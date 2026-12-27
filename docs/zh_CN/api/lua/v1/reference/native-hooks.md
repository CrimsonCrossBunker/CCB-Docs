---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.native-hooks
title: 钩子进阶与工具库
language: zh_CN
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/ccb_hooks.lua
- data/lua/types/ccb_hooks.d.lua
- data/lua/std/table.lua
- data/lua/std/math.lua
- data/lua/std/variables.lua
- data/lua/std/task_migrations.lua
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- ccb_hooks
- hooks.define
- hooks.override
source_queries:
- MAX_DEPTH
- hooks_frozen
source_fingerprint: 2de7a14b05fbb95a31d15071f83d70e879e481428b19c913ec4bb1c5a820d626
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e866e7fcef93beeb8eabd656a8c24393dfe681fb34080b3dba445369af9b22e0
prerequisites:
- api.lua.platform-v1.lifecycle-and-architecture
- api.lua.v1.reference.runtime-and-events
depends_on: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/native-hooks/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/native-hooks/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/native-hooks/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/native-hooks/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
- path: data/lua/std/table.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/table.lua
- path: data/lua/std/math.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/math.lua
- path: data/lua/std/variables.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/variables.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.native-hooks%29%3A+&body=Document+ID%3A+api.lua.v1.reference.native-hooks%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 钩子进阶与工具库

当你的 Mod 需要向其他 Mod 暴露安全的可扩展接口，或者在不复制原版文件的前提下叠加修改原版世界逻辑时，直接引入内置跨 Mod 钩子模块 `require("ccb_hooks")` 与四个纯 Lua 标准工具库 `require("std.<模块>")`。

```lua
local hooks = require("ccb_hooks")
```

声明式对话与侧边栏 Widget 规则详见 [对话条件与动作列表](declarative-dialogue.md)；引擎内置的 62 个 C++ 同步钩子清单详见 [游戏事件列表](../hooks-reference.md)；旧版 Mod 改造实操详见 [旧版 Mod 迁移指南](../cookbook/native-hooks-migration.md)。

---

## 钩子系统运行机制

### 冻结时机与优先级规则

CCB 中存在两套分工明确的钩子排序机制：

1. **跨 Mod 钩子（`require("ccb_hooks")`）——按 Mod 依赖拓扑排序**：
    - **仅限加载期注册**：所有 `hooks.define`、`hooks.override`、`hooks.wrap` 与 `hooks.on` 必须在 `main.lua` 加载期执行。在全部 Mod 加载完毕、触发 `character_ready` / `world_ready` 之前，引擎发出 `hooks_frozen` 信号并永久冻结钩子表；冻结后再注册或冻结前提前调用钩子都会直接抛错。
    - **拓扑胜出与洋葱包裹**：引擎根据激活 Mod 的依赖关系构图拓扑排序。下游依赖方 Mod 的 `override` 自动覆盖上游基础 Mod（同一 Mod 内 `override` 优先于 `define`，同级按注册先后）。`hooks.wrap` 则从下游到上游由外向内包裹成洋葱链（`最下游扩展 Mod -> 中间 Mod -> 基础 Mod run`）。`hooks.on` 事件监听器按从上游到下游的拓扑顺序依次触发。
    - **兄弟冲突检测与递归保护**：若两个互不依赖的兄弟 Mod 同时覆写同一钩子，引擎会在日志中记录冲突警告并建议改用 `hooks.wrap`。单次调用链最大递归深度为 `64`，超限时抛出完整调用栈以防死循环。
2. **原生引擎钩子（`ccb.runtime.hook(name, handler_id, { priority = 0 })`）——按整数优先级排序**：
    - 用于挂载 C++ 核心暴露的 62 个同步切面（如 `on_avatar_fatal`、`on_creature_melee_attacked`）。`priority` 为有符号整数（默认 `0`），数值越大越先运行；相同优先级保持 Mod 加载顺序与订阅顺序。

### 命名规范与参数校验

每个 `ccb_hooks` 钩子 ID 必须匹配正则 `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`，且冒号前的命名空间必须与定义该钩子的 Mod 官方规范前缀一致：

| 运行时 `mod_id` | 规范前缀 | 运行时 `mod_id` | 规范前缀 |
| --- | --- | --- | --- |
| `ccb` | `dda` | `desertpack` | `desert_region` |
| `mindovermatter` | `mom` | `perk_melee_system` | `perk_melee` |
| `xedra_evolved` | `xedra` | `xedra_evolved_innawoods` | `xedrawood` |
| `Isolation_Protocol` | `isolation_protocol` | 其他任意 Mod ID | 全小写化后的 `mod_id` |

