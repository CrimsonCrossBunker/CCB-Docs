---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.native-hooks
title: Native Hook Engine, Standard Modules & Domain Handlers Reference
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
translation_source_fingerprint: 9c8025b1b611e34069e6a2fd9551275121a00c0da88dade60c217efcff65c99e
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.native-hooks%29%3A+&body=Document+ID%3A+api.lua.v1.reference.native-hooks%0ALanguage%3A+en%0AVerified+commit%3A+6fcb4dc9389451a22f23a1322134ce9b4a416300%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Native Hook Engine & SDK (`require("ccb_hooks")`)

The Native Hook Engine provides typed, load-time-resolved cross-Mod behavior extension points layered on Lua-first Platform v1 (`require("ccb")`). All Mod authors access the public Hook SDK via:

```lua
local hooks = require("ccb_hooks")
```

For declarative dialogue and widget predicates/actions (zero EOC interpreter / string `math_parser`), see [Declarative Dialogue & Widget Reference](./declarative-dialogue.md). For the auto-generated SDK signatures, full 62-hook engine table, and `std.*` index, see [Native Hooks & Events Dictionary](../hooks-reference.md).

## Architecture Overview

Every Mod executes inside its own isolated Lua state (`sol::state`). The Native Hook Engine separates load-time registration from runtime dispatch via three core guarantees:

1. **Load-only mutation & `hooks_frozen` barrier**:
   All `hooks.define`, `hooks.override`, `hooks.wrap`, and `hooks.on` calls must execute during Mod startup (`main.lua` evaluation). Once all Mod `main.lua` files finish and native runtime bridges start, C++ freezes `HookRegistry` and emits `hooks_frozen` **before** `character_ready` and `world_ready`. Calling `hooks.define`, `hooks.override`, `hooks.wrap`, or `hooks.on` after `hooks_frozen` raises an error.
2. **Deterministic cross-Mod resolution**:
   At `hooks_frozen`, `HookRegistry` resolves providers using transitive Mod dependencies (`dependencies` in mod metadata and `mod.lua`), falling back to world Mod load order. Each hook receives an integer `slot_id`, winning `when` and `run` providers, and an outermost-first `wrappers` chain (`Mod Top -> Mod Mid -> Base Mod`). Sibling mods without a dependency edge overriding the same hook log a conflict warning recommending `hooks.wrap`.
3. **Dual dispatch path (fast local closures vs cross-state slots)**:
   - **Single-state fast path**: When a hook's winning `when`, `run`, and all `wrappers` (or `event` listeners) originate in the caller's own Lua state, `ccb_hooks.lua` synthesizes direct local Lua closures on `hooks_frozen` with zero C++ dispatch overhead.
   - **Cross-state path**: When providers span multiple Lua states, dispatch routes by integer `slot_id` through C++ `HookRegistry`, marshalling arguments and return values across states and advancing a C++-managed `wrap` cursor on `next(p)`.

Both paths enforce a combined recursion depth cap of `MAX_HOOK_DEPTH = 64` and raise an error containing the full Hook call chain on overflow.

## Canonical Hook IDs & Official Prefix Map

Every Hook ID must match:

```text
^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$
```

For `hooks.define`, the prefix before `:` must equal the defining Mod's normalized prefix:

| Runtime Mod ID | Official Hook Prefix |
| --- | --- |
| `ccb` | `dda` |
| `mindovermatter` | `mom` |
| `xedra_evolved` | `xedra` |
| `Isolation_Protocol` | `isolation_protocol` |
| `desertpack` | `desert_region` |
| `perk_melee_system` | `perk_melee` |
| `xedra_evolved_innawoods` | `xedrawood` |
| Any other Mod ID | Lowercased `mod_id` |

## Hook Kinds & Semantics

| Kind | Primary Call | `when` Predicate | `wrappers` (`wrap`) | Typical Use |
| --- | --- | --- | --- | --- |
| `"action"` | `hooks.call(id, p?, opts?)` | Optional; queried explicitly via `hooks.query(id, p?, opts?)` | Wraps `run` | Imperative game effects, spells, dialogs, actions |
| `"query"` | `hooks.query(id, p?, opts?)` | Optional gating predicate before `run` | Wraps `run` | Pure read-only calculations & predicates |
| `"event"` | `hooks.emit(id, p?)` | Forbidden | Forbidden (`hooks.on` only) | Multi-listener notifications |

