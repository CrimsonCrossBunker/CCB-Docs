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
source_fingerprint: c93ead0263256f43efdb266f3526900d19689fcf99b20e08cd706f8e32e7bf96
authority: api-contract
verified_commit: 6fcb4dc9389451a22f23a1322134ce9b4a416300
verified_at: '2026-12-16'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 773002ae9ef0cfd891fe5adb3dfaa368a1360a65bb93d6b163a0a55b0a867474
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/6fcb4dc9389451a22f23a1322134ce9b4a416300
source_urls:
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/ccb_hooks.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/types/ccb_hooks.d.lua
- path: data/lua/std/table.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/std/table.lua
- path: data/lua/std/math.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/std/math.lua
- path: data/lua/std/variables.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/std/variables.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/std/task_migrations.lua
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.native-hooks%29%3A+&body=Document+ID%3A+api.lua.v1.reference.native-hooks%0ALanguage%3A+zh_CN%0AVerified+commit%3A+6fcb4dc9389451a22f23a1322134ce9b4a416300%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 原生 Hook 引擎与 SDK（`require("ccb_hooks")`）

原生 Hook 引擎在 Lua-first Platform v1（`require("ccb")`）之上提供了带类型校验、在加载期完成解析的跨 Mod 扩展点机制。Mod 作者统一通过以下方式引入公共 SDK：

```lua
local hooks = require("ccb_hooks")
```

声明式对话与 Widget 条件/动作（零 EOC 解释器与零字符串 `math_parser` 依赖）请参阅 [声明式对话与 Widget 参考](./declarative-dialogue.md)；自动生成的 SDK 签名、62 个引擎原生钩子全表与 `std.*` 索引请参阅 [原生 Hooks 与事件字典](../hooks-reference.md)。

## 架构概览

每个 Mod 在独立的 `sol::state` 隔离 Lua 状态中运行。原生 Hook 引擎通过三项核心保证分离加载期注册与运行期分发：

1. **仅限加载期注册与 `hooks_frozen` 生命周期屏障**：
   所有 `hooks.define`、`hooks.override`、`hooks.wrap` 与 `hooks.on` 调用必须在 Mod 启动加载阶段（`main.lua` 执行期间）完成。所有 Mod 的 `main.lua` 加载完成并启动事件桥接后、触发 `character_ready` 与 `world_ready` **之前**，C++ 会冻结 `HookRegistry` 并广播 `hooks_frozen` 事件。冻结之后再尝试注册或修改 Hook 会立即抛出 Lua 错误。
2. **确定性跨 Mod 解析**：
   在 `hooks_frozen` 阶段，`HookRegistry` 会根据 Mod 间的传递依赖关系（`dependencies` 元数据与 `mod.lua`）及世界 Mod 加载顺序决定每个 Hook 唯一的胜出 `when` 与 `run` 实现，并组装由外向内的 `wrappers` 封装链（`顶层依赖 Mod -> 中间 Mod -> 基础 Mod`）。若无依赖关系的兄弟 Mod 修改同一 Hook，系统会输出冲突警告并建议改用 `hooks.wrap`。
3. **双路径分发（同状态快速闭包 vs 跨状态整数槽位）**：
   - **同状态快速路径**：若某 Hook 的胜出 `when`、`run` 及全部 `wrappers`（或 `event` 监听器）均来自调用方所在的同一 Lua 状态，`ccb_hooks.lua` 会在 `hooks_frozen` 时直接合成本地 Lua 闭包，调用时零 C++ 边界开销。
   - **跨状态分发路径**：若提供方跨越多个 Lua 状态，调度会通过整数 `slot_id` 经由 C++ `HookRegistry` 传递参数与返回值，并在 `wrap` 链中推进 `next(p)` 游标。

两条路径共同遵循 `MAX_HOOK_DEPTH = 64` 递归深度上限，超出时抛出包含完整 Hook 调用链的错误。