`hooks.define` 中的 `params` 表声明每个参数的预期类型。在开发者校验模式（`dev_mode`）下，引擎会在 `hooks_frozen` 时将 `params` 编译为高速运行时校验器，传入类型不符或漏传必填项会立刻报错：

- **基础与容器类型**：`"any"`（任意非 `nil` 值）、`"nil"`、`"boolean"`（或 `"bool"`）、`"number"`、`"integer"`（或 `"int"`）、`"string"`、`"table"`、`"function"`、`"userdata"`、`"null"`（`NullValue`）。
- **活体句柄类型**：`"handle"`（或 `"game_handle"`）、`"creature"`、`"character"`（含主角与 NPC）、`"avatar"`、`"npc"`、`"monster"`、`"item"`、`"vehicle"`、`"vehicle_part"`、`"camp"`。
- **平台强类型值**：`"point"`（二维坐标）、`"tripoint"`（三维坐标）、`"coord"`（二维或三维坐标）、`"duration"`（或 `"time_duration"`）、`"time_point"`、`"game_id"`、`"unit"`（或 `"unit_value"`）、`"zone"`（`ZoneToken`）。
- **可选与联合语法**：末尾加 `?` 表示可选（如 `"integer?"`）；用 `|` 拼接联合类型（如 `"character|monster?"`）；也可写完整表 `{ type = "integer", required = false }`。无参数钩子传空表 `{}`。

### 三种钩子类型对比

| 钩子种类 (`kind`) | 触发函数 | `when` 条件语义 | 支持 `wrap` | 纯度限制与典型用途 |
| --- | --- | --- | --- | --- |
| `"action"` | `hooks.call(id, p?, opts?)` | 可选；**仅在显式调 `hooks.query(id, p)` 时求值**，绝不自动短路 `hooks.call` | 支持 | 允许修改世界状态、掷随机数、发消息、排程任务 |
| `"query"` | `hooks.query(id, p?, opts?)` | 可选；为假时直接短路返回，跳过 `run` | 支持 | **严格只读**：禁止随机数、发消息、改变量/状态与排程任务 |
| `"event"` | `hooks.emit(id, p?)` | 禁止定义 `when` 与 `run` | 不支持（改用 `hooks.on`） | 一对多同步通知，所有监听器按拓扑顺序依次执行 |

---

## 跨 Mod 钩子接口手册

### 定义与扩展钩子

```lua
local hooks = require("ccb_hooks")

-- 在 main.lua 加载期（hooks_frozen 之前）声明归属当前 Mod 规范前缀的动作钩子
hooks.define {
    id = "my_mod:camp.heal_tick",
    kind = "action",
    params = { actor = "character", amount = "integer?" },
    -- when 为纯只读前置条件：校验活体角色句柄尚未因死亡或卸载失效
    when = function(p) return p.actor:is_valid() end,
    -- amount 省略时默认恢复 5 点（注意 hooks.call 不会自动执行 when，调用前需显式 query 或在内部核验）
    run = function(p) return p.amount or 5 end,
}

-- 用洋葱中间件在原有恢复量上叠加 +2，可与其他兄弟扩展 Mod 无冲突共存
hooks.wrap("my_mod:camp.heal_tick", function(next_fn, p)
    p.amount = (p.amount or 5) + 2
    return next_fn(p)
end)
```

#### `hooks.define(spec)`

在加载期声明一个归属当前 Mod 的新钩子。

- **参数**
    - `spec.id`（`string`）— 必填，带当前 Mod 规范前缀的钩子 ID。
    - `spec.kind`（`'action'|'query'|'event'`）— 必填，钩子类型。
    - `spec.params`（`table`）— 必填，参数类型声明表（无参数传 `{}`）。
    - `spec.when`（`fun(p: table): boolean`，可选）— 纯只读前置条件函数；`event` 类型不可设置。
    - `spec.run`（`fun(p: table): ...`）— `action` 与 `query` 必填的主体实现函数；`event` 类型不可设置。

#### `hooks.override(id, spec)`

在加载期覆写已有 `action` 或 `query` 钩子的 `when`、`run` 或两者。

- **参数**
    - `id`（`string`）— 目标钩子 ID（若到 `hooks_frozen` 时仍无任何 Mod 定义该 ID，引擎会报错阻止启动）。
    - `spec`（`{ when?: fun(p): boolean, run?: fun(p): ... }`）— 至少提供 `when` 或 `run` 之一；未提供的部分自动沿用低优先级提供方的实现。

