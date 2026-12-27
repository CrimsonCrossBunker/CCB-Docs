---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.native-hooks
title: Hooks & Std Modules
language: en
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/native-hooks/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.native-hooks%29%3A+&body=Document+ID%3A+api.lua.v1.reference.native-hooks%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Hooks & Std Modules

To expose typed cross-Mod extension points—or layer behavior onto vanilla world systems without copying core scripts—require CCB's built-in hook SDK (`require("ccb_hooks")`) alongside the four standard Lua utility modules under `data/lua/std/`.

```lua
local hooks = require("ccb_hooks")
```

For declarative dialogue and HUD widget rules, see [Dialogue Conditions & Actions](declarative-dialogue.md). For the generated catalog of all 62 synchronous C++ engine hooks, see [Native Hooks & Events Dictionary](../hooks-reference.md). For hands-on migration recipes, see [Legacy Mod Migration](../cookbook/native-hooks-migration.md).

---

## Hook System Mechanics

### Freeze Lifecycle and Priority

CCB separates hook ordering into two complementary layers:

1. **Cross-Mod Hooks (`require("ccb_hooks")`) — Mod dependency topological ordering**:
    - **Load-phase registration only**: Every `hooks.define`, `hooks.override`, `hooks.wrap`, and `hooks.on` call must run while `main.lua` loads. Right before `character_ready` and `world_ready`, the engine broadcasts `hooks_frozen` and locks the registry; mutating registrations after `hooks_frozen` or dispatching hooks before `hooks_frozen` throws an error immediately.
    - **Topological winners & onion wrappers**: Active Mods are topologically ranked by their dependency graph. Downstream dependent Mods win `override` resolution over upstream base Mods (within the same rank, `override` beats `define`, then registration order). `hooks.wrap` composes wrappers from outermost downstream Mod to innermost base `run`. `hooks.on` event listeners fire from upstream base Mod to downstream add-on Mod.
    - **Sibling conflict warnings & recursion cap**: If two unrelated sibling Mods both `override` the same hook, CCB logs a warning naming both Mods and recommending `hooks.wrap`. Maximum nested hook dispatch depth is `64`; exceeding it throws the full hook call chain.
2. **Engine Synchronous Hooks (`ccb.runtime.hook(name, handler_id, { priority = 0 })`) — numeric priority ordering**:
    - Subscribes to the 62 C++ engine hooks (`on_avatar_fatal`, `on_creature_melee_attacked`, etc.). `priority` is a signed integer defaulting to `0`; higher numbers run first across Mods, with ties broken by Mod load and subscription order.

### Naming and Schema Validation

Every `ccb_hooks` ID must match `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`, and the prefix before `:` must match the defining Mod's official canonical prefix:

| Runtime `mod_id` | Canonical Prefix | Runtime `mod_id` | Canonical Prefix |
| --- | --- | --- | --- |
| `ccb` | `dda` | `desertpack` | `desert_region` |
| `mindovermatter` | `mom` | `perk_melee_system` | `perk_melee` |
| `xedra_evolved` | `xedra` | `xedra_evolved_innawoods` | `xedrawood` |
| `Isolation_Protocol` | `isolation_protocol` | Any other Mod ID | lowercased `mod_id` |

`hooks.define` requires a `params` schema table. When `dev_mode` is active, `hooks_frozen` compiles `params` into a fast runtime validator that rejects missing required keys or mistyped values:

- **Primitives & containers**: `"any"` (non-`nil`), `"nil"`, `"boolean"` (`"bool"`), `"number"`, `"integer"` (`"int"`), `"string"`, `"table"`, `"function"`, `"userdata"`, `"null"` (`NullValue`).
- **Live `GameHandle` kinds**: `"handle"` (`"game_handle"`), `"creature"`, `"character"` (avatar or NPC), `"avatar"`, `"npc"`, `"monster"`, `"item"`, `"vehicle"`, `"vehicle_part"`, `"camp"`.
- **Typed platform values**: `"point"`, `"tripoint"`, `"coord"` (2D or 3D), `"duration"` (`"time_duration"`), `"time_point"`, `"game_id"`, `"unit"` (`"unit_value"`), `"zone"` (`ZoneToken`).
- **Optional & union syntax**: Append `?` for optional parameters (`"integer?"`), join alternatives with `|` (`"character|monster?"`), or pass `{ type = "integer", required = false }`. Pass `{}` when a hook takes no parameters.

