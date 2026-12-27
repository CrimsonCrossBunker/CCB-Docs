---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.runtime-and-events
title: 运行时与事件载荷 (ccb.runtime)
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
translation_source_fingerprint: dc569406e059af9c88ad5dd4cb59e1386ba556f6092e9aa7d6bacfc120a2cd75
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/runtime-and-events/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.runtime-and-events%29%3A+&body=Document+ID%3A+api.lua.v1.reference.runtime-and-events%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 运行时与事件载荷 (ccb.runtime)

本卷收录 `ccb.runtime` 下的回调函数注册、游戏事件监听、以及每个事件传进来的参数字段说明。

[Mod API 字典首页](../index.md) · [快速速查表](../cheatsheet.md) · [游戏事件与钩子字典](../hooks-reference.md) · [入门总览](../overview.md) · [按 A–Z 查全部](class-index.md) · 配套教程: [原生 Hook 与事件驱动](../../../../mods/native-hooks-and-events.md) · [调试与自动化测试](../../../../mods/debugging-and-testing.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=70 volume_functions=41 -->
**字典分卷:** [入口与核心类型](entrypoint-and-core.md) · [内容定义与构建器 (ccb.content)](content.md) · **运行时与事件载荷 (ccb.runtime)** · [领域服务接口 (ccb.services)](services.md) · [NPC 对话系统 (ccb.dialogue)](dialogue.md) · [状态、任务与界面表现](state-tasks-presentation.md) · [完整类、函数与 A–Z 索引](class-index.md)

> 想看全部 62 个引擎事件、跨 Mod 扩展钩子 (`require("ccb_hooks")`) 和 `std.*` 小工具，请去 [游戏事件与钩子字典](../hooks-reference.md) 与 [游戏事件钩子进阶说明](native-hooks.md)。

## 快速一览: `ccb.runtime`

| 函数 | 参数 | 返回值 | 用途 |
| --- | --- | --- | --- |
| <code>ccb.runtime.call_character(id, character)</code> | <code>id</code>: <code>string</code>：已登记的回调名称。<br><code>character</code>: <code>GameHandle</code>：存活的角色 `GameHandle`。 | <code>nil</code> | 按名字调用最后一个生效 Mod 注册的回调，并传入一个当前存活的角色句柄。 |
| <code>ccb.runtime.call_creature(id, creature)</code> | <code>id</code>: <code>string</code>：已登记的回调名称。<br><code>creature?</code>: <code>GameHandle</code>：可选的生物 `GameHandle`。 | <code>nil</code> | 按名字调用最后一个生效 Mod 注册的回调，并传入一个存活的生物句柄。 |
| <code>ccb.runtime.call_number(id, ...)</code> | <code>id</code>: <code>string</code>：已登记的回调名称。<br><code>...</code>: <code>number</code>：要传入的数字参数（会先做值拷贝）。 | <code>number</code> | 按名字调用最后一个生效 Mod 注册的数值公式回调，传入数字并取回唯一有限数字结果。 |
| <code>ccb.runtime.character_recurring(effect_handler, interval_handler)</code> | <code>effect_handler</code>: <code>string</code>：实际执行效果的回调名称。<br><code>interval_handler</code>: <code>string</code>：决定下次等待回合数的回调名称。 | 无返回值（仅执行操作） | 注册一条按角色周期性执行的效果与间隔规则。 |
| <code>ccb.runtime.dialogue_topic(topic_id, handler_id)</code> | <code>topic_id</code>: <code>string</code>：NPC 对话主题 ID。<br><code>handler_id</code>: <code>string</code>：已登记的回调名称。 | 无返回值（仅执行操作） | 把某个对话主题 ID 交给底层 Lua 回调直接接管渲染。 |
| <code>ccb.runtime.handler(id, callback, payload_version)</code> | <code>id</code>: <code>string</code>：在本 Mod 内唯一的回调名称。<br><code>callback</code>: <code>fun(...: any): any</code>：要执行的函数。<br><code>payload_version?</code>: <code>integer</code>：可选的数据版本号整数（用于定时任务读档升级，推荐写 `1`）。 | 无返回值（仅执行操作） | 给一段 Lua 回调函数登记一个固定名字，供事件、物品使用、定时任务和引擎钩子引用。 |
| <code>ccb.runtime.hook(hook_name, handler_id, options)</code> | <code>hook_name</code>: <code>string</code>：引擎事件钩子名（见《游戏事件与钩子字典》）。<br><code>handler_id</code>: <code>string</code>：已通过 `ccb.runtime.handler` 登记的回调名称。<br><code>options?</code>: <code>CcbNativeHookOptions</code>：可选配置表，可通过 `priority` 控制跨 Mod 调用顺序（数值越大越先执行，默认 `0`）。 | 无返回值（仅执行操作） | 挂接引擎自带的 62 个事件钩子之一（观察或拦截改写默认行为）。 |
| <code>ccb.runtime.migrate_task_handler(old_owner, old_handler, fn)</code> | <code>old_owner</code>: <code>string</code>：旧任务所属 Mod ID。<br><code>old_handler</code>: <code>string</code>：旧回调名称。<br><code>fn?</code>: <code>fun(task: PlatformTaskHandlerRewriteInput): (PlatformTaskHandlerRewriteOutput&#124;boolean&#124;nil)</code>：迁移函数；传 `nil` 表示静默丢弃该旧任务。 | 无返回值（仅执行操作） | 登记读档时的定时任务迁移或静默退场规则，避免旧存档改名或删除回调后报错。 |
| <code>ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, callback)</code> | <code>handler_id</code>: <code>string</code>：目标回调名称。<br><code>from_version</code>: <code>integer</code>：旧版本号。<br><code>to_version</code>: <code>integer</code>：新版本号。<br><code>callback</code>: <code>fun(payload: table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;, migration: PlatformTaskMigration): table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code>：接收旧表并返回新表的升级函数。 | 无返回值（仅执行操作） | 登记定时任务自定义数据的版本升级函数，在旧版本任务执行前自动把字段改成新格式。 |
| <code>ccb.runtime.on(event_name, handler_id)</code> | <code>event_name</code>: <code>string</code>：生命周期事件名。<br><code>handler_id</code>: <code>string&#124;fun(payload?: any): any</code>：已登记的回调名称，也可直接传函数（如需跨存档请用回调名称）。 | 无返回值（仅执行操作） | 订阅平台生命周期事件（如 `world_ready`、`character_loaded`）。 |

## 类型与函数详情

### CcbPlatformRuntime

<!-- ccb-lua-class:CcbPlatformRuntime -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12699</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12699)

运行时入口：用来给函数注册名字（`handler`）、订阅生命周期事件（`on`）、挂接引擎钩子（`hook`）以及登记存档迁移。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbPlatformRuntime.call_character -->
#### `ccb.runtime.call_character(id, character)` {#ccbplatformruntime-call_character}

按名字调用最后一个生效 Mod 注册的回调，并传入一个当前存活的角色句柄。

- **参数**
    - `id`（`string`，**必填**）：已登记的回调名称。
    - `character`（`GameHandle`，**必填**）：存活的角色 `GameHandle`。
- **返回值**
    - 无返回值（回调返回值会被忽略）。

<!-- ccb-lua-function:CcbPlatformRuntime.call_creature -->
#### `ccb.runtime.call_creature(id, creature)` {#ccbplatformruntime-call_creature}

按名字调用最后一个生效 Mod 注册的回调，并传入一个存活的生物句柄。

- **参数**
    - `id`（`string`，**必填**）：已登记的回调名称。
    - `creature`（`GameHandle`，可选）：可选的生物 `GameHandle`。
- **返回值**
    - 无返回值（回调返回值会被忽略）。

<!-- ccb-lua-function:CcbPlatformRuntime.call_number -->
#### `ccb.runtime.call_number(id, ...)` {#ccbplatformruntime-call_number}

按名字调用最后一个生效 Mod 注册的数值公式回调，传入数字并取回唯一有限数字结果。

- **参数**
    - `id`（`string`，**必填**）：已登记的回调名称。
    - `...`（`number`，**必填**）：要传入的数字参数（会先做值拷贝）。
- **返回值**
    - 返回单个有限数字结果。

<!-- ccb-lua-function:CcbPlatformRuntime.character_recurring -->
#### `ccb.runtime.character_recurring(effect_handler, interval_handler)` {#ccbplatformruntime-character_recurring}

注册一条按角色周期性执行的效果与间隔规则。

- **参数**
    - `effect_handler`（`string`，**必填**）：实际执行效果的回调名称。
    - `interval_handler`（`string`，**必填**）：决定下次等待回合数的回调名称。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformRuntime.dialogue_topic -->
#### `ccb.runtime.dialogue_topic(topic_id, handler_id)` {#ccbplatformruntime-dialogue_topic}

把某个对话主题 ID 交给底层 Lua 回调直接接管渲染。

- **参数**
    - `topic_id`（`string`，**必填**）：NPC 对话主题 ID。
    - `handler_id`（`string`，**必填**）：已登记的回调名称。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformRuntime.handler -->
#### `ccb.runtime.handler(id, callback, payload_version)` {#ccbplatformruntime-handler}

给一段 Lua 回调函数登记一个固定名字，供事件、物品使用、定时任务和引擎钩子引用。

