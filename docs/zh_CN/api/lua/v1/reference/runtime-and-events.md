---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.runtime-and-events
title: 事件回调与数据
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
translation_source_fingerprint: 683a37c61d6fee6a6fcb11a74a6df7cdf2726c8a905b5ccda6f0e0af6c7263f0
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

# 事件回调与数据

本页收录 `ccb.runtime` 下的回调函数注册、事件监听，以及各事件传进来的参数结构。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [监听游戏事件](../../../../mods/native-hooks-and-events.md) · [调试、热重载与补全](../../../../mods/debugging-and-testing.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=70 volume_functions=41 -->

> 想看全部 62 个引擎事件、跨 Mod 扩展钩子（`require("ccb_hooks")`）和 `std.*` 工具函数，请看 [游戏事件列表](../hooks-reference.md) 与 [钩子进阶与工具库](native-hooks.md)。

## 本页包含的子模块: `ccb.runtime`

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
    - `id`（<code>string</code>）— 已登记的回调名称。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 存活的角色 `GameHandle`。
- **返回值**
    - 无返回值（回调返回值会被忽略）。

<!-- ccb-lua-function:CcbPlatformRuntime.call_creature -->
#### `ccb.runtime.call_creature(id, creature)` {#ccbplatformruntime-call_creature}

按名字调用最后一个生效 Mod 注册的回调，并传入一个存活的生物句柄。

- **参数**
    - `id`（<code>string</code>）— 已登记的回调名称。
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的生物 `GameHandle`。
- **返回值**
    - 无返回值（回调返回值会被忽略）。

<!-- ccb-lua-function:CcbPlatformRuntime.call_number -->
#### `ccb.runtime.call_number(id, ...)` {#ccbplatformruntime-call_number}

按名字调用最后一个生效 Mod 注册的数值公式回调，传入数字并取回唯一有限数字结果。

- **参数**
    - `id`（<code>string</code>）— 已登记的回调名称。
    - `...`（<code>number</code>）— 要传入的数字参数（会先做值拷贝）。
- **返回值**
    - 返回单个有限数字结果。

<!-- ccb-lua-function:CcbPlatformRuntime.character_recurring -->
#### `ccb.runtime.character_recurring(effect_handler, interval_handler)` {#ccbplatformruntime-character_recurring}

注册一条按角色周期性执行的效果与间隔规则。

- **参数**
    - `effect_handler`（<code>string</code>）— 实际执行效果的回调名称。
    - `interval_handler`（<code>string</code>）— 决定下次等待回合数的回调名称。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformRuntime.dialogue_topic -->
#### `ccb.runtime.dialogue_topic(topic_id, handler_id)` {#ccbplatformruntime-dialogue_topic}

把某个对话主题 ID 交给底层 Lua 回调直接接管渲染。

- **参数**
    - `topic_id`（<code>string</code>）— NPC 对话主题 ID。
    - `handler_id`（<code>string</code>）— 已登记的回调名称。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformRuntime.handler -->
#### `ccb.runtime.handler(id, callback, payload_version)` {#ccbplatformruntime-handler}

给一段 Lua 回调函数登记一个固定名字，供事件、物品使用、定时任务和引擎钩子引用。

- **参数**
    - `id`（<code>string</code>）— 在本 Mod 内唯一的回调名称。
    - `callback`（<code>fun(...: any): any</code>）— 要执行的函数。
    - `payload_version`（<code>integer</code>，可选）— 可选的数据版本号整数（用于定时任务读档升级，推荐写 `1`）。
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
    - `hook_name`（<code>string</code>）— 引擎事件钩子名（见《游戏事件与钩子字典》）。
    - `handler_id`（<code>string</code>）— 已通过 `ccb.runtime.handler` 登记的回调名称。
    - `options`（[<code>CcbNativeHookOptions</code>](#ccbnativehookoptions)，可选）— 可选配置表，可通过 `priority` 控制跨 Mod 调用顺序（数值越大越先执行，默认 `0`）。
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
    - `old_owner`（<code>string</code>）— 旧任务所属 Mod ID。
    - `old_handler`（<code>string</code>）— 旧回调名称。
    - `fn`（<code>fun(task: PlatformTaskHandlerRewriteInput): (PlatformTaskHandlerRewriteOutput|boolean|nil)</code>，可选）— 迁移函数；传 `nil` 表示静默丢弃该旧任务。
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
    - `handler_id`（<code>string</code>）— 目标回调名称。
    - `from_version`（<code>integer</code>）— 旧版本号。
    - `to_version`（<code>integer</code>）— 新版本号。
    - `callback`（<code>fun(payload: table&lt;string, boolean|integer|number|string|NullValue|TripointCoord|any[]&gt;, migration: PlatformTaskMigration): table&lt;string, boolean|integer|number|string|NullValue|TripointCoord|any[]&gt;</code>）— 接收旧表并返回新表的升级函数。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformRuntime.on -->
#### `ccb.runtime.on(event_name, handler_id)` {#ccbplatformruntime-on}

订阅平台生命周期事件（如 `world_ready`、`character_loaded`）。

- **参数**
    - `event_name`（<code>string</code>）— 生命周期事件名。
    - `handler_id`（<code>string|fun(payload?: any): any</code>）— 已登记的回调名称，也可直接传函数（如需跨存档请用回调名称）。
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
    - `type_name`（<code>string</code>）— 事件类型名。
    - `requested_args`（<code>any[]</code>，可选）— 可选的附加参数表。
- **返回值**
    - 返回布尔值，表示事件是否成功派出。

### ActivityPolicyPayload

<!-- ccb-lua-class:ActivityPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4124)

触发活动策略时传入的数据表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activity_type_id</code> | <code>string</code> | 活动类型 ID。 |
| <code>phase</code> | <code>&#x27;do_turn&#x27;&#124;&#x27;completion&#x27;</code> | 对应阶段的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>moves_total</code> | <code>integer</code> | 耗时总数（数值）。 |
| <code>moves_left</code> | <code>integer</code> | 耗时 left的数值。 |
| <code>index</code> | <code>integer</code> | 索引的数值。 |
| <code>position</code> | <code>integer</code> | 坐标的数值。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### ActivityPolicyResult

<!-- ccb-lua-class:ActivityPolicyResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4134)

活动策略的返回结果表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cancel?</code> | <code>boolean</code> | 是否开启取消。 |
| <code>moves_total?</code> | <code>integer</code> | 耗时总数（数值）。 |
| <code>moves_left?</code> | <code>integer</code> | 耗时 left的数值。 |
| <code>index?</code> | <code>integer</code> | 索引的数值。 |
| <code>position?</code> | <code>integer</code> | 坐标的数值。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### AddictionTickPolicyPayload

<!-- ccb-lua-class:AddictionTickPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3812)

触发成瘾结算策略时传入的数据表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>addiction_type_id</code> | <code>string</code> | 成瘾类型 ID。 |
| <code>intensity</code> | <code>integer</code> | 强度的数值。 |
| <code>sated_turns</code> | <code>integer</code> | sated 回合数（数值）。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |

### AmmoImpactPolicyPayload

<!-- ccb-lua-class:AmmoImpactPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3745</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3745)

触发弹药 impact 策略时传入的数据表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ammo_effect_id</code> | <code>string</code> | 弹药状态效果 ID。 |
| <code>dealt_damage</code> | <code>integer</code> | dealt 伤害的数值。 |
| <code>source</code> | <code>GameHandle&#124;nil</code> | 对应来源的配置项。 |
| <code>target</code> | <code>GameHandle&#124;nil</code> | 对应目标的配置项。 |
| <code>position</code> | [<code>CcbPlatformBubbleMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformbubblemapsquarepayload) | 对应坐标的配置项。 |
| <code>absolute_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 绝对坐标。 |

### BehaviorPolicyPayload

<!-- ccb-lua-class:BehaviorPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2419)

触发行为策略时传入的数据表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>behavior_id</code> | <code>string</code> | 行为 ID。 |
| <code>argument</code> | <code>string</code> | 参数的名称或 ID。 |
| <code>subject_kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;&#124;&#x27;none&#x27;</code> | 对应subject 类型的配置项。 |
| <code>subject</code> | <code>GameHandle&#124;nil</code> | 对应`subject`的配置项。 |

### CcbEnchantmentCalorieQuery

<!-- ccb-lua-class:CcbEnchantmentCalorieQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7209)