## 规范 Hook ID 与官方前缀映射

所有 Hook ID 必须匹配正则：

```text
^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$
```

调用 `hooks.define` 时，冒号前的前缀必须与当前定义 Mod 的规范前缀一致：

| 运行时 `mod_id` | 官方 Hook 前缀 |
| --- | --- |
| `ccb` | `dda` |
| `mindovermatter` | `mom` |
| `xedra_evolved` | `xedra` |
| `Isolation_Protocol` | `isolation_protocol` |
| `desertpack` | `desert_region` |
| `perk_melee_system` | `perk_melee` |
| `xedra_evolved_innawoods` | `xedrawood` |
| 其他 Mod ID | 小写化后的 `mod_id` |

## Hook 类型与语义

| 类型 (`kind`) | 主调用接口 | `when` 谓词 | `wrappers`（`wrap`） | 典型场景 |
| --- | --- | --- | --- | --- |
| `"action"` | `hooks.call(id, p?, opts?)` | 可选；供 UI 预览或显式 `hooks.query(id, p?, opts?)` 查询 | 包裹 `run` | 修改游戏状态的行为、法术、对话后果等 |
| `"query"` | `hooks.query(id, p?, opts?)` | 可选；在 `run` 前作为门控条件 | 包裹 `run` | 只读条件判断与数值查询 |
| `"event"` | `hooks.emit(id, p?)` | 禁止使用 | 禁止使用（仅 `hooks.on`） | 多订阅者事件通知 |

> **关键不变量（`action` 与 `when`）**：对 `"action"` Hook 调用 `hooks.call(id, p)` **绝对不会**根据 `when` 自动短路跳过 `run`，以保留内部 `if ... else ...` 失败分支。需要检查前置条件或 UI 可用性时，请显式调用 `hooks.query(action_id, p)`。

## Lua SDK 接口（`require("ccb_hooks")`）

### 加载期注册接口

- `hooks.define { id, kind, params, when?, run? }`
  - `id`：匹配当前 Mod 前缀的规范 `<prefix>:<domain>.<action>` 字符串。
  - `kind`：`"action" | "query" | "event"`。
  - `params`：**必填**参数 Schema 表（无参 Hook 传 `{}`）。支持 `"any"`、`"nil"`、`"boolean"`、`"number"`、`"integer"`、`"string"`、`"table"`、`"character"`、`"avatar"`、`"npc"`、`"monster"`、`"creature"`、`"item"`、`"vehicle"`、`"point"`、`"tripoint"`、`"coord"`、`"duration"`、`"time_point"`、`"game_id"`、`"unit"`、`"zone"`、可选后缀 `?`、联合类型 `"a|b"` 或 `{ type = "...", required = boolean }`。
  - `when`：可选纯谓词 `function(p) -> boolean`；`"event"` 禁止提供。
  - `run`：`"action"` 与 `"query"` 必填；`"event"` 禁止提供。
- `hooks.override(id, spec)`
  - 覆写 `when` 和/或 `run`（`{ when = fn }`、`{ run = fn }`、`{ when = fn, run = fn }`）。局部覆写会保留低优先级提供方的另一半实现。
- `hooks.wrap(id, fn)`
  - 为 `"action"` 或 `"query"` 注册洋葱封装函数 `function(next, p) ... return next(p) end`，外层优先执行。
- `hooks.on(id, fn)`
  - 为 `"event"` Hook 订阅监听函数 `function(p)`。

### 调用、可选调用与纯度守卫

- `hooks.call(id, p?, opts?)`：
  - 执行 `"action"` Hook（若目标为 `"query"` 则自动转发给 `hooks.query`）；对 `"event"` 调用将报错。
  - `opts?: { optional?: boolean }`：当在 `hooks_frozen` **之后**传入 `opts.optional == true` 且目标 Hook 无任何注册提供方时，仍会校验 `p` 为 table 或 nil，并直接返回 `nil` 而不抛错；在 `hooks_frozen` 之前调用仍报错。