- **参数**
    - `id`（`string`，**必填**）：在本 Mod 内唯一的回调名称。
    - `callback`（`fun(...: any): any`，**必填**）：要执行的函数。
    - `payload_version`（`integer`，可选）：可选的数据版本号整数（用于定时任务读档升级，推荐写 `1`）。
- **返回值**
    - 无返回值（仅登记回调）。
- **常见用法**（登记一个命名为 welcome 的回调）

  ```lua
  local ccb = require("ccb")
  ccb.runtime.handler("welcome", function()
      ccb.services.message("Mod 已就绪！")
  end, 1)
  ```

<!-- ccb-lua-function:CcbPlatformRuntime.hook -->
#### `ccb.runtime.hook(hook_name, handler_id, options)` {#ccbplatformruntime-hook}

挂接引擎自带的 62 个事件钩子之一（观察或拦截改写默认行为）。

- **参数**
    - `hook_name`（`string`，**必填**）：引擎事件钩子名（见《游戏事件与钩子字典》）。
    - `handler_id`（`string`，**必填**）：已通过 `ccb.runtime.handler` 登记的回调名称。
    - `options`（`CcbNativeHookOptions`，可选）：可选配置表，可通过 `priority` 控制跨 Mod 调用顺序（数值越大越先执行，默认 `0`）。
- **返回值**
    - 无返回值（仅登记钩子监听）。
- **常见用法**（先登记回调再挂接主角致命伤拦截）

  ```lua
  local ccb = require("ccb")
  ccb.runtime.handler("totem_save", function(payload)
      if ccb.state.character.get("has_totem", false) then
          return { allow = false }
      end
  end, 1)
  ccb.runtime.hook("on_avatar_fatal", "totem_save", { priority = 10 })
  ```

<!-- ccb-lua-function:CcbPlatformRuntime.migrate_task_handler -->
#### `ccb.runtime.migrate_task_handler(old_owner, old_handler, fn)` {#ccbplatformruntime-migrate_task_handler}

登记读档时的定时任务迁移或静默退场规则，避免旧存档改名或删除回调后报错。

- **参数**
    - `old_owner`（`string`，**必填**）：旧任务所属 Mod ID。
    - `old_handler`（`string`，**必填**）：旧回调名称。
    - `fn`（`fun(task: PlatformTaskHandlerRewriteInput): (PlatformTaskHandlerRewriteOutput|boolean|nil)`，可选）：迁移函数；传 `nil` 表示静默丢弃该旧任务。
- **返回值**
    - 无返回值。
- **常见用法**（读档时静默清理已删除的旧定时任务）

  ```lua
  local ccb = require("ccb")
  ccb.runtime.migrate_task_handler("my_mod", "old_timer_fn", nil)
  ```

<!-- ccb-lua-function:CcbPlatformRuntime.migrate_task_payload -->
#### `ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, callback)` {#ccbplatformruntime-migrate_task_payload}

登记定时任务自定义数据的版本升级函数，在旧版本任务执行前自动把字段改成新格式。

- **参数**
    - `handler_id`（`string`，**必填**）：目标回调名称。
    - `from_version`（`integer`，**必填**）：旧版本号。
    - `to_version`（`integer`，**必填**）：新版本号。
    - `callback`（`fun(payload: table<string, boolean|integer|number|string|NullValue|TripointCoord|any[]>, migration: PlatformTaskMigration): table<string, boolean|integer|number|string|NullValue|TripointCoord|any[]>`，**必填**）：接收旧表并返回新表的升级函数。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformRuntime.on -->
#### `ccb.runtime.on(event_name, handler_id)` {#ccbplatformruntime-on}

订阅平台生命周期事件（如 `world_ready`、`character_loaded`）。

- **参数**
    - `event_name`（`string`，**必填**）：生命周期事件名。
    - `handler_id`（`string|fun(payload?: any): any`，**必填**）：已登记的回调名称，也可直接传函数（如需跨存档请用回调名称）。
- **返回值**
    - 无返回值（仅建立订阅）。
- **常见用法**（在世界加载好后运行回调）

  ```lua
  local ccb = require("ccb")
  ccb.runtime.on("world_ready", "welcome")
  ```

### CcbPlatformNativeEventsApi

<!-- ccb-lua-class:CcbPlatformNativeEventsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7658</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7658)

手动广播一条引擎事件通知（供其他监听器或扩展接收）。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformNativeEventsApi.emit -->
#### `ccb.services.native_events.emit(type_name, requested_args)` {#ccbplatformnativeeventsapi-emit}

手动向原生事件总线广播一条事件通知。

- **参数**
    - `type_name`（`string`，**必填**）：事件类型名。
    - `requested_args`（`any[]`，可选）：可选的附加参数表。
- **返回值**
    - 返回布尔值，表示事件是否成功派出。

### ActivityPolicyPayload

<!-- ccb-lua-class:ActivityPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4124)

触发「活动策略」时传入的数据载荷表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activity_type_id</code> | <code>string</code> | 文本或 ID：设置或读取「活动类型 ID」。 |
| <code>phase</code> | <code>&#x27;do_turn&#x27;&#124;&#x27;completion&#x27;</code> | 选项取值：设置或读取「阶段」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>moves_total</code> | <code>integer</code> | 数值配置：设置或读取「耗时总数」。 |
| <code>moves_left</code> | <code>integer</code> | 数值配置：设置或读取「耗时 left」。 |
| <code>index</code> | <code>integer</code> | 数值配置：设置或读取「索引」。 |
| <code>position</code> | <code>integer</code> | 数值配置：设置或读取「坐标」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### ActivityPolicyResult

<!-- ccb-lua-class:ActivityPolicyResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4134)

与「活动策略结果」相关的平台数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cancel?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「取消」。 |
| <code>moves_total?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「耗时总数」。 |
| <code>moves_left?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「耗时 left」。 |
| <code>index?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「索引」。 |
| <code>position?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「坐标」。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### AddictionTickPolicyPayload

<!-- ccb-lua-class:AddictionTickPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3812)

触发「成瘾结算策略」时传入的数据载荷表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>addiction_type_id</code> | <code>string</code> | 文本或 ID：设置或读取「成瘾类型 ID」。 |
| <code>intensity</code> | <code>integer</code> | 数值配置：设置或读取「强度」。 |
| <code>sated_turns</code> | <code>integer</code> | 数值配置：设置或读取「sated 回合数」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |

### AmmoImpactPolicyPayload

<!-- ccb-lua-class:AmmoImpactPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3745</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3745)

用于描述「impact 策略附加数据」的弹药相关类型。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ammo_effect_id</code> | <code>string</code> | 文本或 ID：设置或读取「弹药状态效果 ID」。 |
| <code>dealt_damage</code> | <code>integer</code> | 数值配置：设置或读取「dealt 伤害」。 |
| <code>source</code> | <code>GameHandle&#124;nil</code> | 选项取值：设置或读取「来源」。 |
| <code>target</code> | <code>GameHandle&#124;nil</code> | 选项取值：设置或读取「目标」。 |
| <code>position</code> | <code>CcbPlatformBubbleMapSquarePayload</code> | 字段：设置或读取「坐标」。 |
| <code>absolute_position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「绝对坐标」。 |

### BehaviorPolicyPayload

<!-- ccb-lua-class:BehaviorPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2419)

触发「行为策略」时传入的数据载荷表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>behavior_id</code> | <code>string</code> | 文本或 ID：设置或读取「行为 ID」。 |
| <code>argument</code> | <code>string</code> | 文本或 ID：设置或读取「参数」。 |
| <code>subject_kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;&#124;&#x27;none&#x27;</code> | 选项取值：设置或读取「subject 类型」。 |
| <code>subject</code> | <code>GameHandle&#124;nil</code> | 选项取值：设置或读取「subject」。 |

### CcbEnchantmentCalorieQuery

<!-- ccb-lua-class:CcbEnchantmentCalorieQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7209)

用于描述「附魔 calorie 查询」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>day?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「白天」。 |
| <code>kind?</code> | <code>&quot;total&quot;&#124;&quot;spent&quot;&#124;&quot;gained&quot;&#124;&quot;ingested&quot;</code> | 选项取值（可选）：设置或读取「类型」。 |

### CcbEnchantmentCharacterContext

<!-- ccb-lua-class:CcbEnchantmentCharacterContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7332)

用于描述「附魔角色上下文」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_inputs?</code> | <code>CcbEnchantmentCharacterSnapshot</code> | 字段（可选）：设置或读取「角色 inputs」。 |
| <code>speaker?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「说话方」。 |

### CcbEnchantmentCharacterCountQuery

<!-- ccb-lua-class:CcbEnchantmentCharacterCountQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7204)

用于描述「附魔角色数量查询」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>attitude?</code> | <code>&quot;any&quot;&#124;&quot;allies&quot;&#124;&quot;not_allies&quot;&#124;&quot;hostile&quot;</code> | 选项取值（可选）：设置或读取「态度」。 |
| <code>allow_hallucinations?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「允许 hallucinations」。 |

### CcbEnchantmentCharacterInputs

<!-- ccb-lua-class:CcbEnchantmentCharacterInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7213</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7213)

用于描述「附魔角色 inputs」的平台接口或数据结构。