> **Important (`action` vs `when`)**: `hooks.call(id, p)` on an `"action"` hook **never** auto-short-circuits on `when`. An action's `run` executes directly (through any `wrap` chain), preserving internal `if ... else ...` failure branches. Evaluate `when` explicitly via `hooks.query(action_id, p)`.

## Lua SDK API (`require("ccb_hooks")`)

### Registration (Load Time Only)

- `hooks.define { id, kind, params, when?, run? }`
  - `id`: Canonical `<prefix>:<domain>.<action>` matching the defining Mod's prefix.
  - `kind`: `"action" | "query" | "event"`.
  - `params`: **Required** schema table (`{}` for zero-parameter hooks). Supported field specs include `"any"`, `"nil"`, `"boolean"`, `"number"`, `"integer"`, `"string"`, `"table"`, `"character"`, `"avatar"`, `"npc"`, `"monster"`, `"creature"`, `"item"`, `"vehicle"`, `"point"`, `"tripoint"`, `"coord"`, `"duration"`, `"time_point"`, `"game_id"`, `"unit"`, `"zone"`, optional suffix `?`, unions `"a|b"`, or `{ type = "...", required = boolean }`.
  - `when`: Optional pure predicate `function(p) -> boolean`. Forbidden on `"event"`.
  - `run`: Required for `"action"` and `"query"`. Forbidden on `"event"`.
- `hooks.override(id, spec)`
  - Replaces `when`, `run`, or both (`{ when = fn }`, `{ run = fn }`, `{ when = fn, run = fn }`). Partial overrides preserve the unreplaced function from lower-precedence providers.
- `hooks.wrap(id, fn)`
  - Registers `function(next, p) ... return next(p) end` around `"action"` or `"query"` `run`. Outermost wrapper runs first.
- `hooks.on(id, fn)`
  - Subscribes `function(p)` to an `"event"` hook.

### Execution, Optional Calls & Purity

- `hooks.call(id, p?, opts?)`:
  - Invokes an `"action"` hook (or delegates a `"query"` hook to `hooks.query`). Throws on `"event"` hooks.
  - `opts?: { optional?: boolean }`: When `opts.optional == true` and no provider is registered **after** `hooks_frozen`, `hooks.call` validates `p` (must be table or nil) and returns `nil` instead of throwing an unknown-hook error. Calling before `hooks_frozen` always throws.
- `hooks.query(id, p?, opts?)`:
  - On `"query"` hooks: checks `when(p)` if defined (returning falsy without calling `run`), otherwise executes `wrappers -> run(p)`.
  - On `"action"` hooks: evaluates winning `when(p)` (returning `true` when `when` is nil).
  - When `opts.optional == true` after `hooks_frozen` and no provider is registered, `hooks.query` returns `false`.
  - Always executes under C++ `purity_guard`, failing immediately if `services.random.*`, `services.message*`, variable writes (`services.variables.set*`), state writes (`services.state.*.set`), `tasks.*`, or `hooks.schedule` are invoked anywhere in the call tree (across all Lua states).
- `hooks.emit(id, p?)`: Synchronously invokes all listeners on an `"event"` hook.
- In dev/test mode (`ccb._hooks_native.is_dev_mode()`), `hooks.call`, `hooks.query`, and `hooks.emit` validate `p` against `params`.

### Scheduling, Handle Lifting & Recurring Loops

- `hooks.schedule(turns, hook_id, args?, opts?)`:
  - Schedules persistent `"__ccb_hook_task"` with `{ hook_id = hook_id, args = clean_args }` after `math.max(1, math.floor(turns))` turns. Cross-Mod target hooks are supported.
  - `opts`: `{ scope = "world"|"character", actor = GameHandle?, participants = table?, interval_turns = integer? }`. Defaults `scope` to `"character"` when an actor handle is present, otherwise `"world"`.
  - **Option A handle lifting (`actor` and `target`)**:
    - `ccb_hooks.lua` shallow-copies `args` and `opts`, checks `args.actor` and `args.target` with `is_schedule_game_handle(v)` (`userdata` exposing `.is_valid` function and `.identity_generation`), and automatically lifts live `GameHandle` values out of serialized `clean_args` into `resolved_opts.actor` (`actor_handle`) and `resolved_opts.participants.target` (`participant_handles` in C++ `persistent_task`).
    - Coordinate values (`TripointCoord`) and primitives stay inside `args` untouched.
    - Non-`actor`/non-`target` `GameHandle` instances inside `args` remain forbidden and are rejected at C++ persistence validation time.
    - On execution (`task_migration.cpp` / `task_runner.cpp`), C++ rebinds both `actor_handle` into `p.actor` and `participant_handles` entries (e.g., `p.target`) as `HookReboundHandle` without mutating stored `task.payload`.
