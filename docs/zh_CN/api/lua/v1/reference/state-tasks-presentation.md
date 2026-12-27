---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.state-tasks-presentation
title: 存档、定时与弹窗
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
translation_source_fingerprint: f69de6c3bf5e5ea3f569ea2a115147f7c6b893cc0c6a4ee66ba1747df168c129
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/state-tasks-presentation/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/state-tasks-presentation/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/state-tasks-presentation/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/state-tasks-presentation/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.state-tasks-presentation%29%3A+&body=Document+ID%3A+api.lua.v1.reference.state-tasks-presentation%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 存档、定时与弹窗

跨存档保存数据（`ccb.state`）、过几回合自动执行任务（`ccb.tasks`）、以及弹出选项框、输入框和画布窗口（`ccb.presentation`）。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [弹窗菜单、画布与音效贴图](../../../../mods/ui-canvas-and-media.md) · [事件钩子、存档迁移与联机](../../../../mods/native-hooks-and-events.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=17 volume_functions=32 -->

## 存档数据、定时任务与弹窗一览

| 入口 | 类型 | 函数数 |
| --- | --- | --- |
| <code>ccb.state.world / character</code> | [<code>CcbPlatformStateScope</code>](#ccbplatformstatescope) | 3 |
| <code>ccb.tasks</code> | [<code>CcbPlatformTasks</code>](#ccbplatformtasks) | 11 |
| <code>ccb.presentation</code> | [<code>CcbPlatformPresentation</code>](#ccbplatformpresentation) | 9 |
| <code>PlatformCanvasContext</code> | [<code>PlatformCanvasContext</code>](#platformcanvascontext) | 9 |

## 模块与函数详解

### 存档读写方法 · `ccb.state.world / character` {#ccbplatformstatescope}

<!-- ccb-lua-class:CcbPlatformStateScope -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13131</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13131)

单个存档作用域的读写接口，支持 `get`、`set` 和分页遍历键名 `keys`。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbPlatformStateScope.get -->
#### `CcbPlatformStateScope.get(key, fallback)` {#ccbplatformstatescope-get}

从当前存档作用域（`world` 或 `character`）读取一个已保存的键值。

- **参数**
    - `key`（<code>string</code>）— 键名（建议带 Mod 前缀，例如 `"my_mod.count"`）。
    - `fallback`（<code>boolean|integer|number|string|NullValue|TripointCoord|any[]</code>，可选）— 可选默认值；键不存在时返回该值（不填则返回 `nil`）。
- **返回值**
    - 返回保存的值，或 `fallback` / `nil`。
- **常见用法**（读取保存值并提供默认值）

  ```lua
  local ccb = require("ccb")
  -- 从角色存档中读取计数值；键尚不存在时返回默认值 0
  local count = ccb.state.character.get("my_mod.crafts", 0)
  ```

<!-- ccb-lua-function:CcbPlatformStateScope.keys -->
#### `CcbPlatformStateScope.keys(after_key, requested_limit)` {#ccbplatformstatescope-keys}

按分页方式列出当前作用域中已保存的键名。

- **参数**
    - `after_key`（<code>string</code>，可选）— 可选游标；传上一页返回的 `next_after` 继续翻页。
    - `requested_limit`（<code>integer</code>，可选）— 可选的单页最多返回键数。
- **返回值**
    - 返回 `CcbPlatformStateKeyPage` 分页表。
- **常见用法**（分页列出当前作用域的所有键名）

  ```lua
  local ccb = require("ccb")
  -- 从头读取前 50 个已保存的角色键名并逐条输出
  local page = ccb.state.character.keys(nil, 50)
  for _, key in ipairs(page.items) do
      ccb.services.message(key)
  end
  ```

<!-- ccb-lua-function:CcbPlatformStateScope.set -->
#### `CcbPlatformStateScope.set(key, value)` {#ccbplatformstatescope-set}

往当前存档作用域写入或删除一个键值（注意不要存入 `GameHandle` 或函数）。

- **参数**
    - `key`（<code>string</code>）— 键名（最多 256 字节）。
    - `value`（<code>boolean|integer|number|string|NullValue|TripointCoord|any[]|nil</code>）— 支持数字、布尔、字符串、绝对坐标、稠密数组或 `services.types.null`；传 `nil` 会删除该键。
- **返回值**
    - 无返回值。
- **常见用法**（写入一个可跨存档保存的计数器）

  ```lua
  local ccb = require("ccb")
  -- 写入世界级持久数据（切勿把临时 GameHandle 或函数存进来）
  ccb.state.world.set("my_mod.counter", 1)
  ccb.state.world.set("my_mod.obsolete", nil) -- 传入 nil 会彻底删除该键
  ```

### 持久定时任务 · `ccb.tasks` {#ccbplatformtasks}

<!-- ccb-lua-class:CcbPlatformTasks -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13215</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13215)

跨存档持久定时任务入口，支持延时一次执行（`after`）、按间隔重复（`every`）、查询与取消。

**函数与方法 (11):**

<!-- ccb-lua-function:CcbPlatformTasks.after -->
#### `ccb.tasks.after(turns, handler_id, payload, payload_version, scope, actor, participants)` {#ccbplatformtasks-after}

预约一个跨存档的延时定时任务，在指定回合后执行一次指定回调。

- **参数**
    - `turns`（<code>integer</code>）— 延迟的回合数。
    - `handler_id`（<code>string</code>）— 已登记的回调名称。
    - `payload`（<code>table&lt;string, boolean|integer|number|string|NullValue|TripointCoord|any[]&gt;</code>，可选）— 可选的自定义参数表（仅限可保存类型）。
    - `payload_version`（<code>integer</code>，可选）— 可选的数据版本号（配合读档迁移使用）。
    - `scope`（<code>&#x27;character&#x27;|&#x27;world&#x27;</code>，可选）— 可选作用域：`'character'` 或 `'world'`。
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的目标对象 `GameHandle`（如主角）。
    - `participants`（<code>table&lt;string, GameHandle&gt;</code>，可选）— 可选的其他参与实体映射表。
- **返回值**
    - 返回任务整数 ID `task_id`，可用于取消或查询。
- **常见用法**（10 回合后执行一次定时任务）

  ```lua
  local ccb = require("ccb")
  -- 绑定在主角身上：10 回合后触发一次 my_timer_done（存档读档后依然保留计时）
  local avatar = ccb.services.handles.avatar()
  if avatar:is_valid() then
      local task_id = ccb.tasks.after(10, "my_timer_done", { step = 1 }, 1, "character", avatar)
  end
  ```

<!-- ccb-lua-function:CcbPlatformTasks.after_avatar_turn -->
#### `ccb.tasks.after_avatar_turn(turns, handler_id)` {#ccbplatformtasks-after_avatar_turn}

快捷方法：若干回合后针对当前主角触发一次回调（不带自定义数据）。

- **参数**
    - `turns`（<code>integer</code>）— 延迟的回合数。
    - `handler_id`（<code>string</code>）— 已登记的回调名称。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformTasks.after_character_turn -->
#### `ccb.tasks.after_character_turn(character, turns, handler_id, data)` {#ccbplatformtasks-after_character_turn}

快捷方法：若干回合后针对指定角色触发一次回调，并可附带简单数据。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色 `GameHandle`。
    - `turns`（<code>integer</code>）— 延迟的回合数。
    - `handler_id`（<code>string</code>）— 已登记的回调名称。
    - `data`（<code>table&lt;string,boolean|number|string|NullValue|TripointCoord|any[]&gt;</code>，可选）— 可选的简单键值表。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformTasks.cancel -->
#### `ccb.tasks.cancel(task_id)` {#ccbplatformtasks-cancel}

根据任务 ID 取消尚未执行完的定时任务。

- **参数**
    - `task_id`（<code>integer</code>）— 由 `after` 或 `every` 返回的任务编号。
- **返回值**
    - 成功找到并取消返回 `true`，否则返回 `false`。
- **常见用法**（取消已预约的定时任务）

  ```lua
  local ccb = require("ccb")
  -- 传入创建任务时返回的 task_id 取消尚未结束的定时器
  local removed = ccb.tasks.cancel(task_id)
  ```

<!-- ccb-lua-function:CcbPlatformTasks.ensure_avatar_turn -->
#### `ccb.tasks.ensure_avatar_turn(turns, handler_id)` {#ccbplatformtasks-ensure_avatar_turn}

快捷方法：只有当主角还没有同名待执行任务时，才预约一次定时任务。

- **参数**
    - `turns`（<code>integer</code>）— 延迟的回合数。
    - `handler_id`（<code>string</code>）— 已登记的回调名称。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformTasks.every -->
#### `ccb.tasks.every(interval_turns, handler_id, payload, payload_version, scope, actor, participants)` {#ccbplatformtasks-every}

预约一个跨存档的周期性定时任务，每隔指定回合重复执行一次。

- **参数**
    - `interval_turns`（<code>integer</code>）— 每次执行间隔的回合数。
    - `handler_id`（<code>string</code>）— 已登记的回调名称。
    - `payload`（<code>table&lt;string, boolean|integer|number|string|NullValue|TripointCoord|any[]&gt;</code>，可选）— 可选的自定义参数表。
    - `payload_version`（<code>integer</code>，可选）— 可选的数据版本号。
    - `scope`（<code>&#x27;character&#x27;|&#x27;world&#x27;</code>，可选）— 可选作用域：`'character'` 或 `'world'`。
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的目标对象 `GameHandle`。
    - `participants`（<code>table&lt;string, GameHandle&gt;</code>，可选）— 可选的其他参与实体映射表。
- **返回值**
    - 返回任务整数 ID `task_id`。
- **常见用法**（每隔 30 回合重复执行）

  ```lua
  local ccb = require("ccb")
  -- 注册世界级循环定时任务：每 30 回合自动调用一次 my_periodic_tick
  local task_id = ccb.tasks.every(30, "my_periodic_tick", {}, 1, "world")
  ```

<!-- ccb-lua-function:CcbPlatformTasks.get -->
#### `ccb.tasks.get(id)` {#ccbplatformtasks-get}

按任务 ID 读取单个定时任务的当前状态与剩余回合。

- **参数**
    - `id`（<code>integer</code>）— 任务整数编号。
- **返回值**
    - 存在时返回 `CcbPlatformTaskSnapshot`，不存在时返回 `nil`。

<!-- ccb-lua-function:CcbPlatformTasks.has_avatar_turn -->
#### `ccb.tasks.has_avatar_turn(handler_id)` {#ccbplatformtasks-has_avatar_turn}

检查当前主角是否已经排着同名的定时任务。

- **参数**
    - `handler_id`（<code>string</code>）— 已登记的回调名称。
- **返回值**
    - 已有排队任务返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformTasks.has_character_turn -->
#### `ccb.tasks.has_character_turn(character, handler_id)` {#ccbplatformtasks-has_character_turn}

检查指定角色是否已经排着同名的定时任务。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色 `GameHandle`。
    - `handler_id`（<code>string</code>）— 已登记的回调名称。
- **返回值**
    - 存在返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformTasks.list -->
#### `ccb.tasks.list(handler_id, scope, requested_limit)` {#ccbplatformtasks-list}

按条件分页查看当前排队的定时任务。

- **参数**
    - `handler_id`（<code>string</code>，可选）— 可选，仅筛选某个回调名。
    - `scope`（<code>string</code>，可选）— 可选，仅筛选 `'world'` 或 `'character'`。
    - `requested_limit`（<code>integer</code>，可选）— 可选的单页返回上限。
- **返回值**
    - 返回 `CcbPlatformTaskPage` 分页表。

<!-- ccb-lua-function:CcbPlatformTasks.next -->
#### `ccb.tasks.next(handler_id, scope)` {#ccbplatformtasks-next}

查找某个回调名下一次即将到期的定时任务。

- **参数**
    - `handler_id`（<code>string</code>）— 要查询的回调名称。
    - `scope`（<code>string</code>，可选）— 可选作用域筛选。
- **返回值**
    - 存在时返回 `CcbPlatformTaskSnapshot`，否则返回 `nil`。

### 非阻塞弹窗与画布 · `ccb.presentation` {#ccbplatformpresentation}

<!-- ccb-lua-class:CcbPlatformPresentation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13368</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13368)

向玩家展示界面的入口：支持选项菜单、文本输入框、确认框、提醒弹窗、播放音效和简易画布窗口。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbPlatformPresentation.canvas -->
#### `ccb.presentation.canvas(options, draw)` {#ccbplatformpresentation-canvas}

打开一个可自定义绘制的简易交互窗口，每帧调用 `draw(ctx)`。

- **参数**
    - `options`（[<code>PlatformCanvasOptions</code>](#platformcanvasoptions)）— 窗口配置（标题 `title`、宽高 `width`/`height`、帧率等）。
    - `draw`（<code>fun(context: PlatformCanvasContext)</code>）— 绘制回调 `function(ctx)`，在里面调用 `ctx:rect`、`ctx:text`、`ctx:button` 等。
- **返回值**
    - 窗口正常开启并结束时返回 `true`，无法打开时返回 `false`。
- **常见用法**（打开一个带关闭按钮的简易画布）

  ```lua
  local ccb = require("ccb")
  -- 打开 260x140 自定义画布窗口，每帧绘制底色、文字与关闭按钮
  ccb.presentation.canvas({ title = "Demo", width = 260, height = 140 }, function(ctx)
      if ctx:key_pressed("escape") then ctx:close() return end
      ctx:rect(0, 0, 260, 140, 20, 24, 32, 255)
      ctx:text(16, 16, "你好，画布！", 255, 255, 255, 255)
      if ctx:button("close", "关闭", 16, 56, 80, 28, false) then ctx:close() end
  end)
  ```

<!-- ccb-lua-function:CcbPlatformPresentation.choose -->
#### `ccb.presentation.choose(prompt, entries)` {#ccbplatformpresentation-choose}

弹出一个选项菜单让玩家点选，支持联机和回放。

- **参数**
    - `prompt`（<code>string</code>）— 显示在菜单顶部的提示语。
    - `entries`（<code>PlatformChoice[]</code>）— 选项数组（每项为 `PlatformChoice`，含 `id` 和 `label`）。
- **返回值**
    - 玩家选中时返回该项的 `id` 字符串；取消时返回 `nil`。
- **常见用法**（弹出让玩家二选一的菜单）

  ```lua
  local ccb = require("ccb")
  -- 弹出回放与联机安全的选项菜单，返回玩家所选条目的 id（取消则为 nil）
  local choice = ccb.presentation.choose("要怎么处理？", {
      { id = "yes", label = "继续" },
      { id = "no", label = "算了" },
  })
  if choice == "yes" then ccb.services.message("你选择了继续") end
  ```

<!-- ccb-lua-function:CcbPlatformPresentation.confirm -->
#### `ccb.presentation.confirm(question)` {#ccbplatformpresentation-confirm}

弹出一个“是/否”确认框。

- **参数**
    - `question`（<code>string</code>）— 询问玩家的问题文字。
- **返回值**
    - 选“是”返回 `true`，否则返回 `false`。
- **常见用法**（弹出是/否确认框）

  ```lua
  local ccb = require("ccb")
  -- 弹出确认弹窗，玩家确认时返回 true
  if ccb.presentation.confirm("确定要这么做吗？") then
      ccb.services.message("已确认！")
  end
  ```

<!-- ccb-lua-function:CcbPlatformPresentation.input_text -->
#### `ccb.presentation.input_text(prompt, options)` {#ccbplatformpresentation-input_text}

弹出一个文本输入框，让玩家输入文字或数字。

- **参数**
    - `prompt`（<code>string</code>）— 输入框提示标题。
    - `options`（[<code>PlatformTextInputOptions</code>](#platformtextinputoptions)，可选）— 可选配置（默认文字、提示说明、长度上限和仅限数字）。
- **返回值**
    - 玩家确认时返回输入的字符串；取消时返回 `nil`。
- **常见用法**（弹出文本输入框）

  ```lua
  local ccb = require("ccb")
  -- 弹出输入框并限制最长 24 个字符；玩家按 Esc 取消时返回 nil
  local name = ccb.presentation.input_text("起个名字", { max_length = 24 })
  if name then ccb.services.message("新名字：" .. name) end
  ```

<!-- ccb-lua-function:CcbPlatformPresentation.notice -->
#### `ccb.presentation.notice(message)` {#ccbplatformpresentation-notice}

弹出一段消息提醒窗口（带默认确认）。

- **参数**
    - `message`（<code>string</code>）— 要展示的提示文本。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformPresentation.notice_any_key -->
#### `ccb.presentation.notice_any_key(message)` {#ccbplatformpresentation-notice_any_key}

弹出消息并等待玩家按任意键关闭。

- **参数**
    - `message`（<code>string</code>）— 要展示的提示文本。
- **返回值**
    - 返回底层弹窗响应。

<!-- ccb-lua-function:CcbPlatformPresentation.notice_large -->
#### `ccb.presentation.notice_large(message)` {#ccbplatformpresentation-notice_large}

用大号窗口显示较长的多行提示文本。

- **参数**
    - `message`（<code>string</code>）— 要展示的长文本。
- **返回值**
    - 返回底层弹窗响应。

<!-- ccb-lua-function:CcbPlatformPresentation.notice_top -->
#### `ccb.presentation.notice_top(message)` {#ccbplatformpresentation-notice_top}

在屏幕顶部位置显示一条提示弹窗。

- **参数**
    - `message`（<code>string</code>）— 要展示的提示文本。
- **返回值**
    - 返回底层弹窗响应。

<!-- ccb-lua-function:CcbPlatformPresentation.play_sound -->
#### `ccb.presentation.play_sound(file, volume)` {#ccbplatformpresentation-play_sound}

通过表现层直接播放一段音效文件。

- **参数**
    - `file`（<code>string</code>）— 音效文件路径或 ID。
    - `volume`（<code>integer</code>，可选）— 可选音量整数。
- **返回值**
    - 无返回值。

### 画布绘制接口 · `PlatformCanvasContext` {#platformcanvascontext}

<!-- ccb-lua-class:PlatformCanvasContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13299</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13299)

画布绘制回调每一帧收到的上下文，用来画矩形、文字、贴图、按钮并读取键盘和鼠标。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>width</code> | <code>integer</code> | 当前画布宽度。 |
| <code>height</code> | <code>integer</code> | 当前画布高度。 |
| <code>elapsed_ms</code> | <code>integer</code> | 窗口打开以来累计经过的毫秒数。 |
| <code>delta_ms</code> | <code>integer</code> | 上一帧到这一帧经过的毫秒数。 |

**函数与方法 (9):**

<!-- ccb-lua-function:PlatformCanvasContext.button -->
#### `PlatformCanvasContext:button(id, label, x, y, width, height, request_focus)` {#platformcanvascontext-button}

绘制一个可点击按钮，并返回玩家本帧是否点到了它。

- **参数**
    - `id`（<code>string</code>）— 按钮唯一标识。
    - `label`（<code>string</code>）— 按钮上显示的文字。
    - `x`（<code>number</code>）— 左上角横坐标。
    - `y`（<code>number</code>）— 左上角纵坐标。
    - `width`（<code>number</code>）— 按钮宽度。
    - `height`（<code>number</code>）— 按钮高度。
    - `request_focus`（<code>boolean</code>，可选）— 是否把焦点默认放到该按钮上。
- **返回值**
    - 玩家本帧点击了该按钮时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:PlatformCanvasContext.close -->
#### `PlatformCanvasContext:close()` {#platformcanvascontext-close}

请求关闭当前画布窗口。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformCanvasContext.is_open -->
#### `PlatformCanvasContext:is_open()` {#platformcanvascontext-is_open}

判断当前画布窗口是否仍然打开着。

- **参数**
    - 无需传参
- **返回值**
    - 打开中返回 `true`，已关闭返回 `false`。

<!-- ccb-lua-function:PlatformCanvasContext.key_down -->
#### `PlatformCanvasContext:key_down(key)` {#platformcanvascontext-key_down}

判断指定按键此刻是否正处于按住状态。

- **参数**
    - `key`（<code>string</code>）— 按键名称（例如 `"escape"`、`"up"`）。
- **返回值**
    - 按住中返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:PlatformCanvasContext.key_pressed -->
#### `PlatformCanvasContext:key_pressed(key)` {#platformcanvascontext-key_pressed}

判断指定按键是否在当前这一帧刚刚按下。

- **参数**
    - `key`（<code>string</code>）— 按键名称。
- **返回值**
    - 本帧刚按下返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:PlatformCanvasContext.mouse -->
#### `PlatformCanvasContext:mouse()` {#platformcanvascontext-mouse}

读取鼠标在画布内的坐标与按键状态。

- **参数**
    - 无需传参
- **返回值**
    - 返回鼠标状态表（含 `x`、`y` 等字段）。

<!-- ccb-lua-function:PlatformCanvasContext.rect -->
#### `PlatformCanvasContext:rect(x, y, width, height, r, g, b, a)` {#platformcanvascontext-rect}

在画布上画一个纯色填充矩形。

- **参数**
    - `x`（<code>number</code>）— 左上角横坐标。
    - `y`（<code>number</code>）— 左上角纵坐标。
    - `width`（<code>number</code>）— 矩形宽度。
    - `height`（<code>number</code>）— 矩形高度。
    - `r`（<code>number</code>）— 红色分量（0–255）。
    - `g`（<code>number</code>）— 绿色分量（0–255）。
    - `b`（<code>number</code>）— 蓝色分量（0–255）。
    - `a`（<code>number</code>）— 不透明度（0–255）。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformCanvasContext.sprite -->
#### `PlatformCanvasContext:sprite(id, x, y, width, height)` {#platformcanvascontext-sprite}

在画布指定区域绘制一张贴图精灵。

- **参数**
    - `id`（<code>string</code>）— 贴图 ID。
    - `x`（<code>number</code>）— 左上角横坐标。
    - `y`（<code>number</code>）— 左上角纵坐标。
    - `width`（<code>number</code>）— 绘制宽度。
    - `height`（<code>number</code>）— 绘制高度。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformCanvasContext.text -->
#### `PlatformCanvasContext:text(x, y, value, r, g, b, a)` {#platformcanvascontext-text}

在画布指定坐标绘制一段文字。

- **参数**
    - `x`（<code>number</code>）— 横坐标。
    - `y`（<code>number</code>）— 纵坐标。
    - `value`（<code>string</code>）— 要绘制的文字内容。
    - `r`（<code>number</code>）— 红色分量（0–255）。
    - `g`（<code>number</code>）— 绿色分量（0–255）。
    - `b`（<code>number</code>）— 蓝色分量（0–255）。
    - `a`（<code>number</code>）— 不透明度（0–255）。
- **返回值**
    - 无返回值。

## 参数与返回值结构表 (13)

#### `CcbPlatformState` {#ccbplatformstate}

<!-- ccb-lua-class:CcbPlatformState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13150)

跨存档数据存储入口，分 `world`（整个存档共享）和 `character`（每个角色独立）两个作用域。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | [<code>CcbPlatformStateScope</code>](#ccbplatformstatescope) | 当前角色独立的持久存储作用域。 |
| <code>world</code> | [<code>CcbPlatformStateScope</code>](#ccbplatformstatescope) | 整个存档共享的世界持久存储作用域。 |

#### `CcbPlatformStateKeyPage` {#ccbplatformstatekeypage}

<!-- ccb-lua-class:CcbPlatformStateKeyPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13122</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13122)

`ccb.state.*.keys(...)` 返回的分页结果，包含当前页键名列表和下一页游标 `next_after`。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>matched</code> | <code>integer</code> | 匹配的数值。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |
| <code>next_after?</code> | <code>string</code> | 下一页起始游标（传回 `after_key` 继续翻页）。 |

#### `PlatformTaskPayload` {#platformtaskpayload}

<!-- ccb-lua-class:PlatformTaskPayload -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13154)

定时任务回调触发时收到的数据对象，包含任务 ID、到期回合、参与者句柄和自定义参数 `payload`。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | 唯一标识 ID。 |
| <code>due_turn</code> | <code>integer</code> | 到期回合的数值。 |
| <code>overdue_turns</code> | <code>integer</code> | 逾期回合数（数值）。 |
| <code>recurring</code> | <code>boolean</code> | 是否开启周期性。 |
| <code>interval_turns</code> | <code>integer</code> | 间隔回合数（数值）。 |
| <code>next_due_turn?</code> | <code>integer</code> | 下一个到期回合的数值。 |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | 对应所属方的配置项。 |
| <code>owner_mod_id</code> | <code>string</code> | 所属方 Mod ID。 |
| <code>actor?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>actor_kind?</code> | <code>&#x27;character&#x27;&#124;&#x27;item&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;vehicle&#x27;</code> | 对应角色类型的配置项。 |
| <code>actor_character_id?</code> | <code>integer</code> | 角色 ID的数值。 |
| <code>actor_item_uid?</code> | <code>integer</code> | 角色物品唯一编号的数值。 |
| <code>actor_monster_uid?</code> | <code>integer</code> | 角色怪物唯一编号的数值。 |
| <code>actor_vehicle_uid?</code> | <code>integer</code> | 角色载具唯一编号的数值。 |
| <code>participants</code> | <code>table&lt;string, GameHandle&gt;</code> | 参与者键值表。 |
| <code>payload_version</code> | <code>integer</code> | 附加数据版本的数值。 |
| <code>payload</code> | <code>table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> | 附加数据键值表。 |

#### `PlatformTaskMigration` {#platformtaskmigration}

<!-- ccb-lua-class:PlatformTaskMigration -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13105)

任务数据升级回调收到的版本迁移信息（原版本、目标版本和任务编号）。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | 任务 ID的数值。 |
| <code>handler_id</code> | <code>string</code> | 回调 ID。 |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | 对应所属方的配置项。 |
| <code>from_version</code> | <code>integer</code> | 起始版本的数值。 |
| <code>to_version</code> | <code>integer</code> | 到版本的数值。 |

#### `CcbPlatformTaskSnapshot` {#ccbplatformtasksnapshot}

<!-- ccb-lua-class:CcbPlatformTaskSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13182)