**字段 (54):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_strings?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「角色 strings」。 |
| <code>mana?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「mana」。 |
| <code>active_traits?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「启用特性」。 |
| <code>wielded_damage?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「手持的伤害」。 |
| <code>body_part_armor?</code> | <code>table&lt;string, string[]&gt;</code> | 映射配置表（可选）：设置或读取「身体部件护甲」。 |
| <code>attack_speed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「攻击速度」。 |
| <code>global_variable_defaults?</code> | <code>table&lt;string, number&gt;</code> | 映射配置表（可选）：设置或读取「全局变量默认」。 |
| <code>calorie_history?</code> | <code>table&lt;string, CcbEnchantmentCalorieQuery&gt;</code> | 映射配置表（可选）：设置或读取「calorie history」。 |
| <code>species?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「物种」。 |
| <code>wielded_skills?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「手持的技能」。 |
| <code>wielded_categories?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「手持的分类」。 |
| <code>wielded_ammunition?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「手持的弹药」。 |
| <code>encumbrance?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「累赘度」。 |
| <code>identity?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「identity」。 |
| <code>stat_bonuses?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「属性 bonuses」。 |
| <code>artifact_resonance?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「artifact resonance」。 |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, string[]&gt;</code> | 映射配置表（可选）：设置或读取「身体部件状态效果 intensities」。 |
| <code>nearby_characters?</code> | <code>table&lt;string, CcbEnchantmentCharacterCountQuery&gt;</code> | 映射配置表（可选）：设置或读取「附近角色」。 |
| <code>hit_points?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「hit 点列表」。 |
| <code>max_hit_points?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「最大 hit 点列表」。 |
| <code>known_proficiencies?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「已知专长」。 |
| <code>calorie_reserves?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「calorie reserves」。 |
| <code>base_stats?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「基础属性」。 |
| <code>climate_heat?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「气候 heat」。 |
| <code>category_counts?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「分类 counts」。 |
| <code>skills?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「技能」。 |
| <code>physiology?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「physiology」。 |
| <code>fine_detail_vision?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「fine detail vision」。 |
| <code>stats?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「属性」。 |
| <code>vitamins?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「维生素」。 |
| <code>effects?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「状态效果」。 |
| <code>traits?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「特性」。 |
| <code>worn_items?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「worn 物品」。 |
| <code>worn_flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「worn 标记」。 |
| <code>wielded_flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「手持的标记」。 |
| <code>effect_intensities?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「状态效果 intensities」。 |
| <code>character_variables?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「角色变量」。 |
| <code>global_variables?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「全局变量」。 |
| <code>character_flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「角色标记」。 |
| <code>proficiency_percentages?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「专长 percentages」。 |
| <code>spell_levels?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「法术等级」。 |
| <code>spell_school_levels?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「法术 school 等级」。 |
| <code>spell_school_level_sums?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「法术 school 等级 sums」。 |
| <code>move_mode?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「移动模式」。 |
| <code>armed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「armed」。 |
| <code>pain?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「疼痛」。 |
| <code>morale?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「士气」。 |
| <code>max_mana?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「最大 mana」。 |
| <code>radiation?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「辐射」。 |
| <code>kill_xp?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「击杀 xp」。 |
| <code>environment?</code> | <code>CcbEnchantmentEnvironmentInputs</code> | 字段（可选）：设置或读取「环境」。 |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | 映射配置表（可选）：设置或读取「身体部件状态效果」。 |
| <code>spell_school_counts?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「法术 school counts」。 |
| <code>nearby_monsters?</code> | <code>table&lt;string, CcbEnchantmentMonsterCountQuery&gt;</code> | 映射配置表（可选）：设置或读取「附近怪物」。 |

### CcbEnchantmentCharacterSnapshot

<!-- ccb-lua-class:CcbEnchantmentCharacterSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7269)

用于描述「附魔角色快照」的平台接口或数据结构。

**字段 (53):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_strings?</code> | <code>table&lt;string, string&gt;</code> | 映射配置表（可选）：设置或读取「角色 strings」。 |
| <code>mana?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「mana」。 |
| <code>active_traits?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「启用特性」。 |
| <code>wielded_damage?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「手持的伤害」。 |
| <code>body_part_armor?</code> | <code>table&lt;string, table&lt;string, number&gt;&gt;</code> | 映射配置表（可选）：设置或读取「身体部件护甲」。 |
| <code>attack_speed?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「攻击速度」。 |
| <code>calorie_history?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「calorie history」。 |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「物种」。 |
| <code>wielded_skills?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「手持的技能」。 |
| <code>wielded_categories?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「手持的分类」。 |
| <code>wielded_ammunition?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「手持的弹药」。 |
| <code>encumbrance?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「累赘度」。 |
| <code>identity?</code> | <code>{ avatar: boolean, npc: boolean, character: boolean, monster: boolean }</code> | 字段（可选）：设置或读取「identity」。 |
| <code>stat_bonuses?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 字段（可选）：设置或读取「属性 bonuses」。 |
| <code>artifact_resonance?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「artifact resonance」。 |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, table&lt;string, integer&gt;&gt;</code> | 映射配置表（可选）：设置或读取「身体部件状态效果 intensities」。 |
| <code>nearby_characters?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「附近角色」。 |
| <code>hit_points?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「hit 点列表」。 |
| <code>max_hit_points?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「最大 hit 点列表」。 |
| <code>known_proficiencies?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「已知专长」。 |
| <code>calorie_reserves?</code> | <code>{ stored: integer, healthy: integer }</code> | 字段（可选）：设置或读取「calorie reserves」。 |
| <code>base_stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 字段（可选）：设置或读取「基础属性」。 |
| <code>climate_heat?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「气候 heat」。 |
| <code>category_counts?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「分类 counts」。 |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「技能」。 |
| <code>physiology?</code> | <code>CcbEnchantmentPhysiologySnapshot</code> | 字段（可选）：设置或读取「physiology」。 |
| <code>fine_detail_vision?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「fine detail vision」。 |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 字段（可选）：设置或读取「属性」。 |
| <code>vitamins?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「维生素」。 |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「状态效果」。 |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「特性」。 |
| <code>worn_items</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「worn 物品」。 |
| <code>worn_flags</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「worn 标记」。 |
| <code>wielded_flags</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「手持的标记」。 |
| <code>effect_intensities</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表：设置或读取「状态效果 intensities」。 |
| <code>character_variables</code> | <code>table&lt;string, number&gt;</code> | 映射配置表：设置或读取「角色变量」。 |
| <code>global_variables</code> | <code>table&lt;string, number&gt;</code> | 映射配置表：设置或读取「全局变量」。 |
| <code>character_flags</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「角色标记」。 |
| <code>proficiency_percentages</code> | <code>table&lt;string, number&gt;</code> | 映射配置表：设置或读取「专长 percentages」。 |
| <code>spell_levels</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表：设置或读取「法术等级」。 |
| <code>spell_school_levels</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表：设置或读取「法术 school 等级」。 |
| <code>spell_school_level_sums</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表：设置或读取「法术 school 等级 sums」。 |
| <code>move_mode?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「移动模式」。 |
| <code>armed?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「armed」。 |
| <code>pain?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「疼痛」。 |
| <code>morale?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「士气」。 |
| <code>max_mana?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「最大 mana」。 |
| <code>radiation?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「辐射」。 |
| <code>kill_xp?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「击杀 xp」。 |
| <code>environment?</code> | <code>CcbEnchantmentEnvironmentSnapshot</code> | 字段（可选）：设置或读取「环境」。 |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | 映射配置表（可选）：设置或读取「身体部件状态效果」。 |
| <code>spell_school_counts</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表：设置或读取「法术 school counts」。 |
| <code>nearby_monsters?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「附近怪物」。 |

### CcbEnchantmentEnvironmentInputs

<!-- ccb-lua-class:CcbEnchantmentEnvironmentInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7158</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7158)

用于描述「附魔环境 inputs」的平台接口或数据结构。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>furniture?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「家具」。 |
| <code>faction_camp?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「派系营地」。 |
| <code>moon_phase?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「月相阶段」。 |
| <code>turns_since_midnight?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「回合数 since midnight」。 |
| <code>temperature_fahrenheit?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「温度 fahrenheit」。 |
| <code>season?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「季节」。 |
| <code>weather?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「天气」。 |
| <code>dimension?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「维度」。 |
| <code>position_z?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「坐标 z」。 |
| <code>daylight?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「daylight」。 |
| <code>outside?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「outside」。 |
| <code>terrain?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「地形」。 |
| <code>terrain_flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「地形标记」。 |
| <code>fields?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「场」。 |
| <code>divable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「divable」。 |
| <code>overmap_terrain?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「大地图地形」。 |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「附近大地图地形」。 |
| <code>temperature_kelvin?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「温度 kelvin」。 |

### CcbEnchantmentEnvironmentSnapshot

<!-- ccb-lua-class:CcbEnchantmentEnvironmentSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7178</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7178)