- `hooks.every { id, scope, interval, start_key?, deact_key?, legacy_due_key?, stop_when?, avatar_only?, args? }`:
  - `scope = "world"`: Checks `deact_key` (`services.variables.get_global` and `ccb.state.world`) and `start_key` (`eoc_glob_started:*` in `ccb.state.world`) on `world_ready`, avoiding duplicate startup scheduling when loading existing saves. Action hooks returning `false` continue rescheduling unless `deact_key` or `stop_when` triggers.
  - `scope = "character"`: Registers per-character recurring timers honoring `eoc_deact:*`, `legacy_due_key` (`__ccb_recurring_<uint64>`), numeric or function `interval`, and `avatar_only` (default `true`).

### Inspection

```lua
local info = hooks.provider_info(hook_id)
```

Headless CLI inspection of registered hooks, winning providers, wrapper chains, and sibling conflicts:

```bash
ccb_headless --list-hooks [--json] [mod_id...]
```

## Pure-Lua Standard Modules (`data/lua/std/*`)

Core shared helpers live in pure-Lua modules loadable via `require("std.<module>")`:

- **`std.table`** (`data/lua/std/table.lua`):
  - `shallow_copy(tbl)`, `merge_missing(dst, src)`, `merge_into(dst, src)`, `extend(dst, list)`, `contains(list, val)`, `is_empty(tbl)`
- **`std.math`** (`data/lua/std/math.lua`):
  - `apply_op(cur, val, op)`: supports `"="` (or `nil`), `"+="`, `"-="`, `"*="`, `"/="`, `"%="`
  - `round_half_away(v)`, `clamp(v, lo, hi)`, `rl_dist(a, b)` (2D Chebyshev distance between `{x, y, z}` tripoints on the same `z`-level, or `999999`), `time_since(point_turns, unit_div?)`, `time_until_named(kind, is_since?)` (`"midnight"|"noon"|"sunset"|"sunrise"|"night_time"|"daylight_time"`)
- **`std.variables`** (`data/lua/std/variables.lua`):
  - `safe_id(kind, name)` (validates via `services.types.id`), `global_num(k, default?)`, `global_str(k, default?)`, `get_num(actor, k, default?)`, `get_num_opt(actor, k)`, `get_str(actor, k, default?)`, `set_var(scope, actor, k, val)` (`"global"` or character handle; `nil` removes, booleans store `1`/`0`), `var_exists(scope, actor, k)`
  - Coordinate helpers: `get_tripoint(scope, actor, k)`, `parse_tripoint_if_string(v)`, `adjust_tripoint_axis(scope, actor, k, axis, val, op?)`
- **`std.task_migrations`** (`data/lua/std/task_migrations.lua`):
  - `migrate_task(old_owner, old_handler, target, opts?)`, `migrate_world_every(old_owner, old_handler, hook_id, extra_args?, target_owner?)`, `retire_task(old_owner, old_handler)`, `retire_tasks(entries)`, `parse_tripoint_if_string`
  - Built-in silent retirement lists & installers: `RETIRED_SHADOW_RECLAIMER_TASKS` (37 legacy Shadow/Reclaimer tasks / 39 entries), `install_retired_shadow_reclaimer_tasks()`, `install_rc5_task_migrations()`, `install_default_migrations()` (runs automatically on `require("std.task_migrations")`).
  - Backed directly by `ccb.runtime.migrate_task_handler(old_owner, old_handler, fn_or_nil)`, executed in `task_runner` before invalid-task retirement.

## Native Content Handlers & Hooks (Replacing Legacy Domain EOCs)