查询单个定时任务时返回的详细快照（包含剩余回合、执行状态、目标对象和自定义数据）。

**字段 (22):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | 唯一标识 ID。 |
| <code>handler</code> | <code>string</code> | 回调的名称或 ID。 |
| <code>due_turn</code> | <code>integer</code> | 到期回合的数值。 |
| <code>remaining_turns</code> | <code>integer</code> | 剩余回合数（数值）。 |
| <code>overdue_turns</code> | <code>integer</code> | 逾期回合数（数值）。 |
| <code>recurring</code> | <code>boolean</code> | 是否开启周期性。 |
| <code>interval_turns</code> | <code>integer</code> | 间隔回合数（数值）。 |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | 对应所属方的配置项。 |
| <code>owner_mod_id</code> | <code>string</code> | 所属方 Mod ID。 |
| <code>actor_kind?</code> | <code>&#x27;character&#x27;&#124;&#x27;item&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;vehicle&#x27;</code> | 对应角色类型的配置项。 |
| <code>actor_character_id?</code> | <code>integer</code> | 角色 ID的数值。 |
| <code>actor_item_uid?</code> | <code>integer</code> | 角色物品唯一编号的数值。 |
| <code>actor_item_pending</code> | <code>boolean</code> | 是否开启角色物品待定。 |
| <code>actor_monster_uid?</code> | <code>integer</code> | 角色怪物唯一编号的数值。 |
| <code>actor_monster_pending</code> | <code>boolean</code> | 是否开启角色怪物待定。 |
| <code>actor_vehicle_uid?</code> | <code>integer</code> | 角色载具唯一编号的数值。 |
| <code>actor_vehicle_pending</code> | <code>boolean</code> | 是否开启角色载具待定。 |
| <code>participants</code> | <code>table&lt;string, CcbPlatformTaskParticipantDescriptor&gt;</code> | 参与者键值表。 |
| <code>payload_version</code> | <code>integer</code> | 附加数据版本的数值。 |
| <code>handler_available</code> | <code>boolean</code> | 是否开启回调可用。 |
| <code>payload_current</code> | <code>boolean</code> | 是否开启附加数据当前。 |
| <code>payload</code> | <code>table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> | 附加数据键值表。 |