### Comparing Hook Kinds

| Kind (`kind`) | Dispatch Call | `when` Predicate Semantics | Supports `wrap` | Purity & Typical Use |
| --- | --- | --- | --- | --- |
| `"action"` | `hooks.call(id, p?, opts?)` | Optional; **evaluated only by explicit `hooks.query(id, p)`**, never short-circuits `hooks.call` | Yes | State-changing gameplay actions, RNG rolls, messages, task scheduling |
| `"query"` | `hooks.query(id, p?, opts?)` | Optional; short-circuits and skips `run` when falsy | Yes | **Strictly pure**: blocks RNG, messages, variable/state writes, and task scheduling |
| `"event"` | `hooks.emit(id, p?)` | Must not define `when` or `run` | No (use `hooks.on`) | Synchronous one-to-many notifications across ordered listeners |

---

## Hook SDK Reference

### Defining and Extending Hooks

```lua
local hooks = require("ccb_hooks")

-- Declare a Mod-owned action hook while main.lua loads (before hooks_frozen)
hooks.define {
    id = "my_mod:camp.heal_tick",
    kind = "action",
    params = { actor = "character", amount = "integer?" },
    -- Pure precondition: verify the live character GameHandle has not expired or died
    when = function(p) return p.actor:is_valid() end,
    -- Default healing amount to 5 when omitted (note: hooks.call does not auto-run when)
    run = function(p) return p.amount or 5 end,
}

-- Stack an onion middleware bonus (+2) that composes cleanly alongside sibling add-on Mods
hooks.wrap("my_mod:camp.heal_tick", function(next_fn, p)
    p.amount = (p.amount or 5) + 2
    return next_fn(p)
end)
```

#### `hooks.define(spec)`

Declares a new Mod-owned hook during Mod loading (before `hooks_frozen`).

- **Parameters**
    - `spec.id` (`string`) — Required hook ID prefixed with the defining Mod's canonical prefix.
    - `spec.kind` (`'action'|'query'|'event'`) — Required hook category.
    - `spec.params` (`table`) — Required parameter schema map (`{}` if none).
    - `spec.when` (`fun(p: table): boolean`, optional) — Pure precondition predicate; forbidden on `event` hooks.
    - `spec.run` (`fun(p: table): ...`) — Required implementation body for `action` and `query`; forbidden on `event` hooks.

#### `hooks.override(id, spec)`

Replaces `when`, `run`, or both on an existing `action` or `query` hook during Mod loading.

- **Parameters**
    - `id` (`string`) — Target hook ID (startup fails at `hooks_frozen` if no Mod defined `id`).
    - `spec` (`{ when?: fun(p): boolean, run?: fun(p): ... }`) — Provide `when` and/or `run`; omitted halves retain the lower-priority provider's function.

#### `hooks.wrap(id, fn)`

Wraps an `action` or `query` hook in an onion middleware layer during Mod loading so multiple add-on Mods stack without conflict.

- **Parameters**
    - `id` (`string`) — Target `action` or `query` hook ID.
    - `fn` (`fun(next_fn: fun(p: table): ..., p: table): ...`) — Wrapper receiving `next_fn` and parameter table `p`.

#### `hooks.on(id, fn)`

Subscribes a listener callback to an `event` hook during Mod loading.

- **Parameters**
    - `id` (`string`) — Target `event` hook ID.
    - `fn` (`fun(p: table)`) — Listener invoked synchronously when `hooks.emit(id, p)` runs.

### Dispatching and Inspecting Hooks

```lua
local hooks = require("ccb_hooks")

-- After hooks_frozen, verify an optional cross-Mod hook has a resolved provider
if hooks.provider_info("my_mod:camp.heal_tick") ~= nil then
    -- Evaluate the action hook's pure `when` precondition first under the read-only purity guard
    if hooks.query("my_mod:camp.heal_tick", { actor = avatar }, { optional = true }) then
        -- Precondition passed: dispatch the stateful action chain
        hooks.call("my_mod:camp.heal_tick", { actor = avatar, amount = 8 })
    end
end
```

#### `hooks.call(id, p, opts)`

Dispatches an `action` hook after `hooks_frozen` (delegates `query` hooks to `hooks.query`; errors on `event` hooks). Never skips `run` based on `when`.