- `hooks.query(id, p?, opts?)`：
  - 当目标为 `"query"` 时：若存在 `when(p)` 且返回假值则直接返回该值，否则执行 `wrappers -> run(p)`。
  - 当目标为 `"action"` 时：仅评估胜出的 `when(p)`（未定义 `when` 时返回 `true`）。
  - 在 `hooks_frozen` 之后传入 `opts = { optional = true }` 且目标 Hook 未注册时，安全返回 `false`。
  - 始终在 C++ `purity_guard` 保护下执行，一旦在任意 Lua 状态内调用 `services.random.*`、`services.message*`、变量写入（`services.variables.set*`）、持久状态写入（`services.state.*.set`）、`tasks.*` 或 `hooks.schedule` 会立即抛出异常。
- `hooks.emit(id, p?)`：按顺序同步触发 `"event"` 的全部监听函数。
- 在开发/测试模式（`ccb._hooks_native.is_dev_mode()`）下，调用参数会自动依据 `params` Schema 校验。

### 延时调度、句柄自动提升与周期任务

- `hooks.schedule(turns, hook_id, args?, opts?)`：
  - 将持久任务 `"__ccb_hook_task"`（载荷 `{ hook_id = hook_id, args = clean_args }`）安排在至少 1 回合后触发，允许跨 Mod 目标 Hook。
  - `opts` 支持 `{ scope = "world"|"character", actor = GameHandle?, participants = table?, interval_turns = integer? }`；若存在角色句柄且未显式指定 `scope`，默认使用 `"character"`，否则 `"world"`。
  - **Option A 句柄提升（`actor` 与 `target`）**：
    - `ccb_hooks.lua` 会浅拷贝 `args` 与 `opts`，使用 `is_schedule_game_handle(v)`（具备 `.is_valid` 函数及 `.identity_generation` 属性的 `userdata`）识别并自动从持久化 `clean_args` 中剥离 `args.actor`（提升至 `resolved_opts.actor` / C++ `actor_handle`）与 `args.target`（提升至 `resolved_opts.participants.target` / C++ `participant_handles`）。
    - `TripointCoord` 坐标与普通值直接保留在 `args` 中持久化。
    - 除 `actor` / `target` 之外的其他 `GameHandle` 若直接留在 `args` 中，仍会在 C++ 持久化校验阶段被拒绝。
    - 任务触发时（`task_migration.cpp` / `task_runner.cpp`），C++ 会将 `actor_handle` 与 `participant_handles`（例如 `p.target`）以 `HookReboundHandle` 形式无损注入 `p`，且不修改存档 `task.payload`。
- `hooks.every { id, scope, interval, start_key?, deact_key?, legacy_due_key?, stop_when?, avatar_only?, args? }`：
  - `scope = "world"`：在 `world_ready` 检查 `deact_key`（全局 `services.variables` 与 `ccb.state.world`）和 `start_key`（`eoc_glob_started:*`），读档时避免重复调度；目标 `"action"` 返回 `false` 不会中断后续周期调度，直到 `deact_key` 或 `stop_when` 触发才停止。
  - `scope = "character"`：注册角色级周期检查，兼容 `eoc_deact:*`、旧档 `__ccb_recurring_<uint64>`（`legacy_due_key`）、固定或函数计算 `interval` 以及 `avatar_only`（默认 `true`）。

### 检查与无头命令

```lua
local info = hooks.provider_info(hook_id)
```

通过无头 CLI 检查已注册 Hook、胜出链条与兄弟冲突：

```bash
ccb_headless --list-hooks [--json] [mod_id...]
```

## 纯 Lua 标准库模块（`data/lua/std/*`）

共享标准库位于 `data/lua/std/`，直接通过 `require("std.<module>")` 加载：