用于描述附魔 calorie 查询的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>day?</code> | <code>integer</code> | 白天的数值。 |
| <code>kind?</code> | <code>&quot;total&quot;&#124;&quot;spent&quot;&#124;&quot;gained&quot;&#124;&quot;ingested&quot;</code> | 对应类型的配置项。 |

### CcbEnchantmentCharacterContext

<!-- ccb-lua-class:CcbEnchantmentCharacterContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7332)

用于描述附魔角色上下文的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_inputs?</code> | [<code>CcbEnchantmentCharacterSnapshot</code>](#ccbenchantmentcharactersnapshot) | 对应角色 inputs的配置项。 |
| <code>speaker?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 说话方的临时句柄。 |

### CcbEnchantmentCharacterCountQuery

<!-- ccb-lua-class:CcbEnchantmentCharacterCountQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7204)

用于描述附魔角色数量查询的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>attitude?</code> | <code>&quot;any&quot;&#124;&quot;allies&quot;&#124;&quot;not_allies&quot;&#124;&quot;hostile&quot;</code> | 对应态度的配置项。 |
| <code>allow_hallucinations?</code> | <code>boolean</code> | 控制允许幻觉。 |

### CcbEnchantmentCharacterInputs

<!-- ccb-lua-class:CcbEnchantmentCharacterInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7213</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7213)

用于描述附魔角色 inputs的平台接口或数据结构。

**字段 (54):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_strings?</code> | <code>string[]</code> | 角色 strings列表。 |
| <code>mana?</code> | <code>boolean</code> | 是否开启法力。 |
| <code>active_traits?</code> | <code>string[]</code> | 启用特性列表。 |
| <code>wielded_damage?</code> | <code>string[]</code> | 手持的伤害列表。 |
| <code>body_part_armor?</code> | <code>table&lt;string, string[]&gt;</code> | 身体部件护甲键值表。 |
| <code>attack_speed?</code> | <code>boolean</code> | 是否开启攻击速度。 |
| <code>global_variable_defaults?</code> | <code>table&lt;string, number&gt;</code> | 全局变量默认键值表。 |
| <code>calorie_history?</code> | <code>table&lt;string, CcbEnchantmentCalorieQuery&gt;</code> | `calorie_history`键值表。 |
| <code>species?</code> | <code>string[]</code> | 物种列表。 |
| <code>wielded_skills?</code> | <code>string[]</code> | 手持的技能列表。 |
| <code>wielded_categories?</code> | <code>string[]</code> | 手持的分类列表。 |
| <code>wielded_ammunition?</code> | <code>string[]</code> | 手持的弹药列表。 |
| <code>encumbrance?</code> | <code>string[]</code> | 累赘度列表。 |
| <code>identity?</code> | <code>boolean</code> | 是否开启`identity`。 |
| <code>stat_bonuses?</code> | <code>boolean</code> | 是否开启属性加成。 |
| <code>artifact_resonance?</code> | <code>boolean</code> | 是否开启神器 resonance。 |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, string[]&gt;</code> | 身体部件状态效果 intensities键值表。 |
| <code>nearby_characters?</code> | <code>table&lt;string, CcbEnchantmentCharacterCountQuery&gt;</code> | 附近角色键值表。 |
| <code>hit_points?</code> | <code>string[]</code> | 命中点列表。 |
| <code>max_hit_points?</code> | <code>string[]</code> | 最大命中点列表。 |
| <code>known_proficiencies?</code> | <code>string[]</code> | 已知专长列表。 |
| <code>calorie_reserves?</code> | <code>boolean</code> | 是否开启`calorie_reserves`。 |
| <code>base_stats?</code> | <code>boolean</code> | 是否开启基础属性。 |
| <code>climate_heat?</code> | <code>boolean</code> | 是否开启气候 heat。 |
| <code>category_counts?</code> | <code>string[]</code> | 分类 counts列表。 |
| <code>skills?</code> | <code>string[]</code> | 技能列表。 |
| <code>physiology?</code> | <code>boolean</code> | 是否开启`physiology`。 |
| <code>fine_detail_vision?</code> | <code>boolean</code> | 是否开启fine detail 视野。 |
| <code>stats?</code> | <code>boolean</code> | 是否开启属性。 |
| <code>vitamins?</code> | <code>string[]</code> | 维生素列表。 |
| <code>effects?</code> | <code>string[]</code> | 状态效果列表。 |
| <code>traits?</code> | <code>string[]</code> | 特性列表。 |
| <code>worn_items?</code> | <code>string[]</code> | worn 物品列表。 |
| <code>worn_flags?</code> | <code>string[]</code> | worn 标记列表。 |
| <code>wielded_flags?</code> | <code>string[]</code> | 手持的标记列表。 |
| <code>effect_intensities?</code> | <code>string[]</code> | 状态效果 intensities列表。 |
| <code>character_variables?</code> | <code>string[]</code> | 角色变量列表。 |
| <code>global_variables?</code> | <code>string[]</code> | 全局变量列表。 |
| <code>character_flags?</code> | <code>string[]</code> | 角色标记列表。 |
| <code>proficiency_percentages?</code> | <code>string[]</code> | 专长 percentages列表。 |
| <code>spell_levels?</code> | <code>string[]</code> | 法术等级列表。 |
| <code>spell_school_levels?</code> | <code>string[]</code> | 法术学派等级列表。 |
| <code>spell_school_level_sums?</code> | <code>string[]</code> | 法术学派等级 sums列表。 |
| <code>move_mode?</code> | <code>boolean</code> | 是否开启移动模式。 |
| <code>armed?</code> | <code>boolean</code> | 是否开启已上膛。 |
| <code>pain?</code> | <code>boolean</code> | 是否开启疼痛。 |
| <code>morale?</code> | <code>boolean</code> | 是否开启士气。 |
| <code>max_mana?</code> | <code>boolean</code> | 是否开启最大法力。 |
| <code>radiation?</code> | <code>boolean</code> | 是否开启辐射。 |
| <code>kill_xp?</code> | <code>boolean</code> | 是否开启击杀 xp。 |
| <code>environment?</code> | [<code>CcbEnchantmentEnvironmentInputs</code>](#ccbenchantmentenvironmentinputs) | 对应环境的配置项。 |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | 身体部件状态效果键值表。 |
| <code>spell_school_counts?</code> | <code>string[]</code> | 法术学派 counts列表。 |
| <code>nearby_monsters?</code> | <code>table&lt;string, CcbEnchantmentMonsterCountQuery&gt;</code> | 附近怪物键值表。 |

### CcbEnchantmentCharacterSnapshot

<!-- ccb-lua-class:CcbEnchantmentCharacterSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7269)

ccb 附魔角色的只读状态快照。