#### `CcbPlatformTaskPage` {#ccbplatformtaskpage}

<!-- ccb-lua-class:CcbPlatformTaskPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13206</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13206)

查询定时任务列表时返回的分页结果，包含任务数组 `items` 和是否被截断的标志 `truncated`。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbPlatformTaskSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

#### `CcbPlatformTaskParticipantDescriptor` {#ccbplatformtaskparticipantdescriptor}

<!-- ccb-lua-class:CcbPlatformTaskParticipantDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13173</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13173)

定时任务中某个参与实体的持久身份描述（角色 ID、物品/怪物/载具编号及是否待重连）。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;&#124;&#x27;item&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;vehicle&#x27;</code> | 对应类型的配置项。 |
| <code>character_id?</code> | <code>integer</code> | 角色 ID的数值。 |
| <code>item_uid?</code> | <code>integer</code> | 物品唯一编号的数值。 |
| <code>monster_uid?</code> | <code>integer</code> | 怪物唯一编号的数值。 |
| <code>vehicle_uid?</code> | <code>integer</code> | 载具唯一编号的数值。 |
| <code>pending</code> | <code>boolean</code> | 是否开启待定。 |

#### `PlatformCanvasOptions` {#platformcanvasoptions}

<!-- ccb-lua-class:PlatformCanvasOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13281</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13281)

