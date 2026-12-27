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
translation_source_fingerprint: 89fd222be63d50115b88543aa615aa19d1c3fbe0c6cc55b460e9822761e7ba96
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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [Mod 目录与加载规则](../../../../mods/layout-and-loading.md) · [弹窗菜单、画布与音效贴图](../../../../mods/ui-canvas-and-media.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=42 volume_functions=113 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**生成安全的确定性随机整数并输出提示**

```lua
local ccb = require("ccb")
-- 使用引擎确定性随机数掷 1~6（切勿用 math.random，以免破坏回放一致性）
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

## 模块与函数详解

### `ccb.services.time` {#ccbtimeapi}

<!-- ccb-lua-class:CcbTimeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L357)

时间与日历服务：读取当前时间、构造时长、比较时刻与快进游戏时钟。

**函数与方法 (13):**

<!-- ccb-lua-function:CcbTimeApi.advance -->
#### `ccb.services.time.advance(duration, expected)` {#ccbtimeapi-advance}

在当前活跃世界中将日历时钟直接向前（或按偏移量）拨动指定的 `TimeDuration`，结果时间点必须落在 `turn_zero..turn_max` 范围内。与 `set_now` 相同，本操作仅直接跳转日历时钟（`simulated_turns = false`），不会逐回合模拟怪物行动或世界演化；支持通过 `expected` 执行乐观并发校验。

- **参数**
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 要推进的时长对象（`TimeDuration`），叠加到当前回合数后不得超出引擎允许的 `turn_zero..turn_max` 范围。
    - `expected`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)，可选）— 可选的乐观并发期望当前时间点（`TimePoint`）。若提供该参数且与世界当前真实时间不一致，则拒绝修改并返回错误码为 `"conflict"` 的失败结果；省略时不检查当前时间。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 为包含 `previous`（修改前的时间快照表）、`current`（修改后的时间快照表）、`delta`（实际变更的 `TimeDuration`）和 `simulated_turns`（固定为 `false`）的表；并发冲突时 `ok == false` 且错误码为 `"conflict"`。

<!-- ccb-lua-function:CcbTimeApi.before_time_starts -->
#### `ccb.services.time.before_time_starts()` {#ccbtimeapi-before_time_starts}

获取引擎原生的“时间开始之前”（`calendar::before_time_starts`，对应回合 `-1`）特殊哨兵时间点，常用于与原生快照中表示“尚未记录/未发生”的时间戳进行比较。

- **参数**
    - 无需传参
- **返回值**
    - 返回表示时间起点之前的原生哨兵 `TimePoint` 对象。

<!-- ccb-lua-function:CcbTimeApi.calendar -->
#### `ccb.services.time.calendar()` {#ccbtimeapi-calendar}

读取当前世界的日历全局配置与关键时间节点快照，包括当前时间详情、大灾变起始点、开局时间、季节与年份长度以及永昼/永夜/永恒季节开关。

- **参数**
    - 无需传参
- **返回值**
    - 返回一个独立的日历配置快照表，包含 `now`（当前时间完整快照表）、`turn_zero`、`start_of_cataclysm`、`start_of_game`（均为 `TimePoint`）、`season_length`、`year_length`、`turn_zero_offset`（均为 `TimeDuration`）、`initial_season`（含 `id`/`index`/`name` 的初始季节表），以及布尔字段 `eternal_season`、`eternal_day` 和 `eternal_night`。

<!-- ccb-lua-function:CcbTimeApi.duration -->
#### `ccb.services.time.duration(value, unit)` {#ccbtimeapi-duration}

根据整数数量与原生时间单位构造一个 `TimeDuration` 时长对象（在引擎中 `1` 回合等于 `1` 秒）。换算后的总回合数必须落在原生有符号 32 位整数范围（`-2147483648..2147483647`）内，否则会抛出溢出异常。

- **参数**
    - `value`（<code>integer</code>）— 时间单位的整数数量（支持正数、零和负数），换算为回合后不得超出 `-2147483648..2147483647`。
    - `unit`（<code>string</code>）— 原生时间单位名称字符串，支持 `'turn'`（回合）、`'second'`（秒）、`'minute'`（分钟）、`'hour'`（小时）、`'day'`（天）或 `'week'`（周）。
- **返回值**
    - 返回构造好的 `TimeDuration` 时长对象。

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
  -- 将 30 回合转换为 TimeDuration 对象，供状态效果或时间推进接口使用
  local dur = ccb.services.time.duration_from_turns(30)
  ```

<!-- ccb-lua-function:CcbTimeApi.infinite_duration -->
#### `ccb.services.time.infinite_duration()` {#ccbtimeapi-infinite_duration}

获取与原生数据定义中“无限持续时间”（`calendar::INDEFINITELY_LONG_DURATION`）一致的 `TimeDuration` 对象，适用于永久状态效果或无期限持续时长比较。

- **参数**
    - 无需传参
- **返回值**
    - 返回表示无限持续时长的原生 `TimeDuration` 对象。

<!-- ccb-lua-function:CcbTimeApi.limits -->
#### `ccb.services.time.limits()` {#ccbtimeapi-limits}

查询引擎日历允许的时间点上下界、回合数范围以及时钟跳转行为元数据。

- **参数**
    - 无需传参
- **返回值**
    - 返回一个独立边界描述表，包含 `minimum`（最早有效 `TimePoint`，即 `turn_zero`）、`maximum`（最晚有效 `TimePoint`，即 `turn_max`）、`minimum_turn`、`maximum_turn`（对应的整数回合数）以及 `set_now_simulates_turns`（固定为 `false`）。

<!-- ccb-lua-function:CcbTimeApi.now -->
#### `ccb.services.time.now()` {#ccbtimeapi-now}

读取当前游戏世界的精确时刻。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `TimePoint` 对象。

<!-- ccb-lua-function:CcbTimeApi.point -->
#### `ccb.services.time.point(turn)` {#ccbtimeapi-point}

根据原生有符号 32 位整数回合编号直接构造对应的 `TimePoint` 时间点对象。

- **参数**
    - `turn`（<code>integer</code>）— 目标回合编号（整数，有效范围为 `-2147483648..2147483647`，其中 `0` 对应 `turn_zero`）。
- **返回值**
    - 返回对应于指定回合数的 `TimePoint` 时间点对象。

<!-- ccb-lua-function:CcbTimeApi.reschedule -->
#### `ccb.services.time.reschedule(key, duration)` {#ccbtimeapi-reschedule}

在当前活跃世界中查找所有匹配指定键名（`key`）的全局定时事件（`timed_event`），并将它们的触发时间统一重排为相对于当前时间的偏移量 `duration`。若当前没有任何匹配该键名的定时事件，操作仍会成功返回且 `matched` 为 `0`、`changed` 为 `false`。

- **参数**
    - `key`（<code>string</code>）— 目标定时事件的字符串键名，不得包含 `NUL` 字节且长度不超过 `256` 字节。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 相对于当前时间的重排时间偏移（`TimeDuration`），换算为回合数后必须在 `-31536000..31536000`（约正负 365 天）范围内。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 为包含 `key`（事件键名）、`duration`（传入的 `TimeDuration`）、`matched`（匹配并重排的事件数量）以及 `changed`（是否有至少一个事件被更新的布尔值）的表。

<!-- ccb-lua-function:CcbTimeApi.set_now -->
#### `ccb.services.time.set_now(point, expected)` {#ccbtimeapi-set_now}

将当前活跃世界的日历当前时间直接设置为目标 `TimePoint`（目标时间必须在 `turn_zero..turn_max` 范围内）。该操作仅更新世界时钟本身，不会模拟中间经过的回合（`simulated_turns = false`）；可传入 `expected` 实现乐观并发保护。

- **参数**
    - `point`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)）— 要设置成的目标日历时间点（`TimePoint`），必须处于 `turn_zero..turn_max` 范围内。
    - `expected`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)，可选）— 可选的期望当前时间点（`TimePoint`）。若传入且与修改前的真实世界时间不相等，则放弃修改并返回错误码为 `"conflict"` 的结果；省略时直接覆盖当前时间。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 为包含 `previous`（修改前时间快照表）、`current`（修改后时间快照表）、`delta`（新旧时间差的 `TimeDuration`）与 `simulated_turns`（固定为 `false`）的表；若 `expected` 校验不匹配则 `ok == false`。

<!-- ccb-lua-function:CcbTimeApi.snapshot -->
#### `ccb.services.time.snapshot(point)` {#ccbtimeapi-snapshot}

生成指定时间点（或当前世界日历时间）的完整天文与日历快照，包含年月日、时分秒、季节进度、月相、昼夜晨昏标志及当日日出日落时间。

- **参数**
    - `point`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)，可选）— 可选的目标时间点（`TimePoint`），必须在 `turn_zero..turn_max` 范围内；省略或传 `nil` 时默认取当前世界的日历时间。
- **返回值**
    - 返回一个独立日历快照表，包含 `point`、`turn`、`display`、`time_of_day`、`year`、`day_of_year`、`hour`、`minute`、`second`、`season`（含 `id`/`index`/`name`/`day`）、`moon_phase`、昼夜布尔字段（`is_day`/`is_night`/`is_dawn`/`is_dusk`/`is_twilight`）、当日关键时刻 `TimePoint`（`sunrise`/`sunset`/`daylight`/`nightfall`/`noon`）以及 `turns_since_cataclysm`、`turns_since_game_start` 和 `season_turns`。

<!-- ccb-lua-function:CcbTimeApi.turn_zero -->
#### `ccb.services.time.turn_zero()` {#ccbtimeapi-turn_zero}

获取引擎日历的零点基准时间点（`calendar::turn_zero`，对应第 `0` 回合）。

- **参数**
    - 无需传参
- **返回值**
    - 返回表示第 `0` 回合起点的 `TimePoint` 对象。

### `ccb.services.units` {#ccbunitsapi}

<!-- ccb-lua-class:CcbUnitsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16411)

物理量与带单位数值服务（`ccb.services.units`），用于创建支持安全换算与算术比较的强类型 `UnitValue` 对象（涵盖质量、体积、长度、能量、功率、温度、角度、声音、比能量、货币与存储容量共 11 类）。Mod 作者在配置物品属性、计算物理阈值或跨单位读取数值时使用本模块，避免手写倍率换算出错。对于以整数为基准单位的类别（如质量的 `milligram`、体积的 `milliliter`），构造与缩放后的结果必须能精确表示为基准单位的整数，否则会抛出异常。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbUnitsApi.kinds -->
#### `ccb.services.units.kinds()` {#ccbunitsapi-kinds}

列出平台单位系统支持的全部原生单位类别名称（共 11 类，按字母序排列）。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含所有受支持单位类别名称的 1 起始字符串数组（包括 `'angle'`、`'energy'`、`'length'`、`'mass'`、`'memory'`、`'money'`、`'power'`、`'sound'`、`'specific_energy'`、`'temperature'` 与 `'volume'`）。

<!-- ccb-lua-function:CcbUnitsApi.new -->
#### `ccb.services.units.new(kind, value, unit)` {#ccbunitsapi-new}

按指定的物理量类别、数值大小和具体单位名称构造一个强类型 `UnitValue` 对象。对于基准单位为整数的类别（如 `'mass'` 基准为 `'milligram'`、`'volume'` 基准为 `'milliliter'`、`'length'` 基准为 `'millimeter'` 等），传入的数值换算到基准单位后必须能精确表示为 64 位有符号整数，否则会抛出参数错误。

- **参数**
    - `kind`（<code>string</code>）— 原生单位类别名称字符串（例如 `'mass'`、`'volume'`、`'length'`、`'energy'`、`'power'`、`'temperature'`、`'angle'`、`'money'` 等，可由 `services.units.kinds()` 查询）。
    - `value`（<code>integer|number</code>）— 有限的整数或浮点数大小；若所属 `kind` 采用整数基准单位，则换算后的基准值不能带有小数余量。
    - `unit`（<code>string</code>）— 隶属于该 `kind` 类别的具体单位名称字符串（例如 `'mass'` 下的 `'milligram'`/`'gram'`/`'kilogram'`，或 `'temperature'` 下的 `'celsius'`/`'fahrenheit'`/`'kelvin'`，可由 `services.units.units(kind)` 查询）。
- **返回值**
    - 返回构造好的强类型 `UnitValue` 带单位数值对象。

<!-- ccb-lua-function:CcbUnitsApi.units -->
#### `ccb.services.units.units(kind)` {#ccbunitsapi-units}

查询指定物理量单位类别下支持的所有具体单位名称列表。

- **参数**
    - `kind`（<code>string</code>）— 原生单位类别名称字符串（如 `'mass'`、`'volume'`、`'temperature'` 等）；若传入未知类别名会抛出参数错误。
- **返回值**
    - 返回该单位类别下所有受支持单位名称的 1 起始字符串数组。

### `ccb.services.random` {#ccbplatformrandomapi}

