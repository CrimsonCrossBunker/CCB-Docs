---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.hooks-reference
title: 原生 Hooks 与事件字典 (ccb_hooks)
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
- data/lua/types/ccb_hooks.d.lua
- data/lua/ccb_hooks.lua
- src/scripting/lua_platform/hook_registry.cpp
- src/scripting/lua_platform/hook_registry.h
- src/scripting/lua_platform/rt_hooks/hook_specs.cpp
- data/lua/std/table.lua
- data/lua/std/math.lua
- data/lua/std/variables.lua
- data/lua/std/task_migrations.lua
source_symbols:
- CcbHooksSdk
- CcbHookDefineOptions
source_queries:
- max_hook_depth
source_fingerprint: 8eaa3ea21e44c7195ac91a61885912ef3c34fdc7737599b8e82122cb28336711
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 65cefe25f66120c9326520d410e99b3f229d1fcc7515031f21e0eafd8f9bc65f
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/hooks-reference/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/hooks-reference/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/hooks-reference/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/hooks-reference/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: src/scripting/lua_platform/hook_registry.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/hook_registry.cpp
- path: src/scripting/lua_platform/hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/hook_registry.h
- path: src/scripting/lua_platform/rt_hooks/hook_specs.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/rt_hooks/hook_specs.cpp
- path: data/lua/std/table.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/table.lua
- path: data/lua/std/math.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/math.lua
- path: data/lua/std/variables.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/variables.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.hooks-reference%29%3A+&body=Document+ID%3A+api.lua.v1.hooks-reference%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 原生 Hooks 与事件字典 (ccb_hooks)

查所有可监听的游戏事件名（`ccb.runtime.hook`）、跨 Mod 扩展钩子 (`require("ccb_hooks")`) 以及内置 `std.*` 工具函数，都在这一页。

[Mod API 字典首页](index.md) · [快速速查表](cheatsheet.md) · [按 A–Z 查全部](reference/class-index.md) · 配套教程: [原生 Hook 与事件驱动](../../../mods/native-hooks-and-events.md) · [调试与自动化测试](../../../mods/debugging-and-testing.md)

<!-- ccb-hooks-summary: classes=7 functions=10 engine_hooks=62 -->
<a id="hook-sdk-overview"></a>

## 这里能做什么

用 `require("ccb_hooks")` 可以定义你自己的游戏事件钩子，让其他 Mod 覆盖或包一层逻辑，也可以等所有 Mod 加载完毕后安全地按顺序调用。最大嵌套深度为 `MAX_HOOK_DEPTH = 64`。

> 进阶规则和魔法公式写法见 [游戏事件钩子进阶说明](reference/native-hooks.md)；手把手教程见 [游戏事件与钩子教程](../../../mods/native-hooks-and-events.md)。

<a id="official-prefix-map"></a>

## 官方 Mod 的钩子前缀表

钩子 ID 的格式是 `前缀:分组.名称`（例如 `my_mod:sample.greet`）；不在下表里的 Mod 默认直接用小写后的 Mod ID 当作前缀。

| 小写 Mod ID | 钩子前缀 |
| --- | --- |
| <code>ccb</code> | <code>dda</code> |
| <code>mindovermatter</code> | <code>mom</code> |
| <code>xedra_evolved</code> | <code>xedra</code> |
| <code>isolation_protocol</code> | <code>isolation_protocol</code> |
| <code>desertpack</code> | <code>desert_region</code> |
| <code>perk_melee_system</code> | <code>perk_melee</code> |
| <code>xedra_evolved_innawoods</code> | <code>xedrawood</code> |

<a id="param-schema-types"></a>

## 参数类型检查表支持的名称

提取自 `data/lua/ccb_hooks.lua` 的参数类型检查表；末尾加 `?` 表示可选，用 `|` 表示多种类型都可以。

<code>any</code>, <code>nil</code>, <code>boolean</code>, <code>bool</code>, <code>number</code>, <code>integer</code>, <code>int</code>, <code>string</code>, <code>table</code>, <code>function</code>, <code>userdata</code>, <code>handle</code>, <code>game_handle</code>, <code>creature</code>, <code>character</code>, <code>avatar</code>, <code>npc</code>, <code>monster</code>, <code>item</code>, <code>vehicle</code>, <code>vehicle_part</code>, <code>camp</code>, <code>point</code>, <code>tripoint</code>, <code>coord</code>, <code>duration</code>, <code>time_duration</code>, <code>time_point</code>, <code>game_id</code>, <code>unit</code>, <code>unit_value</code>, <code>zone</code>, <code>null</code>

<a id="sdk-classes-and-types"></a>

## `ccb_hooks` 选项表与类型

### CcbHookCallOptions

<!-- ccb-hook-class:CcbHookCallOptions -->
**类型定义:** [<code>data/lua/types/ccb_hooks.d.lua:40</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L40)

调用 `ccb_hooks.call` 或 `ccb_hooks.query` 时的附加选项（如钩子未注册时是否静默跳过）。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>optional?</code> | <code>boolean</code> | 设为 `true` 时，如果目标不存在或未注册，直接返回空值/假而不报错。 |

### CcbHookDefineOptions

<!-- ccb-hook-class:CcbHookDefineOptions -->
**类型定义:** [<code>data/lua/types/ccb_hooks.d.lua:5</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L5)

定义跨 Mod 扩展钩子（`ccb_hooks.define`）时的配置表，需指定 `id`、`kind` 和 `params`。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 钩子唯一 ID，格式为 `前缀:分组.名称`（须与当前 Mod 前缀一致）。 |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | 钩子类型：`"action"`（执行动作）、`"query"`（只读查询）或 `"event"`（广播通知）。 |
| <code>params</code> | <code>table&lt;string, string&#124;{ type: string, required?: boolean }&gt;</code> | 参数校验表，例如 `{ actor = "character?" }`；加 `?` 表示可选。 |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 可选的前置判断函数，供纯检查预览调用；不会阻止 `hooks.call` 执行 `action`。 |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 执行主体函数（`action` 与 `query` 必填，`event` 不填）。 |