- **Parameters**
    - `id` (`string`) — Target hook ID.
    - `p` (`table`, optional) — Parameter table (`nil` normalizes to `{}`).
    - `opts` (`{ optional?: boolean }`, optional) — When `optional = true`, returns `nil` if no provider is registered.
- **Returns**
    - Forwards all return values produced by the winning `run` chain.

#### `hooks.query(id, p, opts)`

Evaluates a `query` hook (`when` followed by `run`) or an `action` hook's `when` predicate (`true` if the `action` has no `when`) inside native purity checks.

- **Parameters**
    - `id` (`string`) — Target `query` or `action` hook ID.
    - `p` (`table`, optional) — Parameter table.
    - `opts` (`{ optional?: boolean }`, optional) — When `optional = true`, returns `false` if no provider is registered.
- **Returns**
    - Query result; throws immediately if any side-effecting service (`random`, `message`, variable/state writes, `tasks`, `hooks.schedule`) is called.

#### `hooks.emit(id, p)`

Broadcasts an `event` hook synchronously to every registered `hooks.on` listener in topological order.

- **Parameters**
    - `id` (`string`) — Defined `event` hook ID.
    - `p` (`table`, optional) — Event payload table (`nil` normalizes to `{}`).

#### `hooks.provider_info(id)`

Checks whether a hook has a resolved provider after `hooks_frozen` and returns its winning metadata.

- **Parameters**
    - `id` (`string`) — Hook ID to inspect.
- **Returns**
    - `nil` when unregistered or before `hooks_frozen`; otherwise `{ owner_mod_id, when_owner_mod_id, run_owner_mod_id, single_state, kind }`. You can also inspect every resolved hook chain and conflict from the CLI via `ccb_headless --list-hooks --json`.

### Delayed and Recurring Hooks

```lua
local hooks = require("ccb_hooks")

-- Fire once 10 turns later: args.actor (GameHandle) is lifted into native identity storage and rebound on fire
hooks.schedule(10, "my_mod:camp.heal_tick", { actor = avatar, amount = 6 })

-- Register a persistent character-scoped recurring hook every 60 turns during Mod load
hooks.every {
    id = "my_mod:camp.heal_tick",
    scope = "character",
    interval = 60, -- Interval in turns (clamped to >= 1)
    deact_key = "my_mod_stop_heal", -- Stops future cycles when truthy (returning false from run will NOT cancel)
    avatar_only = true, -- Defaults to true so only the active player runs this schedule
}
```

#### `hooks.schedule(turns, hook_id, args, opts)`

Schedules a persistent cross-Mod hook execution via `__ccb_hook_task` (forbidden inside `hooks.query`).

- **Parameters**
    - `turns` (`number`) — Finite delay in turns, floored and clamped to at least `1`.
    - `hook_id` (`string`) — Target hook ID (cross-Mod IDs supported).
    - `args` (`table`, optional) — Saved arguments. **Live `GameHandle` values under `args.actor` and `args.target` are lifted automatically into native identity slots and rebound as fresh handles on fire**; handles under any other key in `args` are rejected.
    - `opts` (`table`, optional) — Accepts `scope` (defaults to `"character"` when `actor` is present, else `"world"`), `actor`, `participants` (map of extra `GameHandle` roles), and `interval_turns`.
- **Returns**
    - Integer persistent `task_id`.

#### `hooks.every(spec)`

Registers a persistent recurring hook schedule during Mod loading (`world` or `character` scope).

- **Parameters (`CcbHookEveryOptions`)**
    - `spec.id` (`string`) — Required target hook ID.
    - `spec.scope` (`'world'|'character'`) — Required persistence scope.
    - `spec.interval` (`integer | fun(p: table): integer`) — Required turn interval or function returning turns (floored and clamped to `>= 1`).
    - `spec.start_key` (`string`, optional, `world` only) — World guard key preventing duplicate scheduling on reload (defaults to `"__ccb_every_started:" .. spec.id`).
    - `spec.deact_key` (`string`, optional) — Deactivation flag checked in `ccb.state` and global native variables; returning `false` from `run` **never** cancels future cycles—set `deact_key` or `stop_when` instead.
    - `spec.stop_when` (`fun(p: table): boolean`, optional, `world` only) — Evaluated after each tick; returning `true` stops subsequent scheduling.
    - `spec.args` (`table`, optional, `world` only) — Static arguments passed to each world tick.
    - `spec.legacy_due_key` (`string`, optional, `character` only) — Adopts a legacy `__ccb_recurring_<uint64>` character due key from older saves.
    - `spec.avatar_only` (`boolean`, optional, `character` only) — **Defaults to `true`**; set `false` to run across all characters.