用于描述「附魔环境快照」的平台接口或数据结构。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>furniture?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「家具」。 |
| <code>faction_camp?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「派系营地」。 |
| <code>moon_phase?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「月相阶段」。 |
| <code>turns_since_midnight?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「回合数 since midnight」。 |
| <code>temperature_fahrenheit?</code> | <code>number</code> | 数值配置（可选）：设置或读取「温度 fahrenheit」。 |
| <code>season?</code> | <code>&quot;spring&quot;&#124;&quot;summer&quot;&#124;&quot;autumn&quot;&#124;&quot;winter&quot;</code> | 选项取值（可选）：设置或读取「季节」。 |
| <code>weather?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「天气」。 |
| <code>dimension?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「维度」。 |
| <code>position_z?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「坐标 z」。 |
| <code>daylight?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「daylight」。 |
| <code>outside?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「outside」。 |
| <code>terrain?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「地形」。 |
| <code>terrain_flags?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「地形标记」。 |
| <code>fields?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「场」。 |
| <code>divable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「divable」。 |
| <code>overmap_terrain?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「大地图地形」。 |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「附近大地图地形」。 |
| <code>temperature_kelvin?</code> | <code>number</code> | 数值配置（可选）：设置或读取「温度 kelvin」。 |

### CcbEnchantmentMonsterCountQuery

<!-- ccb-lua-class:CcbEnchantmentMonsterCountQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7198</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7198)

用于描述「附魔怪物数量查询」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「半径」。 |
| <code>attitude?</code> | <code>&quot;hostile&quot;&#124;&quot;friendly&quot;&#124;&quot;both&quot;</code> | 选项取值（可选）：设置或读取「态度」。 |
| <code>species?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「物种」。 |
| <code>types?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「类型」。 |

### CcbEnchantmentNumericInputs

<!-- ccb-lua-class:CcbEnchantmentNumericInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6916) · **继承:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

用于描述「附魔 numeric inputs」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 字段（可选）：设置或读取「属性」。 |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「技能」。 |
| <code>spell_levels?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「法术等级」。 |

### CcbEnchantmentPhysiologySnapshot

<!-- ccb-lua-class:CcbEnchantmentPhysiologySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7324)

用于描述「附魔 physiology 快照」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hunger</code> | <code>integer</code> | 数值配置：设置或读取「饥饿」。 |
| <code>thirst</code> | <code>integer</code> | 数值配置：设置或读取「口渴」。 |
| <code>sleepiness</code> | <code>integer</code> | 数值配置：设置或读取「sleepiness」。 |
| <code>focus</code> | <code>integer</code> | 数值配置：设置或读取「专注」。 |
| <code>perceived_pain</code> | <code>integer</code> | 数值配置：设置或读取「perceived 疼痛」。 |
| <code>body_size</code> | <code>integer</code> | 数值配置：设置或读取「身体大小」。 |

### CcbEnchantmentValueModifierOptions

<!-- ccb-lua-class:CcbEnchantmentValueModifierOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6921)

用于描述「附魔值修正值选项」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>add?</code> | <code>number</code> | 数值配置（可选）：设置或读取「添加」。 |
| <code>multiply?</code> | <code>number</code> | 数值配置（可选）：设置或读取「multiply」。 |
| <code>add_handler?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「添加回调」。 |
| <code>multiply_handler?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「multiply 回调」。 |
| <code>load_skills?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「加载技能」。 |
| <code>load_spell_levels?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「加载法术等级」。 |

### CcbEnchantmentVisionContext

<!-- ccb-lua-class:CcbEnchantmentVisionContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7389</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7389) · **继承:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

用于描述「附魔 vision 上下文」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetSnapshot</code> | 字段（可选）：设置或读取「目标 inputs」。 |
| <code>interlocutor?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「对话 NPC」。 |

### CcbEnchantmentVisionDescription

<!-- ccb-lua-class:CcbEnchantmentVisionDescription -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7345</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7345)

用于描述「附魔 vision 说明」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string&#124;LocalizedText</code> | 可翻译文本：设置或读取「文本」。 |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetInputs</code> | 字段（可选）：设置或读取「目标 inputs」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbEnchantmentVisionOptions

<!-- ccb-lua-class:CcbEnchantmentVisionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7393</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7393)

用于描述「附魔 vision 选项」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>distance?</code> | <code>number</code> | 数值配置（可选）：设置或读取「距离」。 |
| <code>distance_handler?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「距离回调」。 |
| <code>condition_handler?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「条件回调」。 |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetInputs</code> | 字段（可选）：设置或读取「目标 inputs」。 |
| <code>descriptions?</code> | <code>CcbEnchantmentVisionDescription[]</code> | 列表数组（可选）：设置或读取「descriptions」。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbEnchantmentVisionTargetInputs

<!-- ccb-lua-class:CcbEnchantmentVisionTargetInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7357)

用于描述「附魔 vision 目标 inputs」的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「divable」。 |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | 映射配置表（可选）：设置或读取「身体部件状态效果」。 |
| <code>species?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「物种」。 |
| <code>flags?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「标记」。 |
| <code>traits?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「特性」。 |
| <code>effects?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「状态效果」。 |
| <code>line_of_sight?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「连线的视线」。 |
| <code>warm?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「warm」。 |
| <code>size?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「大小」。 |
| <code>npc?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「NPC」。 |
| <code>character?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「角色」。 |
| <code>hostile?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hostile」。 |
| <code>anger?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「愤怒」。 |
| <code>spell_count?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「法术数量」。 |

### CcbEnchantmentVisionTargetSnapshot

<!-- ccb-lua-class:CcbEnchantmentVisionTargetSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7373)

用于描述「附魔 vision 目标快照」的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「divable」。 |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | 映射配置表（可选）：设置或读取「身体部件状态效果」。 |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「物种」。 |
| <code>flags?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「标记」。 |
| <code>traits?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「特性」。 |
| <code>effects?</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表（可选）：设置或读取「状态效果」。 |
| <code>line_of_sight?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「连线的视线」。 |
| <code>warm?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「warm」。 |
| <code>size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「大小」。 |
| <code>npc?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「NPC」。 |
| <code>character?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「角色」。 |
| <code>hostile?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「hostile」。 |
| <code>anger?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「愤怒」。 |
| <code>spell_count?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「法术数量」。 |

### CcbHooksNative

<!-- ccb-lua-class:CcbHooksNative -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22073)

用于描述「钩子原生」的平台接口或数据结构。

**函数与方法 (22):**

<!-- ccb-lua-function:CcbHooksNative.call_by_id -->
#### `CcbHooksNative.call_by_id(id, p, caller_chain)` {#ccbhooksnative-call_by_id}

执行「调用按 ID」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `p`（`table<string, any>`，**必填**）：映射配置表：「p」。
    - `caller_chain`（`string[]`，可选）：列表数组：「caller chain」。
- **返回值**
    - `...`：字段。

<!-- ccb-lua-function:CcbHooksNative.call_slot -->
#### `CcbHooksNative.call_slot(slot_id, p, caller_chain)` {#ccbhooksnative-call_slot}

执行「调用槽位」操作。

- **参数**
    - `slot_id`（`integer`，**必填**）：数值配置：「槽位 ID」。
    - `p`（`table<string, any>`，**必填**）：映射配置表：「p」。
    - `caller_chain`（`string[]`，可选）：列表数组：「caller chain」。
- **返回值**
    - `...`：字段。

<!-- ccb-lua-function:CcbHooksNative.emit_by_id -->
#### `CcbHooksNative.emit_by_id(id, p, caller_chain)` {#ccbhooksnative-emit_by_id}

执行「释放按 ID」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `p`（`table<string, any>`，**必填**）：映射配置表：「p」。
    - `caller_chain`（`string[]`，可选）：列表数组：「caller chain」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.emit_slot -->
#### `CcbHooksNative.emit_slot(slot_id, p, caller_chain)` {#ccbhooksnative-emit_slot}

执行「释放槽位」操作。

- **参数**
    - `slot_id`（`integer`，**必填**）：数值配置：「槽位 ID」。
    - `p`（`table<string, any>`，**必填**）：映射配置表：「p」。
    - `caller_chain`（`string[]`，可选）：列表数组：「caller chain」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.eval_when_by_id -->
#### `CcbHooksNative.eval_when_by_id(id, p, caller_chain)` {#ccbhooksnative-eval_when_by_id}

执行「eval 条件按 ID」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `p`（`table<string, any>`，**必填**）：映射配置表：「p」。
    - `caller_chain`（`string[]`，可选）：列表数组：「caller chain」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbHooksNative.eval_when_slot -->
#### `CcbHooksNative.eval_when_slot(slot_id, p, caller_chain)` {#ccbhooksnative-eval_when_slot}

执行「eval 条件槽位」操作。

- **参数**
    - `slot_id`（`integer`，**必填**）：数值配置：「槽位 ID」。
    - `p`（`table<string, any>`，**必填**）：映射配置表：「p」。
    - `caller_chain`（`string[]`，可选）：列表数组：「caller chain」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:CcbHooksNative.is_dev_mode -->
#### `CcbHooksNative.is_dev_mode()` {#ccbhooksnative-is_dev_mode}

检查是否满足「dev 模式」。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbHooksNative.is_frozen -->
#### `CcbHooksNative.is_frozen()` {#ccbhooksnative-is_frozen}

检查是否满足「frozen」。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:CcbHooksNative.max_depth -->
#### `CcbHooksNative.max_depth()` {#ccbhooksnative-max_depth}

执行「最大深度」操作。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbHooksNative.normalize_prefix -->
#### `CcbHooksNative.normalize_prefix(mod_id)` {#ccbhooksnative-normalize_prefix}

执行「normalize 前缀」操作。

- **参数**
    - `mod_id`（`string`，**必填**）：文本或 ID：「Mod ID」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:CcbHooksNative.query_by_id -->