- **`std.table`**（`data/lua/std/table.lua`）：
  - `shallow_copy(tbl)`、`merge_missing(dst, src)`、`merge_into(dst, src)`、`extend(dst, list)`、`contains(list, val)`、`is_empty(tbl)`
- **`std.math`**（`data/lua/std/math.lua`）：
  - `apply_op(cur, val, op)`：支持 `"="`（或 `nil`）、`"+="`、`"-="`、`"*="`、`"/="`、`"%="`
  - `round_half_away(v)`、`clamp(v, lo, hi)`、`rl_dist(a, b)`（计算同 `z` 层 `{x, y, z}` 三维坐标间的二维切比雪夫距离，无效或跨层返回 `999999`）、`time_since(point_turns, unit_div?)`、`time_until_named(kind, is_since?)`（`"midnight"|"noon"|"sunset"|"sunrise"|"night_time"|"daylight_time"`）
- **`std.variables`**（`data/lua/std/variables.lua`）：
  - `safe_id(kind, name)`（通过 `services.types.id` 校验并返回合法 ID）、`global_num(k, default?)`、`global_str(k, default?)`、`get_num(actor, k, default?)`、`get_num_opt(actor, k)`、`get_str(actor, k, default?)`、`set_var(scope, actor, k, val)`（`scope` 为 `"global"` 或使用 `actor`；`val == nil` 移除，布尔值转为 `1`/`0`）、`var_exists(scope, actor, k)`
  - 坐标辅助：`get_tripoint(scope, actor, k)`、`parse_tripoint_if_string(v)`、`adjust_tripoint_axis(scope, actor, k, axis, val, op?)`
- **`std.task_migrations`**（`data/lua/std/task_migrations.lua`）：
  - `migrate_task(old_owner, old_handler, target, opts?)`、`migrate_world_every(old_owner, old_handler, hook_id, extra_args?, target_owner?)`、`retire_task(old_owner, old_handler)`、`retire_tasks(entries)`、`parse_tripoint_if_string`
  - 内置静默淘汰与 RC5 迁移规则：`RETIRED_SHADOW_RECLAIMER_TASKS`（37 个已删除 Shadow/Reclaimer 任务 / 39 条处理器映射）、`install_retired_shadow_reclaimer_tasks()`、`install_rc5_task_migrations()`、`install_default_migrations()`（模块加载时自动安装）。
  - 底层由 `ccb.runtime.migrate_task_handler(old_owner, old_handler, fn_or_nil)` 驱动，在 `task_runner` 丢弃无效任务之前运行。

## 原生内容处理器与 Hook（替代 L4a 各领域 EOC）

此前绑定旧 `effect_on_condition` ID 的各游戏领域触发点，现已全部替换为直接绑定至原生内容定义的 `ccb.runtime.handler(handler_id, fn)` 回调（需要跨 Mod 扩展时，可在处理器内部转调 `hooks.call` / `hooks.query` / `hooks.emit`）：