---

## Standard Utility Modules

Four dependency-free helper modules ship under `data/lua/std/` and can be required from any Mod file.

### Table Utilities

Loaded via `local tutil = require("std.table")` (all 6 exported functions):

```lua
local tutil = require("std.table")

local copy = tutil.shallow_copy({ a = 1 })                   -- New single-level copy (returns {} safely if nil)
local cfg = tutil.merge_missing({ a = 1 }, { a = 9, b = 2 }) -- Fills missing b = 2 without overwriting a = 1
local arr = tutil.extend({ "x" }, { "y", "z" })              -- Appends in place onto dst: { "x", "y", "z" }
```

- **`shallow_copy(tbl)`**: Returns a new shallow copy of `tbl`, or `{}` when `tbl` is `nil` or not a table.
- **`merge_missing(dst, src)`**: Copies `src[k]` into `dst[k]` only where `dst[k] == nil`; mutates and returns `dst`.
- **`merge_into(dst, src)`**: Copies all keys from `src` into `dst`, overwriting existing keys; mutates and returns `dst`.
- **`extend(dst, list)`**: Appends array items `1..#list` onto `dst`; mutates and returns `dst`.
- **`contains(list, target)`**: Returns `true` if `target` appears in `1..#list`, else `false` (safe on non-tables).
- **`is_empty(tbl)`**: Returns `true` when `tbl` is not a table or `next(tbl) == nil`.

### Math and Time Utilities

Loaded via `local mutil = require("std.math")` (all 6 exported functions):

```lua
local mutil = require("std.math")

local next_val = mutil.apply_op(10, 3, "+=")             -- Evaluates to 13 (nil or "=" assigns val directly)
local dist = mutil.rl_dist(pos_a, pos_b)                 -- Same-z 2D Chebyshev distance (999999 across z-levels)
local to_dawn = mutil.time_until_named("sunrise", false) -- Remaining duration in turns until next sunrise
```

- **`apply_op(cur, val, op?)`**: Evaluates an assignment operator: returns `val` when `op` is `"="` or `nil`, and supports `"+="`, `"-="`, `"*="`, `"%="`, and `"/="` (fallback branch divides `cur / val`).
- **`round_half_away(v)`**: Rounds `v` to the nearest integer with ties rounded away from zero (`2.5 -> 3`, `-2.5 -> -3`).
- **`clamp(v, lo, hi)`**: Clamps `v` into `[lo, hi]`.
- **`rl_dist(a, b)`**: Returns 2D Chebyshev distance `max(|dx|, |dy|)` when both points exist and `a.z == b.z`; returns `999999` otherwise.
- **`time_since(point_turns, unit_div?)`**: Returns `ccb.services.turn() - point_turns` (divided by `unit_div` when provided and `~= 1`), or `-1` when `point_turns == nil`.
- **`time_until_named(kind, is_since?)`**: Returns turns until (or turns elapsed since, when `is_since == true`, wrapping negative deltas by `+86400`) one of 6 named daily landmarks: `"midnight"`, `"noon"`, `"sunset"`, `"sunrise"`, `"night_time"`, or `"daylight_time"`.

### Variable and ID Utilities

Loaded via `local vutil = require("std.variables")`, wrapping `services.types.id` and `services.variables` (all 11 exported functions):

```lua
local vutil = require("std.variables")

-- Resolve an optional Mod's flag ID safely: returns nil instead of throwing if unregistered
local flag = vutil.safe_id("json_flag", "OPTIONAL_MOD_FLAG")
-- Unwrap the two-level services.variables envelope, falling back to 0 when unset
local count = vutil.get_num(avatar, "my_counter", 0)
-- Persist the incremented counter on the character handle (passing nil deletes the key)
vutil.set_var("character", avatar, "my_counter", count + 1)
```