#### `hooks.wrap(id, fn)`

在加载期为已有 `action` 或 `query` 钩子包裹一层洋葱中间件，多个兄弟 Mod 可无冲突叠加。

- **参数**
    - `id`（`string`）— 目标 `action` 或 `query` 钩子 ID。
    - `fn`（`fun(next_fn: fun(p: table): ..., p: table): ...`）— 包裹函数；调用 `next_fn(p)` 进入下一层提供方。

#### `hooks.on(id, fn)`

在加载期向 `event` 类型钩子订阅一个监听器。

- **参数**
    - `id`（`string`）— 目标 `event` 钩子 ID。
    - `fn`（`fun(p: table)`）— 事件触发时接收参数表 `p` 的监听回调。

### 调用查询与状态自检

```lua
local hooks = require("ccb_hooks")

-- 在 hooks_frozen 之后先确认目标钩子已有提供方注册，适合做可选联动 Mod 兼容
if hooks.provider_info("my_mod:camp.heal_tick") ~= nil then
    -- 对 action 钩子显式调用 hooks.query，可在只读纯度守卫下先行评估其 when 前置条件
    if hooks.query("my_mod:camp.heal_tick", { actor = avatar }, { optional = true }) then
        -- 条件通过后再触发可写 hooks.call 执行完整洋葱包装链
        hooks.call("my_mod:camp.heal_tick", { actor = avatar, amount = 8 })
    end
end
```

#### `hooks.call(id, p, opts)`

在 `hooks_frozen` 之后执行一个 `action` 钩子（若目标为 `query` 钩子则自动委托给 `hooks.query`；不可用于 `event` 钩子）。注意它**不会**因 `when` 为假而跳过 `run`。

- **参数**
    - `id`（`string`）— 目标钩子 ID。
    - `p`（`table`，可选）— 参数表，传 `nil` 时自动视为空表 `{}`。
    - `opts`（`{ optional?: boolean }`，可选）— `optional = true` 时，若目标未注册则静默返回 `nil`。
- **返回值**
    - 原样透传胜出 `run` 链的全部返回值。

#### `hooks.query(id, p, opts)`

在只读纯度守卫保护下求值 `query` 钩子（先跑 `when`，通过后再跑 `run` 链），或单独评估 `action` 钩子的 `when` 预览条件（若该 `action` 未设 `when` 则返回 `true`）。

- **参数**
    - `id`（`string`）— 目标 `query` 或 `action` 钩子 ID。
    - `p`（`table`，可选）— 参数表。
    - `opts`（`{ optional?: boolean }`，可选）— `optional = true` 时，若目标未注册则静默返回 `false`。
- **返回值**
    - 返回查询结果（布尔值或只读计算值）。期间若触发随机数、消息、状态写入或任务调度则立即抛错。

#### `hooks.emit(id, p)`

同步广播一个 `event` 钩子，按拓扑顺序依次调用所有通过 `hooks.on` 注册的监听器。

- **参数**
    - `id`（`string`）— 已定义的 `event` 钩子 ID。
    - `p`（`table`，可选）— 广播载荷表，传 `nil` 时视为空表 `{}`。

#### `hooks.provider_info(id)`

检查指定钩子在 `hooks_frozen` 后是否已注册（替代猜测处理器是否存在的判断），并读取最终胜出的提供方元数据。

- **参数**
    - `id`（`string`）— 钩子 ID。
- **返回值**
    - 未注册或尚未冻结时返回 `nil`；已解析时返回 `{ owner_mod_id, when_owner_mod_id, run_owner_mod_id, single_state, kind }`。此外可在命令行运行 `ccb_headless --list-hooks --json` 导出全部已注册钩子、胜出链与冲突报告。

### 延时与周期调度

```lua
local hooks = require("ccb_hooks")

-- 排程 10 回合后执行一次：args.actor 中的活体 GameHandle 会自动抽离持久化并在到期时重绑还原
hooks.schedule(10, "my_mod:camp.heal_tick", { actor = avatar, amount = 6 })

-- 在加载期注册每 60 回合触发一次的角色级持久化周期任务
hooks.every {
    id = "my_mod:camp.heal_tick",
    scope = "character",
    interval = 60, -- 触发间隔（单位：回合，最小钳位为 1）
    deact_key = "my_mod_stop_heal", -- 该状态键为真值时停止后续周期（run 返回 false 不会取消排程）
    avatar_only = true, -- 默认 true，仅在主控角色身上运行
}
```

