---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.native-hooks
title: 原生 Hook 引擎、标准库模块与领域处理器参考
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
translation_source_fingerprint: 0b749f2fee34b5f1bfbc5353eee5192992b560c013bab7ec13743edc7b7be70d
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

# 跨 Mod 钩子工具（`require("ccb_hooks")`）与常用标准库

想让自己的 Mod 安全地给别人留“插口”，或者在不复制原版脚本的前提下改动别人的逻辑？直接引入纯 Lua 工具包 `ccb_hooks` 就行：

```lua
local hooks = require("ccb_hooks")
```

声明式对话与侧边栏 Widget 条件请参阅 [声明式对话与 Widget 规则参考](./declarative-dialogue.md)；自动生成的全部 62 个引擎事件钩子清单请参阅 [原生 Hooks 与事件字典](../hooks-reference.md)。

---

## 1. 三条基本规则

1. **只能在加载期注册**：所有 `hooks.define`、`hooks.override`、`hooks.wrap` 和 `hooks.on` 都要在 `main.lua` 执行期间写完。全部 Mod 加载完毕、进入世界（触发 `character_ready` / `world_ready`）**之前**，引擎会发出 `hooks_frozen` 信号并锁定注册表；之后再修改会立刻报错。
2. **按依赖决定谁覆盖谁**：两个 Mod 都修改同一个 Hook 时，依赖下游的 Mod 胜出；用 `hooks.wrap` 注册的包裹函数会从外到内套成洋葱链（`顶层 Mod -> 中间 Mod -> 基础 Mod`）。如果两个没有依赖关系的兄弟 Mod 同时改写同一个 Hook，引擎会提示冲突并建议改用 `hooks.wrap`。
3. **最大递归深度为 `64`**：防止 Hook 之间死循环互调；超出上限会报错并打印完整调用链。

### 合法 Hook ID 与官方前缀

Hook ID 必须匹配 `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`，且冒号前的名字必须与当前 Mod 的规范前缀一致：

| 运行时 `mod_id` | 官方前缀 |
| --- | --- |
| `ccb` | `dda` |
| `mindovermatter` | `mom` |
| `xedra_evolved` | `xedra` |
| `Isolation_Protocol` | `isolation_protocol` |
| `desertpack` | `desert_region` |
| `perk_melee_system` | `perk_melee` |
| `xedra_evolved_innawoods` | `xedrawood` |
| 其他 Mod ID | 小写化后的 `mod_id` |

---

## 2. 三种 Hook 类型怎么选？

| 类型 (`kind`) | 调用方式 | `when` 预览条件 | 能不能 `wrap` | 适合做什么 |
| --- | --- | --- | --- | --- |
| `"action"` | `hooks.call(id, p?, opts?)` | 可选（只用于菜单预览或显式 `hooks.query`） | 可以 | 会改动游戏状态的行为、法术、对话后果 |
| `"query"` | `hooks.query(id, p?, opts?)` | 可选（为假时直接跳过 `run`） | 可以 | 纯只读判断与数值查询 |
| `"event"` | `hooks.emit(id, p?)` | 不允许 | 不允许（改用 `hooks.on`） | 一对多通知事件 |

> **最常见坑**：对 `"action"` 调用 `hooks.call(id, p)` **不会**因为 `when` 返回 `false` 就自动跳过 `run`——这样可以保留 `run` 里的“失败提示”分支。想提前判断能不能执行，请显式调 `hooks.query(action_id, p)`。

---

## 3. `ccb_hooks` 常用函数逐一示例

### 3.1 定义一个新的 Hook（`hooks.define`）

`params` 是**必填**的参数说明表（无参数传 `{}`）。支持 `"any"`、`"nil"`、`"boolean"`、`"number"`、`"integer"`、`"string"`、`"table"`、`"character"`、`"avatar"`、`"npc"`、`"monster"`、`"creature"`、`"item"`、`"vehicle"`、`"point"`、`"tripoint"`、`"coord"`、`"duration"`、`"time_point"`、`"game_id"`、`"unit"`、`"zone"`，也支持可选后缀 `?`、联合类型 `"a|b"` 或 `{ type = "...", required = boolean }`。

```lua
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:camp.heal_tick",
    kind = "action",
    params = { actor = "character", amount = "integer?" },
    when = function(p) return p.actor:is_valid() end,
    run = function(p)
        -- 执行治疗逻辑；未传 amount 时自行给默认值
        local amt = p.amount or 5
        return amt
    end,
}
```

### 3.2 替换（`override`）或包一层（`wrap`）

想彻底换掉原实现（或只换 `when` / `run` 其中一半）用 `override`；只想在原逻辑前后加点料，**优先用 `wrap`**，这样多个扩展 Mod 也能和平叠加：

```lua
hooks.wrap("my_mod:camp.heal_tick", function(next_fn, p)
    p.amount = (p.amount or 5) + 2
    return next_fn(p)
end)

-- 局部覆写：只改 run，会保留低优先级提供方的 when
hooks.override("my_mod:camp.heal_tick", {
    run = function(p) return (p.amount or 5) * 2 end,
})
```