Domain triggers previously bound to legacy `effect_on_condition` IDs now attach directly to native content definitions using named handlers registered via `ccb.runtime.handler(handler_id, fn)` (which may in turn delegate to `hooks.call` / `hooks.query` / `hooks.emit` across Mods):

| Domain | Content Binding | Payload & Return Contract |
| --- | --- | --- |
| **Spells** | `define_spell` / `Spell`: `impact_handler` / `:lua_impact(id)`, `caster_when`, `target_when` (and `:caster_when(id, msg)`, `:target_when(id, msg)`) | `impact_handler` / `lua_impact` runs per impacted tile: `{ caster, target_creature?, spell, target (bubble coord), level }`. `caster_when` / `target_when` receive `{ speaker, interlocutor, has_speaker, has_interlocutor, spell, phase }` and return `boolean`. |
| **Examine (Terrain / Furniture)** | `Terrain:on_examine(id)`, `Furniture:on_examine(id)`, ordered `examine_handler` | Receives `CcbTileExamineContext`: `{ target_kind ("terrain"|"furniture"), target_id, terrain_id, furniture_id, character, position (abs_ms) }`. |
| **Items** | `Item:on_use(id, label?, desc?, opts?)`, `Item:on_tick(id)`, `Item:on_consume(id, label?)`, static `on_consume` | `on_use` / `on_tick` receive `{ item, character?, position }` (`character` is `nil` when uncarried; `on_tick` positive integer return retains engine charge/destruction policy; `on_use` returns move cost). |
| **Addictions** | `AddictionType:tick_policy(id)` | Receives `{ addiction_type_id, intensity, sated_turns, character }`; must return `boolean` (whether the tick produced an observable effect). |
| **Vehicle Parts** | `VehiclePart { on_activate = id }` | Receives `{ part_id, part_index, character, vehicle (GameHandle), mount (vehicle_mount_ms) }`. |
| **Overmap Terrain & Specials** | `OvermapTerrain { on_entry = id, on_exit = id }`, `OvermapSpecial { condition_handler = id, on_place = id }` | Terrain entry/exit receives `{ terrain_id, phase ("entry"|"exit"), character, old_position (abs_omt), new_position (abs_omt) }`. Special condition/placement receives `{ special_id, phase ("condition"|"placement"), position (abs_omt), rotation, city_name, city_size, city_population }` (`condition_handler` returns `boolean`). |
| **Snippets** | `SnippetCategory` entry field `on_examine = id` | Receives `SnippetExaminePayload`: `{ snippet_id, category_id, item_type_id, character }`. |

## Native Lua Spell & Magic-Type Formula Handlers (Replacing `jmath`)

All legacy `jmath` / `MathFunction` JSON & Lua registrations have been removed. `define_magic_type` / `MagicType` and per-spell overrides on `define_spell` / `Spell` bind named `ccb.runtime.handler` callbacks directly:

- **`define_magic_type` fields**: `get_level_formula`, `exp_for_level_formula`, `casting_xp_formula`, `failure_chance_formula`, `on_failure`.
- **`MagicType` builder methods**: `:progression(level_for_experience_id, experience_for_level_id)`, `:casting_experience(id)`, `:failure_chance(id)`, `:failure_cost(id)`, `:failure_experience(id)`, `:on_failure(id)`.
- **`define_spell` / `Spell` per-spell overrides**: `get_level_formula`, `exp_for_level_formula` (also valid when a spell has no `magic_type` / `energy_source = "NONE"`). Resolution precedence: per-spell handler -> `magic_type` handler -> engine built-in log/exp fallback.
- **Handler payload**:
  ```lua
  -- ctx passed to formula handlers
  {
      magic_type_id = string, -- "" when spell has no magic_type
      spell_id = string,
      phase = "level_for_experience"
          | "experience_for_level"
          | "casting_experience"
          | "failure_chance"
          | "failure_cost"
          | "failure_experience",
      input = number,
      experience = number?, -- set when phase == "level_for_experience"
      level = number?,      -- set when phase == "experience_for_level"
      caster = GameHandle?,
  }
  ```