#### `CcbHooksNative.query_by_id(id, p, caller_chain)` {#ccbhooksnative-query_by_id}

执行「查询按 ID」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `p`（`table<string, any>`，**必填**）：映射配置表：「p」。
    - `caller_chain`（`string[]`，可选）：列表数组：「caller chain」。
- **返回值**
    - `...`：字段。

<!-- ccb-lua-function:CcbHooksNative.query_slot -->
#### `CcbHooksNative.query_slot(slot_id, p, caller_chain)` {#ccbhooksnative-query_slot}

执行「查询槽位」操作。

- **参数**
    - `slot_id`（`integer`，**必填**）：数值配置：「槽位 ID」。
    - `p`（`table<string, any>`，**必填**）：映射配置表：「p」。
    - `caller_chain`（`string[]`，可选）：列表数组：「caller chain」。
- **返回值**
    - `...`：字段。

<!-- ccb-lua-function:CcbHooksNative.register_character_recurring -->
#### `CcbHooksNative.register_character_recurring(opts)` {#ccbhooksnative-register_character_recurring}

注册「角色周期性」。

- **参数**
    - `opts`（`CcbNativeHookCharacterRecurringSpec`，**必填**）：字段：「opts」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.register_define -->
#### `CcbHooksNative.register_define(spec)` {#ccbhooksnative-register_define}

注册「定义」。

- **参数**
    - `spec`（`CcbNativeHookDefineSpec`，**必填**）：字段：「spec」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.register_on -->
#### `CcbHooksNative.register_on(id, fn)` {#ccbhooksnative-register_on}

注册「在」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `fn`（`fun(p: table<string, any>)`，**必填**）：回调函数：「fn」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.register_override -->
#### `CcbHooksNative.register_override(id, spec)` {#ccbhooksnative-register_override}

注册「覆盖」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `spec`（`CcbNativeHookOverrideSpec`，**必填**）：字段：「spec」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.register_wrap -->
#### `CcbHooksNative.register_wrap(id, fn)` {#ccbhooksnative-register_wrap}

注册「wrap」。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
    - `fn`（`fun(next_fn: fun(p: table<string, any>): ..., p: table<string, any>): ...`，**必填**）：回调函数：「fn」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.schedule_hook_task -->
#### `CcbHooksNative.schedule_hook_task(turns, hook_id, args, opts)` {#ccbhooksnative-schedule_hook_task}

执行「预约钩子任务」操作。

- **参数**
    - `turns`（`integer`，**必填**）：数值配置：「回合数」。
    - `hook_id`（`string`，**必填**）：文本或 ID：「钩子 ID」。
    - `args`（`table<string, any>`，可选）：映射配置表：「参数」。
    - `opts`（`CcbNativeHookScheduleOpts`，可选）：字段：「opts」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:CcbHooksNative.set_entry_depth_sink -->
#### `CcbHooksNative.set_entry_depth_sink(sink)` {#ccbhooksnative-set_entry_depth_sink}

设置「条目深度 sink」。

- **参数**
    - `sink`（`fun(depth: integer, chain?: string[])`，**必填**）：回调函数：「sink」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.slot_of -->
#### `CcbHooksNative.slot_of(id)` {#ccbhooksnative-slot_of}

执行「槽位的」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `integer|nil`：选项取值。

<!-- ccb-lua-function:CcbHooksNative.throw_depth_error -->
#### `CcbHooksNative.throw_depth_error(chain, overflow_hook)` {#ccbhooksnative-throw_depth_error}

执行「投掷深度错误」操作。

- **参数**
    - `chain`（`string[]|string`，**必填**）：选项取值：「chain」。
    - `overflow_hook`（`string`，可选）：文本或 ID：「溢出钩子」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.with_purity -->
#### `CcbHooksNative.with_purity(fn)` {#ccbhooksnative-with_purity}

执行「带 purity」操作。

- **参数**
    - `fn`（`fun(): ...`，**必填**）：回调函数：「fn」。
- **返回值**
    - `...`：字段。

### CcbMartialArtPhaseContext

<!-- ccb-lua-class:CcbMartialArtPhaseContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4504</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4504)

用于描述「武术 art 阶段上下文」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>martial_art_id</code> | <code>string</code> | 文本或 ID：设置或读取「武术 art ID」。 |
| <code>phase</code> | <code>CcbMartialArtPhase</code> | 字段：设置或读取「阶段」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |

### CcbMonsterDefinitionDeathPayload

<!-- ccb-lua-class:CcbMonsterDefinitionDeathPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21095</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21095)

用于描述「怪物定义死亡附加数据」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | 文本或 ID：设置或读取「怪物类型 ID」。 |
| <code>monster</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「怪物」。 |
| <code>killer?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「击杀者」。 |
| <code>position</code> | <code>CcbPlatformAbsoluteMapSquarePayload</code> | 字段：设置或读取「坐标」。 |
| <code>killer_position?</code> | <code>TripointCoord</code> | 三维地图坐标（可选）：设置或读取「击杀者坐标」。 |
| <code>get_number</code> | <code>fun(key: string): number?</code> | 回调函数：设置或读取「读取数值」。 |

### CcbMonsterUpgradedHookPayload

<!-- ccb-lua-class:CcbMonsterUpgradedHookPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12788</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12788)

用于描述「怪物已进化钩子附加数据」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_monster_upgraded&#x27;</code> | 选项取值：设置或读取「钩子」。 |
| <code>cancellable</code> | <code>boolean</code> | 布尔开关：设置或读取「cancellable」。 |
| <code>monster</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「怪物」。 |
| <code>from_type</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「起始类型」。 |
| <code>to_type</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「到类型」。 |
| <code>position</code> | <code>{coordinate_space:&#x27;abs_ms&#x27;,x:integer,y:integer,z:integer}</code> | 字段：设置或读取「坐标」。 |
| <code>reason</code> | <code>&#x27;age_grow&#x27;&#124;&#x27;half_life&#x27;</code> | 选项取值：设置或读取「原因」。 |

### CcbMountedChargeDamagePayload

<!-- ccb-lua-class:CcbMountedChargeDamagePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4316)

用于描述「骑乘中充能伤害附加数据」的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 文本或 ID：设置或读取「招式 ID」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>weapon_id</code> | <code>string</code> | 文本或 ID：设置或读取「武器 ID」。 |
| <code>completed_steps</code> | <code>integer</code> | 数值配置：设置或读取「completed steps」。 |
| <code>mount_speed</code> | <code>number</code> | 数值配置：设置或读取「坐骑速度」。 |
| <code>running</code> | <code>boolean</code> | 布尔开关：设置或读取「running」。 |
| <code>damage_type</code> | <code>string</code> | 文本或 ID：设置或读取「伤害类型」。 |
| <code>multiplier_per_step</code> | <code>number</code> | 数值配置：设置或读取「倍率 per 步骤」。 |
| <code>max_multiplier</code> | <code>number</code> | 数值配置：设置或读取「最大倍率」。 |

### CcbNativeEventCreature

<!-- ccb-lua-class:CcbNativeEventCreature -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12649)

用于描述「原生事件生物」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>dead</code> | <code>boolean</code> | 布尔开关：设置或读取「dead」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>species</code> | <code>string[]</code> | 列表数组：设置或读取「物种」。 |

### CcbNativeHookCharacterRecurringSpec

<!-- ccb-lua-class:CcbNativeHookCharacterRecurringSpec -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22041)

用于描述「原生钩子角色周期性 spec」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook_id</code> | <code>string</code> | 文本或 ID：设置或读取「钩子 ID」。 |
| <code>interval</code> | <code>integer&#124;fun(p: table&lt;string, any&gt;): integer</code> | 选项取值：设置或读取「间隔」。 |
| <code>deact_key?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「停用键」。 |
| <code>legacy_due_key?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「旧版到期键」。 |
| <code>avatar_only?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「主角仅」。 |

### CcbNativeHookDefineSpec

<!-- ccb-lua-class:CcbNativeHookDefineSpec -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22030</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22030)

用于描述「原生钩子定义 spec」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>params</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「参数」。 |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 回调函数（可选）：设置或读取「条件」。 |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 回调函数（可选）：设置或读取「运行」。 |

### CcbNativeHookFrozenEntry

<!-- ccb-lua-class:CcbNativeHookFrozenEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22054)

用于描述「原生钩子 frozen 条目」的平台接口或数据结构。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>slot_id</code> | <code>integer</code> | 数值配置：设置或读取「槽位 ID」。 |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>params</code> | <code>table&lt;string, any&gt;</code> | 映射配置表：设置或读取「参数」。 |
| <code>owner_mod_id</code> | <code>string</code> | 文本或 ID：设置或读取「所属方 Mod ID」。 |
| <code>when_owner_mod_id</code> | <code>string</code> | 文本或 ID：设置或读取「条件所属方 Mod ID」。 |
| <code>run_owner_mod_id</code> | <code>string</code> | 文本或 ID：设置或读取「运行所属方 Mod ID」。 |
| <code>single_state</code> | <code>boolean</code> | 布尔开关：设置或读取「单一状态」。 |
| <code>when_fn?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 回调函数（可选）：设置或读取「条件 fn」。 |
| <code>run_fn?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 回调函数（可选）：设置或读取「运行 fn」。 |
| <code>wrappers?</code> | <code>(fun(next_fn: fun(p: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...)[]</code> | 列表数组（可选）：设置或读取「wrappers」。 |
| <code>listeners?</code> | <code>(fun(p: table&lt;string, any&gt;))[]</code> | 列表数组（可选）：设置或读取「listeners」。 |
| <code>has_conflicts</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有 conflicts」。 |

### CcbNativeHookFrozenSnapshot

<!-- ccb-lua-class:CcbNativeHookFrozenSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22069)

用于描述「原生钩子 frozen 快照」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>caller_mod_id</code> | <code>string</code> | 文本或 ID：设置或读取「caller Mod ID」。 |
| <code>hooks</code> | <code>table&lt;string, CcbNativeHookFrozenEntry&gt;</code> | 映射配置表：设置或读取「钩子」。 |

### CcbNativeHookOptions

<!-- ccb-lua-class:CcbNativeHookOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12785)