#### `hooks.schedule(turns, hook_id, args, opts)`

通过持久化 `__ccb_hook_task` 排程跨回合钩子调用（不可在 `hooks.query` 内调用）。

- **参数**
    - `turns`（`number`）— 有限延迟回合数，内部向下取整并至少钳位为 `1` 回合。
    - `hook_id`（`string`）— 目标钩子 ID（允许跨 Mod 调度其他 Mod 的钩子）。
    - `args`（`table`，可选）— 持久化参数表。**若 `args.actor` 或 `args.target` 为活体 `GameHandle`，会自动抽离为稳定身份持久化并在触发时重绑还原**；其他键名下不可直接存放 `GameHandle`。
    - `opts`（`table`，可选）— 支持 `scope`（有 `actor` 时默认 `"character"`，否则默认 `"world"`）、`actor`（显式主体句柄）、`participants`（额外命名参与方句柄表）与 `interval_turns`（底层重复间隔）。
- **返回值**
    - 返回持久化整数 `task_id`。

#### `hooks.every(spec)`

在加载期注册持久化周期钩子任务，分世界与角色两种作用域。

- **参数（`CcbHookEveryOptions`）**
    - `spec.id`（`string`）— 必填，周期触发的目标钩子 ID。
    - `spec.scope`（`'world'|'character'`）— 必填，任务作用域。
    - `spec.interval`（`integer | fun(p: table): integer`）— 必填，固定回合数或每次返回下一轮间隔回合数的函数（至少钳位为 `1`）。
    - `spec.start_key`（`string`，可选，仅 `world`）— 标记世界周期任务已首次启动的状态键（默认 `"__ccb_every_started:" .. spec.id`），防止每次读档重复排程。
    - `spec.deact_key`（`string`，可选）— 停用开关状态键（同时检查 `ccb.state` 与原生全局变量；为真值时停止后续触发）。注意钩子 `run` 返回 `false` **不会**中止后续周期，须使用 `deact_key` 或 `stop_when`。
    - `spec.stop_when`（`fun(p: table): boolean`，可选，仅 `world`）— 每次触发后评估，返回真值时停止后续周期排程。
    - `spec.args`（`table`，可选，仅 `world`）— 每次世界周期触发时注入的静态参数表。
    - `spec.legacy_due_key`（`string`，可选，仅 `character`）— 兼容继承旧存档中的 `__ccb_recurring_<uint64>` 到期键。
    - `spec.avatar_only`（`boolean`，可选，仅 `character`）— **默认 `true`**（仅在主角身上运行）；设为 `false` 时对所有角色生效。

---

## 内置标准工具库

`data/lua/std/` 下提供四个零外部依赖的官方辅助模块，在任意脚本中直接 `require` 即可使用。

### 表操作工具库

通过 `local tutil = require("std.table")` 引入，包含全部 6 个纯表处理函数：

```lua
local tutil = require("std.table")

local copy = tutil.shallow_copy({ a = 1 })                   -- 创建单层浅拷贝新表（传 nil 时安全返回 {}）
local cfg = tutil.merge_missing({ a = 1 }, { a = 9, b = 2 }) -- 仅补齐缺失键 b = 2，保留已有键 a = 1 不被覆盖
local arr = tutil.extend({ "x" }, { "y", "z" })              -- 按顺序原位追加到末尾：{ "x", "y", "z" }
```

- **`shallow_copy(tbl)`**：返回 `tbl` 的单层浅拷贝新表；若 `tbl` 为 `nil` 或非 `table`，安全返回空表 `{}`。
- **`merge_missing(dst, src)`**：仅当 `dst[k] == nil` 时把 `src[k]` 补进 `dst`（不覆盖已有值），原位修改并返回 `dst`。
- **`merge_into(dst, src)`**：把 `src` 中所有键值复制到 `dst`（覆盖同名键），原位修改并返回 `dst`。
- **`extend(dst, list)`**：按 `1..#list` 顺序将 `list` 数组元素追加到 `dst` 末尾，原位修改并返回 `dst`。
- **`contains(list, target)`**：线性扫描 `1..#list`，存在 `list[i] == target` 时返回 `true`，否则（含非表输入）返回 `false`。
- **`is_empty(tbl)`**：当 `tbl` 不是表或没有任何键值对（`next(tbl) == nil`）时返回 `true`。

### 数学与时间工具库

通过 `local mutil = require("std.math")` 引入，包含全部 6 个数值、距离与日历时间函数：