- **Native numeric bounds (`invoke_magic_type_number_handler`)**:
  - Handlers must return **exactly one** finite number `>= 0.0`.
  - `"level_for_experience"`, `"experience_for_level"`, and `"casting_experience"` must not exceed `INT_MAX` (`2147483647`). Native callers floor `level_for_experience` to `>= 0`, return `0` directly when `exp_for_level(0)` is queried, and ceil `experience_for_level`.
  - `"failure_chance"` must lie in `[0.0, 1.0]`; clamp computed chances inside `[0.0, 1.0]` in Lua before returning.

## Standalone Procedural Event & Timer Hooks (L5)

Beyond content-bound callbacks and dialogue logic, standalone procedural event listeners (`ccb.runtime.on`, `ccb.runtime.hook`) and delayed/recurring timers (`hooks.schedule`) across `dda` and bundled Mods expose typed `ccb_hooks` extension points so downstream Mods can inspect, `wrap`, or `override` world-simulation steps without copying core scripts.

### Key Core Procedural Hook Families (`dda`)

| Hook ID | Kind | `params` Schema | Role |
| --- | --- | --- | --- |
| `dda:portal_storm.start` | `"action"` | `{ actor = "creature?" }` | Activates a portal storm and schedules `dda:portal_storm.end_due`. |
| `dda:portal_storm.stop` | `"action"` | `{ actor = "character?" }` | Ends an active portal storm and invokes `dda:portal_storm.worsen`. |
| `dda:portal_storm.begin_early` | `"action"` | `{ actor = "character?" }` | Picks storm center and delegates to `dda:portal_storm.finish_early`. |
| `dda:portal_storm.finish_early` | `"action"` | `{ actor = "character?" }` | Sets early portal storm warning state and schedules `dda:portal_storm.start_due`. |
| `dda:portal_storm.worsen` | `"action"` | `{ actor = "character?" }` | Scales post-storm strength, duration, or distance thresholds. |
| `dda:portal_storm.cycle` | `"action"` | `{ actor = "character?" }` | Periodic portal storm cycle step (dispatches `begin_early` or `worsen`). |
| `dda:portal_storm.cycle_interval` | `"action"` | `{}` | Returns integer turn delay until the next cycle (`action`, not `query`, because it uses `services.random`). |
| `dda:portal_storm.end_due` | `"action"` | `{ actor = "character?" }` | Scheduled timer target that ends the active portal storm via `dda:portal_storm.stop`. |
| `dda:lixa_hallway.unfold_hallway` | `"action"` | `{ actor = "character", stage = "integer" }` | Delayed map-unfold step for the LIXA infinite corridor. |
| `dda:mission_construction.finish_isherwood_wall` | `"action"` | `{ actor = "character?" }` | Delayed completion callback for Isherwood wall construction. |

### L5 Design & Compatibility Rules

- **Thin runtime adapters**: Engine lifecycle subscriptions (`ccb.runtime.on`, `ccb.runtime.hook`) and content-referenced handlers (`on_start`, `on_examine`, `lua_impact`) stay thin 1–3 line adapters delegating to `hooks.call` / `hooks.query`.
- **Prefer `hooks.wrap` across sibling Mods**: Total-conversion and expansion Mods customizing shared `dda:portal_storm.*` hooks (for example, `innawood:portal_storm.worsen` wrapping `dda:portal_storm.worsen`) use `hooks.wrap` rather than `hooks.override` so independent sibling Mods compose with zero conflict warnings.
- **RNG-bearing interval calculators use `kind = "action"`**: Because `hooks.query` enforces `purity_guard` (forbidding `services.random`), hooks that roll randomized delays (such as `dda:portal_storm.cycle_interval`) must declare `kind = "action"`.
- **Per-object pure data callbacks remain outside `HookRegistry`**: High-frequency enchantment evaluators, spell-math formulas, technique predicates, and monster-attack predicates remain direct `ccb.runtime.handler` callbacks rather than global hooks.
- **Savegame task migration**: Every standalone timer converted from `ccb.tasks.after*` to `hooks.schedule` registers a `task_migrations.migrate_task(old_owner, old_handler, new_hook_id)` rule in `<Mod>/migrations/task_handlers.lua` (required from `main.lua`, using the Mod's exact runtime `id` as `old_owner`, e.g., `"ccb"` for `dda` and `"innawood"` for `innawood`).