用于描述「原生钩子选项」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>priority?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「优先级」。 |

### CcbNativeHookOverrideSpec

<!-- ccb-lua-class:CcbNativeHookOverrideSpec -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22037</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22037)

用于描述「原生钩子覆盖 spec」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 回调函数（可选）：设置或读取「条件」。 |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 回调函数（可选）：设置或读取「运行」。 |

### CcbNativeHookScheduleOpts

<!-- ccb-lua-class:CcbNativeHookScheduleOpts -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22048)

用于描述「原生钩子预约 opts」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scope?</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | 选项取值（可选）：设置或读取「作用域」。 |
| <code>actor?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「角色」。 |
| <code>participants?</code> | <code>table&lt;string, GameHandle&gt;</code> | 映射配置表（可选）：设置或读取「参与者」。 |
| <code>interval_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「间隔回合数」。 |

### CcbNpcDeathContext

<!-- ccb-lua-class:CcbNpcDeathContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:9478</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L9478)

用于描述「NPC 死亡上下文」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>npc_template_id</code> | <code>string</code> | 文本或 ID：设置或读取「NPC template ID」。 |
| <code>npc</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「NPC」。 |
| <code>killer?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「击杀者」。 |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | 字段：设置或读取「坐标」。 |
| <code>prevent_death</code> | <code>fun()</code> | 回调函数：设置或读取「prevent 死亡」。 |
| <code>cast_spell</code> | <code>fun(spell:GameId)</code> | 回调函数：设置或读取「施放法术」。 |

### CcbNpcShopConditionContext

<!-- ccb-lua-class:CcbNpcShopConditionContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:9525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L9525)

用于描述「NPC 商店条件上下文」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>avatar</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「主角」。 |
| <code>customer</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「customer」。 |
| <code>shopkeeper</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「店主」。 |
| <code>item?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「物品」。 |
| <code>owner_id</code> | <code>string</code> | 文本或 ID：设置或读取「所属方 ID」。 |
| <code>policy_kind</code> | <code>&quot;npc_class_shop_group&quot;&#124;&quot;npc_class_price_rule&quot;&#124;&quot;faction_price_rule&quot;&#124;&quot;shopkeeper_blacklist&quot;&#124;&quot;shopkeeper_whitelist&quot;&#124;&quot;shopkeeper_consumption_rate&quot;</code> | 选项取值：设置或读取「策略类型」。 |
| <code>selector_kind</code> | <code>&quot;item&quot;&#124;&quot;group&quot;&#124;&quot;category&quot;&#124;&quot;all&quot;</code> | 选项取值：设置或读取「选择器类型」。 |
| <code>selector_id</code> | <code>string</code> | 文本或 ID：设置或读取「选择器 ID」。 |

### CcbPlatformAvatarFatalHook

<!-- ccb-lua-class:CcbPlatformAvatarFatalHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12684)

用于描述「平台主角 fatal 钩子」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_avatar_fatal&#x27;</code> | 选项取值：设置或读取「钩子」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>killer?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「击杀者」。 |
| <code>cancellable</code> | <code>true</code> | 字段：设置或读取「cancellable」。 |
| <code>results</code> | <code>table</code> | 映射配置表：设置或读取「结果」。 |

### CcbPlatformNativeEvent

<!-- ccb-lua-class:CcbPlatformNativeEvent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12606</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12606)

用于描述「平台原生事件」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 文本或 ID：设置或读取「类型」。 |
| <code>turn</code> | <code>integer</code> | 数值配置：设置或读取「回合」。 |
| <code>data</code> | <code>table&lt;string, boolean&#124;integer&#124;string&gt;</code> | 映射配置表：设置或读取「数据」。 |
| <code>data_types</code> | <code>table&lt;string, string&gt;</code> | 映射配置表：设置或读取「数据类型」。 |
| <code>actors</code> | <code>table&lt;string, CcbDialogueParticipant&#124;CcbDetachedDialogueParticipant&gt;</code> | 映射配置表：设置或读取「角色」。 |
| <code>participants</code> | <code>{ speaker?: CcbNativeEventCreature, interlocutor?: CcbNativeEventCreature }</code> | 字段：设置或读取「参与者」。 |

### CcbPlatformNpcFatalHook

<!-- ccb-lua-class:CcbPlatformNpcFatalHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12692</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12692)

用于描述「平台 NPC fatal 钩子」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_npc_fatal&#x27;</code> | 选项取值：设置或读取「钩子」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>killer?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「击杀者」。 |
| <code>cancellable</code> | <code>true</code> | 字段：设置或读取「cancellable」。 |
| <code>results</code> | <code>table</code> | 映射配置表：设置或读取「结果」。 |

### CcbTechniqueApplicationContext

<!-- ccb-lua-class:CcbTechniqueApplicationContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21271</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21271)

用于描述「招式应用上下文」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 文本或 ID：设置或读取「招式 ID」。 |
| <code>attacker</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「攻击者」。 |
| <code>target</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「目标」。 |
| <code>repeat_index</code> | <code>integer</code> | 数值配置：设置或读取「repeat 索引」。 |
| <code>repeat_count</code> | <code>integer</code> | 数值配置：设置或读取「repeat 数量」。 |
| <code>total_damage?</code> | <code>number</code> | 数值配置（可选）：设置或读取「总数伤害」。 |
| <code>weapon_id?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「武器 ID」。 |

### CcbTechniqueCombatContext

<!-- ccb-lua-class:CcbTechniqueCombatContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21262)

用于描述「招式战斗上下文」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>attacker</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「攻击者」。 |
| <code>target</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「目标」。 |
| <code>attacker_size</code> | <code>integer</code> | 数值配置：设置或读取「攻击者大小」。 |
| <code>target_size</code> | <code>integer</code> | 数值配置：设置或读取「目标大小」。 |
| <code>attacker_strength</code> | <code>integer</code> | 数值配置：设置或读取「攻击者强度」。 |
| <code>target_grab_strength</code> | <code>integer</code> | 数值配置：设置或读取「目标 grab 强度」。 |
| <code>target_bodytype</code> | <code>string</code> | 文本或 ID：设置或读取「目标 bodytype」。 |

### CcbTechniqueConditionPayload

<!-- ccb-lua-class:CcbTechniqueConditionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4366)

用于描述「招式条件附加数据」的平台接口或数据结构。

**字段 (22):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 文本或 ID：设置或读取「招式 ID」。 |
| <code>phase</code> | <code>&#x27;menu&#x27;&#124;&#x27;start&#x27;&#124;&#x27;continue&#x27;&#124;&#x27;target&#x27;</code> | 选项取值：设置或读取「阶段」。 |
| <code>target?</code> | <code>CcbTechniqueTargetSnapshot</code> | 字段（可选）：设置或读取「目标」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>weapon_id</code> | <code>string</code> | 文本或 ID：设置或读取「武器 ID」。 |
| <code>moves</code> | <code>integer</code> | 数值配置：设置或读取「耗时」。 |
| <code>stamina</code> | <code>integer</code> | 数值配置：设置或读取「耐力」。 |
| <code>mounted</code> | <code>boolean</code> | 布尔开关：设置或读取「骑乘中」。 |
| <code>mount_kind</code> | <code>&#x27;none&#x27;&#124;&#x27;animal&#x27;&#124;&#x27;mech&#x27;</code> | 选项取值：设置或读取「坐骑类型」。 |
| <code>activity_active</code> | <code>boolean</code> | 布尔开关：设置或读取「活动启用」。 |
| <code>activity_id</code> | <code>string</code> | 文本或 ID：设置或读取「活动 ID」。 |
| <code>grabbed</code> | <code>boolean</code> | 布尔开关：设置或读取「grabbed」。 |
| <code>auto_moving</code> | <code>boolean</code> | 布尔开关：设置或读取「自动 moving」。 |
| <code>hauling</code> | <code>boolean</code> | 布尔开关：设置或读取「hauling」。 |
| <code>in_vehicle</code> | <code>boolean</code> | 布尔开关：设置或读取「内载具」。 |
| <code>controlling_vehicle</code> | <code>boolean</code> | 布尔开关：设置或读取「controlling 载具」。 |
| <code>crouching</code> | <code>boolean</code> | 布尔开关：设置或读取「crouching」。 |
| <code>prone</code> | <code>boolean</code> | 布尔开关：设置或读取「prone」。 |
| <code>in_shell</code> | <code>boolean</code> | 布尔开关：设置或读取「内 shell」。 |
| <code>phase_movement</code> | <code>boolean</code> | 布尔开关：设置或读取「阶段移动」。 |
| <code>can_attack</code> | <code>boolean</code> | 布尔开关：设置或读取「是否能攻击」。 |
| <code>can_move</code> | <code>boolean</code> | 布尔开关：设置或读取「是否能移动」。 |