**字段 (53):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_strings?</code> | <code>table&lt;string, string&gt;</code> | 角色 strings键值表。 |
| <code>mana?</code> | <code>integer</code> | 法力的数值。 |
| <code>active_traits?</code> | <code>table&lt;string, boolean&gt;</code> | 启用特性键值表。 |
| <code>wielded_damage?</code> | <code>table&lt;string, integer&gt;</code> | 手持的伤害键值表。 |
| <code>body_part_armor?</code> | <code>table&lt;string, table&lt;string, number&gt;&gt;</code> | 身体部件护甲键值表。 |
| <code>attack_speed?</code> | <code>integer</code> | 攻击速度的数值。 |
| <code>calorie_history?</code> | <code>table&lt;string, integer&gt;</code> | `calorie_history`键值表。 |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | 物种键值表。 |
| <code>wielded_skills?</code> | <code>table&lt;string, boolean&gt;</code> | 手持的技能键值表。 |
| <code>wielded_categories?</code> | <code>table&lt;string, boolean&gt;</code> | 手持的分类键值表。 |
| <code>wielded_ammunition?</code> | <code>table&lt;string, boolean&gt;</code> | 手持的弹药键值表。 |
| <code>encumbrance?</code> | <code>table&lt;string, integer&gt;</code> | 累赘度键值表。 |
| <code>identity?</code> | <code>{ avatar: boolean, npc: boolean, character: boolean, monster: boolean }</code> | 对应`identity`的配置项。 |
| <code>stat_bonuses?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 对应属性加成的配置项。 |
| <code>artifact_resonance?</code> | <code>integer</code> | 神器 resonance的数值。 |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, table&lt;string, integer&gt;&gt;</code> | 身体部件状态效果 intensities键值表。 |
| <code>nearby_characters?</code> | <code>table&lt;string, integer&gt;</code> | 附近角色键值表。 |
| <code>hit_points?</code> | <code>table&lt;string, integer&gt;</code> | 命中点列表键值表。 |
| <code>max_hit_points?</code> | <code>table&lt;string, integer&gt;</code> | 最大命中点列表键值表。 |
| <code>known_proficiencies?</code> | <code>table&lt;string, boolean&gt;</code> | 已知专长键值表。 |
| <code>calorie_reserves?</code> | <code>{ stored: integer, healthy: integer }</code> | 对应`calorie_reserves`的配置项。 |
| <code>base_stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 对应基础属性的配置项。 |
| <code>climate_heat?</code> | <code>integer</code> | 气候 heat的数值。 |
| <code>category_counts?</code> | <code>table&lt;string, integer&gt;</code> | 分类 counts键值表。 |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | 技能键值表。 |
| <code>physiology?</code> | [<code>CcbEnchantmentPhysiologySnapshot</code>](#ccbenchantmentphysiologysnapshot) | 对应`physiology`的配置项。 |
| <code>fine_detail_vision?</code> | <code>integer</code> | fine detail 视野的数值。 |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 对应属性的配置项。 |
| <code>vitamins?</code> | <code>table&lt;string, integer&gt;</code> | 维生素键值表。 |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | 状态效果键值表。 |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | 特性键值表。 |
| <code>worn_items</code> | <code>table&lt;string, boolean&gt;</code> | worn 物品键值表。 |
| <code>worn_flags</code> | <code>table&lt;string, boolean&gt;</code> | worn 标记键值表。 |
| <code>wielded_flags</code> | <code>table&lt;string, boolean&gt;</code> | 手持的标记键值表。 |
| <code>effect_intensities</code> | <code>table&lt;string, integer&gt;</code> | 状态效果 intensities键值表。 |
| <code>character_variables</code> | <code>table&lt;string, number&gt;</code> | 角色变量键值表。 |
| <code>global_variables</code> | <code>table&lt;string, number&gt;</code> | 全局变量键值表。 |
| <code>character_flags</code> | <code>table&lt;string, boolean&gt;</code> | 角色标记键值表。 |
| <code>proficiency_percentages</code> | <code>table&lt;string, number&gt;</code> | 专长 percentages键值表。 |
| <code>spell_levels</code> | <code>table&lt;string, integer&gt;</code> | 法术等级键值表。 |
| <code>spell_school_levels</code> | <code>table&lt;string, integer&gt;</code> | 法术学派等级键值表。 |
| <code>spell_school_level_sums</code> | <code>table&lt;string, integer&gt;</code> | 法术学派等级 sums键值表。 |
| <code>move_mode?</code> | <code>string</code> | 移动模式的名称或 ID。 |
| <code>armed?</code> | <code>boolean</code> | 是否开启已上膛。 |
| <code>pain?</code> | <code>integer</code> | 疼痛的数值。 |
| <code>morale?</code> | <code>integer</code> | 士气的数值。 |
| <code>max_mana?</code> | <code>integer</code> | 最大法力的数值。 |
| <code>radiation?</code> | <code>integer</code> | 辐射的数值。 |
| <code>kill_xp?</code> | <code>integer</code> | 击杀 xp的数值。 |
| <code>environment?</code> | [<code>CcbEnchantmentEnvironmentSnapshot</code>](#ccbenchantmentenvironmentsnapshot) | 对应环境的配置项。 |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | 身体部件状态效果键值表。 |
| <code>spell_school_counts</code> | <code>table&lt;string, integer&gt;</code> | 法术学派 counts键值表。 |
| <code>nearby_monsters?</code> | <code>table&lt;string, integer&gt;</code> | 附近怪物键值表。 |

### CcbEnchantmentEnvironmentInputs

<!-- ccb-lua-class:CcbEnchantmentEnvironmentInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7158</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7158)

用于描述附魔环境 inputs的平台接口或数据结构。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>furniture?</code> | <code>boolean</code> | 是否开启家具。 |
| <code>faction_camp?</code> | <code>boolean</code> | 是否开启派系营地。 |
| <code>moon_phase?</code> | <code>boolean</code> | 是否开启月相阶段。 |
| <code>turns_since_midnight?</code> | <code>boolean</code> | 是否开启回合数 since midnight。 |
| <code>temperature_fahrenheit?</code> | <code>boolean</code> | 是否开启温度 fahrenheit。 |
| <code>season?</code> | <code>boolean</code> | 是否开启季节。 |
| <code>weather?</code> | <code>boolean</code> | 是否开启天气。 |
| <code>dimension?</code> | <code>boolean</code> | 是否开启维度。 |
| <code>position_z?</code> | <code>boolean</code> | 是否开启坐标楼层 Z。 |
| <code>daylight?</code> | <code>boolean</code> | 是否开启`daylight`。 |
| <code>outside?</code> | <code>boolean</code> | 是否开启室外。 |
| <code>terrain?</code> | <code>boolean</code> | 是否开启地形。 |
| <code>terrain_flags?</code> | <code>string[]</code> | 地形标记列表。 |
| <code>fields?</code> | <code>string[]</code> | 场列表。 |
| <code>divable?</code> | <code>boolean</code> | 是否开启可潜水。 |
| <code>overmap_terrain?</code> | <code>boolean</code> | 是否开启大地图地形。 |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, integer&gt;</code> | 附近大地图地形键值表。 |
| <code>temperature_kelvin?</code> | <code>boolean</code> | 是否开启温度 kelvin。 |

### CcbEnchantmentEnvironmentSnapshot

<!-- ccb-lua-class:CcbEnchantmentEnvironmentSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7178</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7178)

ccb 附魔环境的只读状态快照。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>furniture?</code> | <code>string</code> | 家具的名称或 ID。 |
| <code>faction_camp?</code> | <code>boolean</code> | 是否开启派系营地。 |
| <code>moon_phase?</code> | <code>integer</code> | 月相阶段的数值。 |
| <code>turns_since_midnight?</code> | <code>integer</code> | 回合数 since midnight的数值。 |
| <code>temperature_fahrenheit?</code> | <code>number</code> | 温度 fahrenheit的数值。 |
| <code>season?</code> | <code>&quot;spring&quot;&#124;&quot;summer&quot;&#124;&quot;autumn&quot;&#124;&quot;winter&quot;</code> | 对应季节的配置项。 |
| <code>weather?</code> | <code>string</code> | 天气的名称或 ID。 |
| <code>dimension?</code> | <code>string</code> | 维度的名称或 ID。 |
| <code>position_z?</code> | <code>integer</code> | 坐标楼层 Z的数值。 |
| <code>daylight?</code> | <code>boolean</code> | 是否开启`daylight`。 |
| <code>outside?</code> | <code>boolean</code> | 是否开启室外。 |
| <code>terrain?</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>terrain_flags?</code> | <code>table&lt;string, boolean&gt;</code> | 地形标记键值表。 |
| <code>fields?</code> | <code>table&lt;string, boolean&gt;</code> | 场键值表。 |
| <code>divable?</code> | <code>boolean</code> | 是否开启可潜水。 |
| <code>overmap_terrain?</code> | <code>string</code> | 大地图地形的名称或 ID。 |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, boolean&gt;</code> | 附近大地图地形键值表。 |
| <code>temperature_kelvin?</code> | <code>number</code> | 温度 kelvin的数值。 |

### CcbEnchantmentMonsterCountQuery

<!-- ccb-lua-class:CcbEnchantmentMonsterCountQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7198</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7198)

用于描述附魔怪物数量查询的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>attitude?</code> | <code>&quot;hostile&quot;&#124;&quot;friendly&quot;&#124;&quot;both&quot;</code> | 对应态度的配置项。 |
| <code>species?</code> | <code>string[]</code> | 物种列表。 |
| <code>types?</code> | <code>string[]</code> | 类型列表。 |

### CcbEnchantmentNumericInputs

<!-- ccb-lua-class:CcbEnchantmentNumericInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6916) · **继承:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

用于描述附魔 numeric inputs的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 对应属性的配置项。 |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | 技能键值表。 |
| <code>spell_levels?</code> | <code>table&lt;string, integer&gt;</code> | 法术等级键值表。 |

### CcbEnchantmentPhysiologySnapshot

<!-- ccb-lua-class:CcbEnchantmentPhysiologySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7324)