<!-- ccb-lua-class:CcbPlatformRandomApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20101) · **继承:** [<code>CcbRandomApi</code>](#ccbrandomapi)

确定性随机数与概率检定服务（`ccb.services.random`），提供当前 Mod 独立随机流与引擎全局共享原生 RNG 两套随机数接口。常规脚本逻辑应优先使用 `int`、`chance`、`one_in`、`probability`、`sample_integers` 与 `contested`，它们消耗 Mod 专属的确定性随机流而不会改变游戏本体的全局随机序列；仅在需要与原生机制或存档重建附魔回调严格对齐随机次数时才使用 `native_*` 与 `weighted_index`。所有随机函数都必须在活跃的运行时回调中使用，且禁止在声明为纯函数（pure）的钩子内触发。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbPlatformRandomApi.chance -->
#### `ccb.services.random.chance(numerator, denominator)` {#ccbplatformrandomapi-chance}

在当前 Mod 独立的确定性随机流上按整数分数 `numerator / denominator` 进行一次概率判定，不会推进游戏全局共享的原生 RNG。当分子为 `0` 或等于分母时会直接返回 `false` 或 `true` 而不消耗随机数；其余情况在 `1..denominator` 中均匀抽取整数并与 `numerator` 比较。

- **参数**
    - `numerator`（<code>integer</code>）— 概率分子整数，必须满足 `0 <= numerator <= denominator`。
    - `denominator`（<code>integer</code>）— 概率分母正整数，取值范围为 `1..1000000000`。
- **返回值**
    - 若本次整数概率检定命中则返回 `true`，未命中则返回 `false`。

<!-- ccb-lua-function:CcbPlatformRandomApi.contested -->
#### `ccb.services.random.contested(check, difficulty, die_size)` {#ccbplatformrandomapi-contested}

在当前 Mod 独立的确定性随机流上执行一次对抗检定：投掷一枚 `1..die_size` 的均匀整数骰，判断 `骰点 + check > difficulty` 是否成立。该检定不会推进游戏全局共享的原生 RNG。

- **参数**
    - `check`（<code>number</code>）— 发起方的检定加值或能力数值（必须为有限实数）。
    - `difficulty`（<code>number</code>）— 目标难度阈值（必须为有限实数）；投掷结果加上 `check` 必须严格大于该值才算成功。
    - `die_size`（<code>integer</code>，可选）— 可选的骰子面数上限（正整数，范围 `1..1000000000`）；省略或传 `nil` 时默认使用 `10`（即投掷 `1..10`）。
- **返回值**
    - 当 `random(1, die_size) + check > difficulty` 时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformRandomApi.int -->
#### `ccb.services.random.int(minimum, maximum)` {#ccbplatformrandomapi-int}

在当前 Mod 独立的确定性随机流上，从闭区间 `[minimum, maximum]` 中均匀抽取一个随机整数。不会推进引擎全局共享的原生 RNG，仅可在活跃的运行时回调且非纯函数钩子中使用。

- **参数**
    - `minimum`（<code>integer</code>）— 闭区间下界整数，范围须在 `-2147483648..2147483647` 内且满足 `minimum <= maximum`。
    - `maximum`（<code>integer</code>）— 闭区间上界整数，范围须在 `-2147483648..2147483647` 内且满足 `minimum <= maximum`。
- **返回值**
    - 返回抽中的闭区间 `[minimum, maximum]` 内的随机整数。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_float -->
#### `ccb.services.random.native_float(minimum, maximum)` {#ccbplatformrandomapi-native_float}

通过引擎全局共享的原生 `rng_float` 抽取一个随机浮点数（支持在普通运行时回调及存档重建期的附魔回调中使用）。若上下界顺序颠倒会自动交换；上下界相等的有限值仍会照常消耗一次全局原生随机数；若任一边界为 `NaN` 或无穷大，则会输出原生诊断信息并直接返回 `0` 且不消耗随机数。

- **参数**
    - `minimum`（<code>number</code>）— 原生浮点区间的一个端点（若大于 `maximum` 会被自动交换）。
    - `maximum`（<code>number</code>）— 原生浮点区间的另一个端点。
- **返回值**
    - 返回由全局共享原生 RNG 抽取的随机浮点数（边界非法时返回 `0`）。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_int -->
#### `ccb.services.random.native_int(minimum, maximum)` {#ccbplatformrandomapi-native_int}

通过引擎全局共享的原生 RNG 从闭区间 `[minimum, maximum]` 中均匀抽取一个随机整数（支持在普通运行时回调及存档重建期的附魔回调中使用）。与 `services.random.int` 不同，本函数会推进全局游戏随机流。

- **参数**
    - `minimum`（<code>integer</code>）— 闭区间下界整数，范围须在 `-2147483648..2147483647` 内且满足 `minimum <= maximum`。
    - `maximum`（<code>integer</code>）— 闭区间上界整数，范围须在 `-2147483648..2147483647` 内且满足 `minimum <= maximum`。
- **返回值**
    - 返回由全局共享原生 RNG 抽中的闭区间 `[minimum, maximum]` 内的整数。

<!-- ccb-lua-function:CcbPlatformRandomApi.native_probability -->
#### `ccb.services.random.native_probability(numerator, denominator)` {#ccbplatformrandomapi-native_probability}

通过引擎全局共享的原生 `x_in_y`（`ratio`）机制执行一次概率检定，同样可在存档重建期的附魔回调中使用。参数不做额外截断，每次调用固定消耗一次全局原生浮点随机数并与 `numerator / denominator` 比较。

- **参数**
    - `numerator`（<code>number</code>）— 概率分子实数，原样透传给原生 `x_in_y` 比较逻辑而不做裁剪。
    - `denominator`（<code>number</code>）— 概率分母实数，原样透传给原生 `x_in_y` 比较逻辑而不做裁剪。
- **返回值**
    - 若原生概率抽取命中则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformRandomApi.one_in -->
#### `ccb.services.random.one_in(denominator)` {#ccbplatformrandomapi-one_in}

在当前 Mod 独立的确定性随机流上执行“N 分之一”（`1 / denominator`）概率判定，不会推进全局共享原生 RNG。分母会先向零截断为整数；截断后小于或等于 `1` 时直接返回 `true` 且不消耗随机数。

- **参数**
    - `denominator`（<code>number</code>）— 有限实数分母，向零截断后的整数须在 `-2147483648..2147483647` 范围内；截断值 `<= 1` 时必定命中。
- **返回值**
    - 若命中 `1 / trunc(denominator)` 概率（或分母截断后 `<= 1`）则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformRandomApi.probability -->
#### `ccb.services.random.probability(numerator, denominator)` {#ccbplatformrandomapi-probability}

在当前 Mod 独立的确定性随机流上按实数比值 `numerator / denominator` 进行连续概率判定，不会推进全局共享原生 RNG。当 `numerator == 0` 时直接返回 `false`，当 `numerator == denominator` 时直接返回 `true`（这两种边界均不消耗随机数）。

- **参数**
    - `numerator`（<code>number</code>）— 有限实数分子，必须满足 `0 <= numerator <= denominator`。
    - `denominator`（<code>number</code>）— 有限正实数分母，必须满足 `denominator > 0` 且 `numerator <= denominator`。
- **返回值**
    - 若浮点随机抽取结果命中 `numerator / denominator` 概率则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformRandomApi.sample_integers -->
#### `ccb.services.random.sample_integers(minimum, maximum, count, with_replacement)` {#ccbplatformrandomapi-sample_integers}

在当前 Mod 独立的确定性随机流上，从闭区间 `[minimum, maximum]` 中连续抽取 `count` 个随机整数（默认无放回抽样，保证元素互不重复）。不会推进全局共享原生 RNG。

- **参数**
    - `minimum`（<code>integer</code>）— 抽样闭区间下界整数，取值范围为 `-1000000000..1000000000` 且须满足 `minimum <= maximum`。
    - `maximum`（<code>integer</code>）— 抽样闭区间上界整数，取值范围为 `-1000000000..1000000000` 且须满足 `minimum <= maximum`。
    - `count`（<code>integer</code>）— 要抽取的整数个数，取值范围为 `0..1024`；在无放回模式（`with_replacement = false`）下不得超过区间总长度 `maximum - minimum + 1`。
    - `with_replacement`（<code>boolean</code>，可选）— 可选的布尔值，省略或传 `nil` 时默认为 `false`（无放回抽样，返回结果互不重复）；设为 `true` 时改为有放回抽样，允许出现重复值。
- **返回值**
    - 返回按抽取顺序排列的 1 起始稠密整数数组（长度为 `count`）。

<!-- ccb-lua-function:CcbPlatformRandomApi.weighted_index -->
#### `ccb.services.random.weighted_index(weights)` {#ccbplatformrandomapi-weighted_index}

按照引擎原生 `weighted_int_list` 语义并使用全局共享的原生 RNG，从权重数组中按权重比例随机挑选一个原始行号（1 起始索引）。权重小于或等于 `0` 的行会被忽略；即使所有行权重之和为 `0` 或仅有一行正权重，也会固定消耗一次全局原生随机数。

- **参数**
    - `weights`（<code>integer[]</code>）— 由有符号 32 位整数（`-2147483648..2147483647`）组成的 1 起始稠密数组；其中所有正权重的累加总和不得超过 `2147483647`。
- **返回值**
    - 返回被抽中元素在原数组中的 1 起始整数索引；若数组为空或没有任何大于 `0` 的正权重行，则在消耗一次全局 RNG 后返回 `nil`。

### `CcbRandomApi` {#ccbrandomapi}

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

### `ccb.services.constants` {#ccbconstantsapi}

<!-- ccb-lua-class:CcbConstantsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16272)

引擎核心物理与环境常量查询服务（`ccb.services.constants`），以独立快照表的形式暴露人体冷热体温阈值与环境光照基准等底层常量。Mod 作者在编写体温判定、环境舒适度或光照阈值逻辑时可读取本模块，而无需在脚本中硬编码魔数。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbConstantsApi.snapshot -->
#### `ccb.services.constants.snapshot()` {#ccbconstantsapi-snapshot}

获取引擎核心生理体温阈值与环境光照基准常量的独立快照表。

- **参数**
    - 无需传参
- **返回值**
    - 返回一个独立常量快照表，包含 `body_temperature`（含摄氏度浮点数 `cold_c`、`normal_c`、`hot_c`）与 `lighting`（含环境明亮阈值 `ambient_lit`）。

### `ccb.services.variables` {#ccbvariablesapi}

<!-- ccb-lua-class:CcbVariablesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19108</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19108)

实体、全局与回调上下文变量存储服务（`ccb.services.variables`），用于读写挂载在生物、物品、载具、终端机（`computer`）上的原生 `diag_value` 变量，以及世界全局变量与回调 `context` 槽位。Mod 作者在跨钩子持久化自定义状态、与原生对话/数学表达式共享变量或按 `u`/`npc`/`global`/`context`/`var` 作用域动态解析变量时使用本模块。读取方法可在任意可读阶段执行（其中 `get_string`/`get_number`/`get_tripoint` 等类型化读取可避免无关大数组的完整快照开销），而所有写入、复制与删除方法均必须在可写阶段的活跃运行时回调中执行。

**函数与方法 (19):**

<!-- ccb-lua-function:CcbVariablesApi.copy -->
#### `ccb.services.variables.copy(source_owner, source_key, destination_owner, destination_key)` {#ccbvariablesapi-copy}

在底层原生存储之间直接复制一个变量值，无需将大数组、显式空值、坐标或超长含 `NUL` 字符串绕经 Lua 层转换。要求在可写阶段的活跃运行时回调中使用；写入前会先校验源和目标双方的句柄有效性，若源键不存在则会在目标键写入一个显式原生空值。

- **参数**
    - `source_owner`（<code>GameHandle|CcbDialogueParticipant|nil</code>）— 源变量所属的生物、物品、载具或终端机句柄（`GameHandle` 或对话参与者对象）；传 `nil` 表示从世界全局变量表读取。
    - `source_key`（<code>string</code>）— 源变量的原始字符串键名，不受回调上下文键长限制。
    - `destination_owner`（<code>GameHandle|CcbDialogueParticipant|nil</code>）— 目标变量所属的生物、物品、载具或终端机句柄（`GameHandle` 或对话参与者对象）；传 `nil` 表示写入世界全局变量表。
    - `destination_key`（<code>string</code>）— 目标变量的原始字符串键名，不受回调上下文键长限制；允许与源对象和源键名相同。
- **返回值**
    - 返回 `CcbVariableCopyResult`（`CcbResult`）：当 `ok == true` 时，`value` 包含布尔字段 `source_exists`（源键原本是否存在）和 `destination_existed`（目标键在覆盖前是否已存在）；若任一句柄无效或缺少活跃世界则返回错误结果。

<!-- ccb-lua-function:CcbVariablesApi.get -->
#### `ccb.services.variables.get(owner, key)` {#ccbvariablesapi-get}

读取指定实体（生物、物品、载具或终端机）上存储的任意类型原生变量值，并将其转换为对应的 Lua 值。若变量键不存在或存储的是顶层显式空值，`value.value` 均为 `nil`，可通过 `value.exists` 区分两者。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 持有该变量的实时生物、物品、载具或终端机对象（`GameHandle` 或 `CcbDialogueParticipant`）。
    - `key`（<code>string</code>）— 实体变量存储中的原始字符串键名，不受回调上下文的键名限制。
- **返回值**
    - 返回 `CcbVariableReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = any }`（数组内的空槽位使用 `services.types.null` 表示）；句柄失效时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.get_context_number -->
#### `ccb.services.variables.get_context_number(context, key, options)` {#ccbvariablesapi-get_context_number}

按原生数值语义读取回调上下文表（`context`）中指定槽位的数值，布尔值会按原生规则折算为 `1` 或 `0`，`services.types.null` 返回 `0` 且不报错。默认模式下若槽位存放的是字符串、表（数组）或绝对地图格坐标，会触发原生类型不匹配诊断并返回 `0`（不会遍历表内元素）；开启 `strict = true` 时则改为返回结构化的 `variable_type_mismatch` 错误且不输出诊断。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 回调上下文键值表；传 `nil` 时视为所有键均不存在。
    - `key`（<code>string</code>）— 上下文槽位的原始字符串键名，支持空字符串、超长键名以及内嵌 `NUL` 字节。
    - `options`（[<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions)，可选）— 可选的数值读取配置表（`CcbVariableNumberReadOptions`），支持布尔字段 `strict`（默认为 `false`；设为 `true` 时遇到不兼容类型返回 `variable_type_mismatch` 错误而非诊断加 `0`）。
- **返回值**
    - 返回 `CcbVariableNumberReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = number&#124;nil }`（键缺失时 `value` 为 `nil`，显式空值时为 `0`）；严格模式下类型不兼容时 `ok == false` 且错误码为 `"variable_type_mismatch"`。

<!-- ccb-lua-function:CcbVariablesApi.get_context_string -->
#### `ccb.services.variables.get_context_string(context, key)` {#ccbvariablesapi-get_context_string}

