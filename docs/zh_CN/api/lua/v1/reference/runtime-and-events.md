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
translation_source_fingerprint: 4396e02d9aa943d330df65e753130aa52950d252fd685919b368203881f1f265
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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [事件钩子、存档迁移与联机](../../../../mods/native-hooks-and-events.md) · [调试、热重载、补全与测试](../../../../mods/debugging-and-testing.md)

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

## 模块与函数详解

### 事件与回调入口 · `ccb.runtime` {#ccbplatformruntime}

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
  -- 注册命名回调函数（末尾的 1 为版本号，方便后续热更新或存档迁移）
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
  -- 拦截主角致死事件：若角色存档标记拥有免死图腾，则返回 allow = false 阻止死亡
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
  -- 传入 nil 目标，读老存档时自动丢弃旧版遗留的 old_timer_fn 任务而不报错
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
  -- 当存档加载或新建世界就绪时，自动触发上面注册的 welcome 回调
  ccb.runtime.on("world_ready", "welcome")
  ```

### `ccb.services.native_events` {#ccbplatformnativeeventsapi}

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

### `CcbHooksNative` {#ccbhooksnative}

<!-- ccb-lua-class:CcbHooksNative -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22073)

挂载于 `ccb._hooks_native` 的底层 C++ `HookRegistry` 原生桥接表，负责跨 Mod 钩子的注册、冻结槽位解析、跨 Lua 状态参数封送、纯度守卫（Purity Guard）、递归深度追踪以及持久化钩子任务调度。常规 Mod 代码应始终使用高层模块 `require("ccb_hooks")`（如 `hooks.define`、`hooks.call`、`hooks.query`、`hooks.emit`、`hooks.schedule`），切勿绕过封装层直接操作此内部桥接表。

**函数与方法 (22):**

<!-- ccb-lua-function:CcbHooksNative.call_by_id -->
#### `CcbHooksNative.call_by_id(id, p, caller_chain)` {#ccbhooksnative-call_by_id}

在 `hooks_frozen` 冻结完成后，按规范钩子 ID 查找并分发一个 `action` 钩子（若目标为 `query` 钩子则自动转入查询路径，若为 `event` 钩子则抛出异常）。参数表经跨状态封送后依次穿过所有 `wrap` 包装器并抵达最终胜出的 `run` 函数。

- **参数**
    - `id`（<code>string</code>）— 已注册的规范钩子 ID 字符串（形如 `<prefix>:<domain>.<action>`）。
    - `p`（<code>table&lt;string, any&gt;</code>）— 传递给钩子处理链的键值参数表（`table<string, any>`）。
    - `caller_chain`（<code>string[]</code>，可选）— 可选的当前本端 Lua 快速路径调用栈（`string[]` 字符串数组表），用于同步跨状态递归深度与错误追踪链；省略时表示无本端挂起栈帧。
- **返回值**
    - 返回钩子包装链与最终 run 函数经跨状态解封后的全部返回值（可变多返回值）。

<!-- ccb-lua-function:CcbHooksNative.call_slot -->
#### `CcbHooksNative.call_slot(slot_id, p, caller_chain)` {#ccbhooksnative-call_slot}

在 `hooks_frozen` 冻结完成后，直接按 1 起始的整数槽位编号分发 `action` 钩子（若对应 `query` 钩子则自动转入 `query_slot`，对应 `event` 钩子则报错），避免运行期按字符串重复检索槽位。

- **参数**
    - `slot_id`（<code>integer</code>）— 冻结后分配给目标钩子的正整数槽位编号。
    - `p`（<code>table&lt;string, any&gt;</code>）— 传递给钩子处理链的键值参数表（`table<string, any>`）。
    - `caller_chain`（<code>string[]</code>，可选）— 可选的当前本端 Lua 快速路径调用栈（`string[]` 字符串数组表）；省略时表示无本端挂起栈帧。
- **返回值**
    - 返回钩子处理链经跨状态解封后的全部返回值（可变多返回值）。

<!-- ccb-lua-function:CcbHooksNative.emit_by_id -->
#### `CcbHooksNative.emit_by_id(id, p, caller_chain)` {#ccbhooksnative-emit_by_id}

在 `hooks_frozen` 冻结完成后，按规范钩子 ID 广播一个 `event` 事件钩子，按解析后的顺序依次运行所有已注册的事件监听器（若目标不是 `event` 钩子则抛出参数异常）。

- **参数**
    - `id`（<code>string</code>）— 已注册的 `event` 类型规范钩子 ID 字符串。
    - `p`（<code>table&lt;string, any&gt;</code>）— 广播给各事件监听器的事件参数表（`table<string, any>`）。
    - `caller_chain`（<code>string[]</code>，可选）— 可选的当前本端 Lua 快速路径调用栈（`string[]` 字符串数组表），用于递归深度上限检查；省略时视为空链。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbHooksNative.emit_slot -->
#### `CcbHooksNative.emit_slot(slot_id, p, caller_chain)` {#ccbhooksnative-emit_slot}

在 `hooks_frozen` 冻结完成后，直接按整数槽位编号广播 `event` 事件钩子并依次通知全部活跃订阅者；对非 `event` 槽位触发会抛出异常。

- **参数**
    - `slot_id`（<code>integer</code>）— 冻结后分配给目标 `event` 钩子的正整数槽位编号。
    - `p`（<code>table&lt;string, any&gt;</code>）— 广播给各事件监听器的事件参数表（`table<string, any>`）。
    - `caller_chain`（<code>string[]</code>，可选）— 可选的当前本端 Lua 快速路径调用栈（`string[]` 字符串数组表）；省略时视为空链。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbHooksNative.eval_when_by_id -->
#### `CcbHooksNative.eval_when_by_id(id, p, caller_chain)` {#ccbhooksnative-eval_when_by_id}

在只读纯度守卫（Purity Guard）下按规范钩子 ID 单独求值 `action` 或 `query` 钩子的 `when` 前置谓词；若该钩子未定义 `when` 谓词则直接返回 `true`，对 `event` 钩子求值会抛出异常。

- **参数**
    - `id`（<code>string</code>）— 已注册的 `action` 或 `query` 规范钩子 ID 字符串。
    - `p`（<code>table&lt;string, any&gt;</code>）— 传递给 `when` 谓词函数的参数表（`table<string, any>`）。
    - `caller_chain`（<code>string[]</code>，可选）— 可选的当前本端 Lua 快速路径调用栈（`string[]` 字符串数组表）；省略时视为空链。
- **返回值**
    - 返回布尔值：谓词返回 Lua 真值（或该钩子未定义 when 谓词）时返回 true，否则返回 false。

<!-- ccb-lua-function:CcbHooksNative.eval_when_slot -->
#### `CcbHooksNative.eval_when_slot(slot_id, p, caller_chain)` {#ccbhooksnative-eval_when_slot}

在只读纯度守卫保护下直接按整数槽位编号单独求值 `action` 或 `query` 钩子胜出的 `when` 前置谓词；未定义 `when` 时返回 `true`，对 `event` 槽位求值会报错。

- **参数**
    - `slot_id`（<code>integer</code>）— 冻结后分配给目标 `action` 或 `query` 钩子的正整数槽位编号。
    - `p`（<code>table&lt;string, any&gt;</code>）— 传递给 `when` 谓词函数的参数表（`table<string, any>`）。
    - `caller_chain`（<code>string[]</code>，可选）— 可选的当前本端 Lua 快速路径调用栈（`string[]` 字符串数组表）；省略时视为空链。
- **返回值**
    - 返回布尔值：谓词返回 Lua 真值（或该钩子未定义 when 谓词）时返回 true，否则返回 false。

<!-- ccb-lua-function:CcbHooksNative.is_dev_mode -->
#### `CcbHooksNative.is_dev_mode()` {#ccbhooksnative-is_dev_mode}

查询引擎当前是否开启钩子开发期严格检查模式（在测试模式、调试模式、非 `NDEBUG` 构建或环境变量 `CCB_HOOK_DEV_CHECKS` 非零时开启）。`ccb_hooks` 据此决定是否在冻结时编译参数 schema 校验器并在本端快速查询中强制启用纯度守卫。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值：已启用钩子开发期检查时为 true，否则为 false。

<!-- ccb-lua-function:CcbHooksNative.is_frozen -->
#### `CcbHooksNative.is_frozen()` {#ccbhooksnative-is_frozen}

查询当前会话的 `HookRegistry` 是否已完成冲突消解并进入 `hooks_frozen` 冻结状态。冻结前无法分发钩子，冻结后无法再注册或改写任何钩子。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值：钩子注册表已冻结时为 true，仍处于注册阶段时为 false。

<!-- ccb-lua-function:CcbHooksNative.max_depth -->
#### `CcbHooksNative.max_depth()` {#ccbhooksnative-max_depth}

读取原生 `HookRegistry` 允许的最大钩子嵌套递归深度上限（当前引擎常量为 `64`），供 Lua 层快速分发栈对齐溢出阈值。

- **参数**
    - 无需传参
- **返回值**
    - 返回正整数，表示允许的最大钩子嵌套递归深度（64）。

<!-- ccb-lua-function:CcbHooksNative.normalize_prefix -->
#### `CcbHooksNative.normalize_prefix(mod_id)` {#ccbhooksnative-normalize_prefix}

将 Mod ID 转换为该 Mod 定义钩子时必须使用的规范命名空间前缀（转小写并对特定内置/官方移植 Mod 应用固定短前缀映射，如 `"ccb"` 转为 `"dda"`、`"mindovermatter"` 转为 `"mom"`、`"xedra_evolved"` 转为 `"xedra"`、`"desertpack"` 转为 `"desert_region"`、`"perk_melee_system"` 转为 `"perk_melee"`）。

- **参数**
    - `mod_id`（<code>string</code>）— 待规范化的 Mod ID 字符串。
- **返回值**
    - 返回规范化后的小写钩子前缀字符串（即钩子 ID 冒号前的 `<prefix>`）。

<!-- ccb-lua-function:CcbHooksNative.query_by_id -->
#### `CcbHooksNative.query_by_id(id, p, caller_chain)` {#ccbhooksnative-query_by_id}

在只读纯度守卫保护下按规范钩子 ID 进行无副作用查询：目标为 `query` 钩子时先求值 `when`（若返回假值或无返回值则直接短路返回该假值或 `nil`），通过后再运行包装链与 `run`；目标为 `action` 钩子时仅求值并返回其 `when` 谓词结果。不可对 `event` 钩子使用。

- **参数**
    - `id`（<code>string</code>）— 已注册的 `query` 或 `action` 规范钩子 ID 字符串。
    - `p`（<code>table&lt;string, any&gt;</code>）— 传递给查询钩子的参数表（`table<string, any>`）。
    - `caller_chain`（<code>string[]</code>，可选）— 可选的当前本端 Lua 快速路径调用栈（`string[]` 字符串数组表）；省略时视为空链。
- **返回值**
    - 返回查询结果（可变多返回值）：query 钩子返回解封后的结果（或被 when 短路时的假值/nil），action 钩子返回 when 判定的布尔值。

<!-- ccb-lua-function:CcbHooksNative.query_slot -->
#### `CcbHooksNative.query_slot(slot_id, p, caller_chain)` {#ccbhooksnative-query_slot}

在只读纯度守卫保护下直接按整数槽位编号进行无副作用查询（`query` 钩子先验 `when` 再跑 `run` 链，`action` 钩子仅求值 `when` 谓词，`event` 钩子抛出异常）。

- **参数**
    - `slot_id`（<code>integer</code>）— 冻结后分配给目标 `query` 或 `action` 钩子的正整数槽位编号。
    - `p`（<code>table&lt;string, any&gt;</code>）— 传递给查询钩子的参数表（`table<string, any>`）。
    - `caller_chain`（<code>string[]</code>，可选）— 可选的当前本端 Lua 快速路径调用栈（`string[]` 字符串数组表）；省略时视为空链。
- **返回值**
    - 返回查询结果（可变多返回值）：query 钩子返回解封后的结果（或被 when 短路时的假值/nil），action 钩子返回布尔值。

<!-- ccb-lua-function:CcbHooksNative.register_character_recurring -->
#### `CcbHooksNative.register_character_recurring(opts)` {#ccbhooksnative-register_character_recurring}

向当前 Mod 运行时注册一条角色级周期性触发钩子规则（底层支撑 `hooks.every({ scope = "character", ... })`）。单个 Mod 可注册的角色周期处理器数量受引擎上限保护，且到期回合存储变量键不可冲突。

- **参数**
    - `opts`（[<code>CcbNativeHookCharacterRecurringSpec</code>](#ccbnativehookcharacterrecurringspec)）— `CcbNativeHookCharacterRecurringSpec` 配置表：必填合法规范钩子 ID `hook_id` 与触发间隔 `interval`（正整数回合数，或动态计算回合间隔的函数）；可选填 `deact_key`（停用标记变量键）、`legacy_due_key`（自定义到期时间变量键，省略时按 `hook_id` 哈希生成）和 `avatar_only`（是否仅对玩家主角运行，省略时默认为 `true`）。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbHooksNative.register_define -->
#### `CcbHooksNative.register_define(spec)` {#ccbhooksnative-register_define}

在 `hooks_frozen` 冻结前向原生 `HookRegistry` 注册新钩子定义。`spec.id` 必须满足 `<prefix>:<domain>.<action>` 小写标识符格式且前缀须与当前 Mod 经 `normalize_prefix` 所得前缀一致；同一 Mod 内不可重复定义同一 ID。

- **参数**
    - `spec`（[<code>CcbNativeHookDefineSpec</code>](#ccbnativehookdefinespec)）— `CcbNativeHookDefineSpec` 定义表：必填规范钩子 `id`、类型 `kind`（`'action'`、`'query'` 或 `'event'`）以及参数 schema 表 `params`（无参数时传 `{}`）；`action` 与 `query` 须提供 `run` 函数且可选提供 `when` 谓词，`event` 不得声明 `when`。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbHooksNative.register_on -->
#### `CcbHooksNative.register_on(id, fn)` {#ccbhooksnative-register_on}

在 `hooks_frozen` 冻结前为指定的 `event` 事件钩子注册监听器函数；事件触发时所有订阅监听器按冻结解析顺序依次运行。

- **参数**
    - `id`（<code>string</code>）— 目标事件钩子的规范 ID 字符串。
    - `fn`（<code>fun(p: table&lt;string, any&gt;)</code>）— 接收事件载荷表 `p` 的监听回调函数 `fun(p: table<string, any>)`。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbHooksNative.register_override -->
#### `CcbHooksNative.register_override(id, spec)` {#ccbhooksnative-register_override}

在 `hooks_frozen` 冻结前注册对目标 `action` 或 `query` 钩子的覆盖实现（可单独覆盖 `when`、单独覆盖 `run` 或同时覆盖两者）；冻结阶段将按 Mod 依赖关系与加载顺序裁决最终生效的实现。

- **参数**
    - `id`（<code>string</code>）— 待覆盖的目标规范钩子 ID 字符串。
    - `spec`（[<code>CcbNativeHookOverrideSpec</code>](#ccbnativehookoverridespec)）— `CcbNativeHookOverrideSpec` 覆盖表，必须提供 `when` 函数、`run` 函数或两者皆有。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbHooksNative.register_wrap -->
#### `CcbHooksNative.register_wrap(id, fn)` {#ccbhooksnative-register_wrap}

在 `hooks_frozen` 冻结前为目标钩子注册一层洋葱模型包装器函数。注意传递给包装器的 `next_fn` 仅在当前栈帧存活期内有效，离开该帧后继续触发 `next_fn` 会因栈帧过期而报错。

- **参数**
    - `id`（<code>string</code>）— 待包装的目标规范钩子 ID 字符串。
    - `fn`（<code>fun(next_fn: fun(p: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...</code>）— 包装器函数 `fun(next_fn, p)`：第一个参数 `next_fn` 用于推进下一层包装器或最终 `run` 实现（可传新参数表替换，或不传参沿用当前 `p`），第二个参数为当前参数表 `p`。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbHooksNative.schedule_hook_task -->
#### `CcbHooksNative.schedule_hook_task(turns, hook_id, args, opts)` {#ccbhooksnative-schedule_hook_task}

向生命周期任务系统注册一个随存档持久化的定时或周期钩子任务（底层支撑 `hooks.schedule`），在指定游戏回合后自动还原关联实体句柄并触发目标钩子。

- **参数**
    - `turns`（<code>integer</code>）— 首次触发前延迟等待的整数游戏回合数。
    - `hook_id`（<code>string</code>）— 到期触发的合法规范钩子 ID 字符串（若注册表已冻结则该钩子必须已存在）。
    - `args`（<code>table&lt;string, any&gt;</code>，可选）— 可选的传递给目标钩子的可序列化参数表（`table<string, any>`）；省略或为 `nil` 时默认为空表 `{}`。
    - `opts`（[<code>CcbNativeHookScheduleOpts</code>](#ccbnativehookscheduleopts)，可选）— 可选的 `CcbNativeHookScheduleOpts` 表：支持 `scope`（`'world'` 或 `'character'`，省略时有 `actor` 默认 `'character'`、否则默认 `'world'`）、`actor`（绑定角色 `GameHandle`）、`participants`（额外参与者句柄表 `table<string, GameHandle>`）和 `interval_turns`（周期重复回合数，默认 `0` 表示单次任务）。
- **返回值**
    - 返回新注册持久化钩子任务的整数任务 ID。

<!-- ccb-lua-function:CcbHooksNative.set_entry_depth_sink -->
#### `CcbHooksNative.set_entry_depth_sink(sink)` {#ccbhooksnative-set_entry_depth_sink}

为当前 Mod 运行时设置跨状态入口深度同步回调：原生引擎每次进入该 Mod 运行钩子函数、谓词、包装器或监听器时都会触发该回调通报当前全局栈深度与追踪链，退出时自动回退至上一层深度。

- **参数**
    - `sink`（<code>fun(depth: integer, chain?: string[])</code>）— 接收 `(depth: integer, chain?: string[])` 的同步通知函数；当该 Mod 的所有原生入口帧全部退出时会收到 `(0, nil)`。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbHooksNative.slot_of -->
#### `CcbHooksNative.slot_of(id)` {#ccbhooksnative-slot_of}

查询指定规范钩子 ID 在冻结解析后对应的 1 起始整数槽位编号；若尚未冻结或钩子未注册则返回 `nil`。

- **参数**
    - `id`（<code>string</code>）— 要查询槽位编号的规范钩子 ID 字符串。
- **返回值**
    - 若目标钩子已解析存在则返回其正整数槽位编号，否则返回 nil。

<!-- ccb-lua-function:CcbHooksNative.throw_depth_error -->
#### `CcbHooksNative.throw_depth_error(chain, overflow_hook)` {#ccbhooksnative-throw_depth_error}

由 Lua 层快速分发路径在检测到嵌套深度达到上限时触发，将原生栈帧与传入的本端栈帧合并格式化为 `a -> b -> c` 追踪链，并立即抛出钩子递归深度超限异常。

- **参数**
    - `chain`（<code>string[]|string</code>）— 当前 Mod 本端快速路径累积的钩子 ID 字符串数组表（`string[]`；底层 C++ 仅接受数组表或 `nil`，传入单个裸字符串会报类型错误）。
    - `overflow_hook`（<code>string</code>，可选）— 可选的即将导致溢出的最后一个目标钩子 ID 字符串；提供时会拼接在报错追踪链最末尾。
- **返回值**
    - 不返回；始终直接抛出钩子递归深度超限的运行时错误。

<!-- ccb-lua-function:CcbHooksNative.with_purity -->
#### `CcbHooksNative.with_purity(fn)` {#ccbhooksnative-with_purity}

在原生纯度守卫（Purity Guard）作用域内同步运行无参函数 `fn` 并透传其全部返回值。守卫生效期间，任何世界领域写入操作与 `services.random` 玩法随机数抽取都会被立即拦截报错，退出作用域时自动解除守卫。

- **参数**
    - `fn`（<code>fun(): ...</code>）— 需要在只读无副作用约束下运行的无参 Lua 函数 `fun(): ...`。
- **返回值**
    - 原样返回函数 fn 运行产生的全部返回值（可变多返回值）。

### `ComputerAccessContext` {#computeraccesscontext}

<!-- ccb-lua-class:ComputerAccessContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6896)

角色访问终端计算机（Computer）时传递给平台访问控制回调的借用型上下文对象；该对象不可复制，回调返回或报错后立即失效，保存其引用不会延长生命周期。Mod 作者可在回调中读写该终端的名称、拒绝访问文本、安防等级、警报计数、关联任务 ID 及终端本地持久化键值存储（上限 256 项），并通过回调返回的布尔值决定是否允许访问。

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

从当前终端计算机实例的持久化键值存储中读取指定键的数据，并返回与底层存储解耦的独立快照。顶层缺失或为空时返回 `nil`，嵌套表或数组中的显式空槽位会还原为 `ccb.services.types.null`。

- **参数**
    - `key`（<code>string</code>）— 长度在 `1..128` 字节之间且仅包含可打印 ASCII 字符（`0x20..0x7E`）的终端存储键名字符串。
- **返回值**
    - 返回该键所存数据的独立 Lua 快照（布尔、数字、字符串或表）；键不存在或顶层为空时返回 nil。

<!-- ccb-lua-function:ComputerAccessContext.message -->
#### `ComputerAccessContext:message(text)` {#computeraccesscontext-message}

通过当前正在访问该终端的角色（`character`）的 `add_msg_if_player` 路径向玩家消息日志输出一条提示文本；若操作者为 NPC 则静默忽略。

- **参数**
    - `text`（<code>string</code>）— 要输出到消息日志的提示文本字符串。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:ComputerAccessContext.remove_value -->
#### `ComputerAccessContext:remove_value(key)` {#computeraccesscontext-remove_value}

从当前终端计算机实例的持久化键值存储中删除指定键及其对应数据。

- **参数**
    - `key`（<code>string</code>）— 长度在 `1..128` 字节之间的可打印 ASCII 终端存储键名字符串。
- **返回值**
    - 返回布尔值：删除前该键存在时返回 true，原本不存在时返回 false。

<!-- ccb-lua-function:ComputerAccessContext.set_value -->
#### `ComputerAccessContext:set_value(key, value)` {#computeraccesscontext-set_value}

向当前终端计算机实例的持久化键值存储写入或删除一个条目；单台终端最多可保存 256 个不同键名，新增键超出上限时会抛出运行时错误。

- **参数**
    - `key`（<code>string</code>）— 长度在 `1..128` 字节之间的可打印 ASCII 终端存储键名字符串。
    - `value`（<code>any</code>）— 要存入的序列化数据（布尔、数字、字符串或嵌套表）；传入 `nil` 会删除该键，传入 `ccb.services.types.null` 则显式写入空占位值（包括数组内部元素）。
- **返回值**
    - 无返回值。

### `ItemUseContext` {#itemusecontext}

<!-- ccb-lua-class:ItemUseContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6489)

物品使用回调（如 `ItemDefinition:on_use`）同步执行期间借用的上下文对象；回调一旦返回或抛出错误，该对象及其所有属性立即失效。它携带实际执行使用动作的 `Character`（若由无角色的原生环境触发且具备地图上下文，则 `character` 与 `player_name` 为 `nil`，不会拿玩家主角顶替；若连地图上下文也不存在，动作会在进入 Lua 前安全中止）以及被使用的精确物品实例句柄与坐标。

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

结合当前实际使用物品的 `Character`（若存在）、被使用的精确物品实例及其物品类型 `id` 上下文，展开文本中的原生 `<snippet>` 片段标签与对话替换标记。

- **参数**
    - `text`（<code>string</code>）— 待展开的包含原生片段或对话标签的原始文本字符串。
- **返回值**
    - 返回完成标签与文本片段展开后的结果字符串。

<!-- ccb-lua-function:ItemUseContext.message -->
#### `ItemUseContext:message(text, type)` {#itemusecontext-message}

通过实际使用者角色的 `add_msg_if_player` 通道向玩家输出带严重度配色的消息；若当前动作在无原生 `Character` 的环境路径下触发（`character == nil`），会在解析 `type` 前直接无操作返回。

- **参数**
    - `text`（<code>string</code>）— 面向玩家输出的消息文本字符串。
    - `type`（<code>CcbPlatformMessageType</code>，可选）— 可选的消息严重度类型（`CcbPlatformMessageType`，可选 `'neutral'`、`'good'`、`'bad'`、`'mixed'`、`'warning'`、`'info'`、`'debug'`、`'headshot'`、`'critical'` 或 `'grazing'`）；省略时默认为 `'neutral'`。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:ItemUseContext.require_wielded -->
#### `ItemUseContext:require_wielded()` {#itemusecontext-require_wielded}

检查当前动作角色是否正将该被使用的精确物品实例握持在手中；若存在使用者但尚未持握该物品，会自动向玩家输出原生的“需要先持握该物品才能激活”提示并返回 `false`。若无使用者角色（`character == nil`），直接返回 `false`。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值：存在使用者角色且正持握该精确物品实例时为 true，否则为 false。

<!-- ccb-lua-function:ItemUseContext.transform -->
#### `ItemUseContext:transform(target, active)` {#itemusecontext-transform}

将当前被使用的精确物品实例连同其所在容器或携带关系原地变形为指定的新物品类型，并立即废止该物品实例此前派发的所有旧 `GameHandle`（使其身份世代失效）。

- **参数**
    - `target`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标物品类型的 `GameId`（必须为 `kind == "item"` 且已在内容注册表中存在的有效 `GameId<item>`）。
    - `active`（<code>boolean</code>，可选）— 可选布尔值，指定变形后的物品是否开启逐回合激活状态；省略时默认为 `false`，但带有原生温度追踪特性的物品变形后始终保持激活。
- **返回值**
    - 无返回值。

## 参数与返回值结构表 (65)

#### `ActivityPolicyPayload` {#activitypolicypayload}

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

#### `ActivityPolicyResult` {#activitypolicyresult}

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

#### `AddictionTickPolicyPayload` {#addictiontickpolicypayload}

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

#### `AmmoImpactPolicyPayload` {#ammoimpactpolicypayload}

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

#### `BehaviorPolicyPayload` {#behaviorpolicypayload}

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

#### `CcbEnchantmentCalorieQuery` {#ccbenchantmentcaloriequery}

<!-- ccb-lua-class:CcbEnchantmentCalorieQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7209)

用于描述附魔 calorie 查询的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>day?</code> | <code>integer</code> | 白天的数值。 |
| <code>kind?</code> | <code>&quot;total&quot;&#124;&quot;spent&quot;&#124;&quot;gained&quot;&#124;&quot;ingested&quot;</code> | 对应类型的配置项。 |

#### `CcbEnchantmentCharacterContext` {#ccbenchantmentcharactercontext}

<!-- ccb-lua-class:CcbEnchantmentCharacterContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7332)

用于描述附魔角色上下文的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_inputs?</code> | [<code>CcbEnchantmentCharacterSnapshot</code>](#ccbenchantmentcharactersnapshot) | 对应角色 inputs的配置项。 |
| <code>speaker?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 说话方的临时句柄。 |

#### `CcbEnchantmentCharacterCountQuery` {#ccbenchantmentcharactercountquery}

<!-- ccb-lua-class:CcbEnchantmentCharacterCountQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7204)

用于描述附魔角色数量查询的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>attitude?</code> | <code>&quot;any&quot;&#124;&quot;allies&quot;&#124;&quot;not_allies&quot;&#124;&quot;hostile&quot;</code> | 对应态度的配置项。 |
| <code>allow_hallucinations?</code> | <code>boolean</code> | 控制允许幻觉。 |

#### `CcbEnchantmentCharacterInputs` {#ccbenchantmentcharacterinputs}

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

#### `CcbEnchantmentCharacterSnapshot` {#ccbenchantmentcharactersnapshot}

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

#### `CcbEnchantmentEnvironmentInputs` {#ccbenchantmentenvironmentinputs}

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

#### `CcbEnchantmentEnvironmentSnapshot` {#ccbenchantmentenvironmentsnapshot}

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

#### `CcbEnchantmentMonsterCountQuery` {#ccbenchantmentmonstercountquery}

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

#### `CcbEnchantmentNumericInputs` {#ccbenchantmentnumericinputs}

<!-- ccb-lua-class:CcbEnchantmentNumericInputs -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:6916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6916) · **继承:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

用于描述附魔 numeric inputs的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 对应属性的配置项。 |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | 技能键值表。 |
| <code>spell_levels?</code> | <code>table&lt;string, integer&gt;</code> | 法术等级键值表。 |

#### `CcbEnchantmentPhysiologySnapshot` {#ccbenchantmentphysiologysnapshot}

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

#### `CcbEnchantmentValueModifierOptions` {#ccbenchantmentvaluemodifieroptions}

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

#### `CcbEnchantmentVisionContext` {#ccbenchantmentvisioncontext}

<!-- ccb-lua-class:CcbEnchantmentVisionContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7389</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7389) · **继承:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

用于描述附魔视野上下文的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target_inputs?</code> | [<code>CcbEnchantmentVisionTargetSnapshot</code>](#ccbenchantmentvisiontargetsnapshot) | 对应目标 inputs的配置项。 |
| <code>interlocutor?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 对话 NPC的临时句柄。 |

#### `CcbEnchantmentVisionDescription` {#ccbenchantmentvisiondescription}

<!-- ccb-lua-class:CcbEnchantmentVisionDescription -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7345</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7345)

用于描述附魔视野说明的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string&#124;LocalizedText</code> | 文本（支持多语言翻译）。 |
| <code>target_inputs?</code> | [<code>CcbEnchantmentVisionTargetInputs</code>](#ccbenchantmentvisiontargetinputs) | 对应目标 inputs的配置项。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

#### `CcbEnchantmentVisionOptions` {#ccbenchantmentvisionoptions}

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

#### `CcbEnchantmentVisionTargetInputs` {#ccbenchantmentvisiontargetinputs}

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

#### `CcbEnchantmentVisionTargetSnapshot` {#ccbenchantmentvisiontargetsnapshot}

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

#### `CcbMartialArtPhaseContext` {#ccbmartialartphasecontext}

<!-- ccb-lua-class:CcbMartialArtPhaseContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4504</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4504)

用于描述武术艺术阶段上下文的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>martial_art_id</code> | <code>string</code> | 武术艺术 ID。 |
| <code>phase</code> | <code>CcbMartialArtPhase</code> | 对应阶段的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |

#### `CcbMonsterDefinitionDeathPayload` {#ccbmonsterdefinitiondeathpayload}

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

#### `CcbMonsterUpgradedHookPayload` {#ccbmonsterupgradedhookpayload}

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

#### `CcbMountedChargeDamagePayload` {#ccbmountedchargedamagepayload}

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

#### `CcbNativeEventCreature` {#ccbnativeeventcreature}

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

#### `CcbNativeHookCharacterRecurringSpec` {#ccbnativehookcharacterrecurringspec}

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

#### `CcbNativeHookDefineSpec` {#ccbnativehookdefinespec}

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

#### `CcbNativeHookFrozenEntry` {#ccbnativehookfrozenentry}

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

#### `CcbNativeHookFrozenSnapshot` {#ccbnativehookfrozensnapshot}

<!-- ccb-lua-class:CcbNativeHookFrozenSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22069)

ccb 原生钩子 frozen的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>caller_mod_id</code> | <code>string</code> | 调用方 Mod ID。 |
| <code>hooks</code> | <code>table&lt;string, CcbNativeHookFrozenEntry&gt;</code> | 钩子键值表。 |

#### `CcbNativeHookOptions` {#ccbnativehookoptions}

<!-- ccb-lua-class:CcbNativeHookOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12785)

配置ccb 原生钩子时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>priority?</code> | <code>integer</code> | 优先级的数值。 |

#### `CcbNativeHookOverrideSpec` {#ccbnativehookoverridespec}

<!-- ccb-lua-class:CcbNativeHookOverrideSpec -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:22037</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22037)

用于描述原生钩子覆盖 spec的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 条件回调函数。 |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 运行回调函数。 |

#### `CcbNativeHookScheduleOpts` {#ccbnativehookscheduleopts}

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

#### `CcbNpcDeathContext` {#ccbnpcdeathcontext}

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

#### `CcbNpcShopConditionContext` {#ccbnpcshopconditioncontext}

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

#### `CcbPlatformAvatarFatalHook` {#ccbplatformavatarfatalhook}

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

#### `CcbPlatformNativeEvent` {#ccbplatformnativeevent}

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

#### `CcbPlatformNpcFatalHook` {#ccbplatformnpcfatalhook}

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

#### `CcbTechniqueApplicationContext` {#ccbtechniqueapplicationcontext}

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

#### `CcbTechniqueCombatContext` {#ccbtechniquecombatcontext}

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

#### `CcbTechniqueConditionPayload` {#ccbtechniqueconditionpayload}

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

#### `CcbTechniqueCooldownPayload` {#ccbtechniquecooldownpayload}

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

#### `CcbTechniqueGrapplePayload` {#ccbtechniquegrapplepayload}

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

#### `CcbTechniqueGrapplePlan` {#ccbtechniquegrappleplan}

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

#### `CcbTechniquePositionPayload` {#ccbtechniquepositionpayload}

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

#### `CcbTechniquePositionPlan` {#ccbtechniquepositionplan}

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

#### `CcbTechniqueTargetSnapshot` {#ccbtechniquetargetsnapshot}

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

#### `CcbTileExamineContext` {#ccbtileexaminecontext}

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

#### `CcbTrapTriggerContext` {#ccbtraptriggercontext}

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

#### `CharacterModifierPayload` {#charactermodifierpayload}

<!-- ccb-lua-class:CharacterModifierPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3831</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3831)

触发角色修正值时传入的数据表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>modifier_id</code> | <code>string</code> | 修正值 ID。 |
| <code>skill_id</code> | <code>string</code> | 技能 ID。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |

#### `EmissionProfilePayload` {#emissionprofilepayload}

<!-- ccb-lua-class:EmissionProfilePayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3337)

触发释放物配置档案时传入的数据表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>emission_id</code> | <code>string</code> | 释放物 ID。 |
| <code>position</code> | [<code>CcbPlatformBubbleMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformbubblemapsquarepayload) | 对应坐标的配置项。 |
| <code>fallback</code> | [<code>EmissionProfile</code>](class-index.md#emissionprofile) | 对应默认值的配置项。 |

#### `EndScreenConditionPayload` {#endscreenconditionpayload}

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

#### `MissionPhasePayload` {#missionphasepayload}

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

#### `MonsterAttackPolicyPayload` {#monsterattackpolicypayload}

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

#### `MonsterAttackResultPayload` {#monsterattackresultpayload}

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

#### `MutationActivationPayload` {#mutationactivationpayload}

<!-- ccb-lua-class:MutationActivationPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7431</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7431)

触发突变激活时传入的数据表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>mutation</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 突变的游戏 ID。 |

#### `PlatformAvatarDeathPayload` {#platformavatardeathpayload}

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

#### `PlatformCharacterRecurringPayload` {#platformcharacterrecurringpayload}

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

#### `PlatformDamageTypePayload` {#platformdamagetypepayload}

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

#### `PlatformNativeEventParticipant` {#platformnativeeventparticipant}

<!-- ccb-lua-class:PlatformNativeEventParticipant -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12748)

用于描述原生事件参与者的平台辅助结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 对应类型的配置项。 |
| <code>dead</code> | <code>boolean</code> | 是否开启`dead`。 |
| <code>species</code> | <code>string[]</code> | 物种列表。 |

#### `PlatformNativeEventPayload` {#platformnativeeventpayload}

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

#### `ShopkeeperWhitelistPayload` {#shopkeeperwhitelistpayload}

<!-- ccb-lua-class:ShopkeeperWhitelistPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:4956</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4956)

触发店主白名单时传入的数据表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | <code>table</code> | 物品键值表。 |
| <code>shopkeeper</code> | <code>table</code> | 店主键值表。 |

#### `SnippetExaminePayload` {#snippetexaminepayload}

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

#### `WeatherConditionPayload` {#weatherconditionpayload}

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

#### `WeatherDebugActionPayload` {#weatherdebugactionpayload}

<!-- ccb-lua-class:WeatherDebugActionPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:3995</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3995)

触发天气调试动作时传入的数据表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather_type_id</code> | <code>string</code> | 天气类型 ID。 |
| <code>phase</code> | <code>&#x27;enter&#x27;&#124;&#x27;leave&#x27;</code> | 对应阶段的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