ccb 附魔 physiology的只读状态快照。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hunger</code> | <code>integer</code> | 饥饿的数值。 |
| <code>thirst</code> | <code>integer</code> | 口渴的数值。 |
| <code>sleepiness</code> | <code>integer</code> | 困倦度的数值。 |
| <code>focus</code> | <code>integer</code> | 专注的数值。 |
| <code>perceived_pain</code> | <code>integer</code> | perceived 疼痛的数值。 |
| <code>body_size</code> | <code>integer</code> | 身体大小的数值。 |

### CcbEnchantmentValueModifierOptions

<!-- ccb-lua-class:CcbEnchantmentValueModifierOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6921)

配置ccb 附魔值修正值时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>add?</code> | <code>number</code> | 添加的数值。 |
| <code>multiply?</code> | <code>number</code> | `multiply`的数值。 |
| <code>add_handler?</code> | <code>string</code> | 添加回调的名称或 ID。 |
| <code>multiply_handler?</code> | <code>string</code> | multiply 回调的名称或 ID。 |
| <code>load_skills?</code> | <code>string[]</code> | 加载技能列表。 |
| <code>load_spell_levels?</code> | <code>string[]</code> | 加载法术等级列表。 |

### CcbEnchantmentVisionContext

<!-- ccb-lua-class:CcbEnchantmentVisionContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7389</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7389) · **继承:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

用于描述附魔视野上下文的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target_inputs?</code> | [<code>CcbEnchantmentVisionTargetSnapshot</code>](#ccbenchantmentvisiontargetsnapshot) | 对应目标 inputs的配置项。 |
| <code>interlocutor?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 对话 NPC的临时句柄。 |

### CcbEnchantmentVisionDescription

<!-- ccb-lua-class:CcbEnchantmentVisionDescription -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7345</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7345)

用于描述附魔视野说明的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string&#124;LocalizedText</code> | 文本（支持多语言翻译）。 |
| <code>target_inputs?</code> | [<code>CcbEnchantmentVisionTargetInputs</code>](#ccbenchantmentvisiontargetinputs) | 对应目标 inputs的配置项。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbEnchantmentVisionOptions

<!-- ccb-lua-class:CcbEnchantmentVisionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7393</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7393)

配置ccb 附魔视野时传入的选项表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>distance?</code> | <code>number</code> | 距离的数值。 |
| <code>distance_handler?</code> | <code>string</code> | 距离回调的名称或 ID。 |
| <code>condition_handler?</code> | <code>string</code> | 条件回调的名称或 ID。 |
| <code>target_inputs?</code> | [<code>CcbEnchantmentVisionTargetInputs</code>](#ccbenchantmentvisiontargetinputs) | 对应目标 inputs的配置项。 |
| <code>descriptions?</code> | <code>CcbEnchantmentVisionDescription[]</code> | `descriptions`列表。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbEnchantmentVisionTargetInputs

<!-- ccb-lua-class:CcbEnchantmentVisionTargetInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7357)

用于描述附魔视野目标 inputs的平台接口或数据结构。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | 是否开启可潜水。 |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | 身体部件状态效果键值表。 |
| <code>species?</code> | <code>string[]</code> | 物种列表。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |
| <code>traits?</code> | <code>string[]</code> | 特性列表。 |
| <code>effects?</code> | <code>string[]</code> | 状态效果列表。 |
| <code>line_of_sight?</code> | <code>boolean</code> | 是否开启连线的视线。 |
| <code>warm?</code> | <code>boolean</code> | 是否开启`warm`。 |
| <code>size?</code> | <code>boolean</code> | 是否开启大小。 |
| <code>npc?</code> | <code>boolean</code> | 是否开启`npc`。 |
| <code>character?</code> | <code>boolean</code> | 是否开启角色。 |
| <code>hostile?</code> | <code>boolean</code> | 是否开启敌对。 |
| <code>anger?</code> | <code>boolean</code> | 是否开启愤怒。 |
| <code>spell_count?</code> | <code>boolean</code> | 是否开启法术数量。 |

### CcbEnchantmentVisionTargetSnapshot

<!-- ccb-lua-class:CcbEnchantmentVisionTargetSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7373)

ccb 附魔视野目标的只读状态快照。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | 是否开启可潜水。 |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | 身体部件状态效果键值表。 |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | 物种键值表。 |
| <code>flags?</code> | <code>table&lt;string, boolean&gt;</code> | 标志列表。 |
| <code>traits?</code> | <code>table&lt;string, boolean&gt;</code> | 特性键值表。 |
| <code>effects?</code> | <code>table&lt;string, boolean&gt;</code> | 状态效果键值表。 |
| <code>line_of_sight?</code> | <code>boolean</code> | 是否开启连线的视线。 |
| <code>warm?</code> | <code>boolean</code> | 是否开启`warm`。 |
| <code>size?</code> | <code>integer</code> | 大小的数值。 |
| <code>npc?</code> | <code>boolean</code> | 是否开启`npc`。 |
| <code>character?</code> | <code>boolean</code> | 是否开启角色。 |
| <code>hostile?</code> | <code>boolean</code> | 是否开启敌对。 |
| <code>anger?</code> | <code>integer</code> | 愤怒的数值。 |
| <code>spell_count?</code> | <code>integer</code> | 法术数量（数值）。 |

### CcbHooksNative

<!-- ccb-lua-class:CcbHooksNative -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22073)

用于描述钩子原生的平台接口或数据结构。

**函数与方法 (22):**

<!-- ccb-lua-function:CcbHooksNative.call_by_id -->
#### `CcbHooksNative.call_by_id(id, p, caller_chain)` {#ccbhooksnative-call_by_id}

调用调用按 ID。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `p`（<code>table&lt;string, any&gt;</code>）— `p`键值表。
    - `caller_chain`（<code>string[]</code>，可选）— 调用方连锁列表。
- **返回值**
    - 返回 `...` 对象。

<!-- ccb-lua-function:CcbHooksNative.call_slot -->
#### `CcbHooksNative.call_slot(slot_id, p, caller_chain)` {#ccbhooksnative-call_slot}

调用调用槽位。

- **参数**
    - `slot_id`（<code>integer</code>）— 槽位 ID的数值。
    - `p`（<code>table&lt;string, any&gt;</code>）— `p`键值表。
    - `caller_chain`（<code>string[]</code>，可选）— 调用方连锁列表。
- **返回值**
    - 返回 `...` 对象。

<!-- ccb-lua-function:CcbHooksNative.emit_by_id -->
#### `CcbHooksNative.emit_by_id(id, p, caller_chain)` {#ccbhooksnative-emit_by_id}

调用释放按 ID。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `p`（<code>table&lt;string, any&gt;</code>）— `p`键值表。
    - `caller_chain`（<code>string[]</code>，可选）— 调用方连锁列表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.emit_slot -->
#### `CcbHooksNative.emit_slot(slot_id, p, caller_chain)` {#ccbhooksnative-emit_slot}

调用释放槽位。

- **参数**
    - `slot_id`（<code>integer</code>）— 槽位 ID的数值。
    - `p`（<code>table&lt;string, any&gt;</code>）— `p`键值表。
    - `caller_chain`（<code>string[]</code>，可选）— 调用方连锁列表。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.eval_when_by_id -->
#### `CcbHooksNative.eval_when_by_id(id, p, caller_chain)` {#ccbhooksnative-eval_when_by_id}

调用eval 条件按 ID。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `p`（<code>table&lt;string, any&gt;</code>）— `p`键值表。
    - `caller_chain`（<code>string[]</code>，可选）— 调用方连锁列表。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbHooksNative.eval_when_slot -->
#### `CcbHooksNative.eval_when_slot(slot_id, p, caller_chain)` {#ccbhooksnative-eval_when_slot}

调用eval 条件槽位。

- **参数**
    - `slot_id`（<code>integer</code>）— 槽位 ID的数值。
    - `p`（<code>table&lt;string, any&gt;</code>）— `p`键值表。
    - `caller_chain`（<code>string[]</code>，可选）— 调用方连锁列表。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbHooksNative.is_dev_mode -->
#### `CcbHooksNative.is_dev_mode()` {#ccbhooksnative-is_dev_mode}

检查是否处于dev 模式状态。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbHooksNative.is_frozen -->
#### `CcbHooksNative.is_frozen()` {#ccbhooksnative-is_frozen}

检查是否处于`frozen`状态。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbHooksNative.max_depth -->
#### `CcbHooksNative.max_depth()` {#ccbhooksnative-max_depth}