按原生字符串语义读取回调上下文表（`context`）中指定槽位的文本，能够精确区分“键缺失”与“显式 `services.types.null` 空值”。字符串会保留完整字节序列；`NullValue` 静默返回空字符串；若槽位是数值、布尔值、Lua 表（在此仅作为外层数组类型看待，不复制或校验内部元素）或绝对地图格坐标，则输出原生类型不匹配诊断并返回空字符串。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 回调上下文键值表；传 `nil` 时视为所有键均不存在。
    - `key`（<code>string</code>）— 上下文槽位的原始字符串键名，允许空串、控制字符、超长键名及内嵌 `NUL` 字节。
- **返回值**
    - 返回 `CcbVariableStringReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = string&#124;nil }`（键存在时返回字符串，键缺失时 `exists == false` 且 `value == nil`）。

<!-- ccb-lua-function:CcbVariablesApi.get_context_tripoint -->
#### `ccb.services.variables.get_context_tripoint(context, key)` {#ccbvariablesapi-get_context_tripoint}

按原生三维坐标语义读取回调上下文表（`context`）中的指定槽位，其中存放的坐标必须是绝对地图格（`abs` + `map_square`）的 `TripointCoord`。`services.types.null` 会静默返回原点零坐标；数值、布尔值、普通字符串（不会当作旧版坐标字符串解析）以及 Lua 表（不遍历表内容）会输出原生类型诊断并返回零坐标。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 回调上下文键值表；传 `nil` 时视为所有键均不存在。
    - `key`（<code>string</code>）— 上下文槽位的原始字符串键名。
- **返回值**
    - 返回 `CcbVariableTripointReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = TripointCoord&#124;nil }`（存在时为绝对地图格 `TripointCoord`，键缺失时为 `nil`）。

<!-- ccb-lua-function:CcbVariablesApi.get_global -->
#### `ccb.services.variables.get_global(key)` {#ccbvariablesapi-get_global}

从当前活跃世界的全局变量表中读取指定键名的任意类型原生变量值，并转换为对应的 Lua 值。

- **参数**
    - `key`（<code>string</code>）— 世界全局变量表中的原始字符串键名，不受回调上下文键名限制。
- **返回值**
    - 返回 `CcbVariableReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = any }`（键缺失或顶层显式空值时 `value` 为 `nil`，由 `exists` 区分）；无活跃世界时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.get_global_number -->
#### `ccb.services.variables.get_global_number(key, options)` {#ccbvariablesapi-get_global_number}

直接按原生数值类型读取世界全局变量，保留旧版数字字符串转换缓存与原生类型诊断，且不会触发无关数组类型的快照转换限制。默认模式下不兼容的存储类型会输出原生诊断并返回 `0`；若在 `options` 中将 `strict` 设为 `true`，则改为返回结构化的 `variable_type_mismatch` 错误。

- **参数**
    - `key`（<code>string</code>）— 世界全局变量表的原始字符串键名。
    - `options`（[<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions)，可选）— 可选的数值读取配置表（`CcbVariableNumberReadOptions`），支持 `strict` 布尔选项（默认为 `false`；设为 `true` 时对不兼容类型返回错误而非 `0`）。
- **返回值**
    - 返回 `CcbVariableNumberReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = number&#124;nil }`（显式空值返回 `0`，键缺失返回 `nil`）；严格模式类型不匹配或无活跃世界时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.get_global_string -->
#### `ccb.services.variables.get_global_string(key)` {#ccbvariablesapi-get_global_string}

直接按原生字符串类型读取世界全局变量，无需将完整的底层存储值（如大型数组）转换到 Lua。保留完整的原始字节序列、旧版字符串转换语义及类型不匹配时的原生诊断提示。

- **参数**
    - `key`（<code>string</code>）— 世界全局变量表的原始字符串键名，完整保留所有字节。
- **返回值**
    - 返回 `CcbVariableStringReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = string&#124;nil }`（空值或不兼容类型返回空字符串 `""`，键缺失返回 `nil`）；无活跃世界时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.get_global_tripoint -->
#### `ccb.services.variables.get_global_tripoint(key)` {#ccbvariablesapi-get_global_tripoint}

直接按原生三维坐标类型读取世界全局变量，保留与 `get_tripoint` 完全一致的旧版坐标转换、存在性标记与类型诊断行为，且不会遍历无关数组。

- **参数**
    - `key`（<code>string</code>）— 世界全局变量表的原始字符串键名。
- **返回值**
    - 返回 `CcbVariableTripointReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = TripointCoord&#124;nil }`（显式空值或不兼容类型返回零坐标，键缺失返回 `nil`）；无活跃世界时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.get_number -->
#### `ccb.services.variables.get_number(owner, key, options)` {#ccbvariablesapi-get_number}

直接按原生数值类型读取指定实体（生物、物品、载具或终端机）上的变量，包含完整的句柄生命周期校验且不会快照无关数组。当设置 `options.strict = true` 时，可准确将存储类型不匹配（返回 `variable_type_mismatch` 错误）与合法的 `0` 或缺失键区分开来，而失效句柄依然保持原有的句柄错误码。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 持有该变量的生物、物品、载具或终端机对象（`GameHandle` 或 `CcbDialogueParticipant`）。
    - `key`（<code>string</code>）— 实体变量的原始字符串键名。
    - `options`（[<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions)，可选）— 可选的数值读取配置表（`CcbVariableNumberReadOptions`），支持 `strict` 布尔选项（默认为 `false`）。
- **返回值**
    - 返回 `CcbVariableNumberReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = number&#124;nil }`；句柄失效或严格模式下类型不匹配时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.get_string -->
#### `ccb.services.variables.get_string(owner, key)` {#ccbvariablesapi-get_string}

直接按原生字符串类型读取指定实体（生物、物品、载具或终端机）上的变量，跳过对无关数组结构的 Lua 快照转换。完整保留字节序列、旧版字符串转换及类型不匹配时的原生诊断信息。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 持有该变量的生物、物品、载具或终端机对象（`GameHandle` 或 `CcbDialogueParticipant`）。
    - `key`（<code>string</code>）— 实体变量的原始字符串键名，完整保留所有字节序列。
- **返回值**
    - 返回 `CcbVariableStringReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = string&#124;nil }`（键缺失时为 `nil`，空值或不兼容类型时为空字符串）；句柄失效时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.get_tripoint -->
#### `ccb.services.variables.get_tripoint(owner, key)` {#ccbvariablesapi-get_tripoint}

直接按原生三维坐标类型读取指定实体（生物、物品、载具或终端机）上存储的坐标变量，保留句柄生命周期校验、旧版坐标转换与类型诊断。显式空值返回零坐标，不兼容类型输出原生诊断并返回零坐标；普通字符串不会被当作旧版坐标解析，无关数组也不会被遍历。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 持有该变量的生物、物品、载具或终端机对象（`GameHandle` 或 `CcbDialogueParticipant`）。
    - `key`（<code>string</code>）— 实体变量的原始字符串键名，支持空字符串、超长键名及内嵌 `NUL` 字节。
- **返回值**
    - 返回 `CcbVariableTripointReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = TripointCoord&#124;nil }`（绝对地图格 `TripointCoord`，键缺失时为 `nil`）；句柄失效时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.remove -->
#### `ccb.services.variables.remove(owner, key, options)` {#ccbvariablesapi-remove}

在可写阶段的活跃运行时回调中，从指定实体（生物、物品、载具或终端机）的变量表里彻底删除给定的键（删除后 `exists` 变为 `false`，区别于写入 `nil` 保留空槽位）。若该键原本就不存在，操作同样成功且 `value.removed` 为 `false`。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 持有该变量的实时生物、物品、载具或终端机对象（`GameHandle` 或 `CcbDialogueParticipant`）。
    - `key`（<code>string</code>）— 要删除的实体变量原始字符串键名，不受回调上下文键名限制。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 可选的变更选项表（`CcbVariableMutationOptions`），传 `nil` 时默认 `include_before = true`；若将 `include_before` 设为 `false`，则跳过删除前旧值的 Lua 转换并在返回结果中省略 `before` 字段。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 包含布尔值 `removed`（该键原本是否存在并被移除），以及默认附带的 `before`（移除前的旧值，当 `include_before = false` 时省略）；句柄失效时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.remove_global -->
#### `ccb.services.variables.remove_global(key, options)` {#ccbvariablesapi-remove_global}

在可写阶段的活跃运行时回调中，从当前世界的全局变量表里彻底删除指定的键。

- **参数**
    - `key`（<code>string</code>）— 要删除的世界全局变量原始字符串键名，不受回调上下文键名限制。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 可选的变更选项表（`CcbVariableMutationOptions`），传 `nil` 时默认 `include_before = true`；设为 `{ include_before = false }` 可省略返回表中的 `before` 旧值快照。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 包含布尔值 `removed` 及默认附带的 `before` 旧值（`include_before = false` 时省略）；无活跃世界时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.resolve -->
#### `ccb.services.variables.resolve(context, actor, scope, key, participants)` {#ccbvariablesapi-resolve}