| 领域 | 内容定义绑定方式 | 载荷与返回值契约 |
| --- | --- | --- |
| **法术（Spells）** | `define_spell` / `Spell`：`impact_handler` / `:lua_impact(id)`、`caster_when`、 `target_when`（及 `:caster_when(id, msg)`、`:target_when(id, msg)`） | `impact_handler` / `lua_impact` 对每个命中格点调用：`{ caster, target_creature?, spell, target (bubble 坐标), level }`。`caster_when` / `target_when` 接收 `{ speaker, interlocutor, has_speaker, has_interlocutor, spell, phase }` 并返回 `boolean`。 |
| **检视地形/家具（Examine）** | `Terrain:on_examine(id)`、`Furniture:on_examine(id)`、静态字段 `examine_handler` | 接收 `CcbTileExamineContext`：`{ target_kind ("terrain"|"furniture"), target_id, terrain_id, furniture_id, character, position (abs_ms) }`。 |
| **物品（Items）** | `Item:on_use(id, label?, desc?, opts?)`、`Item:on_tick(id)`、`Item:on_consume(id, label?)`、静态字段 `on_consume` | `on_use` 与 `on_tick` 接收 `{ item, character?, position }`（地面未持有物品时 `character` 为 `nil`；`on_tick` 返回正整数保留消耗/销毁策略；`on_use` 返回消耗行动点）。 |
| **成瘾（Addictions）** | `AddictionType:tick_policy(id)` | 接收 `{ addiction_type_id, intensity, sated_turns, character }`；必须返回 `boolean`（本次跳变是否产生可观测效果）。 |
| **载具部件（Vehicles）** | `VehiclePart { on_activate = id }` | 接收 `{ part_id, part_index, character, vehicle (GameHandle), mount (vehicle_mount_ms) }`。 |
| **大地图地形与特殊地点（Overmap）** | `OvermapTerrain { on_entry = id, on_exit = id }`、`OvermapSpecial { condition_handler = id, on_place = id }` | 进出地形处理器接收 `{ terrain_id, phase ("entry"|"exit"), character, old_position (abs_omt), new_position (abs_omt) }`。特殊地点条件/放置处理器接收 `{ special_id, phase ("condition"|"placement"), position (abs_omt), rotation, city_name, city_size, city_population }`（`condition_handler` 须返回 `boolean`）。 |
| **文本片段（Snippets）** | `SnippetCategory` 条目字段 `on_examine = id` | 接收 `SnippetExaminePayload`：`{ snippet_id, category_id, item_type_id, character }`。 |

## 原生 Lua 法术与魔法体系数值公式处理器（替代 `jmath`）

所有旧版 `jmath` / `MathFunction` JSON 与 Lua 定义已全部移除。`define_magic_type` / `MagicType` 以及 `define_spell` / `Spell` 上的单法术覆写字段直接绑定命名 `ccb.runtime.handler` 回调：

- **`define_magic_type` 字段**：`get_level_formula`、`exp_for_level_formula`、`casting_xp_formula`、`failure_chance_formula`、`on_failure`。
- **`MagicType` 链式构建方法**：`:progression(level_for_experience_id, experience_for_level_id)`、`:casting_experience(id)`、`:failure_chance(id)`、`:failure_cost(id)`、`:failure_experience(id)`、`:on_failure(id)`。
- **`define_spell` / `Spell` 单法术覆写**：`get_level_formula`、`exp_for_level_formula`（即使法术无 `magic_type` / `energy_source = "NONE"` 也同样生效）。解析优先级：单法术处理器 -> `magic_type` 处理器 -> 引擎内置对数/指数公式回退。
- **处理器载荷（`ctx`）**：
  ```lua
  {
      magic_type_id = string, -- 无 magic_type 时为空字符串 ""
      spell_id = string,
      phase = "level_for_experience"
          | "experience_for_level"
          | "casting_experience"
          | "failure_chance"
          | "failure_cost"
          | "failure_experience",
      input = number,
      experience = number?, -- 仅 phase == "level_for_experience" 时提供
      level = number?,      -- 仅 phase == "experience_for_level" 时提供
      caster = GameHandle?,
  }
  ```
- **原生值域检查（`invoke_magic_type_number_handler`）**：
  - 处理器必须返回**唯一一个**非负有限数字（`>= 0.0`）。
  - `"level_for_experience"`、`"experience_for_level"` 与 `"casting_experience"` 不得超过 `INT_MAX`（`2147483647`）；原生侧会对 `level_for_experience` 向下取整且 `>= 0`，`exp_for_level(0)` 原生返回 `0`，`exp_for_level` 向上取整。
  - `"failure_chance"` 必须在 `[0.0, 1.0]` 区间内；请在 Lua 回调返回前显式钳位到 `[0.0, 1.0]`。

## 独立过程式事件与定时任务 Hook（L5）