### CcbHookEveryOptions

<!-- ccb-hook-class:CcbHookEveryOptions -->
**类型定义:** [<code>data/lua/types/ccb_hooks.d.lua:22</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L22)

通过 `ccb_hooks.every` 注册周期性重复钩子时的间隔、作用域与停用开关配置。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 要定期调用的目标钩子 ID。 |
| <code>scope</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | 作用域：`"world"`（全局）或 `"character"`（按角色）。 |
| <code>interval</code> | <code>integer&#124;fun(p: table&lt;string, any&gt;): integer</code> | 两次触发之间相隔的回合数（整数或返回整数的函数）。 |
| <code>start_key?</code> | <code>string</code> | 防止读档时重复启动的标记键名。 |
| <code>deact_key?</code> | <code>string</code> | 用来临时关闭该周期任务的开关键名。 |
| <code>legacy_due_key?</code> | <code>string</code> | 兼容老存档的角色级到期时间键名。 |
| <code>stop_when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 可选的终止条件函数；返回 `true` 时自动停止（仅世界作用域）。 |
| <code>avatar_only?</code> | <code>boolean</code> | 角色作用域下是否只针对主角触发（默认 `true`）。 |
| <code>args?</code> | <code>table&lt;string, any&gt;</code> | 世界作用域下每次调用附带的固定参数表。 |

### CcbHookOverrideOptions

<!-- ccb-hook-class:CcbHookOverrideOptions -->
**类型定义:** [<code>data/lua/types/ccb_hooks.d.lua:12</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L12)

覆盖已有钩子的条件判断（`when`）或执行体（`run`）时传入的配置表。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 替换原有钩子的 `when` 判断函数。 |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 替换原有钩子的 `run` 主体函数。 |

### CcbHookProviderInfo

<!-- ccb-hook-class:CcbHookProviderInfo -->
**类型定义:** [<code>data/lua/types/ccb_hooks.d.lua:33</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L33)

所有 Mod 加载完成后，`ccb_hooks.provider_info(id)` 返回的钩子归属与覆盖信息。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>owner_mod_id</code> | <code>string</code> | 最初定义该钩子的 Mod ID。 |
| <code>when_owner_mod_id</code> | <code>string</code> | 最终提供 `when` 判断的 Mod ID。 |
| <code>run_owner_mod_id</code> | <code>string</code> | 最终提供 `run` 实现的 Mod ID。 |
| <code>single_state</code> | <code>boolean</code> | 该钩子是否仅由单一提供方持有（未被其他 Mod 改写）。 |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | 钩子类型（`action` / `query` / `event`）。 |

### CcbHookScheduleOptions

<!-- ccb-hook-class:CcbHookScheduleOptions -->
**类型定义:** [<code>data/lua/types/ccb_hooks.d.lua:16</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L16)

通过 `ccb_hooks.schedule` 延迟调用钩子时的作用域、目标角色和参与者配置。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scope?</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | 保存作用域：`"character"` 或 `"world"`；传了 `actor` 时默认 `"character"`。 |
| <code>actor?</code> | <code>GameHandle</code> | 绑定到的目标角色 `GameHandle`。 |
| <code>participants?</code> | <code>table&lt;string, GameHandle&gt;</code> | 其他需要跨存档重绑的参与对象表。 |
| <code>interval_turns?</code> | <code>integer</code> | 可选的重复间隔回合数。 |

### CcbHooksSdk

<!-- ccb-hook-class:CcbHooksSdk -->
**类型定义:** [<code>data/lua/types/ccb_hooks.d.lua:43</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L43)

`require("ccb_hooks")` 返回的跨 Mod 钩子工具集，支持定义、覆盖、包裹、监听、调用和定时调度。

<a id="sdk-functions"></a>

## `ccb_hooks.*` 常用函数

<!-- ccb-hook-function:ccb_hooks.define -->
#### `ccb_hooks.define(spec)` {#ccb_hooks-define}

在 Mod 加载阶段（钩子冻结前）定义一个供自己或其他 Mod 调用的扩展钩子。

- **参数**
    - `spec`（`CcbHookDefineOptions`，**必填**）：钩子定义表，含唯一 `id`（格式 `前缀:分组.名称`）、类型 `kind`、参数表 `params` 和可选 `when`/`run`。
- **返回值**
    - 无返回值（仅执行登记）。
- **常见用法**（定义一个可供其他 Mod 扩展的动作钩子）

  ```lua
  local ccb = require("ccb")
  local hooks = require("ccb_hooks")
  hooks.define {
      id = "my_mod:sample.greet",
      kind = "action",
      params = { actor = "character?" },
      run = function(p) ccb.services.message("你好！") end,
  }
  ```

<!-- ccb-hook-function:ccb_hooks.override -->
#### `ccb_hooks.override(id, spec)` {#ccb_hooks-override}

在 Mod 加载阶段替换某个已有钩子的 `when` 条件或 `run` 主逻辑。

- **参数**
    - `id`（`string`，**必填**）：要覆盖的钩子 ID。
    - `spec`（`CcbHookOverrideOptions`，**必填**）：包含新 `when` 和/或新 `run` 的配置表。
- **返回值**
    - 无返回值（仅执行覆盖）。

<!-- ccb-hook-function:ccb_hooks.wrap -->
#### `ccb_hooks.wrap(id, fn)` {#ccb_hooks-wrap}

在 Mod 加载阶段给 `action` 或 `query` 钩子包一层逻辑（可在原逻辑前后加代码）。