- **`safe_id(kind, name)`**: Calls `services.types.id(kind, name)` inside `pcall` and checks `:is_valid()`; returns `nil` instead of throwing when `name` is empty or unknown.
- **`global_num(key, default_val?)`**: Reads a global numeric variable, defaulting to `default_val` (`0` if omitted).
- **`global_str(key, default_val?)`**: Reads a global string variable, defaulting to `default_val` (`""` if omitted).
- **`get_num(actor, key, default_val?)`**: Reads a numeric variable on `actor`, defaulting to `default_val` (`0` if omitted or `actor == nil`).
- **`get_num_opt(actor, key)`**: Reads a numeric variable on `actor`, returning `nil` when unset or `actor == nil`.
- **`get_str(actor, key, default_val?)`**: Reads a string variable on `actor`, defaulting to `default_val` (`""` if omitted or `actor == nil`).
- **`set_var(scope, actor, key, val)`**: Writes or deletes a variable on `"global"` or `actor`. Passing `val == nil` removes the key; booleans convert to `1` / `0`.
- **`var_exists(scope, actor, key)`**: Returns `true` when `key` exists on `"global"` or `actor`.
- **`get_tripoint(scope, actor, key)`**: Reads a stored `TripointCoord` variable from `"global"` or `actor`, or `nil` when absent.
- **`parse_tripoint_if_string(v)`**: Passes coordinate `userdata` through unchanged, or parses legacy `"x, y, z"` / `"(x, y, z)"` strings into `services.coords.tripoint_abs_ms(x, y, z)`.
- **`adjust_tripoint_axis(scope, actor, key, axis, val, op?)`**: Reads a stored tripoint (defaulting to `(0, 0, 0)`), updates `"x"`, `"y"`, or `"z"` via `apply_op` + `round_half_away`, and writes back a `tripoint_abs_ms`.

### Task Migration Utilities

Loaded via `local tm = require("std.task_migrations")`. **Requiring this module automatically runs `install_default_migrations()`** to register silent retirements for deleted Shadow/Reclaimer tasks and RC5 save migrations (all 8 exported functions + 1 constant table):

```lua
local tm = require("std.task_migrations")

-- Rewrite queued tasks from older saves onto a new ccb_hooks target during save validation
tm.migrate_task("my_mod", "eoc:EOC_OLD_TIMER", "my_mod:timers.on_fire", {
    owner = "my_mod",
    map_args = function(args)
        -- Convert legacy "x, y, z" coordinate strings into typed tripoint_abs_ms values
        return { target_pos = tm.parse_tripoint_if_string(args.target_pos) }
    end,
})
-- Silently drop obsolete tasks from removed quests so players see no load-time warning popups
tm.retire_task("my_mod", "eoc:EOC_DELETED_QUEST")
```

- **`migrate_task(old_owner, old_handler, target, opts?)`**: Registers a load-time task rewrite via `ccb.runtime.migrate_task_handler`. When `target` is a hook ID string, flattens legacy `task.payload.vars`, runs optional `opts.map_args(raw_args, task)`, and redirects execution to `{ hook_id = target, args = final_args, owner = opts.owner }`. Also accepts a custom rewrite function or `nil`.
- **`migrate_world_every(old_owner, old_handler, hook_id, extra_args?, target_owner?)`**: Rewrites a legacy global recurring task (`"eoc_glob:..."`) onto a `hooks.every` world hook, merging `extra_args` and setting `__ccb_every_tick = true`.
- **`retire_task(old_owner, old_handler)`**: Silently drops an obsolete queued task on save load without warning popups.
- **`retire_tasks(entries)`**: Silently retires an array of `{ old_owner, old_handler }` pairs.
- **`parse_tripoint_if_string(v)`**: Re-exported from `std.variables` for convenience in `map_args`.
- **`install_retired_shadow_reclaimer_tasks()`** / **`install_rc5_task_migrations()`** / **`install_default_migrations()`**: Install built-in `RETIRED_SHADOW_RECLAIMER_TASKS` (39 `{ owner, handler }` pairs) and core RC5 task rescues (already invoked automatically on module load).

---

## Domain Formulas and Phases

High-frequency numeric formulas and content lifecycle phases bind directly to `ccb.runtime.handler(id, fn)`. Forward to `hooks.call` or `hooks.query` inside your handler whenever you want downstream Mods to wrap or override that behavior.

### Magic and Spell Formulas

Bind handler IDs on `define_magic_type` / `MagicType` or override per spell on `define_spell` / `Spell`. Lookup precedence is **spell handler → `magic_type` handler → built-in default**:

```lua
local ccb = require("ccb")

-- Casting XP formula handler: must return a finite non-negative integer clamped to [0, 2147483647]
ccb.runtime.handler("my_cast_xp", function(ctx)
    return math.min(2147483647, math.max(0, math.floor((ctx.input or 0) * 1.5)))
end)

-- Bind shared magic-system formulas and failed-cast fractions in *.data.lua
ccb.content.define_magic_type {
    id = "my_sorcery",
    casting_xp_formula = "my_cast_xp",
    failure_cost_fraction = 0, -- Lose 0% energy on a failed cast (defaults to 0)
    failure_experience_fraction = 0.2, -- Award 20% casting XP on failure (defaults to 0.2)
}
```

- **Payloads & numeric bounds**:
    - `get_level_formula` (`phase = "level_for_experience"`, `ctx.experience`), `exp_for_level_formula` (`phase = "experience_for_level"`, `ctx.level`), and `casting_xp_formula` (`phase = "casting_experience"`): receive `{ magic_type_id, spell_id, phase, input, caster, ... }` and must return a finite non-negative value in `[0, 2147483647]`.
    - `failure_chance_formula` (`phase = "failure_chance"`): must return a finite number clamped to `[0.0, 1.0]`.
    - Failure costs & backlash: `define_magic_type` supports `failure_cost_fraction` (default `0`) and `failure_experience_fraction` (default `0.2`), while `MagicType` also exposes dynamic `:failure_cost(id)`, `:failure_experience(id)`, and `on_failure` (`{ magic_type_id, spell_id, caster }`).

### Enchantment Modifiers and Vision

Because `ccb.content.Enchantment` evaluates modifiers during save reconstruction before `world_ready`, declare detached inputs explicitly:

```lua
local ccb = require("ccb")

-- Enchantment modifiers run during save-load character reconstruction (before world_ready)
ccb.runtime.handler("my_ench_speed_mult", function(ctx)
    -- Grant +0.02 speed per dodge level (defaults to 0 when the skill is untrained)
    return (ctx.skills["dodge"] or 0) * 0.02
end)

-- Declare load_skills = { "dodge" } explicitly so ctx.skills["dodge"] is populated during save reconstruction
ccb.content.add(ccb.content.Enchantment { id = "ENCH_AGILE_STEP", native_modifier_order = true }
    :value("SPEED", { add_handler = "my_ench_speed_mult", load_skills = { "dodge" } }))
```

- **Modifier slots**: `:value(slot, opts)`, `:incoming_damage(type, opts)`, `:melee_damage(type, opts)`, and `:post_armor_damage(type, opts)` accept `add_handler` and `multiply_handler`; set `load_skills` (`{}` for `ctx.stats` alone) or `load_spell_levels` to enable save-reconstruction evaluation.
- **Activation & vision**: Top-level `condition_handler` pairs with `load_character_inputs` (`ctx.character_inputs`); `:vision(opts)` accepts `distance_handler`, `condition_handler`, and `target_inputs` (`ctx.target_inputs`). Per-item constant relics (`item_instance = true`) reject dynamic numeric and distance handlers.

### Martial Arts and Techniques

Styles and techniques bind synchronous post-phase callbacks and tactical planners:

```lua
local ccb = require("ccb")

-- Post-block phase callback invoked synchronously after native martial-art block buffs apply
ccb.runtime.handler("my_style_on_block", function(ctx)
    -- Verify ctx.character (GameHandle) is still valid/alive after the hit before applying side effects
    if not ctx.character:is_valid() then return end
end)

-- In *.data.lua (or chain :on("block", id) on the MartialArt builder in main.lua)
ccb.content.set_martial_art_handler("style_my_guard", "block", "my_style_on_block")
```

- **11 `CcbMartialArtPhase` phases**: `"static"`, `"move"`, `"pause"`, `"hit"`, `"attack"`, `"dodge"`, `"block"`, `"gethit"`, `"miss"`, `"crit"`, and `"kill"` (invoked after native phase buffs).
- **Technique handlers**: `define_technique` accepts `when` (`CcbTechniqueCombatContext -> boolean`) and `on_apply` (`CcbTechniqueApplicationContext`); `Technique` builders support `active_when` (`CcbTechniqueConditionPayload -> boolean`), `cooldown_duration`, `charge_damage` (`1..max_multiplier`), `grapple_plan` (`CcbTechniqueGrapplePlan`), and `position_plan` (`CcbTechniquePositionPlan`).