创建自定义画布窗口（`ccb.presentation.canvas`）时的标题、宽高、帧率与退出开关配置。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | 窗口标题。 |
| <code>width?</code> | <code>integer</code> | 窗口逻辑宽度（像素）。 |
| <code>height?</code> | <code>integer</code> | 窗口逻辑高度（像素）。 |
| <code>fps?</code> | <code>integer</code> | 目标刷新帧率。 |
| <code>allow_quit?</code> | <code>boolean</code> | 是否允许玩家直接关闭窗口退出。 |
| <code>music?</code> | <code>string</code> | 打开窗口时可选播放的背景音乐。 |

#### `PlatformChoice` {#platformchoice}

<!-- ccb-lua-class:PlatformChoice -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13267)

`ccb.presentation.choose` 菜单里的单个选项，可设置编号 `id`、文字 `label`、说明和是否禁用。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position?</code> | <code>Tripoint</code> | 选项在菜单中的顺序位置。 |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>label</code> | <code>string</code> | 界面上显示的按钮或选项文字。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>enabled?</code> | <code>boolean</code> | 是否启用。 |

#### `PlatformTextInputOptions` {#platformtextinputoptions}

<!-- ccb-lua-class:PlatformTextInputOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13274)

`ccb.presentation.input_text` 输入框配置（默认文字、提示语、宽度、长度上限与仅限数字开关）。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>initial?</code> | <code>string</code> | 输入框里预先填好的默认文字。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>width?</code> | <code>integer</code> | 宽度。 |
| <code>max_length?</code> | <code>integer</code> | 允许输入的最大字符长度。 |
| <code>only_digits?</code> | <code>boolean</code> | 设为 `true` 时只允许输入数字。 |