调用最大深度。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbHooksNative.normalize_prefix -->
#### `CcbHooksNative.normalize_prefix(mod_id)` {#ccbhooksnative-normalize_prefix}

调用normalize 前缀。

- **参数**
    - `mod_id`（<code>string</code>）— 目标 Mod 的 ID。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbHooksNative.query_by_id -->
#### `CcbHooksNative.query_by_id(id, p, caller_chain)` {#ccbhooksnative-query_by_id}

调用查询按 ID。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `p`（<code>table&lt;string, any&gt;</code>）— `p`键值表。
    - `caller_chain`（<code>string[]</code>，可选）— 调用方连锁列表。
- **返回值**
    - 返回 `...` 对象。

<!-- ccb-lua-function:CcbHooksNative.query_slot -->
#### `CcbHooksNative.query_slot(slot_id, p, caller_chain)` {#ccbhooksnative-query_slot}

调用查询槽位。

- **参数**
    - `slot_id`（<code>integer</code>）— 槽位 ID的数值。
    - `p`（<code>table&lt;string, any&gt;</code>）— `p`键值表。
    - `caller_chain`（<code>string[]</code>，可选）— 调用方连锁列表。
- **返回值**
    - 返回 `...` 对象。

<!-- ccb-lua-function:CcbHooksNative.register_character_recurring -->
#### `CcbHooksNative.register_character_recurring(opts)` {#ccbhooksnative-register_character_recurring}

注册角色周期性。

- **参数**
    - `opts`（[<code>CcbNativeHookCharacterRecurringSpec</code>](#ccbnativehookcharacterrecurringspec)）— 指定`opts`。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.register_define -->
#### `CcbHooksNative.register_define(spec)` {#ccbhooksnative-register_define}

注册定义。

- **参数**
    - `spec`（[<code>CcbNativeHookDefineSpec</code>](#ccbnativehookdefinespec)）— 指定`spec`。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.register_on -->
#### `CcbHooksNative.register_on(id, fn)` {#ccbhooksnative-register_on}

注册在。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `fn`（<code>fun(p: table&lt;string, any&gt;)</code>）— `fn`回调函数。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.register_override -->
#### `CcbHooksNative.register_override(id, spec)` {#ccbhooksnative-register_override}

注册覆盖。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `spec`（[<code>CcbNativeHookOverrideSpec</code>](#ccbnativehookoverridespec)）— 指定`spec`。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.register_wrap -->
#### `CcbHooksNative.register_wrap(id, fn)` {#ccbhooksnative-register_wrap}

注册`wrap`。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
    - `fn`（<code>fun(next_fn: fun(p: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...</code>）— `fn`回调函数。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.schedule_hook_task -->
#### `CcbHooksNative.schedule_hook_task(turns, hook_id, args, opts)` {#ccbhooksnative-schedule_hook_task}

调用预约钩子任务。

- **参数**
    - `turns`（<code>integer</code>）— 回合数（数值）。
    - `hook_id`（<code>string</code>）— 钩子 ID。
    - `args`（<code>table&lt;string, any&gt;</code>，可选）— 参数键值表。
    - `opts`（[<code>CcbNativeHookScheduleOpts</code>](#ccbnativehookscheduleopts)，可选）— 指定`opts`。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbHooksNative.set_entry_depth_sink -->
#### `CcbHooksNative.set_entry_depth_sink(sink)` {#ccbhooksnative-set_entry_depth_sink}

设置条目深度 sink。

- **参数**
    - `sink`（<code>fun(depth: integer, chain?: string[])</code>）— `sink`回调函数。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.slot_of -->
#### `CcbHooksNative.slot_of(id)` {#ccbhooksnative-slot_of}

调用槽位的。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbHooksNative.throw_depth_error -->
#### `CcbHooksNative.throw_depth_error(chain, overflow_hook)` {#ccbhooksnative-throw_depth_error}

调用投掷深度错误。

- **参数**
    - `chain`（<code>string[]|string</code>）— 指定连锁。
    - `overflow_hook`（<code>string</code>，可选）— 溢出钩子的名称或 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:CcbHooksNative.with_purity -->
#### `CcbHooksNative.with_purity(fn)` {#ccbhooksnative-with_purity}

调用带 purity。

- **参数**
    - `fn`（<code>fun(): ...</code>）— `fn`回调函数。
- **返回值**
    - 返回 `...` 对象。

### CcbMartialArtPhaseContext

<!-- ccb-lua-class:CcbMartialArtPhaseContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4504</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4504)

用于描述武术艺术阶段上下文的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>martial_art_id</code> | <code>string</code> | 武术艺术 ID。 |
| <code>phase</code> | <code>CcbMartialArtPhase</code> | 对应阶段的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |

### CcbMonsterDefinitionDeathPayload

<!-- ccb-lua-class:CcbMonsterDefinitionDeathPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21095</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21095)

触发ccb 怪物定义死亡时传入的数据表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | 怪物类型 ID。 |
| <code>monster</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 怪物的临时句柄。 |
| <code>killer?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 击杀者的临时句柄。 |
| <code>position</code> | [<code>CcbPlatformAbsoluteMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformabsolutemapsquarepayload) | 对应坐标的配置项。 |
| <code>killer_position?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 击杀者坐标。 |
| <code>get_number</code> | <code>fun(key: string): number?</code> | 读取数值回调函数。 |

### CcbMonsterUpgradedHookPayload

<!-- ccb-lua-class:CcbMonsterUpgradedHookPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12788</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12788)

触发ccb 怪物已进化钩子时传入的数据表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_monster_upgraded&#x27;</code> | 对应钩子的配置项。 |
| <code>cancellable</code> | <code>boolean</code> | 是否开启`cancellable`。 |
| <code>monster</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 怪物的临时句柄。 |
| <code>from_type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 起始类型的游戏 ID。 |
| <code>to_type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 到类型的游戏 ID。 |
| <code>position</code> | <code>{coordinate_space:&#x27;abs_ms&#x27;,x:integer,y:integer,z:integer}</code> | 对应坐标的配置项。 |
| <code>reason</code> | <code>&#x27;age_grow&#x27;&#124;&#x27;half_life&#x27;</code> | 对应原因的配置项。 |

### CcbMountedChargeDamagePayload

<!-- ccb-lua-class:CcbMountedChargeDamagePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4316)

触发ccb 骑乘中充能伤害时传入的数据表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 招式 ID。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>weapon_id</code> | <code>string</code> | 武器 ID。 |
| <code>completed_steps</code> | <code>integer</code> | `completed_steps`的数值。 |
| <code>mount_speed</code> | <code>number</code> | 坐骑速度的数值。 |
| <code>running</code> | <code>boolean</code> | 是否开启`running`。 |
| <code>damage_type</code> | <code>string</code> | 伤害类型的名称或 ID。 |
| <code>multiplier_per_step</code> | <code>number</code> | 倍率 per 步骤的数值。 |
| <code>max_multiplier</code> | <code>number</code> | 最大倍率的数值。 |

### CcbNativeEventCreature

<!-- ccb-lua-class:CcbNativeEventCreature -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12649)

用于描述原生事件生物的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 对应类型的配置项。 |
| <code>dead</code> | <code>boolean</code> | 是否开启`dead`。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>species</code> | <code>string[]</code> | 物种列表。 |

### CcbNativeHookCharacterRecurringSpec

<!-- ccb-lua-class:CcbNativeHookCharacterRecurringSpec -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22041)

用于描述原生钩子角色周期性 spec的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook_id</code> | <code>string</code> | 钩子 ID。 |
| <code>interval</code> | <code>integer&#124;fun(p: table&lt;string, any&gt;): integer</code> | 对应间隔的配置项。 |
| <code>deact_key?</code> | <code>string</code> | 停用键的名称或 ID。 |
| <code>legacy_due_key?</code> | <code>string</code> | 旧版到期键的名称或 ID。 |
| <code>avatar_only?</code> | <code>boolean</code> | 是否开启主角仅。 |

### CcbNativeHookDefineSpec

<!-- ccb-lua-class:CcbNativeHookDefineSpec -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22030</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22030)

用于描述原生钩子定义 spec的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | 对应类型的配置项。 |
| <code>params</code> | <code>table&lt;string, any&gt;</code> | 参数键值表。 |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 条件回调函数。 |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 运行回调函数。 |

### CcbNativeHookFrozenEntry