### 3.3 广播与监听事件（`hooks.on` / `hooks.emit`）

```lua
hooks.define { id = "my_mod:storm.changed", kind = "event", params = { active = "boolean" } }

hooks.on("my_mod:storm.changed", function(p)
    ccb.services.message(p.active and "风暴开始了" or "风暴结束了")
end)

hooks.emit("my_mod:storm.changed", { active = true })
```

### 3.4 调用与只读查询（`hooks.call` / `hooks.query`）

- 目标可能没装时，在 `hooks_frozen` **之后**传 `{ optional = true }`：`call` 安全返回 `nil`，`query` 安全返回 `false`（锁定前传仍会报错）。
- **`hooks.query` 禁止改状态**：在它内部调随机数（`services.random.*`）、发消息、写变量、写 `ccb.state`、`tasks.*` 或 `hooks.schedule` 会立刻报错。

```lua
local can_run = hooks.query("my_mod:camp.heal_tick", { actor = avatar }, { optional = true })
if can_run then
    hooks.call("my_mod:camp.heal_tick", { actor = avatar, amount = 8 })
end
```

### 3.5 延时与周期任务（`hooks.schedule` / `hooks.every`）

- **`hooks.schedule(turns, hook_id, args?, opts?)`**：至少延迟 1 回合后触发，允许跨 Mod 调用。
- **自动处理 `actor` 和 `target` 句柄**：你直接把 `args = { actor = char_h, target = mob_h }` 传进去就行；`ccb_hooks` 会自动把这两个句柄从存档参数里拎出来单独绑定，等任务触发时再还原成新鲜有效的句柄。**其他键名里的 `GameHandle` 仍会被拒绝存档。**
- `opts` 支持 `scope`（有角色句柄默认 `"character"`，否则 `"world"`）、`actor`、`participants`、`interval_turns`。

```lua
hooks.schedule(10, "my_mod:camp.heal_tick", {
    actor = avatar,
    amount = 6,
})
```

周期任务用 `hooks.every`：

```lua
hooks.every {
    id = "my_mod:camp.heal_tick",
    scope = "character",
    interval = 60,
    deact_key = "my_mod_stop_heal",
    avatar_only = true,
}
```

- `scope = "world"` 配合 `start_key` / `deact_key` 防止读档重复创建；目标返回 `false` **不会**中止后续周期，要靠 `deact_key` 或 `stop_when` 停下。
- `scope = "character"` 支持固定整数或函数型 `interval`、`legacy_due_key` 兼容旧档，以及 `avatar_only`（默认 `true`）。

### 3.6 查看谁赢了（调试与无头命令）

```lua
local info = hooks.provider_info("my_mod:camp.heal_tick")
if info then
    ccb.services.message("胜出方：" .. info.run_owner_mod_id)
end
```

也可以在命令行直接导出全部已注册 Hook、胜出链条和兄弟冲突：

```sh
ccb_headless --list-hooks --json
```

---

## 4. 纯 Lua 标准库（`require("std.<模块>")`）

CCB 在 `data/lua/std/` 内置了 4 个常用小工具，直接 `require` 就能用：

- **`std.table`**：`shallow_copy(tbl)`、`merge_missing(dst, src)`、`merge_into(dst, src)`、`extend(dst, list)`、`contains(list, target)`、`is_empty(tbl)`。
- **`std.math`**：`apply_op(cur, val, op)`（支持 `"="` / `"+="` / `"-="` / `"*="` / `"/="` / `"%="`）、`round_half_away(v)`、`clamp(v, lo, hi)`、`rl_dist(a, b)`（同层二维切比雪夫距离，跨层或无效返回 `999999`）、`time_since(point_turns, unit_div?)`、`time_until_named(kind, is_since?)`。
- **`std.variables`**：`safe_id(kind, name)`、`global_num(k, default?)`、`global_str(k, default?)`、`get_num(actor, k, default?)`、`get_num_opt(actor, k)`、`get_str(actor, k, default?)`、`set_var(scope, actor, k, val)`、`var_exists(scope, actor, k)`、`get_tripoint(scope, actor, k)`、`parse_tripoint_if_string(v)`、`adjust_tripoint_axis(scope, actor, k, axis, val, op?)`。
- **`std.task_migrations`**：`migrate_task(old_owner, old_handler, target, opts?)`、`migrate_world_every(...)`、`retire_task(old_owner, old_handler)`、`retire_tasks(entries)`（以及模块加载时自动安装的默认迁移 `install_default_migrations()`）。

```lua
local tutil = require("std.table")
local mutil = require("std.math")

local merged = tutil.merge_missing({ a = 1 }, { a = 9, b = 2 }) -- { a = 1, b = 2 }
local clamped = mutil.clamp(120, 0, 100)                        -- 100
```

```lua
local vars = require("std.variables")
local turns = vars.get_num(avatar, "my_counter", 0)
vars.set_var("character", avatar, "my_counter", turns + 1)
```

---

## 5. 直接绑在内容上的回调与魔法数值公式