除内容绑定回调与对话逻辑外，`dda` 及各内置 Mod 中的独立过程式事件监听（`ccb.runtime.on`、`ccb.runtime.hook`）与延时/周期定时任务（`hooks.schedule`）均暴露了类型化的 `ccb_hooks` 扩展点，使下游 Mod 无需复制核心脚本即可通过 `wrap` 或 `override` 扩展世界模拟流程。

### 核心过程式 Hook 族示例（`dda`）

| Hook ID | 类型 (`kind`) | `params` Schema | 职责 |
| --- | --- | --- | --- |
| `dda:portal_storm.start` | `"action"` | `{ actor = "creature?" }` | 激活传送门风暴并调度 `dda:portal_storm.end_due`。 |
| `dda:portal_storm.stop` | `"action"` | `{ actor = "character?" }` | 结束当前传送门风暴并调用 `dda:portal_storm.worsen`。 |
| `dda:portal_storm.begin_early` | `"action"` | `{ actor = "character?" }` | 选择风暴中心并转调 `dda:portal_storm.finish_early`。 |
| `dda:portal_storm.finish_early` | `"action"` | `{ actor = "character?" }` | 进入前期风暴预警状态并调度 `dda:portal_storm.start_due`。 |
| `dda:portal_storm.worsen` | `"action"` | `{ actor = "character?" }` | 递进调整风暴强度、持续时间或距离阈值。 |
| `dda:portal_storm.cycle` | `"action"` | `{ actor = "character?" }` | 周期性传送门风暴轮询入口（分发至 `begin_early` 或 `worsen`）。 |
| `dda:portal_storm.cycle_interval` | `"action"` | `{}` | 返回距下一次风暴周期的整数回合间隔（因调用 `services.random`，须声明为 `action` 而非 `query`）。 |
| `dda:portal_storm.end_due` | `"action"` | `{ actor = "character?" }` | 定时任务触发目标，经由 `dda:portal_storm.stop` 结束风暴。 |
| `dda:lixa_hallway.unfold_hallway` | `"action"` | `{ actor = "character", stage = "integer" }` | LIXA 无尽走廊的延时地图展开步骤。 |
| `dda:mission_construction.finish_isherwood_wall` | `"action"` | `{ actor = "character?" }` | Isherwood 围墙建造的延时完工回调。 |

### L5 设计与兼容性规则

- **薄运行时适配器**：引擎生命周期订阅（`ccb.runtime.on`、`ccb.runtime.hook`）及内容引用的处理器（`on_start`、`on_examine`、`lua_impact`）仅保留 1–3 行薄适配层，统一委托给 `hooks.call` / `hooks.query`。
- **兄弟 Mod 优先使用 `hooks.wrap`**：定制共享 `dda:portal_storm.*` Hook 的大型或扩展 Mod（例如 `innawood:portal_storm.worsen` 包裹 `dda:portal_storm.worsen`）应使用 `hooks.wrap` 而非 `hooks.override`，确保无依赖关系的兄弟 Mod 可零冲突警告叠加。
- **含随机数计算的间隔 Hook 使用 `kind = "action"`**：由于 `hooks.query` 在 `purity_guard` 下禁止调用 `services.random`，需要抽取随机回合间隔的 Hook（如 `dda:portal_storm.cycle_interval`）必须声明为 `kind = "action"`。
- **高频单对象纯数据回调不纳入全局 `HookRegistry`**：附魔数值计算、法术数学公式、武术招式谓词与怪物攻击谓词继续保持直接 `ccb.runtime.handler` 回调。
- **存档定时任务无损迁移**：每个从 `ccb.tasks.after*` 迁移至 `hooks.schedule` 的独立定时任务，都必须在 `<Mod>/migrations/task_handlers.lua`（并由 `main.lua` 加载）中注册 `task_migrations.migrate_task(old_owner, old_handler, new_hook_id)`，且 `old_owner` 必须匹配 Mod 精确运行时 `id`（例如 `dda` 为 `"ccb"`、`innawood` 为 `"innawood"`）。