### CcbTechniqueCooldownPayload

<!-- ccb-lua-class:CcbTechniqueCooldownPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20018)

用于描述「招式冷却附加数据」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 文本或 ID：设置或读取「招式 ID」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>weapon_id</code> | <code>string</code> | 文本或 ID：设置或读取「武器 ID」。 |
| <code>base_cooldown_seconds</code> | <code>number</code> | 数值配置：设置或读取「基础冷却 seconds」。 |

### CcbTechniqueGrapplePayload

<!-- ccb-lua-class:CcbTechniqueGrapplePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4350)

用于描述「招式擒抱附加数据」的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 文本或 ID：设置或读取「招式 ID」。 |
| <code>strength</code> | <code>integer</code> | 数值配置：设置或读取「强度」。 |
| <code>unarmed_skill</code> | <code>number</code> | 数值配置：设置或读取「unarmed 技能」。 |
| <code>size_difference</code> | <code>integer</code> | 数值配置：设置或读取「大小 difference」。 |
| <code>target_weight_kg</code> | <code>number</code> | 数值配置：设置或读取「目标重量 kg」。 |
| <code>power</code> | <code>integer</code> | 数值配置：设置或读取「威力」。 |
| <code>base_stamina</code> | <code>integer</code> | 数值配置：设置或读取「基础耐力」。 |

### CcbTechniqueGrapplePlan

<!-- ccb-lua-class:CcbTechniqueGrapplePlan -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4359)

用于描述「招式擒抱规划」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | 布尔开关：设置或读取「允许」。 |
| <code>stamina_cost?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「耐力消耗」。 |
| <code>move_cost?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「移动消耗」。 |
| <code>duration_turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「时长回合数」。 |
| <code>damage?</code> | <code>number</code> | 数值配置（可选）：设置或读取「伤害」。 |

### CcbTechniquePositionPayload

<!-- ccb-lua-class:CcbTechniquePositionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4327)

用于描述「招式坐标附加数据」的平台接口或数据结构。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 文本或 ID：设置或读取「招式 ID」。 |
| <code>phase</code> | <code>&#x27;target&#x27;&#124;&#x27;execute&#x27;</code> | 选项取值：设置或读取「阶段」。 |
| <code>strength</code> | <code>integer</code> | 数值配置：设置或读取「强度」。 |
| <code>melee_skill</code> | <code>number</code> | 数值配置：设置或读取「近战技能」。 |
| <code>unarmed_skill</code> | <code>number</code> | 数值配置：设置或读取「unarmed 技能」。 |
| <code>armed</code> | <code>boolean</code> | 布尔开关：设置或读取「armed」。 |
| <code>weapon_bash</code> | <code>number</code> | 数值配置：设置或读取「武器钝击」。 |
| <code>terrain</code> | <code>string</code> | 文本或 ID：设置或读取「地形」。 |
| <code>furniture</code> | <code>string</code> | 文本或 ID：设置或读取「家具」。 |
| <code>window</code> | <code>boolean</code> | 布尔开关：设置或读取「window」。 |
| <code>door</code> | <code>boolean</code> | 布尔开关：设置或读取「door」。 |
| <code>bashable</code> | <code>boolean</code> | 布尔开关：设置或读取「bashable」。 |
| <code>passable</code> | <code>boolean</code> | 布尔开关：设置或读取「passable」。 |
| <code>bash_strength</code> | <code>integer</code> | 数值配置：设置或读取「钝击强度」。 |
| <code>bash_resistance</code> | <code>integer</code> | 数值配置：设置或读取「钝击抗性」。 |

### CcbTechniquePositionPlan

<!-- ccb-lua-class:CcbTechniquePositionPlan -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4344)

用于描述「招式坐标规划」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | 布尔开关：设置或读取「允许」。 |
| <code>stamina_cost?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「耐力消耗」。 |
| <code>move_cost?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「移动消耗」。 |
| <code>bash_power?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「钝击威力」。 |

### CcbTechniqueTargetSnapshot

<!-- ccb-lua-class:CcbTechniqueTargetSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4389</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4389)

用于描述「招式目标快照」的平台接口或数据结构。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>creature</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「生物」。 |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>hostile</code> | <code>boolean</code> | 布尔开关：设置或读取「hostile」。 |
| <code>alive</code> | <code>boolean</code> | 布尔开关：设置或读取「alive」。 |
| <code>downed</code> | <code>boolean</code> | 布尔开关：设置或读取「downed」。 |
| <code>flying</code> | <code>boolean</code> | 布尔开关：设置或读取「flying」。 |
| <code>bodytype</code> | <code>string</code> | 文本或 ID：设置或读取「bodytype」。 |
| <code>armed</code> | <code>boolean</code> | 布尔开关：设置或读取「armed」。 |
| <code>adjacent</code> | <code>boolean</code> | 布尔开关：设置或读取「adjacent」。 |
| <code>weight_kg</code> | <code>number</code> | 数值配置：设置或读取「重量 kg」。 |
| <code>size_difference</code> | <code>integer</code> | 数值配置：设置或读取「大小 difference」。 |
| <code>gripped</code> | <code>boolean</code> | 布尔开关：设置或读取「gripped」。 |
| <code>own_grip</code> | <code>boolean</code> | 布尔开关：设置或读取「own grip」。 |

### CcbTileExamineContext

<!-- ccb-lua-class:CcbTileExamineContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8928</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8928)

用于描述「方格查看上下文」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target_kind</code> | <code>&quot;terrain&quot;&#124;&quot;furniture&quot;</code> | 选项取值：设置或读取「目标类型」。 |
| <code>target_id</code> | <code>string</code> | 文本或 ID：设置或读取「目标 ID」。 |
| <code>terrain_id</code> | <code>string</code> | 文本或 ID：设置或读取「地形 ID」。 |
| <code>furniture_id</code> | <code>string</code> | 文本或 ID：设置或读取「家具 ID」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | 字段：设置或读取「坐标」。 |

### CcbTrapTriggerContext

<!-- ccb-lua-class:CcbTrapTriggerContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4547)

用于描述「陷阱触发上下文」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>trap_id</code> | <code>string</code> | 文本或 ID：设置或读取「陷阱 ID」。 |
| <code>position</code> | <code>{coordinate_space:&#x27;abs_ms&#x27;,x:integer,y:integer,z:integer}</code> | 字段：设置或读取「坐标」。 |
| <code>creature?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「生物」。 |
| <code>trigger_kind</code> | <code>&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;environment&#x27;</code> | 选项取值：设置或读取「触发类型」。 |

### CharacterModifierPayload

<!-- ccb-lua-class:CharacterModifierPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3831</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3831)

触发「角色修正值」时传入的数据载荷表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>modifier_id</code> | <code>string</code> | 文本或 ID：设置或读取「修正值 ID」。 |
| <code>skill_id</code> | <code>string</code> | 文本或 ID：设置或读取「技能 ID」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |

### ComputerAccessContext

<!-- ccb-lua-class:ComputerAccessContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6896)

与「电脑访问上下文」相关的平台数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>access_denied</code> | <code>string</code> | 文本或 ID：设置或读取「访问 denied」。 |
| <code>alerts</code> | <code>integer</code> | 数值配置：设置或读取「alerts」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>mission_id</code> | <code>integer</code> | 数值配置：设置或读取「任务 ID」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>security</code> | <code>integer</code> | 数值配置：设置或读取「security」。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ComputerAccessContext.get_value -->
#### `ComputerAccessContext:get_value(key)` {#computeraccesscontext-get_value}

读取「值」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `any`：字段。

<!-- ccb-lua-function:ComputerAccessContext.message -->
#### `ComputerAccessContext:message(text)` {#computeraccesscontext-message}

执行「消息」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ComputerAccessContext.remove_value -->
#### `ComputerAccessContext:remove_value(key)` {#computeraccesscontext-remove_value}

移除或清除「值」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ComputerAccessContext.set_value -->
#### `ComputerAccessContext:set_value(key, value)` {#computeraccesscontext-set_value}

设置「值」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`any`，**必填**）：字段：「值」。
- **返回值**
    - 无返回值（仅执行操作）

### EmissionProfilePayload

<!-- ccb-lua-class:EmissionProfilePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3337)

触发「释放物配置档案」时传入的数据载荷表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>emission_id</code> | <code>string</code> | 文本或 ID：设置或读取「释放物 ID」。 |
| <code>position</code> | <code>CcbPlatformBubbleMapSquarePayload</code> | 字段：设置或读取「坐标」。 |
| <code>fallback</code> | <code>EmissionProfile</code> | 字段：设置或读取「默认值」。 |

### EndScreenConditionPayload

<!-- ccb-lua-class:EndScreenConditionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4087</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4087)

触发「结束 screen 条件」时传入的数据载荷表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>end_screen_id</code> | <code>string</code> | 文本或 ID：设置或读取「结束 screen ID」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>alive</code> | <code>boolean</code> | 布尔开关：设置或读取「alive」。 |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「特性」。 |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | 映射配置表：设置或读取「状态效果」。 |
| <code>items</code> | <code>table&lt;string, boolean&gt;</code> | 当前页返回的结果数组。 |