下列游戏事件可以直接在定义物品/法术/地形时绑定 `ccb.runtime.handler(id, fn)`（需要跨 Mod 扩展时，在回调里转调 `hooks.call` / `hooks.query` / `hooks.emit` 即可）：

| 场景 | 内容定义字段 / 方法 | 回调参数与返回值 |
| --- | --- | --- |
| **法术** | `impact_handler` / `:lua_impact(id)`、`caster_when`、`target_when` | 命中格点：`{ caster, target_creature?, spell, target, level }`；条件返回 `boolean` |
| **检视地形/家具** | `:on_examine(id)` / `examine_handler` | `{ target_kind, target_id, terrain_id, furniture_id, character, position }` |
| **物品** | `:on_use`、`:on_tick`、`:on_consume` | `{ item, character?, position }`（`on_use` 返回消耗行动点；`on_tick` 返回正整数控制保留策略） |
| **成瘾** | `AddictionType:tick_policy(id)` | `{ addiction_type_id, intensity, sated_turns, character }`，必须返回 `boolean` |
| **载具部件** | `VehiclePart { on_activate = id }` | `{ part_id, part_index, character, vehicle, mount }` |
| **大地图地形/特殊地点** | `on_entry`、`on_exit`、`condition_handler`、`on_place` | 地形进出坐标为 `abs_omt`；特殊地点条件须返回 `boolean` |
| **文本片段** | `SnippetCategory` 条目 `on_examine = id` | `{ snippet_id, category_id, item_type_id, character }` |

**法术与魔法体系数值公式**：旧版 JSON 表达式公式已移除，改在 `define_magic_type` / `MagicType`（或单法术 `define_spell` / `Spell` 覆写）上绑定 `get_level_formula`、`exp_for_level_formula`、`casting_xp_formula`、`failure_chance_formula`、`failure_cost`、`failure_experience`、`on_failure`。优先级为“单法术 → `magic_type` → 内置默认公式”。回调须返回单个非负有限数字（等级与经验不超过 `2147483647`；失败率须钳位在 `[0.0, 1.0]`）。

---

## 6. 内置世界事件常用扩展点与实践建议

内置 `dda` 脚本也把传送门风暴、特殊地图展开和任务完工等流程公开成了 Hook，下游 Mod 不用抄一份脚本就能扩展：

| Hook ID | 类型 | 参数 | 说明 |
| --- | --- | --- | --- |
| `dda:portal_storm.start` / `stop` | `"action"` | `{ actor = "creature?" / "character?" }` | 开启或结束传送门风暴 |
| `dda:portal_storm.begin_early` / `finish_early` | `"action"` | `{ actor = "character?" }` | 提前预警与选择风暴中心 |
| `dda:portal_storm.worsen` / `cycle` | `"action"` | `{ actor = "character?" }` | 升级强度或执行周期轮询 |
| `dda:portal_storm.cycle_interval` | `"action"` | `{}` | 返回下一次风暴间隔（含随机，不能用 `query`） |
| `dda:portal_storm.end_due` | `"action"` | `{ actor = "character?" }` | 风暴定时结束入口 |
| `dda:lixa_hallway.unfold_hallway` | `"action"` | `{ actor = "character", stage = "integer" }` | 延时展开 LIXA 走廊 |
| `dda:mission_construction.finish_isherwood_wall` | `"action"` | `{ actor = "character?" }` | 围墙延时完工回调 |

**实用经验**：
- 扩展共享 Hook 时**优先用 `hooks.wrap`**，方便兄弟 Mod 和平叠加。
- 如果间隔计算里要掷骰子（调 `services.random`），声明为 `kind = "action"`。
- 老 Mod 迁移旧 `ccb.tasks.after*` 时，在 `<Mod>/migrations/task_handlers.lua` 里用 `std.task_migrations.migrate_task(old_owner, old_handler, new_hook_id)` 接住旧存档（`dda` 的 `old_owner` 是 `"ccb"`）。

<details>
<summary>给引擎开发者：展开查看双路径分发与句柄重绑细节</summary>

- **同状态快速路径**：若胜出 `when`、`run` 和全部 `wrappers`（或 `event` 监听器）都在调用方同一个 `sol::state`，`ccb_hooks.lua` 在 `hooks_frozen` 时合成纯 Lua 闭包，零 C++ 边界开销。
- **跨状态分发路径**：跨多个 `sol::state` 时经 C++ `HookRegistry` 按整数 `slot_id` 调度并推进 `next(p)` 游标；两路径共享 `max_hook_depth = 64`（`hook_registry.h:29`）。
- **任务句柄重绑**：`hooks.schedule` 识别含 `.is_valid` 函数与 `.identity_generation` 属性的 `userdata` 并提升 `actor` / `target` 到 C++ `actor_handle` / `participant_handles`；触发时以 `HookReboundHandle` 形式无损注入 `p`，不改写存档 `task.payload`。
- **只读纯度守卫**：`purity_guard` 在跨 Lua 状态调用 `hooks.query` 期间拦截 `services.random.*`、`services.message*`、`services.variables.set*`、`services.state.*.set`、`tasks.*` 与 `hooks.schedule`。

</details>