```lua
local mutil = require("std.math")

local next_val = mutil.apply_op(10, 3, "+=")             -- 按运算符累加：13（op 为 nil 或 "=" 时直接赋新值）
local dist = mutil.rl_dist(pos_a, pos_b)                 -- 同 z 层二维切比雪夫距离（跨层或空值返回哨兵 999999）
local to_dawn = mutil.time_until_named("sunrise", false) -- 距离下次日出还剩多少回合（单位：turns）
```

- **`apply_op(cur, val, op?)`**：执行算术赋值运算。`op` 为 `"="` 或 `nil` 时返回 `val`；支持 `"+="`、`"-="`、`"*="`、`"%="` 与 `"/="`（其余运算符走除法 `cur / val`）。
- **`round_half_away(v)`**：四舍五入到最近整数，半值向远离零的方向取整（如 `2.5 -> 3`，`-2.5 -> -3`）。
- **`clamp(v, lo, hi)`**：将数值 `v` 钳位在闭区间 `[lo, hi]` 内。
- **`rl_dist(a, b)`**：计算两个三维坐标在同一 `z` 层上的二维切比雪夫距离 `max(|dx|, |dy|)`；若任一为空或 `a.z ~= b.z`，返回哨兵值 `999999`。
- **`time_since(point_turns, unit_div?)`**：计算当前回合 `ccb.services.turn()` 减去 `point_turns` 的经过回合数；若传入不为 `1` 的 `unit_div` 则除以该换算因子；`point_turns == nil` 时返回 `-1`。
- **`time_until_named(kind, is_since?)`**：查询距离指定日历时刻的回合数（`is_since == true` 时改为该时刻已过去多少回合，负差值自动加 `86400` 跨日对齐）。`kind` 支持 6 种取值：`"midnight"`、`"noon"`、`"sunset"`、`"sunrise"`、`"night_time"`、`"daylight_time"`。

### 持久化变量工具库

通过 `local vutil = require("std.variables")` 引入，封装了对 `ccb.services.types.id` 与 `ccb.services.variables` 二层结果信封的零样板读写，共导出 11 个函数：

```lua
local vutil = require("std.variables")

-- 安全构造可选联动 Mod 的标志 ID：若该 Mod 未启用则返回 nil 而非抛错中断
local flag = vutil.safe_id("json_flag", "OPTIONAL_MOD_FLAG")
-- 自动解包 services.variables 的二层结果信封，键未设置时回退为默认值 0
local count = vutil.get_num(avatar, "my_counter", 0)
-- 将递增后的计数写回角色实体持久化变量（传 nil 则删除该键）
vutil.set_var("character", avatar, "my_counter", count + 1)
```

- **`safe_id(kind, name)`**：安全调用 `services.types.id(kind, name)`；若 `name` 为空字符串、类型非法或该 ID 未在当前激活 Mod 中注册，返回 `nil` 而非抛错。
- **`global_num(key, default_val?)`**：读取全局数值变量，未设置或读取失败时返回 `default_val`（省略时默认 `0`）。
- **`global_str(key, default_val?)`**：读取全局字符串变量，未设置时返回 `default_val`（省略时默认 `""`）。
- **`get_num(actor, key, default_val?)`**：读取实体 `actor` 上的数值变量，未设置或 `actor == nil` 时返回 `default_val`（省略时默认 `0`）。
- **`get_num_opt(actor, key)`**：读取实体 `actor` 上的数值变量，未设置或 `actor == nil` 时返回 `nil`（适合区分“值为 `0`”与“从未设置”）。
- **`get_str(actor, key, default_val?)`**：读取实体 `actor` 上的字符串变量，未设置或 `actor == nil` 时返回 `default_val`（省略时默认 `""`）。
- **`set_var(scope, actor, key, val)`**：写入或删除持久化变量。`scope == "global"` 时操作全局变量，否则操作 `actor` 实体变量；`val == nil` 时自动移除该键；`val` 为布尔值时自动按原生存档习惯转为 `1` 或 `0`。
- **`var_exists(scope, actor, key)`**：检查 `"global"` 或 `actor` 上的变量键是否已存在，返回 `boolean`。
- **`get_tripoint(scope, actor, key)`**：读取 `"global"` 或 `actor` 上存储的三维坐标变量，不存在时返回 `nil`。
- **`parse_tripoint_if_string(v)`**：若 `v` 已是坐标 `userdata` 则原样返回；若 `v` 是旧存档中的 `"x, y, z"` 或 `"(x, y, z)"` 字符串，正则提取三轴整数并构造 `services.coords.tripoint_abs_ms(x, y, z)` 返回。
- **`adjust_tripoint_axis(scope, actor, key, axis, val, op?)`**：读取已有三维坐标变量（不存在时从 `(0, 0, 0)` 起算），对指定轴 `axis`（`"x"`、`"y"` 或 `"z"`）应用 `std.math.apply_op` 与 `round_half_away` 后写回为 `tripoint_abs_ms`。