### ItemUseContext

<!-- ccb-lua-class:ItemUseContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6489)

用于描述「使用上下文」的物品相关类型。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>player_name?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「玩家名称」。 |
| <code>item_id</code> | <code>string</code> | 文本或 ID：设置或读取「物品 ID」。 |
| <code>character?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「角色」。 |
| <code>item</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「物品」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>item_position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「物品坐标」。 |
| <code>damage_level</code> | <code>integer</code> | 数值配置：设置或读取「伤害等级」。 |
| <code>charges</code> | <code>integer</code> | 数值配置：设置或读取「充能次数」。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ItemUseContext.expand_text -->
#### `ItemUseContext:expand_text(text)` {#itemusecontext-expand_text}

执行「展开文本」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:ItemUseContext.message -->
#### `ItemUseContext:message(text, type)` {#itemusecontext-message}

执行「消息」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
    - `type`（`CcbPlatformMessageType`，可选）：字段：「类型」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ItemUseContext.require_wielded -->
#### `ItemUseContext:require_wielded()` {#itemusecontext-require_wielded}

执行「要求手持的」操作。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:ItemUseContext.transform -->
#### `ItemUseContext:transform(target, active)` {#itemusecontext-transform}

执行「变形」操作。

- **参数**
    - `target`（`GameId`，**必填**）：强类型游戏 ID：「目标」。
    - `active`（`boolean`，可选）：布尔开关：「启用」。
- **返回值**
    - 无返回值（仅执行操作）

### MissionPhasePayload

<!-- ccb-lua-class:MissionPhasePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6964</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6964)

用于描述「阶段附加数据」的任务相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission</code> | <code>MissionToken</code> | 字段：设置或读取「任务」。 |
| <code>mission_type</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「任务类型」。 |
| <code>phase</code> | <code>&#x27;start&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | 选项取值：设置或读取「阶段」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>giver?</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）（可选）：设置或读取「giver」。 |

### MonsterAttackPolicyPayload

<!-- ccb-lua-class:MonsterAttackPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2460)

用于描述「攻击策略附加数据」的怪物相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>attack_id</code> | <code>string</code> | 文本或 ID：设置或读取「攻击 ID」。 |
| <code>attacker</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「攻击者」。 |
| <code>target</code> | <code>GameHandle&#124;nil</code> | 选项取值：设置或读取「目标」。 |
| <code>attacker_size</code> | <code>integer</code> | 数值配置：设置或读取「攻击者大小」。 |
| <code>target_size?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「目标大小」。 |

### MonsterAttackResultPayload

<!-- ccb-lua-class:MonsterAttackResultPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2467)

用于描述「攻击结果附加数据」的怪物相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | 文本或 ID：设置或读取「怪物类型 ID」。 |
| <code>attack_id</code> | <code>string</code> | 文本或 ID：设置或读取「攻击 ID」。 |
| <code>attacker</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「攻击者」。 |
| <code>target</code> | <code>GameHandle&#124;nil</code> | 选项取值：设置或读取「目标」。 |
| <code>total_damage</code> | <code>integer</code> | 数值配置：设置或读取「总数伤害」。 |

### MutationActivationPayload

<!-- ccb-lua-class:MutationActivationPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7431</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7431)

用于描述「激活附加数据」的突变相关类型。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>mutation</code> | <code>GameId</code> | 强类型游戏 ID：设置或读取「突变」。 |

### PlatformAvatarDeathPayload

<!-- ccb-lua-class:PlatformAvatarDeathPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12759</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12759)

用于描述「主角死亡附加数据」的平台辅助结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_id</code> | <code>integer</code> | 数值配置：设置或读取「角色 ID」。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |
| <code>dimension</code> | <code>string</code> | 文本或 ID：设置或读取「维度」。 |
| <code>whole_body_effects</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表：设置或读取「whole 身体状态效果」。 |

### PlatformCharacterRecurringPayload

<!-- ccb-lua-class:PlatformCharacterRecurringPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12742</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12742)

用于描述「角色周期性附加数据」的平台辅助结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
| <code>first_schedule</code> | <code>boolean</code> | 布尔开关：设置或读取「首个预约」。 |
| <code>due_turn?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「到期回合」。 |
| <code>overdue_turns</code> | <code>integer</code> | 数值配置：设置或读取「逾期回合数」。 |

### PlatformDamageTypePayload

<!-- ccb-lua-class:PlatformDamageTypePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6291)

用于描述「伤害类型附加数据」的平台辅助结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>damage_type_id</code> | <code>string</code> | 文本或 ID：设置或读取「伤害类型 ID」。 |
| <code>phase</code> | <code>&#x27;on_hit&#x27;&#124;&#x27;on_damage&#x27;</code> | 选项取值：设置或读取「阶段」。 |
| <code>source</code> | <code>GameHandle&#124;nil</code> | 选项取值：设置或读取「来源」。 |
| <code>target</code> | <code>GameHandle&#124;nil</code> | 选项取值：设置或读取「目标」。 |
| <code>body_part</code> | <code>string</code> | 文本或 ID：设置或读取「身体部件」。 |
| <code>total_damage</code> | <code>number</code> | 数值配置：设置或读取「总数伤害」。 |
| <code>damage_taken</code> | <code>number</code> | 数值配置：设置或读取「伤害 taken」。 |

### PlatformNativeEventParticipant

<!-- ccb-lua-class:PlatformNativeEventParticipant -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12748)

用于描述「原生事件参与者」的平台辅助结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>dead</code> | <code>boolean</code> | 布尔开关：设置或读取「dead」。 |
| <code>species</code> | <code>string[]</code> | 列表数组：设置或读取「物种」。 |

### PlatformNativeEventPayload

<!-- ccb-lua-class:PlatformNativeEventPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12753)

用于描述「原生事件附加数据」的平台辅助结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>data</code> | <code>table&lt;string,any&gt;</code> | 映射配置表：设置或读取「数据」。 |
| <code>data_types</code> | <code>table&lt;string,string&gt;</code> | 映射配置表：设置或读取「数据类型」。 |
| <code>actors</code> | <code>table&lt;string,any&gt;</code> | 映射配置表：设置或读取「角色」。 |
| <code>participants</code> | <code>table&lt;string,PlatformNativeEventParticipant&gt;</code> | 映射配置表：设置或读取「参与者」。 |

### ShopkeeperWhitelistPayload

<!-- ccb-lua-class:ShopkeeperWhitelistPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4956</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4956)

触发「店主白名单」时传入的数据载荷表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | <code>table</code> | 映射配置表：设置或读取「物品」。 |
| <code>shopkeeper</code> | <code>table</code> | 映射配置表：设置或读取「店主」。 |

### SnippetExaminePayload

<!-- ccb-lua-class:SnippetExaminePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4181)

触发「文本片段查看」时传入的数据载荷表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>snippet_id</code> | <code>string</code> | 文本或 ID：设置或读取「文本片段 ID」。 |
| <code>category_id</code> | <code>string</code> | 文本或 ID：设置或读取「分类 ID」。 |
| <code>item_type_id</code> | <code>string</code> | 文本或 ID：设置或读取「物品类型 ID」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |

### WeatherConditionPayload

<!-- ccb-lua-class:WeatherConditionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3976</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3976)

用于描述「条件附加数据」的天气相关类型。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>daylight</code> | <code>boolean</code> | 布尔开关：设置或读取「daylight」。 |
| <code>dimension</code> | <code>string</code> | 文本或 ID：设置或读取「维度」。 |
| <code>climate_match?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「气候 match」。 |
| <code>weather_type_id</code> | <code>string</code> | 文本或 ID：设置或读取「天气类型 ID」。 |
| <code>temperature_kelvin</code> | <code>number</code> | 数值配置：设置或读取「温度 kelvin」。 |
| <code>temperature_celsius</code> | <code>number</code> | 数值配置：设置或读取「温度 celsius」。 |
| <code>humidity</code> | <code>number</code> | 数值配置：设置或读取「湿度」。 |
| <code>pressure</code> | <code>number</code> | 数值配置：设置或读取「pressure」。 |
| <code>windpower</code> | <code>number</code> | 数值配置：设置或读取「风力」。 |
| <code>wind_description</code> | <code>string</code> | 文本或 ID：设置或读取「风力说明」。 |
| <code>wind_direction</code> | <code>integer</code> | 数值配置：设置或读取「风力方向」。 |
| <code>turn</code> | <code>integer</code> | 数值配置：设置或读取「回合」。 |
| <code>location</code> | <code>CcbPlatformAbsoluteMapSquarePayload</code> | 字段：设置或读取「位置」。 |

### WeatherDebugActionPayload

<!-- ccb-lua-class:WeatherDebugActionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3995</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3995)

用于描述「调试动作附加数据」的天气相关类型。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather_type_id</code> | <code>string</code> | 文本或 ID：设置或读取「天气类型 ID」。 |
| <code>phase</code> | <code>&#x27;enter&#x27;&#124;&#x27;leave&#x27;</code> | 选项取值：设置或读取「阶段」。 |
| <code>character</code> | <code>GameHandle</code> | 临时引用编号（`GameHandle`）：设置或读取「角色」。 |