按原生变量作用域（`'u'`、`'npc'`、`'global'`、`'context'` 或支持最多 8 层间接引用的 `'var'`）解析并读取变量值。在未提供 `participants` 表时，`'u'` 与 `'npc'` 作用域均以显式传入的 `actor` 为变量拥有者；若提供了 `participants` 表，则 `'u'` 选取其中的 `alpha`、`'npc'` 选取其中的 `beta`（包括 `'var'` 间接跳转后的目标作用域，若对应参与者缺席则视为变量缺失而非回退到 `actor`）。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 供 `'context'` 与 `'var'` 间接引用查找的回调上下文数据表；传 `nil` 时上下文键均视为不存在。
    - `actor`（<code>GameHandle|CcbDialogueParticipant|nil</code>）— 当未提供 `participants` 时，供 `'u'` 或 `'npc'` 作用域使用的显式实体拥有者（`GameHandle`、`CcbDialogueParticipant` 或 `nil`）。
    - `scope`（<code>&#x27;u&#x27;|&#x27;npc&#x27;|&#x27;global&#x27;|&#x27;context&#x27;|&#x27;var&#x27;</code>）— 变量作用域名称，必须为 `'u'`、`'npc'`、`'global'`、`'context'` 或 `'var'`（其中 `'var'` 会先从 `context[key]` 读取目标变量描述符字符串再继续间接解析）。
    - `key`（<code>string</code>）— 所选作用域下的原始变量键名，允许空串、超长键名、ASCII 控制字符及内嵌 `NUL` 字节。
    - `participants`（<code>{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?</code>）— 可选的对话双人参与者映射表 `{ alpha = ..., beta = ... }`（不传时传 `nil`）。一旦提供该表，`'u'` 作用域将固定查找 `participants.alpha`，`'npc'` 作用域将固定查找 `participants.beta`。
- **返回值**
    - 返回 `CcbVariableReadResult`（`CcbResult`）：当 `ok == true` 时，`value` 为 `{ exists = boolean, value = any }`（显式空值 `NullValue` 返回 `exists = true, value = nil`）；句柄失效或世界不可用时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.set -->
#### `ccb.services.variables.set(owner, key, value, options)` {#ccbvariablesapi-set}

在可写阶段的活跃运行时回调中，向指定实体（生物、物品、载具或终端机）写入或覆盖一个原生变量。注意对实体变量传入 `nil` 或 `services.types.null` 会存入一个 `exists = true` 的显式原生空值（若想彻底移除键请使用 `remove`）；顶层字符串完整保留全部字节（含 `NUL`），顶层数值完整保留 IEEE 双精度浮点数（含正负无穷大与 `NaN`）。

- **参数**
    - `owner`（<code>GameHandle|CcbDialogueParticipant</code>）— 目标实时生物、物品、载具或终端机对象（`GameHandle` 或 `CcbDialogueParticipant`）。
    - `key`（<code>string</code>）— 实体变量的原始字符串键名，不受回调上下文键名限制。
    - `value`（<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>）— 要写入的变量值，支持布尔值（按 `1`/`0` 存储）、数值、字符串、绝对地图格 `TripointCoord`、`services.types.null`、稠密嵌套数组（数组内字符串仍有长度边界）或 `nil`（存入显式空值）。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 可选的变更选项表（`CcbVariableMutationOptions`），传 `nil` 时默认包含写入前的旧值快照 `before`；设 `{ include_before = false }` 可跳过旧值转换并省略 `before`。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 包含布尔值 `existed`（写入前该键是否已存在）、`after`（写入后的新值 Lua 表示）以及默认附带的 `before`（写入前旧值，`include_before = false` 时省略）；句柄失效时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.set_global -->
#### `ccb.services.variables.set_global(key, value, options)` {#ccbvariablesapi-set_global}

在可写阶段的活跃运行时回调中，向当前世界的全局变量表写入或覆盖一个原生变量。传入 `nil` 或 `services.types.null` 会写入 `exists = true` 的显式空值；顶层字符串保留全部字节序列，顶层数值保留完整 IEEE 双精度浮点表示（含无穷大与 `NaN`）。

- **参数**
    - `key`（<code>string</code>）— 世界全局变量表的原始字符串键名，不受回调上下文键名限制。
    - `value`（<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>）— 要写入的变量值，支持布尔值、数值、字符串、绝对地图格 `TripointCoord`、`services.types.null`、稠密数组或 `nil`。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 可选的变更选项表（`CcbVariableMutationOptions`），传 `nil` 时默认返回旧值 `before`；设 `{ include_before = false }` 可省略 `before` 并跳过旧值转换。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 包含 `existed`、`after` 以及默认附带的 `before`（`include_before = false` 时省略）；无活跃世界时 `ok == false`。

<!-- ccb-lua-function:CcbVariablesApi.set_resolved -->
#### `ccb.services.variables.set_resolved(context, actor, scope, key, value, participants, options)` {#ccbvariablesapi-set_resolved}

在可写阶段的活跃运行时回调中，按指定作用域（`'u'`、`'npc'`、`'global'`、`'context'` 或 `'var'` 间接引用）解析目标位置并写入变量值。对于 `'context'` 作用域，写入 `nil` 会清除该表键，而写入 `services.types.null` 会保留显式空槽位（使后续 `resolve` 返回 `exists = true, value = nil`）；落到 `'u'`/`'npc'`/`'global'` 的写入（含经 `'var'` 间接跳转到达的目标）均保留顶层字符串的完整字节序列。

- **参数**
    - `context`（<code>table&lt;string, any&gt;|nil</code>）— 供 `'context'` 写入或 `'var'` 间接引用解析使用的回调上下文表；若作用域为 `'context'` 或 `'var'` 但传入 `nil`，将返回 `missing_context` 错误结果。
    - `actor`（<code>GameHandle|CcbDialogueParticipant|nil</code>）— 当未提供 `participants` 时，供 `'u'` 或 `'npc'` 作用域（含间接跳转目标）使用的显式实体拥有者（`GameHandle`、`CcbDialogueParticipant` 或 `nil`）。
    - `scope`（<code>&#x27;u&#x27;|&#x27;npc&#x27;|&#x27;global&#x27;|&#x27;context&#x27;|&#x27;var&#x27;</code>）— 目标变量作用域名称，必须为 `'u'`、`'npc'`、`'global'`、`'context'` 或 `'var'`。
    - `key`（<code>string</code>）— 所选作用域下的原始字符串键名，允许空串、超长键名、控制字符与内嵌 `NUL` 字节。
    - `value`（<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>）— 要写入的变量值（布尔值、数值、字符串、绝对地图格 `TripointCoord`、`services.types.null`、稠密数组或 `nil`）。
    - `participants`（<code>{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?</code>）— 可选的对话参与者表 `{ alpha = ..., beta = ... }`，解析规则与 `resolve` 完全相同；若不需要指定 `participants` 但需传递后面的 `options`，此处请显式传 `nil`。
    - `options`（<code>CcbVariableMutationOptions?</code>）— 可选的变更选项表（`CcbVariableMutationOptions`），传 `nil` 时默认附带旧值 `before`；设 `{ include_before = false }` 时对所有作用域（包括 `'context'`）均省略 `before` 快照。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 包含 `existed`、`after` 及默认附带的 `before`；若缺少目标实体、缺少上下文表或缺少 `'var'` 间接目标，则 `ok == false` 并返回 `missing_actor`、`missing_context` 或 `missing_indirection` 等错误码。

<!-- ccb-lua-function:CcbVariablesApi.set_string_notifying -->
#### `ccb.services.variables.set_string_notifying(character, key, value)` {#ccbvariablesapi-set_string_notifying}

在可写阶段的活跃运行时回调中，向指定角色（`Character`）写入一个原生字符串变量，并立即通过原生对话动作派发该角色的“变量已变更”事件通知（例如触发依赖角色变量的成就、事件统计或监听器）。仅支持实时角色（`Character`），不支持普通怪物、物品或载具。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时角色（玩家或 NPC）的 `GameHandle`；若句柄失效或不是 `Character` 会抛出运行时异常。
    - `key`（<code>string</code>）— 角色变量的原始字符串键名。
    - `value`（<code>string</code>）— 要存入并广播通知的字符串值。
- **返回值**
    - 无返回值；当角色句柄无效或不在可写回调中时直接抛出 Lua 错误。

### `ccb.services.enums` {#ccbenumsapi}

<!-- ccb-lua-class:CcbEnumsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16278)

引擎枚举反射与构造服务（`ccb.services.enums`），用于查询引擎支持的枚举族元数据、校验枚举成员名称以及构造强类型 `GameEnum` 值。Mod 作者在向原生接口传递方向、消息级别、身体部位、阵营态度、音效声道等枚举参数，或排查旧版枚举是否已迁移为动态 `GameId` 时使用本模块。部分已在引擎中改为 JSON 动态定义的类别会标记为 `'dynamic_id'` 并给出替代的 `GameId<...>` 类型说明，而已废弃的旧枚举族则标记为 `'not_applicable'`。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbEnumsApi.describe -->
#### `ccb.services.enums.describe(kind)` {#ccbenumsapi-describe}

获取指定原生枚举族的独立描述元数据，包含该枚举族在当前引擎中的状态（原生固定枚举 `'native'`、已转为 JSON 动态 ID 的 `'dynamic_id'`，或已移除不适用的 `'not_applicable'`）、替代类型建议以及当前可选成员总数。

- **参数**
    - `kind`（<code>string</code>）— 原生枚举族名称字符串（如 `'Direction'`、`'BodyPart'`、`'MsgType'`、`'DamageType'` 等，可由 `services.enums.kinds()` 获取）；传入未知枚举族名会抛出参数错误。
- **返回值**
    - 返回包含 `kind`（枚举族名）、`status`（`'native'`/`'dynamic_id'`/`'not_applicable'`）、`available`（布尔值，是否可用）、`replacement`（建议替代类型字符串，如 `'GameId<damage_type>'`，无则为空串）、`reason`（迁移或废弃原因说明）和 `count`（枚举值数量）的独立表。

<!-- ccb-lua-function:CcbEnumsApi.has -->
#### `ccb.services.enums.has(kind, name)` {#ccbenumsapi-has}

检查指定的枚举族中是否存在给定名称的枚举成员。若该枚举族在当前引擎中标记为 `'not_applicable'` 则返回 `false`；但若 `kind` 本身是未注册的枚举族名则会抛出参数错误。

- **参数**
    - `kind`（<code>string</code>）— 原生枚举族名称字符串（如 `'MsgType'`、`'Attitude'`、`'SfxChannel'` 等）。
    - `name`（<code>string</code>）— 待检测是否存在的枚举成员名称字符串（如 `'warning'`、`'hostile'` 等）。
- **返回值**
    - 若该枚举族可用且包含该成员名称则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbEnumsApi.kinds -->
#### `ccb.services.enums.kinds()` {#ccbenumsapi-kinds}

列出枚举反射服务所登记的全部枚举族名称列表（包括原生枚举、动态 ID 兼容枚举及已退役的占位枚举族）。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含所有枚举族名称的 1 起始字符串数组（如 `'ActionId'`、`'Attitude'`、`'BodyPart'`、`'Direction'`、`'MoonPhase'`、`'MsgType'`、`'SfxChannel'` 等）。

<!-- ccb-lua-function:CcbEnumsApi.value -->
#### `ccb.services.enums.value(kind, name)` {#ccbenumsapi-value}

根据枚举族名称与成员名称构造对应的强类型 `GameEnum` 枚举值对象（若枚举族不可用或成员名称不存在则抛出参数错误）。

- **参数**
    - `kind`（<code>string</code>）— 可用的枚举族名称字符串（其 `status` 不能为 `'not_applicable'`）。
    - `name`（<code>string</code>）— 属于该枚举族的有效成员名称字符串。
- **返回值**
    - 返回对应的 `GameEnum` 强类型枚举对象（带有只读属性 `kind`、`name` 与 0 起始序号 `ordinal`）。

<!-- ccb-lua-function:CcbEnumsApi.values -->
#### `ccb.services.enums.values(kind, offset, limit)` {#ccbenumsapi-values}

分页枚举指定枚举族下的成员，并返回由强类型 `GameEnum` 对象组成的有序数组。不可对状态为 `'not_applicable'` 的已废弃枚举族使用。

- **参数**
    - `kind`（<code>string</code>）— 可用的原生枚举族名称字符串。
    - `offset`（<code>integer</code>，可选）— 可选的 0 起始分页跳过条数（范围 `0..1000000`）；省略或传 `nil` 时默认为 `0`。
    - `limit`（<code>integer</code>，可选）— 可选的单页最大返回条数（范围 `0..512`）；省略或传 `nil` 时默认为 `128`。
- **返回值**
    - 返回当前分页区间内的 1 起始 `GameEnum` 对象数组表。

### `ccb.services.types` {#ccbtypesapi}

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
  -- 分别构造物品类型 ID 与状态效果类型 ID，防止传错类别
  local item_id = ccb.services.types.id("itype", "scrap")
  local eff_id = ccb.services.types.id("effect_type", "poison")
  ```

<!-- ccb-lua-function:CcbTypesApi.id_kinds -->
#### `ccb.services.types.id_kinds()` {#ccbtypesapi-id_kinds}

列出引擎平台支持用于 `services.types.id(kind, value)` 与 `services.registry.definitions` 的全部强类型 `GameId` 种类名称。

- **参数**
    - 无需传参
- **返回值**
    - 返回按字母序排列的所有受支持 `GameId` 种类名称的 1 起始字符串数组（如 `'achievement'`、`'addiction'`、`'bionic'`、`'body_part'`、`'effect'`、`'item'`、`'monster'`、`'mutation'`、`'recipe'`、`'skill'`、`'spell'` 等）。

### `ccb.services.registry` {#ccbregistryapi}

<!-- ccb-lua-class:CcbRegistryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20863)

原生内容注册表只读查询服务（`ccb.services.registry`），支持按原始字符串种类名与字符串 ID 检索物品、怪物、地形、家具、配方、变异、仿生、身体部位、JSON 旗标与技能共 10 类静态定义快照。Mod 作者在运行时按关键词搜索目录、分页枚举定义元数据或查询怪物默认阵营时使用本模块；若已有强类型 `GameId` 或需要检查非目录类 ID 的有效性，也可配合子表 `services.registry.definitions` 使用。目录索引会在游戏语言切换时自动刷新并递增 `revision()` 版本号，便于脚本安全地失效本地缓存。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>definitions</code> | [<code>CcbRegistryDefinitionsApi</code>](#ccbregistrydefinitionsapi) | 对应定义的配置项。 |

**函数与方法 (5):**

<!-- ccb-lua-function:CcbRegistryApi.get -->
#### `ccb.services.registry.get(kind, id)` {#ccbregistryapi-get}

按原始目录种类名称与字符串 ID 查询单条静态内容定义的详细快照（支持 `services.registry.kinds()` 列出的 10 类目录）。若该 ID 在对应目录中未定义，则安全返回 `nil`。

- **参数**
    - `kind`（<code>string</code>）— 受支持的原始注册表目录种类名（必须为 `'bionic'`、`'body_part'`、`'furniture'`、`'item'`、`'json_flag'`、`'monster'`、`'mutation'`、`'recipe'`、`'skill'` 或 `'terrain'` 之一）。
    - `id`（<code>string</code>）— 目标定义的原始字符串 ID，字节长度须在 `1..256` 之间。
- **返回值**
    - 若定义存在，返回对应的 `CcbRegistryRawSnapshot` 独立快照表（包含 `kind`、`id`、`name` 以及该类别专属字段，如物品的 `weight_grams`/`volume_ml`/`flags`/`book_skill`、怪物的 `hp`/`speed`/`difficulty`/`default_faction` 等）；不存在时返回 `nil`。

<!-- ccb-lua-function:CcbRegistryApi.kinds -->
#### `ccb.services.registry.kinds()` {#ccbregistryapi-kinds}

获取 `services.registry.get` 与 `services.registry.list` 支持直接枚举和读取完整快照的 10 类原始注册表种类名称。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含 10 个注册表目录种类名的 1 起始字符串数组：`{'bionic', 'body_part', 'furniture', 'item', 'json_flag', 'monster', 'mutation', 'recipe', 'skill', 'terrain'}`。

<!-- ccb-lua-function:CcbRegistryApi.list -->
#### `ccb.services.registry.list(kind, options)` {#ccbregistryapi-list}

在指定的注册表目录种类中按关键词搜索并分页列出定义条目。默认按字符串 ID 升序排列并仅返回轻量的 `{ id, name }` 摘要；当 `options.details` 设为 `true` 时，每个条目会展开为与 `registry.get` 相同的完整属性快照（对传授技能的书籍物品会额外包含 `book_skill` 字段）。

- **参数**
    - `kind`（<code>string</code>）— 要检索的原始注册表目录种类名（`services.registry.kinds()` 返回的 10 类之一）。
    - `options`（[<code>CcbRegistryQuery</code>](#ccbregistryquery)，可选）— 可选的分页与筛选条件表（`CcbRegistryQuery`）：支持 `offset`（`0..1000000`，默认 `0`）、`limit`（`0..256`，默认 `64`）、`query`（最长 `128` 字节的 ASCII 不区分大小写子串，同时匹配 `id` 和本地化 `name`）、`details`（布尔值，默认 `false`）以及 `order`（`'id'` 默认按 ID 字典序，或 `'native'` 保留底层注册表原始枚举顺序）。
- **返回值**
    - 返回分页结果表，包含 `kind`、`revision`、`offset`、`limit`、`total`（匹配总条数）、`returned`（本页返回条数）、`has_more`（是否还有后续页）以及 1 起始的条目数组 `entries`。

<!-- ccb-lua-function:CcbRegistryApi.monster_default_faction -->
#### `ccb.services.registry.monster_default_faction(id)` {#ccbregistryapi-monster_default_faction}

直接按原始怪物类型字符串 ID 读取该怪物定义在原生工厂中的默认怪物阵营（`default_faction`）名称。与 `registry.get('monster', id)` 不同，本函数不做快照层的 ID 长度限制；当传入未知怪物 ID 时，会保留原生类型工厂的诊断报错并返回回退定义的默认阵营。

- **参数**
    - `id`（<code>string</code>）— 原始怪物类型字符串 ID（`mtype_id`），允许空串、超长名称或含 `NUL` 字节的字符串。
- **返回值**
    - 返回该怪物定义的原生默认阵营 ID 字符串。

<!-- ccb-lua-function:CcbRegistryApi.revision -->
#### `ccb.services.registry.revision()` {#ccbregistryapi-revision}

读取内容注册表目录索引的单调递增修订版本号（每当游戏语言切换导致本地化名称缓存刷新时自动递增）。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前注册表缓存的非负整数修订版本号。

### `CcbRegistryDefinitionsApi` {#ccbregistrydefinitionsapi}

<!-- ccb-lua-class:CcbRegistryDefinitionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20837</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20837)

强类型 `GameId` 定义注册表服务（`ccb.services.registry.definitions`），面向所有受支持的 `GameId` 种类提供存在性校验、种类能力描述、单条快照读取与可枚举种类的分页检索。与使用裸字符串 ID 的 `services.registry` 不同，本模块直接接收并返回强类型 `GameId`：其中 10 类核心目录定义提供完整的属性快照（`detail_level = 'snapshot'`）与 `list()` 分页枚举，其余全部 `GameId` 种类则提供身份校验快照（`detail_level = 'identity'`）。

**函数与方法 (6):**

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.describe -->
#### `CcbRegistryDefinitionsApi.describe(kind)` {#ccbregistrydefinitionsapi-describe}

查询任意受支持的强类型 `GameId` 定义种类在注册表中的能力描述，包括是否支持 `list()` 分页枚举、快照精细度级别以及可返回的字段名列表。

- **参数**
    - `kind`（<code>string</code>）— 受支持的 `GameId` 定义种类名（可由 `services.registry.definitions.kinds()` 获取）；传入未知种类会抛出参数错误。
- **返回值**
    - 返回独立描述表，包含 `kind`、`typed`（固定为 `true`）、`enumerable`（布尔值，是否支持 `list` 分页枚举）、`detail_level`（可枚举的 10 类为 `'snapshot'`，其余种类为 `'identity'`）、`fields`（额外属性字段名数组）、`revision`（当前目录修订号）以及在 `enumerable == true` 时附带的已注册总条数 `count`。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.exists -->
#### `CcbRegistryDefinitionsApi.exists(id)` {#ccbregistrydefinitionsapi-exists}

检查给定的强类型 `GameId` 在当前已加载的游戏内容库中是否对应一条真实存在的有效定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 待检查定义是否存在于内容库中的强类型 `GameId` 对象。
- **返回值**
    - 若该 `GameId` 非空且在对应内容定义库中有效存在则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.get -->
#### `CcbRegistryDefinitionsApi.get(id)` {#ccbregistrydefinitionsapi-get}

按强类型 `GameId` 读取一条定义的强类型快照。若该 ID 属于 10 类核心可枚举目录，返回的快照除了 `id`（`GameId`）、`value`、`valid`、`detail_level = 'snapshot'` 外还包含完整的类别属性字段；若是其他 `GameId` 种类，则在定义有效时返回 `detail_level = 'identity'` 的身份确认快照；若定义不存在则返回 `nil`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要读取定义快照的强类型 `GameId` 对象。
- **返回值**
    - 若定义有效，返回 `CcbRegistryTypedSnapshot` 独立快照表（含 `kind`、强类型 `id`、字符串 `value`、`valid = true`、`detail_level` 及相应属性字段）；若定义不存在则返回 `nil`。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.kinds -->
#### `CcbRegistryDefinitionsApi.kinds()` {#ccbregistrydefinitionsapi-kinds}

列出 `services.registry.definitions` 支持的全部强类型 `GameId` 定义种类名称（与 `services.types.id_kinds()` 范围一致）。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含全部受支持 `GameId` 定义种类名称的 1 起始字符串数组。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.list -->
#### `CcbRegistryDefinitionsApi.list(kind, options)` {#ccbregistrydefinitionsapi-list}

分页检索并筛选指定种类的强类型定义条目（仅支持 `describe(kind).enumerable == true` 的 10 类目录定义，对不可枚举的 `GameId` 种类会抛出参数错误）。每个返回的条目都携带强类型 `GameId` 字段 `id` 与原始字符串 `value`；当 `options.details = true` 时返回完整的 `CcbRegistryTypedSnapshot`（传授技能的书籍物品会附带 `book_skill`）。

- **参数**
    - `kind`（<code>string</code>）— 支持枚举的定义种类名称（即 `'bionic'`、`'body_part'`、`'furniture'`、`'item'`、`'json_flag'`、`'monster'`、`'mutation'`、`'recipe'`、`'skill'` 或 `'terrain'`）。
    - `options`（[<code>CcbRegistryQuery</code>](#ccbregistryquery)，可选）— 可选的分页与筛选条件表（`CcbRegistryQuery`）：支持 `offset`（`0..1000000`，默认 `0`）、`limit`（`0..256`，默认 `64`）、`query`（最长 `128` 字节的不区分大小写 ID/名称子串）、`details`（布尔值，默认 `false`）及 `order`（`'id'` 或 `'native'`，默认 `'id'`）。
- **返回值**
    - 返回分页结果表，包含 `kind`、`revision`、`offset`、`limit`、`total`、`returned`、`has_more` 以及携带强类型 `GameId` 的 1 起始条目数组 `entries`。

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.revision -->
#### `CcbRegistryDefinitionsApi.revision()` {#ccbregistrydefinitionsapi-revision}

读取注册表目录的单调递增整数修订版本号（与 `services.registry.revision()` 共享同一计数器，语言切换时自动递增）。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前注册表目录的非负整数修订版本号。

### `ccb.services.serde` {#ccbserdeapi}

<!-- ccb-lua-class:CcbSerdeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16341</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16341)

平台值确定性序列化与反序列化服务（`ccb.services.serde`），可将脱离运行时的 Lua 基础类型、非循环表以及 `GameId`、`GameEnum`、`UnitValue`、`TimePoint`、`TimeDuration`、`PointCoord`、`TripointCoord` 编码为带版本标记的确定性文本格式（`'ccb_lua_value'` v1）。Mod 作者在持久化复杂结构、生成稳定快照摘要或跨边界交换纯数据时使用本模块。编码器会对表键按确定性顺序排序，并严格限制最大字节数（1 MiB）、最大嵌套深度（16 层）、节点总数（16384）与单表条目数（4096）；实时 `GameHandle`、函数、循环引用表与非有限浮点数不可被序列化。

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

将由 `services.serde.encode` 生成的 `'ccb_lua_value'` 序列化文档字符串还原为对应的 Lua 值或平台强类型值对象。解码时会校验格式标识、版本号（v1）、1 MiB 大小上限、JSON 括号嵌套层数、表键唯一性以及 `GameId`/`GameEnum`/`UnitValue`/坐标等强类型值的合法性。

- **参数**
    - `input`（<code>string</code>）— 由 `services.serde.encode` 产出的序列化 JSON 文档字符串（长度不超过 `1048576` 字节）。
- **返回值**
    - 返回反序列化还原出的独立 Lua 基础值、表或平台强类型值对象（如 `GameId`、`GameEnum`、`UnitValue`、`TimeDuration`、`TimePoint`、`PointCoord`、`TripointCoord`）。

<!-- ccb-lua-function:CcbSerdeApi.encode -->
#### `ccb.services.serde.encode(value)` {#ccbserdeapi-encode}

将脱离运行时的 Lua 值或平台强类型值编码为确定性的 `'ccb_lua_value'`（v1）JSON 字符串；表内的整数键和字符串键会按固定规则排序，保证相同数据始终产出逐字节一致的结果。表键仅允许整数或字符串，浮点数必须有限，不支持循环引用表、函数或实时 `GameHandle`，且受单串 64 KiB、累计字符串 512 KiB、深度 16 层、单表 4096 项、总节点 16384 个及总输出 1 MiB 的配额约束。

- **参数**
    - `value`（<code>CcbLuaValue</code>）— 待序列化的独立值（`CcbLuaValue`），支持 `nil`、布尔值、整数、有限浮点数、字符串、非循环表以及 `GameId`、`GameEnum`、`UnitValue`、`TimeDuration`、`TimePoint`、`PointCoord`、`TripointCoord`。
- **返回值**
    - 返回编码后的确定性 JSON 文档字符串，可直接交由 `services.serde.decode` 还原。

<!-- ccb-lua-function:CcbSerdeApi.types -->
#### `ccb.services.serde.types()` {#ccbserdeapi-types}

列出 `services.serde` 序列化器支持的全部平台值类型标签名称。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含 13 种受支持可序列化类型名称的 1 起始字符串数组（`'boolean'`、`'duration'`、`'enum'`、`'float'`、`'game_id'`、`'integer'`、`'nil'`、`'point_coord'`、`'string'`、`'table'`、`'time_point'`、`'tripoint_coord'`、`'unit'`）。

### `ccb.services.mods` {#ccbmodsapi}

<!-- ccb-lua-class:CcbModsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16318</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16318)

当前世界激活 Mod 查询服务（`ccb.services.mods`），用于在游戏运行期检查指定 Mod 是否在当前存档世界中启用，以及按加载顺序读取当前世界激活的 Mod 列表。Mod 作者在编写跨 Mod 联动逻辑或根据可选扩展包切换运行时行为时使用本模块（若需在内容加载引导期检查 Mod 选择，请使用 `content.is_mod_active`）。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbModsApi.active -->
#### `ccb.services.mods.active()` {#ccbmodsapi-active}

获取当前存档世界中已启用的全部 Mod 标识符及其加载顺序快照（若当前尚未加载任何世界，则返回空列表且 `world_active` 为 `false`）。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前世界激活 Mod 快照表（包含按加载顺序排列的 1 起始 Mod ID 字符串数组 `items`、已启用总数 `total` 以及布尔标志 `world_active`；在 `.d.lua` 中亦简记为按加载顺序排列的 Mod ID 列表）。

<!-- ccb-lua-function:CcbModsApi.is_active -->
#### `ccb.services.mods.is_active(id)` {#ccbmodsapi-is_active}

检查指定标识符的 Mod 是否在当前活跃世界的 Mod 加载列表中处于启用状态（当前无活跃世界时返回 `false`）。

- **参数**
    - `id`（<code>string</code>）— 待检查的 Mod 稳定字符串 ID，长度须为 `1..256` 个非控制字符字节。
- **返回值**
    - 若当前存在活跃世界且该 Mod 已启用则返回 `true`，否则返回 `false`。

### `ccb.services.options` {#ccboptionsapi}

<!-- ccb-lua-class:CcbOptionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16328)

底层引擎选项字符串读取服务（`ccb.services.options`），用于按原生选项键名直接读取已注册游戏选项的序列化字符串值。适合在已知选项必然存在时做轻量读取；若需要判断未知选项是否存在、读取完整的本地化名称/默认值快照或直接获取数值转换结果，请改用 `ccb.services.gameplay.options`。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbOptionsApi.get -->
#### `ccb.services.options.get(name)` {#ccboptionsapi-get}

按原生选项键名读取已注册引擎选项的序列化字符串值。若传入的键名未在选项管理器中注册或超出长度限制，会直接抛出参数错误（若需对未知选项安全返回 `nil`，请使用 `services.gameplay.options.value`）。

- **参数**
    - `name`（<code>string</code>）— 已存在的原生引擎选项键名字符串（例如 `'SEASON_LENGTH'`），长度须为 `1..128` 个非 `NUL` 字节。
- **返回值**
    - 返回该引擎选项当前的序列化字符串值。

### `ccb.services.safety` {#ccbsafetyapi}

<!-- ccb-lua-class:CcbSafetyApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16335)

安全模式与周围威胁态势感知服务（`ccb.services.safety`），用于一次性读取玩家当前的安全模式开关/触发状态，以及八个罗盘方位加脚下区域内的可见怪物、NPC 与危险目标统计。Mod 作者在编写战术预警、自动停步辅助或危险态势 HUD/日志提示时使用本模块；仅在已有活跃游戏与主控玩家角色时可用。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbSafetyApi.snapshot -->
#### `ccb.services.safety.snapshot()` {#ccbsafetyapi-snapshot}

捕获主控玩家角色当前的安全模式状态以及周围八个方向与近身区域的可见威胁统计快照。必须在已有活跃游戏与主控玩家角色时使用。

- **参数**
    - 无需传参
- **返回值**
    - 返回一个独立安全态势表，包含 `mode`（`'off'`、`'on'` 或已触发停步的 `'triggered'`）、`triggered`（布尔值，安全模式是否已触发阻断）、`dangerous_in_proximity`（附近是否存在危险生物）、`newly_seen`（是否有新进入视野的威胁），以及长度为 9 的方位统计数组 `directions`（依次对应 `'north'`、`'northeast'`、`'east'`、`'southeast'`、`'south'`、`'southwest'`、`'west'`、`'northwest'` 与 `'local'`，每项含 `id`、`monster_groups`、`monsters`、`npcs` 与 `dangerous`）。

### `ccb.services.messages` {#ccbplatformmessagesapi}

<!-- ccb-lua-class:CcbPlatformMessagesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7668</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7668)

游戏消息日志服务（`ccb.services.messages`），用于向玩家消息栏推送带颜色级别的提示文本、按玩家听觉与地下深度衰减条件有选择地输出声音文字，以及回溯最近的消息历史。Mod 作者在反馈技能/物品结果、输出外界传来的环境声响描述或检查近期日志时使用本模块。无条件推送 `add` 在 `world_ready` 后的非纯函数钩子中即可使用；而带听觉判定的 `add_if_audible` 与 `add_from_outdoors` 要求处于可写阶段，其中地下深度衰减检定消耗 Mod 独立随机流，不会干扰全局原生 RNG。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbPlatformMessagesApi.add -->
#### `ccb.services.messages.add(message, type)` {#ccbplatformmessagesapi-add}

在 `world_ready` 之后向游戏消息日志无条件追加一条提示文本。禁止在要求纯函数（pure）的钩子中使用。

- **参数**
    - `message`（<code>string</code>）— 要写入消息栏的已本地化文本字符串，不得包含 `NUL` 字节且长度不超过 `8192` 字节。
    - `type`（<code>CcbPlatformMessageType</code>，可选）— 可选的原生消息级别名称（`CcbPlatformMessageType`），支持 `'good'`、`'bad'`、`'mixed'`、`'warning'`、`'info'`、`'neutral'`、`'debug'`、`'headshot'`、`'critical'` 或 `'grazing'`；省略或传 `nil` 时默认为 `'neutral'`。
- **返回值**
    - 消息成功推入世界消息队列后固定返回 `true`。

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_from_outdoors -->
#### `ccb.services.messages.add_from_outdoors(message, type)` {#ccbplatformmessagesapi-add_from_outdoors}

在可写阶段模拟一条从地表户外传来的声音类消息：仅当玩家未处于睡眠（`sleep` 效果）且未耳聋时才可能听见；若玩家当前位于地下（`z < 0`），还会根据地下层深与玩家听力能力在当前 Mod 独立随机流上进行一次衰减概率检定（不消耗全局共享原生 RNG）。

- **参数**
    - `message`（<code>string</code>）— 玩家听见时显示的消息文本，不得包含 `NUL` 字节且长度不超过 `8192` 字节。
    - `type`（<code>CcbPlatformMessageType</code>，可选）— 可选的原生消息级别名称（`CcbPlatformMessageType`）；省略或传 `nil` 时默认为 `'neutral'`。
- **返回值**
    - 返回布尔值：若通过了清醒、听觉与地下深度衰减检定并成功写入玩家消息栏则返回 `true`，被屏蔽或未听见则返回 `false`。

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_if_audible -->
#### `ccb.services.messages.add_if_audible(message, type)` {#ccbplatformmessagesapi-add_if_audible}

在可写阶段向玩家输出一条依赖听觉的消息：仅当主控玩家角色既未处于睡眠状态（`sleep` 效果）也未耳聋时才写入消息栏，不做地下深度概率衰减。

- **参数**
    - `message`（<code>string</code>）— 玩家可听见时显示的消息文本，不得包含 `NUL` 字节且长度不超过 `8192` 字节。
    - `type`（<code>CcbPlatformMessageType</code>，可选）— 可选的原生消息级别名称（`CcbPlatformMessageType`）；省略或传 `nil` 时默认为 `'neutral'`。
- **返回值**
    - 返回布尔值：若玩家当前能够听见并已成功写入消息栏则返回 `true`，因睡眠或耳聋被抑制则返回 `false`。

<!-- ccb-lua-function:CcbPlatformMessagesApi.recent -->
#### `ccb.services.messages.recent(limit)` {#ccbplatformmessagesapi-recent}

读取当前世界消息日志中最近记录的若干条历史消息快照。

- **参数**
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数（整数，取值范围 `0..256`）；省略或传 `nil` 时默认返回最近 `20` 条。
- **返回值**
    - 返回独立的消息历史分页表，包含 `items`（每项为 `{ time = string, text = string }` 的 1 起始消息数组）、`total`（日志总条数）、`returned`（本次实际返回条数）、`limit`（生效的条数上限）和 `truncated`（布尔值，是否仍有更早的消息未包含在本次结果中）。

### `ccb.services.sound` {#ccbplatformsoundapi}

<!-- ccb-lua-class:CcbPlatformSoundApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7712</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7712)

音效播放与世界中物理声源发射服务（`ccb.services.sound`），同时管理客户端音频（`sfx`）播放和游戏世界内的实体声学传播（`sounds::sound`）。Mod 作者需区分两类用途：`play`、`play_ambient`、`play_if_audible`、`play_from_outdoors` 仅向客户端输出音效而不会惊动怪物；`emit` 则会在已加载地图格上产生真实的游戏内声响（音量 `0..1000`），可被怪物与 NPC 听见、触发字幕并可选附带音效包音频。

**函数与方法 (6):**

<!-- ccb-lua-function:CcbPlatformSoundApi.channels -->
#### `ccb.services.sound.channels()` {#ccbplatformsoundapi-channels}

获取 `services.sound.play_ambient` 支持的全部环境音效声道（ambient channel）名称列表（要求在允许执行交互/动作的上下文中使用）。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含 31 个受支持环境音效声道名称的 1 起始字符串数组（如 `'any'`、`'daytime_outdoors_env'`、`'nighttime_outdoors_env'`、`'underground_env'`、`'indoors_env'`、`'radio'`、`'player_activities'` 等）。

<!-- ccb-lua-function:CcbPlatformSoundApi.emit -->
#### `ccb.services.sound.emit(position, volume, category, description, ambient, id, variant)` {#ccbplatformsoundapi-emit}

在活跃动作回调中，于已加载地图的指定绝对地图格位置发射一次真实的游戏内物理声响（`sounds::sound`）。与仅播放客户端音频的 `play` 系列不同，该声响会在模拟层传播，能吸引或惊动怪物与 NPC、在玩家视野外生成听觉方向字幕，并可按需关联音效包中的具体音频；本接口不会对 `description` 做对话标签插值。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 声源所在的绝对地图格三维坐标（`origin = 'abs'`, `scale = 'map_square'` 的 `TripointCoord`），且必须位于当前活跃加载地图边界之内。
    - `volume`（<code>integer</code>）— 游戏模拟层声响响度整数，取值范围为 `0..1000`（决定声音在地图上的传播格数与惊动范围）。
    - `category`（<code>CcbPlatformSoundCategory</code>）— 原生游戏声响分类（`CcbPlatformSoundCategory`），如 `'background'`、`'weather'`、`'sensory'`、`'music'`、`'movement'`、`'speech'`、`'electronic_speech'`、`'activity'`、`'destructive_activity'`、`'alarm'`、`'combat'`、`'alert'` 或 `'order'`。
    - `description`（<code>string</code>）— 已完成本地化的声音文字描述（不含 `NUL` 字节且最多 `4096` 字节），供玩家听见时显示提示；注意其中若有对话标签不会被本服务展开。
    - `ambient`（<code>boolean</code>，可选）— 可选的布尔值，标记该声响是否属于环境背景声；省略或传 `nil` 时默认为 `false`。
    - `id`（<code>string</code>，可选）— 可选的原生音效包声音 ID（`1..128` 个非 `NUL` 字节）；省略或为空时不指定额外音效 ID。
    - `variant`（<code>string</code>，可选）— 可选的原生音效包变体 ID（`1..128` 个非 `NUL` 字节）；省略或传 `nil` 时底层默认使用 `'default'`。
- **返回值**
    - 固定返回 `nil`。

<!-- ccb-lua-function:CcbPlatformSoundApi.play -->
#### `ccb.services.sound.play(id, variant, volume, options)` {#ccbplatformsoundapi-play}

在活跃动作回调中直接触发一次客户端变体音效播放（仅输出音频，不会在游戏世界中产生可被怪物听见的物理噪音）。可通过 `options` 指定声源方位角与随机音高倍率范围。

- **参数**
    - `id`（<code>string</code>）— 原生音效包中的音效 ID 字符串，长度须为 `1..128` 个非 `NUL` 字节。
    - `variant`（<code>string</code>）— 原生音效变体 ID 字符串（如 `'default'` 或具体武器/动作变体名），长度须为 `1..128` 个非 `NUL` 字节。
    - `volume`（<code>integer</code>）— 客户端音频回放音量整数，取值范围为 `0..128`。
    - `options`（[<code>CcbSoundPlayOptions</code>](#ccbsoundplayoptions)，可选）— 可选的播放参数表（`CcbSoundPlayOptions`）：支持 `angle_degrees`（声源角度，范围 `-360..360`）、`pitch_min` 与 `pitch_max`（随机音高倍率上下界，需同时为 `-1` 或有序落在 `0.25..4.0` 内；注意指定音高参数时必须同时提供 `angle_degrees`）。省略时按无方向默认音高播放。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformSoundApi.play_ambient -->
#### `ccb.services.sound.play_ambient(id, variant, volume, options)` {#ccbplatformsoundapi-play_ambient}

在活跃动作回调中在指定环境声道上播放或循环一段客户端环境背景音效（仅影响客户端音频表现，不产生游戏内物理声源）。

- **参数**
    - `id`（<code>string</code>）— 原生环境音效 ID 字符串，长度须为 `1..128` 个非 `NUL` 字节。
    - `variant`（<code>string</code>）— 原生环境音效变体 ID 字符串，长度须为 `1..128` 个非 `NUL` 字节。
    - `volume`（<code>integer</code>）— 客户端音频回放音量整数，取值范围为 `0..128`。
    - `options`（[<code>CcbSoundAmbientOptions</code>](#ccbsoundambientoptions)，可选）— 可选的环境音播放参数表（`CcbSoundAmbientOptions`）：支持 `channel`（声道名，来自 `services.sound.channels()`，默认为 `'any'`）、`fade_in_ms`（淡入毫秒数，`0..60000`，默认 `0`）、`pitch`（音高倍率，`-1` 表示默认或取 `0.25..4.0`）以及 `loops`（循环次数，`-1..100`，默认 `0`）。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformSoundApi.play_from_outdoors -->
#### `ccb.services.sound.play_from_outdoors(id, variant, volume)` {#ccbplatformsoundapi-play_from_outdoors}

在可写阶段播放一段来自地表户外的客户端音效：若玩家睡眠或耳聋则直接跳过；若当前地图位于地下（`z < 0`），则按地下深度与玩家听力能力在 Mod 独立随机流上进行概率衰减（未显式指定 `volume` 时还会按听力比例自动缩放默认音量 `80`）。随机声源方向同样取自当前 Mod 的独立随机流，不会干扰全局共享原生 RNG。

- **参数**
    - `id`（<code>string</code>）— 原生音效 ID 字符串，长度须为 `1..128` 个非 `NUL` 字节。
    - `variant`（<code>string</code>）— 原生音效变体 ID 字符串，长度须为 `1..128` 个非 `NUL` 字节。
    - `volume`（<code>integer</code>，可选）— 可选的回放音量整数（范围 `0..128`）；省略或传 `nil` 时地表默认使用 `80`，地下未显式指定时按 `round(80 * hearing)` 裁剪至 `0..128`。
- **返回值**
    - 返回布尔值：表示本次播放请求是否通过了玩家清醒、听觉与地下深度概率门控（`true` 仅代表通过逻辑门控并已提交给音效层，不代表物理音频硬件确认发声）。

<!-- ccb-lua-function:CcbPlatformSoundApi.play_if_audible -->
#### `ccb.services.sound.play_if_audible(id, variant, volume, native_direction)` {#ccbplatformsoundapi-play_if_audible}

在可写阶段按玩家听觉门控播放客户端音效：仅当主控玩家角色未睡眠且未耳聋时才提交随机方向音效回放。默认从 Mod 独立随机流抽取 360 度回放方向；当需要与原生随机流完全一致时可将 `native_direction` 设为 `true`。

- **参数**
    - `id`（<code>string</code>）— 原生音效 ID 字符串，长度须为 `1..128` 个非 `NUL` 字节。
    - `variant`（<code>string</code>）— 原生音效变体 ID 字符串，长度须为 `1..128` 个非 `NUL` 字节。
    - `volume`（<code>integer</code>，可选）— 可选的回放音量整数（范围 `0..128`）；省略或传 `nil` 时默认使用 `80`。
    - `native_direction`（<code>boolean</code>，可选）— 可选的布尔值，省略或传 `nil` 时默认为 `false`（使用当前 Mod 的独立 RNG 生成随机播放方向）；设为 `true` 时改从全局共享原生 RNG 抽取方向。
- **返回值**
    - 返回布尔值：若通过了玩家的睡眠与耳聋听觉门控则返回 `true`，否则返回 `false`（不代表底层音频后端硬件状态）。

### `ccb.services.tileset` {#ccbplatformtilesetapi}

<!-- ccb-lua-class:CcbPlatformTilesetApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7797</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7797)

Lua 优先的 Mod 图块集注册服务（`ccb.services.tileset`），用于在 Mod 引导加载阶段（bootstrap）直接通过 Lua 表声明图块图集（atlas）、多图块连接（multitile）、加权随机精灵变体、ASCII 回退映射及图层叠加顺序。Mod 作者在为自定义物品、地形、家具、怪物或变异叠加层绑定专属贴图时使用本模块。`register` 仅允许在基于文件系统的 Mod 引导期（`world_ready` 之前）执行，且所有图集图片路径必须为位于当前 Mod 根目录内部的相对路径。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformTilesetApi.limits -->
#### `ccb.services.tileset.limits()` {#ccbplatformtilesetapi-limits}

查询单个 Mod 通过 Lua 注册图块集时的各项引擎容量与配额上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含配额上限的独立表：`{ definitions = 256, atlases_per_definition = 64, tiles_per_atlas = 65536, ids_per_tile = 256, variations_per_layer = 1024, additional_tiles_per_tile = 256, overlay_entries_per_definition = 4096 }`。

<!-- ccb-lua-function:CcbPlatformTilesetApi.register -->
#### `ccb.services.tileset.register(descriptor)` {#ccbplatformtilesetapi-register}

在基于文件系统的 Mod 引导加载阶段（`world_ready` 之前）注册一套 Lua 优先的 Mod 图块集定义。描述表中必须提供在当前 Mod 内唯一的 `id`、非空的兼容基础图块集列表 `compatibility`，以及 `atlases` 或 `overlay_ordering` 中的至少一项；图块与子图块均支持 `fg`、`bg`、`rotates`、`multitile`、`subtile_scale`、`animated`、`height_3d` 与 `additional_tiles`。

- **参数**
    - `descriptor`（<code>table</code>）— 图块集定义描述表，允许的顶层键为：`id`（`1..256` 字节唯一字符串）、`compatibility`（兼容的目标基础图块集名字符串或字符串数组，不可为空）、可选的 `atlases`（最多 64 个图集表，含 Mod 根目录内相对图片路径 `file`、精灵尺寸/偏移、`pixelscale`、`transparency`、`tiles` 或 `ascii`）以及可选的 `overlay_ordering`（最多 4096 条 `{ id = ..., order = ... }` 叠加顺序项，`order` 默认为 `9999`）。
- **返回值**
    - 注册成功时返回该图块集定义的 `id` 字符串。

### `ccb.services.gameplay` {#ccbplatformgameplayapi}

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

### `CcbPlatformGameplayOptionsApi` {#ccbplatformgameplayoptionsapi}

<!-- ccb-lua-class:CcbPlatformGameplayOptionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7631)

运行时游戏选项反射与读取服务（`ccb.services.gameplay.options`），用于检查原生选项是否存在、获取包含显示文本与前置条件状态的完整选项快照，以及按原生字符串或数值语义读取当前选项值。Mod 作者在根据世界难度参数、季节长度或其他客户端/世界选项动态调整玩法机制时使用本模块。对未知选项可先用 `has`、`get` 或 `value` 安全探测（未知时返回 `false` 或 `nil`），而 `get_string` 与 `get_number` 会直接透传到底层原生读取逻辑并保留未知或类型不匹配时的原生诊断提示。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get -->
#### `CcbPlatformGameplayOptionsApi.get(id)` {#ccbplatformgameplayoptionsapi-get}

按选项名称查询单条原生游戏选项的完整元数据与当前状态快照；若该选项名称未注册则安全返回 `nil`。

- **参数**
    - `id`（<code>string</code>）— 原生游戏选项键名字符串（长度须为 `1..256` 个非控制字符字节，可传入已知或未知的选项名）。
- **返回值**
    - 若选项存在，返回独立的 `CcbGameplayOptionSnapshot` 快照表（包含 `id`、`type`、序列化 `value`、本地化 `display_value`、`default_value`、菜单标题 `name`、提示说明 `description`、所属页 `page`、布尔值 `hidden` 与前置条件满足标志 `prerequisite_satisfied`）；选项未知时返回 `nil`。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_number -->
#### `CcbPlatformGameplayOptionsApi.get_number(id)` {#ccbplatformgameplayoptionsapi-get_number}

在活跃游戏中直接按原生数值语义（`get_option<float>`）读取指定游戏选项的当前数值，自动涵盖整数型与布尔型（`1`/`0`）选项的数值折算。若传入未知选项名或不兼容的非数值选项类型，会触发原生选项系统的诊断提示并返回其原生默认数值。

- **参数**
    - `id`（<code>string</code>）— 原始原生游戏选项键名字符串，不做前置未知名称拦截而直接交由原生选项管理器解析。
- **返回值**
    - 返回该游戏选项转换后的数值（未知或类型不兼容时输出原生诊断并返回默认数值）。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_string -->
#### `CcbPlatformGameplayOptionsApi.get_string(id)` {#ccbplatformgameplayoptionsapi-get_string}

在活跃游戏中直接读取指定原生游戏选项的字符串槽位（`get_option<std::string>`），不对选项名做前置校验。若选项名不存在或其原生类型不是字符串类选项，会保留原生选项管理器的诊断提示并返回回退字符串。

- **参数**
    - `id`（<code>string</code>）— 直接透传给原生选项管理器的原始选项键名字符串。
- **返回值**
    - 返回该选项的原生字符串槽位值（未知选项或非字符串类型选项会触发原生诊断并返回回退值）。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.has -->
#### `CcbPlatformGameplayOptionsApi.has(id)` {#ccbplatformgameplayoptionsapi-has}

检查给定的选项键名是否为当前引擎选项管理器中已注册的有效选项。

- **参数**
    - `id`（<code>string</code>）— 待检查的原生游戏选项键名字符串，长度须为 `1..256` 个非控制字符字节。
- **返回值**
    - 若该游戏选项已注册则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.value -->
#### `CcbPlatformGameplayOptionsApi.value(id)` {#ccbplatformgameplayoptionsapi-value}

安全读取指定原生游戏选项的序列化原始字符串值；若该选项名称未知则返回 `nil` 而不会触发原生未知选项诊断。

- **参数**
    - `id`（<code>string</code>）— 原生游戏选项键名字符串，长度须为 `1..256` 个非控制字符字节。
- **返回值**
    - 若选项存在则返回其原生序列化值字符串，未知选项则返回 `nil`。

### `CcbPlatformEnvironmentQueries` {#ccbplatformenvironmentqueries}

<!-- ccb-lua-class:CcbPlatformEnvironmentQueries -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7612</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7612)

挂载于 `ccb.services.gameplay.environment` 的世界环境与当前地图方格服务模块。Mod 作者可在运行时回调中用它查询当前维度、昼夜、视线、室内外与深水可潜状态，或在当前活动地图（现实气泡）内按圆形/方形范围批量修改地形、家具、陷阱与场地。所有空间坐标均须使用绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`），且地图写入操作仅作用于当前已加载地图，不会自动加载未载入的子地图或生成新区块。

**函数与方法 (19):**

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.add_field_area -->
#### `CcbPlatformEnvironmentQueries.add_field_area(position, field_id, options)` {#ccbplatformenvironmentqueries-add_field_area}

在当前活动地图的指定 Z 层内，以 `position` 为中心按圆形或方形范围批量放置或叠加场地（如火焰、烟雾、酸液等）。仅作用于当前已加载的子地图方格，不会加载新地图或跨 Z 层传播；若 `field_id` 未注册或 Z 坐标越界则不放置任何场地并返回 `0`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 区域中心的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`），场地仅在该坐标所在的单个 Z 层生成。
    - `field_id`（<code>string</code>）— 1..256 字节的非空场地类型 ID（如 `"fd_fire"`、`"fd_smoke"`）；若传入未知场地 ID 则静默返回 `0`。
    - `options`（[<code>CcbPlatformFieldAreaOptions</code>](services-world.md#ccbplatformfieldareaoptions)，可选）— 可选的场地范围与属性表（`CcbPlatformFieldAreaOptions`）：`radius` 为向零截断到 `0..32767` 的半径格数（默认 `1`）；`intensity` 为向零截断的场地初始强度整数（默认 `1`，按场地类型上限截断）；`age` 为场地初始已存活时长 `TimeDuration`（默认 1 回合）；`square` 为 `true` 时使用正方形范围，为 `false` 时使用 `trig_dist < radius + 0.5` 圆形范围（默认 `false`）；`outdoor_only` 与 `indoor_only` 分别限制仅在室外或室内方格放置（均默认 `false`）；`hit_player` 控制放置时是否触发原生玩家接触效果（默认 `true`）。省略时全部使用默认值。
- **返回值**
    - 返回当前活动地图中底层 `map::add_field` 成功放置或合并场地的方格数量（整数）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.clear_saved_dimension -->
#### `CcbPlatformEnvironmentQueries.clear_saved_dimension(dimension)` {#ccbplatformenvironmentqueries-clear_saved_dimension}

递归删除当前世界存档目录下指定非活动维度（Dimension）的已保存子目录，用于彻底清理不再需要的独立维度或副本空间数据。必须在活跃游戏的可写上下文中运行；若传入当前正处于活动状态的维度 ID，将抛出参数错误以防止破坏现场。

- **参数**
    - `dimension`（<code>string</code>）— 目标维度的保存前缀 ID 字符串（1..128 字节，仅允许 ASCII 字母、数字、下划线 `_` 与连字符 `-`），且不能等于当前活动维度的 ID。
- **返回值**
    - 返回 `CcbResult`；当 `ok == true` 时，`value` 为结果表 `{ dimension: string, existed: boolean, removed_entries: integer, removed: boolean }`，分别表示目标维度 ID、原存档目录是否存在、实际删除的文件系统条目总数，以及是否删除了至少一个条目。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.dimension -->
#### `CcbPlatformEnvironmentQueries.dimension()` {#ccbplatformenvironmentqueries-dimension}

读取当前世界正处于活动状态的维度（Dimension）稳定前缀标识符。必须在活跃游戏上下文中读取；处于主世界默认维度时返回空字符串 `""`。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前活动维度的前缀 ID 字符串（主世界默认维度为空字符串 `""`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.field_exists -->
#### `CcbPlatformEnvironmentQueries.field_exists(position, field_id, alive_only)` {#ccbplatformenvironmentqueries-field_exists}

检查当前活动地图指定方格上是否存在某种类型的场地（Field）。默认仅匹配仍处于存活状态的场地条目，也可选择同时检查正等待清理回收的衰减条目。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
    - `field_id`（<code>string</code>）— 1..256 字节的非空场地类型 ID（如 `"fd_fire"`、`"fd_blood"`）。
    - `alive_only`（<code>boolean</code>，可选）— 是否仅检查存活中的场地条目；省略时默认为 `true`，显式传入 `false` 时也会匹配已标记销毁但尚未完成清理的场地条目。
- **返回值**
    - 若该位置存在满足条件的指定场地则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_has_flag -->
#### `CcbPlatformEnvironmentQueries.furniture_has_flag(position, flag)` {#ccbplatformenvironmentqueries-furniture_has_flag}

判断当前活动地图指定方格上的家具是否带有给定的家具标志（Flag）。若目标坐标超出当前活动地图边界，或该标志名未知，则安全返回 `false`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 当前活动地图内的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
    - `flag`（<code>string</code>）— 1..256 字节的非空家具标志字符串（如 `"TRANSPARENT"`、`"CONTAINER"`、`"SEALED"`）。
- **返回值**
    - 若坐标在当前活动地图内且其上的家具拥有该标志则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_id -->
#### `CcbPlatformEnvironmentQueries.furniture_id(position)` {#ccbplatformenvironmentqueries-furniture_id}

读取指定地图方格上的家具类型字符串 ID。与底层 `map::furn` 行为一致，不做额外的越界拦截：没有家具的方格或超出当前活动地图边界的坐标均会解析为空家具 ID `"f_null"`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要查询的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
- **返回值**
    - 返回该方格的家具类型 ID 字符串（无家具或坐标越界时返回 `"f_null"`）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_divable -->
#### `CcbPlatformEnvironmentQueries.is_divable(position)` {#ccbplatformenvironmentqueries-is_divable}

根据当前活动地图在指定方格处的地形与家具标志，判断该位置是否为可供潜入/游泳的深水格（对应底层 `map::is_divable`）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
- **返回值**
    - 若该方格属于可潜水的深水地形则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_indoor_tile -->
#### `CcbPlatformEnvironmentQueries.is_indoor_tile(position)` {#ccbplatformenvironmentqueries-is_indoor_tile}

判断指定方格是否处于室内或有屋顶遮蔽。与 `is_outside` 在越界时的兜底规则相反：若传入坐标超出当前活动地图边界，本函数固定返回 `false`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）；越界坐标会直接视为非室内。
- **返回值**
    - 当坐标位于当前活动地图内且处于室内或顶棚遮蔽下时返回 `true`，露天或越界时返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_night -->
#### `CcbPlatformEnvironmentQueries.is_night()` {#ccbplatformenvironmentqueries-is_night}

判断当前世界时刻是否处于夜晚（即太阳高度处于或低于民用晨昏蒙影线，非白昼状态）。若需在 Lua 中判断是否为白天，直接对本函数返回值取反即可。

- **参数**
    - 无需传参
- **返回值**
    - 当前世界处于夜晚时返回 `true`，处于白昼/拂晓后时返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_outside -->
#### `CcbPlatformEnvironmentQueries.is_outside(position)` {#ccbplatformenvironmentqueries-is_outside}

判断指定方格是否处于露天室外（无屋顶遮蔽）。遵循底层 `map::is_outside` 约定：当坐标超出当前活动地图边界时同样返回 `true`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
- **返回值**
    - 当该方格为露天室外或超出当前活动地图范围时返回 `true`，处于室内/屋顶下时返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_passable -->
#### `CcbPlatformEnvironmentQueries.is_passable(position)` {#ccbplatformenvironmentqueries-is_passable}

判断当前活动地图指定方格在综合考虑地形与家具阻挡后是否可通行（即底层 `!map::impassable`）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
- **返回值**
    - 若该方格未被不可通行的地形或家具阻挡则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.line_of_sight -->
#### `CcbPlatformEnvironmentQueries.line_of_sight(from, to, range, with_fields)` {#ccbplatformenvironmentqueries-line_of_sight}

检测当前活动地图上从起点 `from` 到终点 `to` 在给定视距限制内是否存在无遮挡视线（对应底层 `map::sees`）。当终点位于当前活动地图边界之外时固定返回 `false`。

- **参数**
    - `from`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 视线起点的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）；起点允许位于当前活动地图之外。
    - `to`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 视线终点的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）；若终点在当前活动地图外则直接不可见。
    - `range`（<code>number</code>）— 最大视线距离（有限数值，向零截断为原生 `int` 格数）；传入负数可关闭距离上限检查。
    - `with_fields`（<code>boolean</code>，可选）— 计算透光性时是否将浓烟等不透明场地（Field）纳入遮挡判定；省略时默认为 `true`，传 `false` 则忽略场地遮挡。
- **返回值**
    - 若在允许距离内从 `from` 能看清 `to` 则返回 `true`，视线受阻、超距或终点越界时返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.marlossify -->
#### `CcbPlatformEnvironmentQueries.marlossify(position)` {#ccbplatformenvironmentqueries-marlossify}

在当前活动地图的指定方格上应用一次原生玛洛斯（Marloss）真菌化散播效果。必须在可写上下文中运行，且会推进游戏共享随机数流（RNG）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要触发玛洛斯真菌化的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.safe_mode_dangerous -->
#### `CcbPlatformEnvironmentQueries.safe_mode_dangerous(direction)` {#ccbplatformenvironmentqueries-safe_mode_dangerous}

查询主控玩家角色（Avatar）的安全模式视野追踪状态中，指定罗盘方向上是否发现了构成威胁的危险敌对生物。

- **参数**
    - `direction`（<code>string</code>）— 八向罗盘方位缩写字符串，必须为 `"N"`、`"NE"`、`"E"`、`"SE"`、`"S"`、`"SW"`、`"W"`、`"NW"` 之一；传入其他字符串将抛出参数异常。
- **返回值**
    - 若玩家安全模式视野将该方向标记为存在危险生物则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_furniture -->
#### `CcbPlatformEnvironmentQueries.set_furniture(position, furniture_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_furniture}

在当前活动地图的单个 Z 层内，以 `position` 为中心按圆形或方形范围批量设置或清除家具。仅修改当前已加载地图内的方格，不会自动加载新子地图；若 Z 坐标超出地图高度范围则返回 `0`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 区域中心的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`），必须显式给出有效坐标。
    - `furniture_id`（<code>string</code>）— 1..256 字节的已注册家具类型 ID（如 `"f_chair"`）；传入 `"f_null"` 可清除区域内的既有家具，未知 ID 将抛出参数异常。
    - `radius`（<code>number</code>，可选）— 作用半径（有限数值，向零截断后须在 `0..32767` 方格范围内）；省略时默认为 `1`（若只需修改中心单格请传 `0`）。
    - `square`（<code>boolean</code>，可选）— 区域形状开关；省略或传 `false` 时按原生 `trig_dist < radius + 0.5` 圆形规则选取方格，传 `true` 时按轴对齐正方形选取。
    - `avoid_creatures`（<code>boolean</code>，可选）— 是否跳过当前站有生物（玩家、NPC 或怪物）的方格；省略时默认为 `false`，传 `true` 时保留有生物占据位置的原有家具。
- **返回值**
    - 返回当前活动地图中底层 `map::furn_set` 成功执行的方格数量（整数，包含原本就是同款家具的方格）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_terrain -->
#### `CcbPlatformEnvironmentQueries.set_terrain(position, terrain_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_terrain}

在当前活动地图的单个 Z 层内，以 `position` 为中心按圆形或方形范围批量改写地形。仅作用于当前已加载地图内的方格，不会自动加载或生成新地图区块；若 Z 坐标越界则返回 `0`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 区域中心的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`），必须显式指定。
    - `terrain_id`（<code>string</code>）— 1..256 字节的已注册地形类型 ID（如 `"t_dirt"`、`"t_floor"`）；传入未注册的 ID 将抛出参数异常。
    - `radius`（<code>number</code>，可选）— 作用半径（有限数值，向零截断后须在 `0..32767` 方格范围内）；省略时默认为 `1`（仅改写中心单格请传 `0`）。
    - `square`（<code>boolean</code>，可选）— 区域形状开关；省略或传 `false` 时按原生 `trig_dist < radius + 0.5` 圆形规则选取方格，传 `true` 时按正方形选取。
    - `avoid_creatures`（<code>boolean</code>，可选）— 是否跳过当前站有生物的方格；省略时默认为 `false`，传 `true` 时不改动有生物停留位置的地形。
- **返回值**
    - 返回当前活动地图中底层 `map::ter_set` 成功改写地形的方格数量（整数）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_trap_area -->
#### `CcbPlatformEnvironmentQueries.set_trap_area(position, trap_id, radius, square)` {#ccbplatformenvironmentqueries-set_trap_area}

在当前活动地图的单个 Z 层内，以 `position` 为中心按圆形或方形范围批量布置或清除陷阱。仅访问当前活动地图边界内的方格，越界 XY 候选格会被自动裁剪跳过；负半径不会访问任何方格并返回 `0`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 区域中心的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）；Z 坐标越界时直接返回 `0`。
    - `trap_id`（<code>string</code>）— 原生陷阱类型 ID 字符串（如 `"tr_beartrap"`），传入 `"tr_null"` 可清除已有陷阱；若传入未知字符串，会保留原生无效 ID 诊断并回退为空陷阱。
    - `radius`（<code>number</code>，可选）— 作用半径（有限数值，向零截断为原生 `int`）；省略时默认为 `1`（单格请传 `0`）。圆形模式下截断值须在 `-46340..46340` 之间以免 `trig_dist` 整数平方溢出；负数半径在任意模式下均不命中任何方格。
    - `square`（<code>boolean</code>，可选）— 区域形状开关；省略或传 `false` 时使用 `trig_dist < radius + 0.5` 圆形区域，传 `true` 时使用正方形区域。
- **返回值**
    - 返回当前活动地图内实际执行 `map::trap_set` 尝试的方格数量（整数，包含重置相同陷阱或被地形内置陷阱拒绝的调用次数）。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_has_flag -->
#### `CcbPlatformEnvironmentQueries.terrain_has_flag(position, flag)` {#ccbplatformenvironmentqueries-terrain_has_flag}

判断当前活动地图指定方格处的地形是否具有给定的地形标志（Flag）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要检查的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
    - `flag`（<code>string</code>）— 1..256 字节的非空地形标志字符串（如 `"TRANSPARENT"`、`"DIGGABLE"`、`"SWIMMABLE"`）。
- **返回值**
    - 若该位置的地形带有指定标志则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_id -->
#### `CcbPlatformEnvironmentQueries.terrain_id(position)` {#ccbplatformenvironmentqueries-terrain_id}

读取指定地图方格处的地形类型字符串 ID。与底层 `map::ter` 行为一致，不做额外的越界拦截：超出当前活动地图边界的坐标会解析为空地形 ID `"t_null"`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要查询的绝对地图方格坐标（`abs_ms` 空间的 `TripointCoord`）。
- **返回值**
    - 返回该方格的地形类型 ID 字符串（坐标越界时返回 `"t_null"`）。

### `CcbPlatformModQueries` {#ccbplatformmodqueries}

<!-- ccb-lua-class:CcbPlatformModQueries -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16581)

挂载于 `ccb.services.gameplay.mods` 的运行时 Mod 状态与加载顺序查询模块。适合在跨 Mod 联动或兼容分支中判断某个伴随 Mod 是否已作为 Lua Platform 运行时加载、是否包含在当前世界存档的启用列表中，或读取其在世界加载顺序中的位置索引。旧版核心包别名 `"dda"` 会被自动规范化为核心 ID `"ccb"`。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbPlatformModQueries.is_active_in_world -->
#### `CcbPlatformModQueries.is_active_in_world(mod_id)` {#ccbplatformmodqueries-is_active_in_world}

检查给定的 Mod ID（规范化后）是否存在于当前世界存档的启用 Mod 顺序列表（`active_mod_order`）中。当前尚未载入世界存档时返回 `false`。

- **参数**
    - `mod_id`（<code>string</code>）— 1..256 字节的非空原生 Mod ID 字符串；旧核心别名 `"dda"` 会被自动视作核心包 `"ccb"` 处理。
- **返回值**
    - 仅当该规范化 Mod ID 出现在当前世界的启用 Mod 顺序中时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformModQueries.is_loaded -->
#### `CcbPlatformModQueries.is_loaded(mod_id)` {#ccbplatformmodqueries-is_loaded}

判断指定的 Mod 当前是否已处于加载状态：只要该 Mod 拥有活跃的 Lua Platform 运行时实例，或者出现在当前世界存档的启用 Mod 顺序中，即视为已加载。

- **参数**
    - `mod_id`（<code>string</code>）— 1..256 字节的非空 Mod ID 字符串；在匹配世界启用列表时，`"dda"` 会被自动规范化为 `"ccb"`。
- **返回值**
    - 若该 Mod 在 Lua Platform 运行时中活跃或位于当前世界启用列表中则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformModQueries.load_order -->
#### `CcbPlatformModQueries.load_order(id)` {#ccbplatformmodqueries-load_order}

查询指定 Mod 在当前世界启用 Mod 列表（`active_mod_order`）中的从零开始的加载顺序索引，可用于比较两个联动 Mod 的覆盖先后关系。

- **参数**
    - `id`（<code>string</code>）— 1..256 字节的非空 Mod ID 字符串；`"dda"` 会被自动规范化为核心包 `"ccb"`。
- **返回值**
    - 返回该 Mod 在当前世界加载顺序中的 0 基整数下标（如首个核心包为 `0`）；若当前无活跃世界或该 Mod 未在当前世界中启用，则返回 `-1`。

### `CcbPlatformStringPredicates` {#ccbplatformstringpredicates}

<!-- ccb-lua-class:CcbPlatformStringPredicates -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20187)

挂载于 `ccb.services.gameplay.strings` 的字符串数组比较辅助模块。用于在脚本逻辑或事件回调中快速判断一组字符串是否存在重复项，或者是否全部相等。传入参数必须是长度受限（最多 1024 项）且仅包含纯字符串的紧凑连续数组。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformStringPredicates.all_equal -->
#### `CcbPlatformStringPredicates.all_equal(values)` {#ccbplatformstringpredicates-all_equal}

判断一个非空字符串数组中的所有元素是否完全一致。若传入非紧凑数组、元素非字符串或数组长度不在 `1..1024` 范围内，将抛出参数异常。

- **参数**
    - `values`（<code>string[]</code>）— 包含 1 到 1024 个纯字符串的紧凑连续数组（单元素数组固定视为全部相等）。
- **返回值**
    - 当数组中每一项都与第一项严格相等时返回 `true`，只要存在任意一项不同则返回 `false`。

<!-- ccb-lua-function:CcbPlatformStringPredicates.any_equal -->
#### `CcbPlatformStringPredicates.any_equal(values)` {#ccbplatformstringpredicates-any_equal}

判断一个字符串数组中是否存在至少两个完全相同的字符串（即检测重复项）。若传入非紧凑数组、元素非字符串或数组长度不在 `2..1024` 范围内，将抛出参数异常。

- **参数**
    - `values`（<code>string[]</code>）— 包含 2 到 1024 个纯字符串的紧凑连续数组。
- **返回值**
    - 当数组中存在至少两项内容完全相同的字符串时返回 `true`，所有字符串互不相同则返回 `false`。

## 参数与返回值结构表 (20)

#### `CcbGameplayOptionSnapshot` {#ccbgameplayoptionsnapshot}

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

#### `CcbRegistryQuery` {#ccbregistryquery}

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

#### `CcbRegistryRawSnapshot` {#ccbregistryrawsnapshot}

<!-- ccb-lua-class:CcbRegistryRawSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20828) · **继承:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

ccb 注册表 raw的只读状态快照。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |

#### `CcbRegistrySnapshot` {#ccbregistrysnapshot}

<!-- ccb-lua-class:CcbRegistrySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20823)

ccb 注册表的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>book_skill?</code> | <code>string</code> | 书籍技能的名称或 ID。 |

#### `CcbRegistryTypedSnapshot` {#ccbregistrytypedsnapshot}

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

#### `CcbSoundAmbientOptions` {#ccbsoundambientoptions}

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

#### `CcbSoundPlayOptions` {#ccbsoundplayoptions}

<!-- ccb-lua-class:CcbSoundPlayOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7701</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7701)

配置ccb 音效播放时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>angle_degrees?</code> | <code>number</code> | 角度 degrees的数值。 |
| <code>pitch_min?</code> | <code>number</code> | pitch 最小的数值。 |
| <code>pitch_max?</code> | <code>number</code> | pitch 最大的数值。 |

#### `CcbTimeSnapshot` {#ccbtimesnapshot}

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

#### `CcbVariableCopyResult` {#ccbvariablecopyresult}

<!-- ccb-lua-class:CcbVariableCopyResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19118) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量复制的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableCopyValue</code>](#ccbvariablecopyvalue) | 操作成功时返回的具体结果数据。 |

#### `CcbVariableCopyValue` {#ccbvariablecopyvalue}

<!-- ccb-lua-class:CcbVariableCopyValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19114)

用于描述变量复制值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source_exists</code> | <code>boolean</code> | 是否开启来源是否存在。 |
| <code>destination_existed</code> | <code>boolean</code> | 是否开启目标位置 existed。 |

#### `CcbVariableMutationOptions` {#ccbvariablemutationoptions}

<!-- ccb-lua-class:CcbVariableMutationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19105)

配置ccb 变量突变时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>include_before?</code> | <code>boolean</code> | 是否开启包含之前。 |

#### `CcbVariableNumberReadOptions` {#ccbvariablenumberreadoptions}

<!-- ccb-lua-class:CcbVariableNumberReadOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19199)

配置ccb 变量数值读取时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strict?</code> | <code>boolean</code> | 是否开启严格模式。 |

#### `CcbVariableNumberReadResult` {#ccbvariablenumberreadresult}

<!-- ccb-lua-class:CcbVariableNumberReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19196) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量数值读取的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableNumberReadValue</code>](#ccbvariablenumberreadvalue) | 操作成功时返回的具体结果数据。 |

#### `CcbVariableNumberReadValue` {#ccbvariablenumberreadvalue}

<!-- ccb-lua-class:CcbVariableNumberReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19192</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19192)

用于描述变量数值读取值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>value?</code> | <code>number</code> | 操作成功时返回的具体结果数据。 |

#### `CcbVariableReadResult` {#ccbvariablereadresult}

<!-- ccb-lua-class:CcbVariableReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19102) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量读取的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableReadValue</code>](#ccbvariablereadvalue) | 操作成功时返回的具体结果数据。 |

#### `CcbVariableReadValue` {#ccbvariablereadvalue}

<!-- ccb-lua-class:CcbVariableReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19098)

用于描述变量读取值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>value?</code> | <code>any</code> | 操作成功时返回的具体结果数据。 |

#### `CcbVariableStringReadResult` {#ccbvariablestringreadresult}

<!-- ccb-lua-class:CcbVariableStringReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19167) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量字符串读取的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableStringReadValue</code>](#ccbvariablestringreadvalue) | 操作成功时返回的具体结果数据。 |

#### `CcbVariableStringReadValue` {#ccbvariablestringreadvalue}

<!-- ccb-lua-class:CcbVariableStringReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19163)

用于描述变量字符串读取值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>value?</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |

#### `CcbVariableTripointReadResult` {#ccbvariabletripointreadresult}

<!-- ccb-lua-class:CcbVariableTripointReadResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19233</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19233) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 变量三维坐标读取的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableTripointReadValue</code>](#ccbvariabletripointreadvalue) | 操作成功时返回的具体结果数据。 |

#### `CcbVariableTripointReadValue` {#ccbvariabletripointreadvalue}

<!-- ccb-lua-class:CcbVariableTripointReadValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19229)

用于描述变量三维坐标读取值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | 控制是否存在。 |
| <code>value?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 操作成功时返回的具体结果数据。 |