### 存档任务迁移工具库

通过 `local tm = require("std.task_migrations")` 引入。**注意：首次 `require` 该模块时会自动执行 `install_default_migrations()`**，安装核心已废弃暗影/回收者任务的静默清理规则与 RC5 存档迁移。共导出 8 个函数与 1 张常量列表：

```lua
local tm = require("std.task_migrations")

-- 读档校验时将旧存档中遗留的定时处理器平滑改写到新的 ccb_hooks 钩子目标
tm.migrate_task("my_mod", "eoc:EOC_OLD_TIMER", "my_mod:timers.on_fire", {
    owner = "my_mod",
    map_args = function(args)
        -- 将旧档中的 "x, y, z" 坐标字符串无损转换为全局绝对地图格 tripoint_abs_ms
        return { target_pos = tm.parse_tripoint_if_string(args.target_pos) }
    end,
})
-- 静默丢弃已彻底删除支线的旧排队任务，避免读档时向玩家弹出失效任务警告
tm.retire_task("my_mod", "eoc:EOC_DELETED_QUEST")
```

- **`migrate_task(old_owner, old_handler, target, opts?)`**：在读档校验阶段将 `(old_owner, old_handler)` 任务重写到新目标。`target` 传钩子 ID 字符串时，会自动把旧任务载荷中的 `payload.vars` 展平，经可选 `opts.map_args(raw_args, task)` 转换后改写为 `{ hook_id = target, args = final_args, owner = opts.owner }`；`target` 也可直接传自定义重写函数或 `nil`。
- **`migrate_world_every(old_owner, old_handler, hook_id, extra_args?, target_owner?)`**：将旧版全局循环任务（如 `"eoc_glob:..."`）迁移到 `hooks.every` 驱动的世界周期钩子，自动合并 `extra_args` 并注入 `__ccb_every_tick = true` 续接周期调度。
- **`retire_task(old_owner, old_handler)`**：在读档时静默丢弃单条已废弃的旧任务，不向玩家弹任何报错。
- **`retire_tasks(entries)`**：批量静默退役形如 `{ { "mod_id", "eoc:OLD_NAME" }, ... }` 的二元组数组。
- **`parse_tripoint_if_string(v)`**：直接转出 `std.variables.parse_tripoint_if_string`，方便迁移脚本就地转换坐标。
- **`install_retired_shadow_reclaimer_tasks()`** / **`install_rc5_task_migrations()`** / **`install_default_migrations()`**：安装内置的 `RETIRED_SHADOW_RECLAIMER_TASKS`（共 39 条暗影/回收者旧处理器条目）与核心旧档救援规则（模块加载时已自动调用，无需手动重调）。

---

## 领域公式与阶段回调

并非所有逻辑都走 `ccb_hooks`。内容定义（魔法、附魔、武术、物品、地形）上的高频计算与生命周期回调直接绑定到 `ccb.runtime.handler(id, fn)`；若希望下游 Mod 也能扩展某个内容回调，只需在该 `handler` 内转调一次 `hooks.call` 或 `hooks.query`。

### 魔法与法术数值公式

在 `define_magic_type` / `MagicType` 或单法术覆写 `define_spell` / `Spell` 上绑定处理器 ID，查找优先级为 **单法术覆写 → 所属 `magic_type` → 引擎默认公式**：

```lua
local ccb = require("ccb")

-- 注册施法经验公式：必须返回 [0, 2147483647] 闭区间内的有限非负整数
ccb.runtime.handler("my_cast_xp", function(ctx)
    return math.min(2147483647, math.max(0, math.floor((ctx.input or 0) * 1.5)))
end)

-- 在 *.data.lua 中绑定魔法体系统一公式与施法失败折算比例
ccb.content.define_magic_type {
    id = "my_sorcery",
    casting_xp_formula = "my_cast_xp",
    failure_cost_fraction = 0, -- 施法失败时不扣除能量消耗（默认 0）
    failure_experience_fraction = 0.2, -- 施法失败仍获得 20% 施法经验（默认 0.2）
}
```