### Content Interaction Callbacks

| Domain | Field or Builder Method | Payload & Return Contract |
| --- | --- | --- |
| **Spells** | `impact_handler` / `:lua_impact(id)`, `caster_when`, `target_when` | Per-tile impact `{ caster, target_creature?, spell, target, level }`; predicates return `boolean` |
| **Terrain & furniture** | `examine_handler` / `:on_examine(id)` | `{ target_kind, target_id, terrain_id, furniture_id, character, position }` |
| **Traps** | `TrapDefinition:on_trigger(id)` | `{ trap_id, position, creature?, trigger_kind }`; return `true` to continue native action, `false`/`nil` when handled |
| **Items** | `:on_use`, `:on_tick`, `:on_consume` | `{ item, character?, position }` (`on_use` returns charges/cost; `on_tick` returns positive int retention policy) |
| **Addictions** | `AddictionType:tick_policy(id)` | `{ addiction_type_id, intensity, sated_turns, character }`; must return `boolean` |
| **Missions** | `MissionDefinition:start_with` / `finish_with` / `fail_with`, `complete_when` | Phase payload `{ mission = MissionToken, mission_type, phase, character, giver? }`; `complete_when` is read-only |
| **Vehicle parts** | `VehiclePart { on_activate = id }` | `{ part_id, part_index, character, vehicle, mount }` |
| **Overmap tiles & specials** | `on_entry`, `on_exit`, `condition_handler`, `on_place` | Uses `abs_omt` coordinates; `condition_handler` must return `boolean` |
| **Snippets** | `SnippetCategory` entry `on_examine = id` | `{ snippet_id, category_id, item_type_id, character }` |

---

## Built-In World Event Hooks

Core `dda` scripts expose portal storms, delayed LIXA hallway unfolding, and camp construction completions as public `ccb_hooks` so add-ons can customize them via `hooks.wrap` or `hooks.override`:

| Built-In Hook ID | Kind | Parameters | Purpose |
| --- | --- | --- | --- |
| `dda:portal_storm.start` / `stop` | `"action"` | `{ actor = "creature?" / "character?" }` | Start or end a portal storm |
| `dda:portal_storm.begin_early` / `finish_early` | `"action"` | `{ actor = "character?" }` | Early warning and storm center placement |
| `dda:portal_storm.worsen` / `cycle` | `"action"` | `{ actor = "character?" }` | Escalate storm intensity or run periodic checks |
| `dda:portal_storm.cycle_interval` | `"action"` | `{}` | Compute next storm delay (uses RNG, so `action`) |
| `dda:portal_storm.end_due` | `"action"` | `{ actor = "character?" }` | Scheduled storm termination entry point |
| `dda:lixa_hallway.unfold_hallway` | `"action"` | `{ actor = "character", stage = "integer" }` | Staged delayed LIXA hallway expansion |
| `dda:mission_construction.finish_isherwood_wall` | `"action"` | `{ actor = "character?" }` | Delayed Isherwood wall construction callback |

<details>
<summary>For engine contributors: dual-path fast dispatch and handle rebinding internals</summary>

- **Same-state zero-boundary fast path**: When winning `when`, `run`, and all `wrappers` (or `event` `listeners`) live inside the caller's `sol::state` (`single_state == true`), `ccb_hooks.lua` compiles a pure Lua closure chain at `hooks_frozen` with zero C++ boundary overhead.
- **Cross-state slot dispatch**: When providers span multiple Mod `sol::state` instances, C++ `HookRegistry` marshals parameters by integer `slot_id` and advances `next(p)`. Both paths share `max_hook_depth = 64`.
- **Lossless task handle rebinding**: `hooks.schedule` detects `userdata` exposing `.is_valid` and `.identity_generation`, lifts `actor` and `target` into native `actor_handle` and `participant_handles`, and injects `HookReboundHandle` at fire time without mutating saved `task.payload`.
- **Purity guard**: `native.with_purity` blocks `services.random.*`, `services.message*`, `services.variables.set*`, `ccb.state.*.set`, `ccb.tasks.*`, and `hooks.schedule` during `hooks.query`.

</details>