<!-- ccb-lua-class:CcbNativeHookFrozenEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22054)

用于描述原生钩子 frozen 条目的平台接口或数据结构。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>slot_id</code> | <code>integer</code> | 槽位 ID的数值。 |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | 对应类型的配置项。 |
| <code>params</code> | <code>table&lt;string, any&gt;</code> | 参数键值表。 |
| <code>owner_mod_id</code> | <code>string</code> | 所属方 Mod ID。 |
| <code>when_owner_mod_id</code> | <code>string</code> | 条件所属方 Mod ID。 |
| <code>run_owner_mod_id</code> | <code>string</code> | 运行所属方 Mod ID。 |
| <code>single_state</code> | <code>boolean</code> | 是否开启单一状态。 |
| <code>when_fn?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 条件 fn回调函数。 |
| <code>run_fn?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 运行 fn回调函数。 |
| <code>wrappers?</code> | <code>(fun(next_fn: fun(p: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...)[]</code> | `wrappers`列表。 |
| <code>listeners?</code> | <code>(fun(p: table&lt;string, any&gt;))[]</code> | `listeners`列表。 |
| <code>has_conflicts</code> | <code>boolean</code> | 控制是否拥有 conflicts。 |

### CcbNativeHookFrozenSnapshot

<!-- ccb-lua-class:CcbNativeHookFrozenSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22069)

ccb 原生钩子 frozen的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>caller_mod_id</code> | <code>string</code> | 调用方 Mod ID。 |
| <code>hooks</code> | <code>table&lt;string, CcbNativeHookFrozenEntry&gt;</code> | 钩子键值表。 |

### CcbNativeHookOptions

<!-- ccb-lua-class:CcbNativeHookOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12785)

配置ccb 原生钩子时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>priority?</code> | <code>integer</code> | 优先级的数值。 |

### CcbNativeHookOverrideSpec

<!-- ccb-lua-class:CcbNativeHookOverrideSpec -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22037</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22037)

用于描述原生钩子覆盖 spec的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 条件回调函数。 |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 运行回调函数。 |

### CcbNativeHookScheduleOpts

<!-- ccb-lua-class:CcbNativeHookScheduleOpts -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22048)

用于描述原生钩子预约 opts的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scope?</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | 对应作用域的配置项。 |
| <code>actor?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>participants?</code> | <code>table&lt;string, GameHandle&gt;</code> | 参与者键值表。 |
| <code>interval_turns?</code> | <code>integer</code> | 间隔回合数（数值）。 |

### CcbNpcDeathContext

<!-- ccb-lua-class:CcbNpcDeathContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:9478</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L9478)

用于描述NPC 死亡上下文的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>npc_template_id</code> | <code>string</code> | NPC 模板 ID。 |
| <code>npc</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `npc`的临时句柄。 |
| <code>killer?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 击杀者的临时句柄。 |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | 对应坐标的配置项。 |
| <code>prevent_death</code> | <code>fun()</code> | prevent 死亡回调函数。 |
| <code>cast_spell</code> | <code>fun(spell:GameId)</code> | 施放法术回调函数。 |

### CcbNpcShopConditionContext

<!-- ccb-lua-class:CcbNpcShopConditionContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:9525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L9525)

用于描述NPC 商店条件上下文的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>avatar</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 主角的临时句柄。 |
| <code>customer</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `customer`的临时句柄。 |
| <code>shopkeeper</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 店主的临时句柄。 |
| <code>item?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 物品的临时句柄。 |
| <code>owner_id</code> | <code>string</code> | 所属方 ID。 |
| <code>policy_kind</code> | <code>&quot;npc_class_shop_group&quot;&#124;&quot;npc_class_price_rule&quot;&#124;&quot;faction_price_rule&quot;&#124;&quot;shopkeeper_blacklist&quot;&#124;&quot;shopkeeper_whitelist&quot;&#124;&quot;shopkeeper_consumption_rate&quot;</code> | 对应策略类型的配置项。 |
| <code>selector_kind</code> | <code>&quot;item&quot;&#124;&quot;group&quot;&#124;&quot;category&quot;&#124;&quot;all&quot;</code> | 对应选择器类型的配置项。 |
| <code>selector_id</code> | <code>string</code> | 选择器 ID。 |

### CcbPlatformAvatarFatalHook

<!-- ccb-lua-class:CcbPlatformAvatarFatalHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12684)

用于描述平台主角 fatal 钩子的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_avatar_fatal&#x27;</code> | 对应钩子的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>killer?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 击杀者的临时句柄。 |
| <code>cancellable</code> | <code>true</code> | 对应`cancellable`的配置项。 |
| <code>results</code> | <code>table</code> | 结果键值表。 |

### CcbPlatformNativeEvent

<!-- ccb-lua-class:CcbPlatformNativeEvent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12606</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12606)

用于描述平台原生事件的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>turn</code> | <code>integer</code> | 回合的数值。 |
| <code>data</code> | <code>table&lt;string, boolean&#124;integer&#124;string&gt;</code> | 数据键值表。 |
| <code>data_types</code> | <code>table&lt;string, string&gt;</code> | 数据类型键值表。 |
| <code>actors</code> | <code>table&lt;string, CcbDialogueParticipant&#124;CcbDetachedDialogueParticipant&gt;</code> | 角色键值表。 |
| <code>participants</code> | <code>{ speaker?: CcbNativeEventCreature, interlocutor?: CcbNativeEventCreature }</code> | 对应参与者的配置项。 |

### CcbPlatformNpcFatalHook

<!-- ccb-lua-class:CcbPlatformNpcFatalHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12692</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12692)

用于描述平台 NPC fatal 钩子的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_npc_fatal&#x27;</code> | 对应钩子的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>killer?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 击杀者的临时句柄。 |
| <code>cancellable</code> | <code>true</code> | 对应`cancellable`的配置项。 |
| <code>results</code> | <code>table</code> | 结果键值表。 |

### CcbTechniqueApplicationContext

<!-- ccb-lua-class:CcbTechniqueApplicationContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21271</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21271)

用于描述招式应用上下文的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 招式 ID。 |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 攻击者的临时句柄。 |
| <code>target</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标的临时句柄。 |
| <code>repeat_index</code> | <code>integer</code> | repeat 索引的数值。 |
| <code>repeat_count</code> | <code>integer</code> | repeat 数量（数值）。 |
| <code>total_damage?</code> | <code>number</code> | 总数伤害的数值。 |
| <code>weapon_id?</code> | <code>string</code> | 武器 ID。 |

### CcbTechniqueCombatContext

<!-- ccb-lua-class:CcbTechniqueCombatContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21262)

用于描述招式战斗上下文的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 攻击者的临时句柄。 |
| <code>target</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标的临时句柄。 |
| <code>attacker_size</code> | <code>integer</code> | 攻击者大小的数值。 |
| <code>target_size</code> | <code>integer</code> | 目标大小的数值。 |
| <code>attacker_strength</code> | <code>integer</code> | 攻击者强度的数值。 |
| <code>target_grab_strength</code> | <code>integer</code> | 目标 grab 强度的数值。 |
| <code>target_bodytype</code> | <code>string</code> | 目标 bodytype的名称或 ID。 |

### CcbTechniqueConditionPayload

<!-- ccb-lua-class:CcbTechniqueConditionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4366)

触发ccb 招式条件时传入的数据表。

**字段 (22):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 招式 ID。 |
| <code>phase</code> | <code>&#x27;menu&#x27;&#124;&#x27;start&#x27;&#124;&#x27;continue&#x27;&#124;&#x27;target&#x27;</code> | 对应阶段的配置项。 |
| <code>target?</code> | [<code>CcbTechniqueTargetSnapshot</code>](#ccbtechniquetargetsnapshot) | 对应目标的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>weapon_id</code> | <code>string</code> | 武器 ID。 |
| <code>moves</code> | <code>integer</code> | 耗时的数值。 |
| <code>stamina</code> | <code>integer</code> | 耐力的数值。 |
| <code>mounted</code> | <code>boolean</code> | 是否开启骑乘中。 |
| <code>mount_kind</code> | <code>&#x27;none&#x27;&#124;&#x27;animal&#x27;&#124;&#x27;mech&#x27;</code> | 对应坐骑类型的配置项。 |
| <code>activity_active</code> | <code>boolean</code> | 是否开启活动启用。 |
| <code>activity_id</code> | <code>string</code> | 活动 ID。 |
| <code>grabbed</code> | <code>boolean</code> | 是否开启`grabbed`。 |
| <code>auto_moving</code> | <code>boolean</code> | 是否开启自动 moving。 |
| <code>hauling</code> | <code>boolean</code> | 是否开启`hauling`。 |
| <code>in_vehicle</code> | <code>boolean</code> | 是否开启内载具。 |
| <code>controlling_vehicle</code> | <code>boolean</code> | 是否开启controlling 载具。 |
| <code>crouching</code> | <code>boolean</code> | 是否开启`crouching`。 |
| <code>prone</code> | <code>boolean</code> | 是否开启`prone`。 |
| <code>in_shell</code> | <code>boolean</code> | 是否开启内 shell。 |
| <code>phase_movement</code> | <code>boolean</code> | 是否开启阶段移动。 |
| <code>can_attack</code> | <code>boolean</code> | 控制是否能攻击。 |
| <code>can_move</code> | <code>boolean</code> | 控制是否能移动。 |

### CcbTechniqueCooldownPayload

<!-- ccb-lua-class:CcbTechniqueCooldownPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20018)