- **公式载荷与返回值边界**：
    - `get_level_formula`（`phase = "level_for_experience"`，含 `experience`）、`exp_for_level_formula`（`phase = "experience_for_level"`，含 `level`）与 `casting_xp_formula`（`phase = "casting_experience"`）：均接收 `{ magic_type_id, spell_id, phase, input, caster, ... }`，必须返回 `[0, 2147483647]` 范围内的有限非负数。
    - `failure_chance_formula`（`phase = "failure_chance"`）：必须返回 `[0.0, 1.0]` 闭区间内的有限浮点数。
    - 失败惩罚：`define_magic_type` 提供 `failure_cost_fraction`（默认 `0`）与 `failure_experience_fraction`（默认 `0.2`），`MagicType` 构建器额外支持动态 `:failure_cost(id)`、`:failure_experience(id)`，以及失败副作用回调 `on_failure`（接收 `{ magic_type_id, spell_id, caster }`）。

### 附魔动态修正与感知

`ccb.content.Enchantment` 的回调会在读档角色重建阶段（`world_ready` 之前）运行，因此必须通过脱离态输入声明所需数据：

```lua
local ccb = require("ccb")

-- 附魔数值处理器会在读档角色重建期（world_ready 之前）求值，仅可读取已声明的脱离态输入
ccb.runtime.handler("my_ench_speed_mult", function(ctx)
    -- 每级闪避技能提供 +0.02 速度加成（未学该技能时回退为 0）
    return (ctx.skills["dodge"] or 0) * 0.02
end)

-- 通过 load_skills 显式声明依赖 "dodge"，确保读档重建阶段 ctx.skills["dodge"] 已提前注入
ccb.content.add(ccb.content.Enchantment { id = "ENCH_AGILE_STEP", native_modifier_order = true }
    :value("SPEED", { add_handler = "my_ench_speed_mult", load_skills = { "dodge" } }))
```

- **数值修正槽位**：`:value(slot, opts)`、`:incoming_damage(type, opts)`、`:melee_damage(type, opts)`、`:post_armor_damage(type, opts)` 支持 `add_handler` 与 `multiply_handler`；提供 `load_skills`（仅读 `ctx.stats` 时传 `{}`）或 `load_spell_levels` 即可开启读档重建期求值。
- **激活与特殊感知**：顶层 `condition_handler`（配合 `load_character_inputs` 读取 `ctx.character_inputs`）控制附魔何时激活；`:vision(opts)` 支持 `distance_handler`、`condition_handler` 与 `target_inputs`（读取 `ctx.target_inputs`）。当设置 `item_instance = true` 时，不允许绑定动态数值和视野距离处理器。

### 武术流派与招式阶段

流派与招式分别支持阶段后置回调与战术规划处理器：

```lua
local ccb = require("ccb")

-- 格挡阶段后置回调：在原生流派格挡 Buff 结算完毕后同步触发
ccb.runtime.handler("my_style_on_block", function(ctx)
    -- 操作 ctx.character（GameHandle）前先用 :is_valid() 确认角色在本次受击结算后依然存活有效
    if not ctx.character:is_valid() then return end
end)

-- 在 *.data.lua 中绑定（或在 main.lua 用 MartialArt 构建器的 :on("block", id)）
ccb.content.set_martial_art_handler("style_my_guard", "block", "my_style_on_block")
```

- **流派 11 个 `CcbMartialArtPhase` 阶段**：`"static"`、`"move"`、`"pause"`、`"hit"`、`"attack"`、`"dodge"`、`"block"`、`"gethit"`、`"miss"`、`"crit"`、`"kill"`，均在原生阶段 Buff 结算后触发。
- **招式回调槽位**：`define_technique` 支持目标条件 `when`（`CcbTechniqueCombatContext -> boolean`）与连击单次后置 `on_apply`（`CcbTechniqueApplicationContext`）；`Technique` 构建器支持 `active_when`（`CcbTechniqueConditionPayload -> boolean`）、`cooldown_duration`、`charge_damage`（钳位 `1..max_multiplier`）、`grapple_plan`（返回 `CcbTechniqueGrapplePlan`）及 `position_plan`（返回 `CcbTechniquePositionPlan`）。

### 内容直绑交互回调