- **参数**
    - `id`（`string`，**必填**）：要包裹的钩子 ID。
    - `fn`（`fun(next_fn: fun(p?: table<string, any>): ..., p: table<string, any>): ...`，**必填**）：包裹函数 `function(next_fn, p)`，调用 `next_fn(p)` 可继续执行原本的逻辑。
- **返回值**
    - 无返回值（仅注册包裹层）。
- **常见用法**（在原有钩子前后包一层自定义逻辑）

  ```lua
  local hooks = require("ccb_hooks")
  hooks.wrap("my_mod:sample.greet", function(next_fn, p)
      return next_fn(p)
  end)
  ```

<!-- ccb-hook-function:ccb_hooks.on -->
#### `ccb_hooks.on(id, fn)` {#ccb_hooks-on}

在 Mod 加载阶段订阅一个 `event` 类型的广播钩子。

- **参数**
    - `id`（`string`，**必填**）：要监听的事件钩子 ID。
    - `fn`（`fun(p: table<string, any>)`，**必填**）：事件触发时执行的回调函数 `function(p)`。
- **返回值**
    - 无返回值（仅登记监听）。
- **常见用法**（监听一个事件广播钩子）

  ```lua
  local hooks = require("ccb_hooks")
  hooks.on("my_mod:sample.changed", function(p)
      -- 在这里响应变化
  end)
  ```

<!-- ccb-hook-function:ccb_hooks.call -->
#### `ccb_hooks.call(id, p, opts)` {#ccb_hooks-call}

调用一个 `action` 钩子（若目标是 `query` 钩子会自动转交 `query`）。不会因为 `when` 返回 `false` 而跳过执行。

- **参数**
    - `id`（`string`，**必填**）：目标钩子 ID。
    - `p`（`table<string, any>`，可选）：传给钩子的参数表（须符合 `define` 时声明的 `params` 规则）。
    - `opts`（`CcbHookCallOptions`，可选）：可选选项表；设 `optional = true` 时若钩子不存在会直接返回 `nil`/`false` 而不报错。
- **返回值**
    - 返回钩子执行体 `run` 的返回值。
- **常见用法**（安全调用一个动作钩子（未注册时不报错））

  ```lua
  local hooks = require("ccb_hooks")
  hooks.call("my_mod:sample.greet", {}, { optional = true })
  ```

<!-- ccb-hook-function:ccb_hooks.query -->
#### `ccb_hooks.query(id, p, opts)` {#ccb_hooks-query}

执行一个 `query` 钩子，或在纯检查环境中计算某个 `action` 钩子的 `when` 条件。

- **参数**
    - `id`（`string`，**必填**）：目标钩子 ID。
    - `p`（`table<string, any>`，可选）：传给钩子的参数表。
    - `opts`（`CcbHookCallOptions`，可选）：可选选项表；设 `optional = true` 时若无提供者则安全返回空值。
- **返回值**
    - 返回查询钩子或 `when` 条件的计算结果。

<!-- ccb-hook-function:ccb_hooks.emit -->
#### `ccb_hooks.emit(id, p)` {#ccb_hooks-emit}

按顺序同步触发一个 `event` 钩子的全部监听器。

- **参数**
    - `id`（`string`，**必填**）：事件钩子 ID。
    - `p`（`table<string, any>`，可选）：广播给每个监听器的参数表。
- **返回值**
    - 无返回值（仅逐个通知监听器）。

<!-- ccb-hook-function:ccb_hooks.schedule -->
#### `ccb_hooks.schedule(turns, hook_id, args, opts)` {#ccb_hooks-schedule}

通过跨存档持久任务预约在若干回合后调用指定钩子（支持跨 Mod 调用）。

- **参数**
    - `turns`（`integer`，**必填**）：延迟的回合数。
    - `hook_id`（`string`，**必填**）：到期后要调用的钩子 ID。
    - `args`（`table<string, any>`，可选）：传给目标钩子的参数表。
    - `opts`（`CcbHookScheduleOptions`，可选）：作用域与目标对象选项；传了 `actor` 时默认按 `character` 作用域保存。
- **返回值**
    - 返回新建定时任务的整数编号 `task_id`，可用于 `ccb.tasks.cancel(task_id)` 取消。
- **常见用法**（预约 5 回合后触发指定钩子）

  ```lua
  local hooks = require("ccb_hooks")
  local task_id = hooks.schedule(5, "my_mod:sample.greet", {})
  ```

<!-- ccb-hook-function:ccb_hooks.every -->
#### `ccb_hooks.every(spec)` {#ccb_hooks-every}

注册一个跨存档的周期性重复钩子（世界级或角色级）。

- **参数**
    - `spec`（`CcbHookEveryOptions`，**必填**）：周期调度配置表，需指定 `id`、`scope` 和 `interval`（回合数或计算函数）。
- **返回值**
    - 无返回值（登记后自动在世界就绪/读档时按防重规则启动）。

<!-- ccb-hook-function:ccb_hooks.provider_info -->
#### `ccb_hooks.provider_info(id)` {#ccb_hooks-provider_info}

在所有 Mod 加载完成、钩子冻结后，查询某个钩子最终由哪个 Mod 提供和覆盖。

- **参数**
    - `id`（`string`，**必填**）：要查询的钩子 ID。
- **返回值**
    - 找到时返回 `CcbHookProviderInfo` 表；未注册时返回 `nil`。

<a id="engine-script-hooks"></a>

## 引擎自带的游戏事件钩子 (`ccb.runtime.hook`) (62)

下面列出了引擎里全部可监听的事件。`observe` 只通知你发生了什么，不会改结果；`intercept` 允许你返回指定的字段，用来拦下或改写引擎默认行为。