触发ccb 招式冷却时传入的数据表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 招式 ID。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>weapon_id</code> | <code>string</code> | 武器 ID。 |
| <code>base_cooldown_seconds</code> | <code>number</code> | 基础冷却 seconds的数值。 |

### CcbTechniqueGrapplePayload

<!-- ccb-lua-class:CcbTechniqueGrapplePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4350)

触发ccb 招式擒抱时传入的数据表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 招式 ID。 |
| <code>strength</code> | <code>integer</code> | 强度的数值。 |
| <code>unarmed_skill</code> | <code>number</code> | unarmed 技能的数值。 |
| <code>size_difference</code> | <code>integer</code> | 大小 difference的数值。 |
| <code>target_weight_kg</code> | <code>number</code> | 目标重量 kg的数值。 |
| <code>power</code> | <code>integer</code> | 威力的数值。 |
| <code>base_stamina</code> | <code>integer</code> | 基础耐力的数值。 |

### CcbTechniqueGrapplePlan

<!-- ccb-lua-class:CcbTechniqueGrapplePlan -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4359)

用于描述招式擒抱规划的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | 控制允许。 |
| <code>stamina_cost?</code> | <code>integer</code> | 耐力消耗的数值。 |
| <code>move_cost?</code> | <code>integer</code> | 移动消耗的数值。 |
| <code>duration_turns?</code> | <code>integer</code> | 时长回合数（数值）。 |
| <code>damage?</code> | <code>number</code> | 伤害的数值。 |

### CcbTechniquePositionPayload

<!-- ccb-lua-class:CcbTechniquePositionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4327)

触发ccb 招式坐标时传入的数据表。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 招式 ID。 |
| <code>phase</code> | <code>&#x27;target&#x27;&#124;&#x27;execute&#x27;</code> | 对应阶段的配置项。 |
| <code>strength</code> | <code>integer</code> | 强度的数值。 |
| <code>melee_skill</code> | <code>number</code> | 近战技能的数值。 |
| <code>unarmed_skill</code> | <code>number</code> | unarmed 技能的数值。 |
| <code>armed</code> | <code>boolean</code> | 是否开启已上膛。 |
| <code>weapon_bash</code> | <code>number</code> | 武器钝击的数值。 |
| <code>terrain</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>furniture</code> | <code>string</code> | 家具的名称或 ID。 |
| <code>window</code> | <code>boolean</code> | 是否开启`window`。 |
| <code>door</code> | <code>boolean</code> | 是否开启`door`。 |
| <code>bashable</code> | <code>boolean</code> | 是否开启`bashable`。 |
| <code>passable</code> | <code>boolean</code> | 是否开启`passable`。 |
| <code>bash_strength</code> | <code>integer</code> | 钝击强度的数值。 |
| <code>bash_resistance</code> | <code>integer</code> | 钝击抗性的数值。 |

### CcbTechniquePositionPlan

<!-- ccb-lua-class:CcbTechniquePositionPlan -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4344)

用于描述招式坐标规划的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | 控制允许。 |
| <code>stamina_cost?</code> | <code>integer</code> | 耐力消耗的数值。 |
| <code>move_cost?</code> | <code>integer</code> | 移动消耗的数值。 |
| <code>bash_power?</code> | <code>integer</code> | 钝击威力的数值。 |

### CcbTechniqueTargetSnapshot

<!-- ccb-lua-class:CcbTechniqueTargetSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4389</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4389)

ccb 招式目标的只读状态快照。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>creature</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 生物的临时句柄。 |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | 对应类型的配置项。 |
| <code>hostile</code> | <code>boolean</code> | 是否开启敌对。 |
| <code>alive</code> | <code>boolean</code> | 是否开启`alive`。 |
| <code>downed</code> | <code>boolean</code> | 是否开启`downed`。 |
| <code>flying</code> | <code>boolean</code> | 是否开启`flying`。 |
| <code>bodytype</code> | <code>string</code> | `bodytype`的名称或 ID。 |
| <code>armed</code> | <code>boolean</code> | 是否开启已上膛。 |
| <code>adjacent</code> | <code>boolean</code> | 是否开启相邻。 |
| <code>weight_kg</code> | <code>number</code> | 重量 kg的数值。 |
| <code>size_difference</code> | <code>integer</code> | 大小 difference的数值。 |
| <code>gripped</code> | <code>boolean</code> | 是否开启`gripped`。 |
| <code>own_grip</code> | <code>boolean</code> | 是否开启`own_grip`。 |

### CcbTileExamineContext

<!-- ccb-lua-class:CcbTileExamineContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8928</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8928)

用于描述方格查看上下文的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target_kind</code> | <code>&quot;terrain&quot;&#124;&quot;furniture&quot;</code> | 对应目标类型的配置项。 |
| <code>target_id</code> | <code>string</code> | 目标 ID。 |
| <code>terrain_id</code> | <code>string</code> | 地形 ID。 |
| <code>furniture_id</code> | <code>string</code> | 家具 ID。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | 对应坐标的配置项。 |

### CcbTrapTriggerContext

<!-- ccb-lua-class:CcbTrapTriggerContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4547)

用于描述陷阱触发上下文的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>trap_id</code> | <code>string</code> | 陷阱 ID。 |
| <code>position</code> | <code>{coordinate_space:&#x27;abs_ms&#x27;,x:integer,y:integer,z:integer}</code> | 对应坐标的配置项。 |
| <code>creature?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 生物的临时句柄。 |
| <code>trigger_kind</code> | <code>&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;environment&#x27;</code> | 对应触发类型的配置项。 |

### CharacterModifierPayload

<!-- ccb-lua-class:CharacterModifierPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3831</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3831)

触发角色修正值时传入的数据表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>modifier_id</code> | <code>string</code> | 修正值 ID。 |
| <code>skill_id</code> | <code>string</code> | 技能 ID。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |

### ComputerAccessContext

<!-- ccb-lua-class:ComputerAccessContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6896)

电脑访问上下文相关数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>access_denied</code> | <code>string</code> | 访问 denied的名称或 ID。 |
| <code>alerts</code> | <code>integer</code> | `alerts`的数值。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>mission_id</code> | <code>integer</code> | 任务 ID的数值。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>security</code> | <code>integer</code> | `security`的数值。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ComputerAccessContext.get_value -->
#### `ComputerAccessContext:get_value(key)` {#computeraccesscontext-get_value}

读取值。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:ComputerAccessContext.message -->
#### `ComputerAccessContext:message(text)` {#computeraccesscontext-message}

调用消息。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ComputerAccessContext.remove_value -->
#### `ComputerAccessContext:remove_value(key)` {#computeraccesscontext-remove_value}

移除或清除值。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ComputerAccessContext.set_value -->
#### `ComputerAccessContext:set_value(key, value)` {#computeraccesscontext-set_value}

设置值。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>any</code>）— 要写入的值。
- **返回值**
    - 无返回值（仅执行操作）

### EmissionProfilePayload

<!-- ccb-lua-class:EmissionProfilePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3337)

触发释放物配置档案时传入的数据表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>emission_id</code> | <code>string</code> | 释放物 ID。 |
| <code>position</code> | [<code>CcbPlatformBubbleMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformbubblemapsquarepayload) | 对应坐标的配置项。 |
| <code>fallback</code> | [<code>EmissionProfile</code>](class-index.md#emissionprofile) | 对应默认值的配置项。 |

### EndScreenConditionPayload

<!-- ccb-lua-class:EndScreenConditionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4087</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4087)