| 领域 | 定义字段或构建器方法 | 回调载荷与返回值约定 |
| --- | --- | --- |
| **法术命中与条件** | `impact_handler` / `:lua_impact(id)`、`caster_when`、`target_when` | 每个有效命中格接收 `{ caster, target_creature?, spell, target, level }`；两个 `when` 返回 `boolean` |
| **检视地形或家具** | `examine_handler` / `:on_examine(id)` | `{ target_kind, target_id, terrain_id, furniture_id, character, position }` |
| **陷阱触发** | `TrapDefinition:on_trigger(id)` | `{ trap_id, position, creature?, trigger_kind }`；返回 `true` 继续原生陷阱动作，返回 `false`/`nil` 表示已由 Lua 接管 |
| **物品交互与轮询** | `:on_use`、`:on_tick`、`:on_consume` | `{ item, character?, position }`（`on_use` 返回消耗充能/行动值；`on_tick` 返回正整数保留策略） |
| **成瘾发作策略** | `AddictionType:tick_policy(id)` | `{ addiction_type_id, intensity, sated_turns, character }`，必须返回 `boolean` |
| **任务生命周期** | `MissionDefinition:start_with` / `finish_with` / `fail_with`、`complete_when` | 阶段回调接收 `{ mission = MissionToken, mission_type, phase, character, giver? }`；`complete_when` 为只读判断 |
| **载具部件激活** | `VehiclePart { on_activate = id }` | `{ part_id, part_index, character, vehicle, mount }` |
| **大地图地形与地点** | `on_entry`、`on_exit`、`condition_handler`、`on_place` | 坐标均为 `abs_omt`；特殊地点 `condition_handler` 必须返回 `boolean` |
| **文本片段检视** | `SnippetCategory` 条目 `on_examine = id` | `{ snippet_id, category_id, item_type_id, character }` |

---

## 内置世界事件钩子

原版核心 `dda` 脚本已将传送门风暴、LIXA 空间走廊展开和营地围墙完工等流程封装为公开的 `ccb_hooks`，扩展 Mod 可直接用 `hooks.wrap` 或 `hooks.override` 定制：

| 内置 Hook ID | 类型 | 参数契约 | 用途说明 |
| --- | --- | --- | --- |
| `dda:portal_storm.start` / `stop` | `"action"` | `{ actor = "creature?" / "character?" }` | 启动或结束传送门风暴 |
| `dda:portal_storm.begin_early` / `finish_early` | `"action"` | `{ actor = "character?" }` | 风暴提前预警与风暴中心选点 |
| `dda:portal_storm.worsen` / `cycle` | `"action"` | `{ actor = "character?" }` | 提升风暴强度等级或执行周期轮询 |
| `dda:portal_storm.cycle_interval` | `"action"` | `{}` | 计算下一次风暴轮询间隔（内部调用随机数，故为 `action`） |
| `dda:portal_storm.end_due` | `"action"` | `{ actor = "character?" }` | 风暴定时结束回调入口 |
| `dda:lixa_hallway.unfold_hallway` | `"action"` | `{ actor = "character", stage = "integer" }` | 按阶段延时展开 LIXA 异常走廊 |
| `dda:mission_construction.finish_isherwood_wall` | `"action"` | `{ actor = "character?" }` | 农场围墙建设延时完工回调 |

<details>
<summary>给引擎开发者：展开查看双路径快速分发与句柄重绑内部实现</summary>

- **同虚拟机零边界快速路径**：若某个钩子最终胜出的 `when`、`run` 及全部 `wrappers`（或 `event` 的全部 `listeners`）均位于调用方同一个 `sol::state`（`single_state == true`），`ccb_hooks.lua` 会在 `hooks_frozen` 时原地预编译成纯 Lua 闭包链，运行期调用零 C++ 跨界开销。
- **跨虚拟机槽位分发**：当提供方跨越多个 Mod `sol::state` 时，C++ `HookRegistry` 按整数 `slot_id` 编组参数并推进 `next(p)` 游标；两条路径共享 `max_hook_depth = 64` 递归上限。
- **延时句柄无损重绑**：`hooks.schedule` 检测同时具备 `.is_valid` 方法与 `.identity_generation` 属性的 `userdata`，将 `actor` 与 `target` 提升至底层任务的 `actor_handle` 与 `participant_handles`；到期触发时由 C++ 以 `HookReboundHandle` 形式重新注入 `p`，全程不污染持久化 `task.payload`。
- **只读纯度守卫**：`native.with_purity` 在 `hooks.query` 跨状态或开发模式求值期间，从 C++ 侧直接拦截 `services.random.*`、`services.message*`、`services.variables.set*`、`ccb.state.*.set`、`ccb.tasks.*` 与 `hooks.schedule`。

</details>