| 事件钩子名 | 模式 | 什么时候触发 | 传入参数 | 可返回的字段 |
| --- | --- | --- | --- | --- |
| <!-- ccb-native-hook:on_avatar_fatal --><code>on_avatar_fatal</code> | intercept（可拦截改写） | 主角即将受到致命伤害、判定死亡前触发；返回 `{ allow = false }` 可免死一次并把关键部位恢复到至少 1 血。 | <code>character</code>：即将致命的主角句柄<br><code>killer</code>：致死来源生物句柄（可能为空） | <code>allow</code>：返回 `false` 阻止死亡；省略或返回 `true` 则正常死亡。 |
| <!-- ccb-native-hook:on_bionic_activated --><code>on_bionic_activated</code> | observe（只观察） | 角色成功激活一项仿生插件（CBM）时触发。 | <code>character</code>：激活插件的角色句柄<br><code>bionic</code>：仿生插件 ID<br><code>bionic_uid</code>：插件实例唯一编号<br><code>activation_cost_millijoules</code>：激活消耗能量（毫焦） | 只观察，无返回值 |
| <!-- ccb-native-hook:on_bionic_deactivated --><code>on_bionic_deactivated</code> | observe（只观察） | 角色关闭一项已激活的仿生插件时触发。 | <code>character</code>：操作插件的角色句柄<br><code>bionic</code>：仿生插件 ID<br><code>bionic_uid</code>：插件实例唯一编号<br><code>deactivation_cost_millijoules</code>：关闭消耗能量（毫焦） | 只观察，无返回值 |
| <!-- ccb-native-hook:on_bionic_processed --><code>on_bionic_processed</code> | observe（只观察） | 已开启的仿生插件按回合结算持续效果与耗电时触发。 | <code>character</code>：持有插件的角色句柄<br><code>bionic</code>：仿生插件 ID<br><code>bionic_uid</code>：插件实例唯一编号<br><code>over_time_energy_millijoules</code>：本回合持续消耗能量（毫焦） | 只观察，无返回值 |
| <!-- ccb-native-hook:on_character_death --><code>on_character_death</code> | observe（只观察） | 任意角色（主角或 NPC）死亡结算完成后触发。 | <code>character</code>：死亡的角色句柄<br><code>killer</code>：致死来源句柄（可能为空） | 只观察，无返回值 |
| <!-- ccb-native-hook:on_character_display_skill_action --><code>on_character_display_skill_action</code> | intercept（可拦截改写） | 玩家在角色技能界面对某项技能执行操作时触发，可用来接管交互。 | <code>character</code>：当前角色句柄<br><code>skill</code>：技能 ID<br><code>action</code>：触发的动作名 | <code>handled</code>：返回 `true` 表示已由脚本接管，跳过原版默认处理。 |
| <!-- ccb-native-hook:on_character_display_skill_info --><code>on_character_display_skill_info</code> | intercept（可拦截改写） | 界面绘制某项技能的说明文字时触发，可改写展示文本。 | <code>character</code>：当前角色句柄<br><code>skill</code>：技能 ID | <code>text</code>：返回新的说明文本，覆盖默认显示内容。 |
| <!-- ccb-native-hook:on_character_effect --><code>on_character_effect</code> | observe（只观察） | 角色身上的状态效果发生更新或周期结算时触发。 | <code>character</code>：角色句柄<br><code>effect</code>：状态效果 ID<br><code>body_part</code>：作用身体部位<br><code>intensity</code>：当前效果强度 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_character_effect_added --><code>on_character_effect_added</code> | observe（只观察） | 角色新获得一项状态效果（Buff/负面状态）时触发。 | <code>character</code>：角色句柄<br><code>effect</code>：新增的状态效果 ID<br><code>body_part</code>：作用身体部位<br><code>intensity</code>：初始强度 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_character_effect_removed --><code>on_character_effect_removed</code> | observe（只观察） | 角色身上的某项状态效果被移除或过期时触发。 | <code>character</code>：角色句柄<br><code>effect</code>：被移除的状态效果 ID<br><code>body_part</code>：作用身体部位 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_character_reset_stats --><code>on_character_reset_stats</code> | observe（只观察） | 引擎重新计算角色属性加成与上限时触发。 | <code>character</code>：角色句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_character_try_move --><code>on_character_try_move</code> | intercept（可拦截改写） | 任意角色（主角或 NPC）即将迈步移动前触发，可拦下移动。 | <code>character</code>：准备移动的角色句柄<br><code>from</code>：出发格坐标<br><code>to</code>：目标格坐标<br><code>movement_mode</code>：移动姿态（步行/奔跑/潜行等）<br><code>via_ramp</code>：是否经过斜坡<br><code>mounted</code>：是否正在骑乘<br><code>mount</code>：坐骑句柄（未骑乘时为空） | <code>allow</code>：返回 `false` 阻止本次移动。 |
| <!-- ccb-native-hook:on_control_npc --><code>on_control_npc</code> | observe（只观察） | 玩家切换控制某个 NPC 时触发。 | <code>avatar</code>：原主角句柄<br><code>npc</code>：被接管的 NPC 句柄<br><code>debug</code>：是否通过调试功能触发 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_craft_result --><code>on_craft_result</code> | observe（只观察） | 角色完成一次制作（包括批量制作）并生成成品时触发。 | <code>character</code>：制作者角色句柄<br><code>recipe</code>：配方 ID<br><code>result</code>：成品物品句柄或信息<br><code>batch</code>：本次批量制作数量 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_creature_blocked --><code>on_creature_blocked</code> | observe（只观察） | 生物成功格挡攻击时触发。 | <code>creature</code>：格挡攻击的生物句柄<br><code>source</code>：攻击来源句柄<br><code>damage_blocked</code>：本次格挡抵消的伤害值 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_creature_do_turn --><code>on_creature_do_turn</code> | observe（只观察） | 任意生物开始执行自己的一回合行动时触发。 | <code>creature</code>：当前行动的生物句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_creature_dodged --><code>on_creature_dodged</code> | observe（只观察） | 生物成功闪避一次攻击时触发。 | <code>creature</code>：闪避攻击的生物句柄<br><code>source</code>：攻击来源句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_creature_loaded --><code>on_creature_loaded</code> | observe（只观察） | 生物随存档或地图区块加载进内存时触发。 | <code>creature</code>：加载完成的生物句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_creature_melee_attacked --><code>on_creature_melee_attacked</code> | observe（只观察） | 任意生物发生近战攻击结算后触发。 | <code>attacker</code>：攻击者句柄<br><code>target</code>：受击目标句柄<br><code>weapon</code>：使用的武器句柄（徒手时可能为空） | 只观察，无返回值 |
| <!-- ccb-native-hook:on_creature_performed_technique --><code>on_creature_performed_technique</code> | observe（只观察） | 生物在战斗中施展出武术招式时触发。 | <code>creature</code>：施招者句柄<br><code>target</code>：目标句柄<br><code>technique</code>：招式 ID | 只观察，无返回值 |
| <!-- ccb-native-hook:on_creature_spawn --><code>on_creature_spawn</code> | observe（只观察） | 任意生物在地图上新生成时触发。 | <code>creature</code>：新生成的生物句柄<br><code>source</code>：生成来源说明 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_dialogue_end --><code>on_dialogue_end</code> | observe（只观察） | 一段 NPC 对话结束时触发（注意：`speaker` 是玩家方，`interlocutor` 是对方 NPC）。 | <code>speaker</code>：说话发起方（通常是玩家）<br><code>interlocutor</code>：对话对象（通常是 NPC）<br><code>last_topic</code>：结束前最后一个对话主题 ID<br><code>by_radio</code>：是否通过无线电对话<br><code>reason</code>：结束原因 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_dialogue_option --><code>on_dialogue_option</code> | intercept（可拦截改写） | 玩家选中某条对话回复选项后、跳转前触发，可改写跳转结果。 | <code>speaker</code>：说话发起方（通常是玩家）<br><code>interlocutor</code>：对话对象（通常是 NPC）<br><code>current_topic</code>：当前对话主题 ID<br><code>selected_topic</code>：原本准备跳转的主题 ID<br><code>by_radio</code>：是否通过无线电对话<br><code>reason</code>：对话起因 | <code>result</code>：返回控制表以替换跳转或结束对话。 |
| <!-- ccb-native-hook:on_dialogue_start --><code>on_dialogue_start</code> | intercept（可拦截改写） | 一段 NPC 对话即将开始时触发，可重定向开场主题或拦下对话。 | <code>speaker</code>：说话发起方（通常是玩家）<br><code>interlocutor</code>：对话对象（通常是 NPC）<br><code>initial_topic</code>：原本的开场对话主题 ID<br><code>by_radio</code>：是否通过无线电对话<br><code>reason</code>：对话起因 | <code>result</code>：返回控制表以改写开场主题或阻止打开对话。 |
| <!-- ccb-native-hook:on_elevator_try_use --><code>on_elevator_try_use</code> | intercept（可拦截改写） | 角色尝试使用电梯切换楼层前触发，可拦下操作。 | <code>character</code>：操作电梯的角色句柄<br><code>position</code>：当前所在格坐标<br><code>destination</code>：目标楼层格坐标 | <code>allow</code>：返回 `false` 阻止本次乘梯。 |
| <!-- ccb-native-hook:on_explosion_start --><code>on_explosion_start</code> | observe（只观察） | 地图上刚触发一次爆炸时调用。 | <code>position</code>：爆心坐标<br><code>power</code>：爆炸威力数值<br><code>source</code>：引爆来源（可能为空） | 只观察，无返回值 |
| <!-- ccb-native-hook:on_game_load --><code>on_game_load</code> | observe（只观察） | 玩家读取已有存档并完成载入时触发。 | 无需参数 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_game_save --><code>on_game_save</code> | observe（只观察） | 玩家保存当前游戏进度时触发。 | 无需参数 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_game_started --><code>on_game_started</code> | observe（只观察） | 新建世界开局、进入第一回合时触发。 | 无需参数 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_make_mapgen_factory_list --><code>on_make_mapgen_factory_list</code> | intercept（可拦截改写） | 引擎为某块区域挑选候选地图生成模板列表时触发，可筛选或重排候选名单。 | <code>candidates</code>：候选地图生成模板列表 | <code>results</code>：返回修改后的候选列表。 |
| <!-- ccb-native-hook:on_mapgen_postprocess --><code>on_mapgen_postprocess</code> | observe（只观察） | 一块地图区块生成完毕、准备收尾加工时触发。 | <code>context</code>：地图生成画板上下文 `ScriptMapgenContext` | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mission_end --><code>on_mission_end</code> | observe（只观察） | 某项任务成功完成或失败结束时触发。 | <code>mission</code>：任务对象或 ID<br><code>success</code>：任务是否成功（`true`/`false`） | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mission_start --><code>on_mission_start</code> | observe（只观察） | 玩家正式接取并启动一项任务时触发。 | <code>mission</code>：任务对象或 ID | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mon_death --><code>on_mon_death</code> | observe（只观察） | 地图上有怪物死亡时触发。 | <code>monster</code>：死亡的怪物句柄<br><code>killer</code>：击杀者句柄（可能为空） | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mon_effect --><code>on_mon_effect</code> | observe（只观察） | 怪物身上的状态效果发生更新或结算时触发。 | <code>monster</code>：怪物句柄<br><code>effect</code>：状态效果 ID<br><code>body_part</code>：作用部位<br><code>intensity</code>：当前效果强度 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mon_effect_added --><code>on_mon_effect_added</code> | observe（只观察） | 怪物新获得一项状态效果时触发。 | <code>monster</code>：怪物句柄<br><code>effect</code>：新增的状态效果 ID<br><code>body_part</code>：作用部位<br><code>intensity</code>：初始强度 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mon_effect_removed --><code>on_mon_effect_removed</code> | observe（只观察） | 怪物身上的状态效果被移除或过期时触发。 | <code>monster</code>：怪物句柄<br><code>effect</code>：被移除的状态效果 ID<br><code>body_part</code>：作用部位 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_monster_do_turn --><code>on_monster_do_turn</code> | observe（只观察） | 怪物执行自己的一回合行动时触发。 | <code>monster</code>：怪物句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_monster_examine_menu_entry --><code>on_monster_examine_menu_entry</code> | observe（只观察） | 玩家在查看怪物菜单中选中了脚本追加的某个自定义项时触发。 | <code>character</code>：查看怪物的角色句柄<br><code>monster</code>：被查看的怪物句柄<br><code>entry</code>：被选中的菜单项 ID | 只观察，无返回值 |
| <!-- ccb-native-hook:on_monster_get_examine_menu_entries --><code>on_monster_get_examine_menu_entries</code> | intercept（可拦截改写） | 玩家查看某只怪物、准备弹出交互菜单前触发，可动态往菜单里追加选项。 | <code>character</code>：查看怪物的角色句柄<br><code>monster</code>：被查看的怪物句柄 | <code>entries</code>：返回要追加的菜单选项列表。 |
| <!-- ccb-native-hook:on_monster_loaded --><code>on_monster_loaded</code> | observe（只观察） | 怪物随存档或地图区块加载进内存时触发。 | <code>monster</code>：怪物句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_monster_spawn --><code>on_monster_spawn</code> | observe（只观察） | 地图上新生成一只怪物时触发。 | <code>monster</code>：新生成的怪物句柄<br><code>source</code>：生成来源说明 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_monster_tame --><code>on_monster_tame</code> | observe（只观察） | 角色成功驯服一只怪物时触发。 | <code>character</code>：驯服者角色句柄<br><code>monster</code>：被驯服的怪物句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_monster_try_move --><code>on_monster_try_move</code> | intercept（可拦截改写） | 怪物即将移动到相邻格前触发，可拦下移动。 | <code>monster</code>：准备移动的怪物句柄<br><code>from</code>：出发格坐标<br><code>to</code>：目标格坐标<br><code>force</code>：是否为强制移动 | <code>allow</code>：返回 `false` 阻止怪物本次移动。 |
| <!-- ccb-native-hook:on_monster_upgraded --><code>on_monster_upgraded</code> | observe（只观察） | 怪物随时间或条件进化成另一种怪物时触发。 | <code>monster</code>：进化后的怪物句柄<br><code>from_type</code>：进化前的怪物类型 ID<br><code>to_type</code>：进化后的怪物类型 ID<br><code>position</code>：进化发生的位置坐标<br><code>reason</code>：进化原因 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mortar_fired --><code>on_mortar_fired</code> | observe（只观察） | 迫击炮等固定炮位开火发射时触发。 | <code>character</code>：操作炮位的角色句柄<br><code>source</code>：炮位所在坐标<br><code>target</code>：落点目标坐标<br><code>furniture</code>：炮位家具 ID<br><code>ammunition</code>：发射的弹药类型 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mutation_activated --><code>on_mutation_activated</code> | observe（只观察） | 角色主动开启一项可变开关突变时触发。 | <code>character</code>：激活突变的角色句柄<br><code>mutation</code>：突变 ID | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mutation_deactivated --><code>on_mutation_deactivated</code> | observe（只观察） | 角色关闭一项已激活突变时触发。 | <code>character</code>：操作突变的角色句柄<br><code>mutation</code>：突变 ID | 只观察，无返回值 |
| <!-- ccb-native-hook:on_mutation_processed --><code>on_mutation_processed</code> | observe（只观察） | 已激活的突变按回合结算消耗与冷却时触发。 | <code>character</code>：持有突变的角色句柄<br><code>mutation</code>：突变 ID<br><code>activation_cost</code>：持续消耗值<br><code>cooldown_turns</code>：冷却回合数 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_npc_do_turn --><code>on_npc_do_turn</code> | observe（只观察） | NPC 执行自己的一回合行动时触发。 | <code>npc</code>：当前行动的 NPC 句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_npc_fatal --><code>on_npc_fatal</code> | intercept（可拦截改写） | NPC 即将受到致命伤害死亡前触发，返回 `{ allow = false }` 可保住该 NPC。 | <code>character</code>：即将致命的 NPC 句柄<br><code>killer</code>：致死来源生物句柄（可能为空） | <code>allow</code>：返回 `false` 阻止该 NPC 死亡。 |
| <!-- ccb-native-hook:on_npc_interaction --><code>on_npc_interaction</code> | observe（只观察） | 玩家完成与 NPC 的交互触发后调用。 | <code>avatar</code>：主角句柄<br><code>npc</code>：目标 NPC 句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_npc_loaded --><code>on_npc_loaded</code> | observe（只观察） | NPC 随存档或地图区块加载进内存时触发。 | <code>npc</code>：NPC 句柄 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_npc_spawn --><code>on_npc_spawn</code> | observe（只观察） | 地图上新生成一位 NPC 时触发。 | <code>npc</code>：新生成的 NPC 句柄<br><code>source</code>：生成来源说明 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_npc_try_move --><code>on_npc_try_move</code> | intercept（可拦截改写） | NPC 即将迈步移动前触发，可拦下移动。 | <code>npc</code>：准备移动的 NPC 句柄<br><code>from</code>：出发格坐标<br><code>to</code>：目标格坐标<br><code>movement_mode</code>：移动姿态<br><code>via_ramp</code>：是否经过斜坡<br><code>mounted</code>：是否骑乘<br><code>mount</code>：坐骑句柄 | <code>allow</code>：返回 `false` 阻止本次移动。 |
| <!-- ccb-native-hook:on_player_try_move --><code>on_player_try_move</code> | intercept（可拦截改写） | 玩家主角即将迈步移动前触发，可拦下移动。 | <code>player</code>：主角句柄<br><code>from</code>：出发格坐标<br><code>to</code>：目标格坐标<br><code>movement_mode</code>：移动姿态<br><code>via_ramp</code>：是否经过斜坡<br><code>mounted</code>：是否骑乘<br><code>mount</code>：坐骑句柄 | <code>allow</code>：返回 `false` 阻止玩家本次移动。 |
| <!-- ccb-native-hook:on_shoot --><code>on_shoot</code> | observe（只观察） | 角色使用远程武器开火射击后触发。 | <code>character</code>：开火角色句柄<br><code>weapon</code>：射击武器句柄<br><code>target</code>：瞄准目标坐标<br><code>shots</code>：本次射出的发数 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_throw --><code>on_throw</code> | observe（只观察） | 角色投掷物品时触发。 | <code>character</code>：投掷者句柄<br><code>item</code>：被投掷物品句柄<br><code>target</code>：目标坐标 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_try_monster_interaction --><code>on_try_monster_interaction</code> | intercept（可拦截改写） | 玩家尝试与怪物交互前触发，可拦下默认交互。 | <code>avatar</code>：主角句柄<br><code>monster</code>：目标怪物句柄 | <code>allow</code>：返回 `false` 阻止默认交互。 |
| <!-- ccb-native-hook:on_try_npc_interaction --><code>on_try_npc_interaction</code> | intercept（可拦截改写） | 玩家尝试与 NPC 交互前触发，可拦下默认对话或交互。 | <code>avatar</code>：主角句柄<br><code>npc</code>：目标 NPC 句柄 | <code>allow</code>：返回 `false` 阻止默认交互。 |
| <!-- ccb-native-hook:on_weather_changed --><code>on_weather_changed</code> | observe（只观察） | 游戏天气从一种状态切换到另一种状态时触发。 | <code>before</code>：变化前的天气类型<br><code>after</code>：变化后的天气类型 | 只观察，无返回值 |
| <!-- ccb-native-hook:on_weather_updated --><code>on_weather_updated</code> | observe（只观察） | 引擎定时刷新天气、温度与风力数值时触发。 | <code>weather</code>：当前天气类型<br><code>temperature</code>：当前温度<br><code>windpower</code>：当前风力 | 只观察，无返回值 |