触发结束 screen 条件时传入的数据表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>end_screen_id</code> | <code>string</code> | 结束 screen ID。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>alive</code> | <code>boolean</code> | 是否开启`alive`。 |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | 特性键值表。 |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | 状态效果键值表。 |
| <code>items</code> | <code>table&lt;string, boolean&gt;</code> | 当前页返回的结果数组。 |

### ItemUseContext

<!-- ccb-lua-class:ItemUseContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6489)

用于描述使用上下文的物品相关类型。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>player_name?</code> | <code>string</code> | 玩家名称。 |
| <code>item_id</code> | <code>string</code> | 物品 ID。 |
| <code>character?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 物品的临时句柄。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>item_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 物品坐标。 |
| <code>damage_level</code> | <code>integer</code> | 伤害等级的数值。 |
| <code>charges</code> | <code>integer</code> | 充能次数（数值）。 |

**函数与方法 (4):**

<!-- ccb-lua-function:ItemUseContext.expand_text -->
#### `ItemUseContext:expand_text(text)` {#itemusecontext-expand_text}

调用展开文本。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:ItemUseContext.message -->
#### `ItemUseContext:message(text, type)` {#itemusecontext-message}

调用消息。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
    - `type`（<code>CcbPlatformMessageType</code>，可选）— 指定类型。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:ItemUseContext.require_wielded -->
#### `ItemUseContext:require_wielded()` {#itemusecontext-require_wielded}

调用要求手持的。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:ItemUseContext.transform -->
#### `ItemUseContext:transform(target, active)` {#itemusecontext-transform}

调用变形。

- **参数**
    - `target`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标对象或位置。
    - `active`（<code>boolean</code>，可选）— 控制启用。
- **返回值**
    - 无返回值（仅执行操作）

### MissionPhasePayload

<!-- ccb-lua-class:MissionPhasePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6964</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6964)

触发任务阶段时传入的数据表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission</code> | [<code>MissionToken</code>](services-npcs.md#missiontoken) | 对应任务的配置项。 |
| <code>mission_type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 任务类型的游戏 ID。 |
| <code>phase</code> | <code>&#x27;start&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | 对应阶段的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>giver?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `giver`的临时句柄。 |

### MonsterAttackPolicyPayload

<!-- ccb-lua-class:MonsterAttackPolicyPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2460)

触发怪物攻击策略时传入的数据表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>attack_id</code> | <code>string</code> | 攻击 ID。 |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 攻击者的临时句柄。 |
| <code>target</code> | <code>GameHandle&#124;nil</code> | 对应目标的配置项。 |
| <code>attacker_size</code> | <code>integer</code> | 攻击者大小的数值。 |
| <code>target_size?</code> | <code>integer</code> | 目标大小的数值。 |

### MonsterAttackResultPayload

<!-- ccb-lua-class:MonsterAttackResultPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2467)

触发怪物攻击结果时传入的数据表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | 怪物类型 ID。 |
| <code>attack_id</code> | <code>string</code> | 攻击 ID。 |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 攻击者的临时句柄。 |
| <code>target</code> | <code>GameHandle&#124;nil</code> | 对应目标的配置项。 |
| <code>total_damage</code> | <code>integer</code> | 总数伤害的数值。 |

### MutationActivationPayload

<!-- ccb-lua-class:MutationActivationPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7431</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7431)

触发突变激活时传入的数据表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>mutation</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 突变的游戏 ID。 |

### PlatformAvatarDeathPayload

<!-- ccb-lua-class:PlatformAvatarDeathPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12759</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12759)

触发平台主角死亡时传入的数据表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_id</code> | <code>integer</code> | 角色 ID的数值。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>dimension</code> | <code>string</code> | 维度的名称或 ID。 |
| <code>whole_body_effects</code> | <code>table&lt;string, integer&gt;</code> | whole 身体状态效果键值表。 |

### PlatformCharacterRecurringPayload

<!-- ccb-lua-class:PlatformCharacterRecurringPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12742</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12742)

触发平台角色周期性时传入的数据表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>first_schedule</code> | <code>boolean</code> | 是否开启首个预约。 |
| <code>due_turn?</code> | <code>integer</code> | 到期回合的数值。 |
| <code>overdue_turns</code> | <code>integer</code> | 逾期回合数（数值）。 |

### PlatformDamageTypePayload

<!-- ccb-lua-class:PlatformDamageTypePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6291)

触发平台伤害类型时传入的数据表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>damage_type_id</code> | <code>string</code> | 伤害类型 ID。 |
| <code>phase</code> | <code>&#x27;on_hit&#x27;&#124;&#x27;on_damage&#x27;</code> | 对应阶段的配置项。 |
| <code>source</code> | <code>GameHandle&#124;nil</code> | 对应来源的配置项。 |
| <code>target</code> | <code>GameHandle&#124;nil</code> | 对应目标的配置项。 |
| <code>body_part</code> | <code>string</code> | 目标身体部位 ID。 |
| <code>total_damage</code> | <code>number</code> | 总数伤害的数值。 |
| <code>damage_taken</code> | <code>number</code> | 伤害 taken的数值。 |

### PlatformNativeEventParticipant

<!-- ccb-lua-class:PlatformNativeEventParticipant -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12748)

用于描述原生事件参与者的平台辅助结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 对应类型的配置项。 |
| <code>dead</code> | <code>boolean</code> | 是否开启`dead`。 |
| <code>species</code> | <code>string[]</code> | 物种列表。 |

### PlatformNativeEventPayload

<!-- ccb-lua-class:PlatformNativeEventPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12753)

触发平台原生事件时传入的数据表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>data</code> | <code>table&lt;string,any&gt;</code> | 数据键值表。 |
| <code>data_types</code> | <code>table&lt;string,string&gt;</code> | 数据类型键值表。 |
| <code>actors</code> | <code>table&lt;string,any&gt;</code> | 角色键值表。 |
| <code>participants</code> | <code>table&lt;string,PlatformNativeEventParticipant&gt;</code> | 参与者键值表。 |

### ShopkeeperWhitelistPayload

<!-- ccb-lua-class:ShopkeeperWhitelistPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4956</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4956)

触发店主白名单时传入的数据表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | <code>table</code> | 物品键值表。 |
| <code>shopkeeper</code> | <code>table</code> | 店主键值表。 |

### SnippetExaminePayload

<!-- ccb-lua-class:SnippetExaminePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4181)

触发文本片段查看时传入的数据表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>snippet_id</code> | <code>string</code> | 文本片段 ID。 |
| <code>category_id</code> | <code>string</code> | 分类 ID。 |
| <code>item_type_id</code> | <code>string</code> | 物品类型 ID。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |

### WeatherConditionPayload

<!-- ccb-lua-class:WeatherConditionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3976</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3976)

触发天气条件时传入的数据表。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>daylight</code> | <code>boolean</code> | 是否开启`daylight`。 |
| <code>dimension</code> | <code>string</code> | 维度的名称或 ID。 |
| <code>climate_match?</code> | <code>boolean</code> | 是否开启气候匹配。 |
| <code>weather_type_id</code> | <code>string</code> | 天气类型 ID。 |
| <code>temperature_kelvin</code> | <code>number</code> | 温度 kelvin的数值。 |
| <code>temperature_celsius</code> | <code>number</code> | 温度 celsius的数值。 |
| <code>humidity</code> | <code>number</code> | 湿度的数值。 |
| <code>pressure</code> | <code>number</code> | 压力的数值。 |
| <code>windpower</code> | <code>number</code> | 风力的数值。 |
| <code>wind_description</code> | <code>string</code> | 风力说明的名称或 ID。 |
| <code>wind_direction</code> | <code>integer</code> | 风力方向的数值。 |
| <code>turn</code> | <code>integer</code> | 回合的数值。 |
| <code>location</code> | [<code>CcbPlatformAbsoluteMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformabsolutemapsquarepayload) | 对应位置的配置项。 |

### WeatherDebugActionPayload

<!-- ccb-lua-class:WeatherDebugActionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3995</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3995)

触发天气调试动作时传入的数据表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather_type_id</code> | <code>string</code> | 天气类型 ID。 |
| <code>phase</code> | <code>&#x27;enter&#x27;&#124;&#x27;leave&#x27;</code> | 对应阶段的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