#### `PlatformInteractionNumberInputResult` {#platforminteractionnumberinputresult}

<!-- ccb-lua-class:PlatformInteractionNumberInputResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13508</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13508)

交互服务数字输入框的返回结果，先看 `cancelled` 再读 `value`。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>cancelled</code> | <code>boolean</code> | 是否开启`cancelled`。 |
| <code>value</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |

#### `PlatformInteractionTextInputOptions` {#platforminteractiontextinputoptions}

<!-- ccb-lua-class:PlatformInteractionTextInputOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13490</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13490)

交互服务文本输入框的配置表（默认值、说明文字、输入框标识与宽度）。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>default?</code> | <code>string</code> | 默认的名称或 ID。 |
| <code>description?</code> | <code>string&#124;fun():string</code> | 可读说明文字。 |
| <code>identifier?</code> | <code>string&#124;fun():string</code> | 对应标识符的配置项。 |
| <code>width?</code> | <code>integer</code> | 宽度。 |
| <code>width_text?</code> | <code>string</code> | 宽度文本。 |

#### `PlatformInteractionTextInputResult` {#platforminteractiontextinputresult}

<!-- ccb-lua-class:PlatformInteractionTextInputResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13497</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13497)

交互服务文本输入框的返回结果，先看 `cancelled` 再读 `value`。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>cancelled</code> | <code>boolean</code> | 是否开启`cancelled`。 |
| <code>value</code> | <code>string</code> | 操作成功时返回的具体结果数据。 |