<a id="hook-payload-types"></a>

## 相关事件参数类型索引 (43)

下面这些类型定义在 `ccb_platform_v1.d.lua`，点击直接跳转到对应分卷查看字段。

| 类型名称 | 所属分卷 | 字段数 | 源码行 |
| --- | --- | --- | --- |
| [`ActivityPolicyPayload`](reference/runtime-and-events.md#activitypolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 8 | <code>L4124</code> |
| [`AddictionTickPolicyPayload`](reference/runtime-and-events.md#addictiontickpolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L3812</code> |
| [`AmmoImpactPolicyPayload`](reference/runtime-and-events.md#ammoimpactpolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L3745</code> |
| [`BehaviorPolicyPayload`](reference/runtime-and-events.md#behaviorpolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L2419</code> |
| [`CcbHooksNative`](reference/runtime-and-events.md#ccbhooksnative) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 0 | <code>L22073</code> |
| [`CcbMonsterDefinitionDeathPayload`](reference/runtime-and-events.md#ccbmonsterdefinitiondeathpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L21095</code> |
| [`CcbMonsterUpgradedHookPayload`](reference/runtime-and-events.md#ccbmonsterupgradedhookpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L12788</code> |
| [`CcbMountedChargeDamagePayload`](reference/runtime-and-events.md#ccbmountedchargedamagepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 9 | <code>L4316</code> |
| [`CcbNativeHookCharacterRecurringSpec`](reference/runtime-and-events.md#ccbnativehookcharacterrecurringspec) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L22041</code> |
| [`CcbNativeHookDefineSpec`](reference/runtime-and-events.md#ccbnativehookdefinespec) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L22030</code> |
| [`CcbNativeHookFrozenEntry`](reference/runtime-and-events.md#ccbnativehookfrozenentry) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 13 | <code>L22054</code> |
| [`CcbNativeHookFrozenSnapshot`](reference/runtime-and-events.md#ccbnativehookfrozensnapshot) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L22069</code> |
| [`CcbNativeHookOptions`](reference/runtime-and-events.md#ccbnativehookoptions) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 1 | <code>L12785</code> |
| [`CcbNativeHookOverrideSpec`](reference/runtime-and-events.md#ccbnativehookoverridespec) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L22037</code> |
| [`CcbNativeHookScheduleOpts`](reference/runtime-and-events.md#ccbnativehookscheduleopts) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L22048</code> |
| [`CcbPlatformAbsoluteMapSquarePayload`](reference/entrypoint-and-core.md#ccbplatformabsolutemapsquarepayload) | [入口与核心类型](reference/entrypoint-and-core.md) | 4 | <code>L1104</code> |
| [`CcbPlatformAvatarFatalHook`](reference/runtime-and-events.md#ccbplatformavatarfatalhook) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L12684</code> |
| [`CcbPlatformBubbleMapSquarePayload`](reference/entrypoint-and-core.md#ccbplatformbubblemapsquarepayload) | [入口与核心类型](reference/entrypoint-and-core.md) | 4 | <code>L1098</code> |
| [`CcbPlatformDialogueEndHook`](reference/dialogue.md#ccbplatformdialogueendhook) | [NPC 对话系统 (ccb.dialogue)](reference/dialogue.md) | 5 | <code>L12677</code> |
| [`CcbPlatformDialogueOptionHook`](reference/dialogue.md#ccbplatformdialogueoptionhook) | [NPC 对话系统 (ccb.dialogue)](reference/dialogue.md) | 6 | <code>L12669</code> |
| [`CcbPlatformDialogueRenderHook`](reference/dialogue.md#ccbplatformdialoguerenderhook) | [NPC 对话系统 (ccb.dialogue)](reference/dialogue.md) | 8 | <code>L13074</code> |
| [`CcbPlatformDialogueStartHook`](reference/dialogue.md#ccbplatformdialoguestarthook) | [NPC 对话系统 (ccb.dialogue)](reference/dialogue.md) | 5 | <code>L12662</code> |
| [`CcbPlatformNpcFatalHook`](reference/runtime-and-events.md#ccbplatformnpcfatalhook) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L12692</code> |
| [`CcbTechniqueConditionPayload`](reference/runtime-and-events.md#ccbtechniqueconditionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 22 | <code>L4366</code> |
| [`CcbTechniqueCooldownPayload`](reference/runtime-and-events.md#ccbtechniquecooldownpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L20018</code> |
| [`CcbTechniqueGrapplePayload`](reference/runtime-and-events.md#ccbtechniquegrapplepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L4350</code> |
| [`CcbTechniquePositionPayload`](reference/runtime-and-events.md#ccbtechniquepositionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 15 | <code>L4327</code> |
| [`CharacterModifierPayload`](reference/runtime-and-events.md#charactermodifierpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3831</code> |
| [`EmissionProfilePayload`](reference/runtime-and-events.md#emissionprofilepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3337</code> |
| [`EndScreenConditionPayload`](reference/runtime-and-events.md#endscreenconditionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L4087</code> |
| [`MissionPhasePayload`](reference/runtime-and-events.md#missionphasepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L6964</code> |
| [`MonsterAttackPolicyPayload`](reference/runtime-and-events.md#monsterattackpolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L2460</code> |
| [`MonsterAttackResultPayload`](reference/runtime-and-events.md#monsterattackresultpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L2467</code> |
| [`MutationActivationPayload`](reference/runtime-and-events.md#mutationactivationpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L7431</code> |
| [`PlatformAvatarDeathPayload`](reference/runtime-and-events.md#platformavatardeathpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12759</code> |
| [`PlatformCharacterRecurringPayload`](reference/runtime-and-events.md#platformcharacterrecurringpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12742</code> |
| [`PlatformDamageTypePayload`](reference/runtime-and-events.md#platformdamagetypepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L6291</code> |
| [`PlatformNativeEventPayload`](reference/runtime-and-events.md#platformnativeeventpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12753</code> |
| [`PlatformTaskPayload`](reference/state-tasks-presentation.md#platformtaskpayload) | [状态、任务与界面表现](reference/state-tasks-presentation.md) | 17 | <code>L13154</code> |
| [`ShopkeeperWhitelistPayload`](reference/runtime-and-events.md#shopkeeperwhitelistpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L4956</code> |
| [`SnippetExaminePayload`](reference/runtime-and-events.md#snippetexaminepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L4181</code> |
| [`WeatherConditionPayload`](reference/runtime-and-events.md#weatherconditionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 13 | <code>L3976</code> |
| [`WeatherDebugActionPayload`](reference/runtime-and-events.md#weatherdebugactionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3995</code> |

<a id="std-modules"></a>

## 内置 Lua 小工具模块 (`data/lua/std/*`)

| 模块 | 用途 | 源码路径 | 导出函数 |
| --- | --- | --- | --- |
| <code>std.table</code> | 表操作小工具：浅拷贝、补缺合并、覆盖合并、列表拼接、包含检测与判空 | [<code>data/lua/std/table.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/table.lua) | <code>shallow_copy(tbl)</code>, <code>merge_missing(dst, src)</code>, <code>merge_into(dst, src)</code>, <code>extend(dst, list)</code>, <code>contains(list, target)</code>, <code>is_empty(tbl)</code> |
| <code>std.math</code> | 数值与时间小工具：运算赋值、四舍五入、区间夹紧、同层距离、已过回合与距日出/午夜回合 | [<code>data/lua/std/math.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/math.lua) | <code>apply_op(cur, val, op)</code>, <code>round_half_away(v)</code>, <code>clamp(v, lo, hi)</code>, <code>rl_dist(a, b)</code>, <code>time_since(point_turns, unit_div)</code>, <code>time_until_named(kind, is_since)</code> |
| <code>std.variables</code> | 存档变量与坐标小工具：安全查 ID、读写数字/字符串/三维坐标及判空 | [<code>data/lua/std/variables.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/variables.lua) | <code>safe_id(kind, name)</code>, <code>global_num(key, default_val)</code>, <code>global_str(key, default_val)</code>, <code>get_num(actor, key, default_val)</code>, <code>get_num_opt(actor, key)</code>, <code>get_str(actor, key, default_val)</code>, <code>set_var(scope, actor, key, val)</code>, <code>var_exists(scope, actor, key)</code>, <code>get_tripoint(scope, actor, key)</code>, <code>parse_tripoint_if_string(v)</code>, <code>adjust_tripoint_axis(scope, actor, key, axis, val, op)</code> |
| <code>std.task_migrations</code> | 旧版定时任务迁移与静默退场工具（供读档时平滑升级老存档） | [<code>data/lua/std/task_migrations.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua) | <code>migrate_task(old_owner, old_handler, target, opts)</code>, <code>migrate_world_every(old_owner, old_handler, hook_id, extra_args, target_owner)</code>, <code>retire_task(old_owner, old_handler)</code>, <code>retire_tasks(entries)</code>, <code>install_retired_shadow_reclaimer_tasks()</code>, <code>install_rc5_task_migrations()</code>, <code>install_default_migrations()</code> |
