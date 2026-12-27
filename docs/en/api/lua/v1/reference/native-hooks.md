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

# Cross-Mod Hooks (`require("ccb_hooks")`) and Lua Standard Helpers

Want your Mod to expose clean extension points—or tweak another Mod's logic without copying its files? Require the pure-Lua hook helper:

```lua
local hooks = require("ccb_hooks")
```

For declarative dialogue and sidebar widget rules, see [Declarative Dialogue & Widget Rules](./declarative-dialogue.md). For the generated catalog of all 62 engine hooks, see [Native Hooks & Events Dictionary](../hooks-reference.md).

---

## 1. Three Simple Rules

1. **Register during loading only**: Call `hooks.define`, `hooks.override`, `hooks.wrap`, and `hooks.on` while `main.lua` loads. Right before `character_ready` and `world_ready`, the engine broadcasts `hooks_frozen` and locks the registry; registering or changing hooks after that throws an error.
2. **Dependency order decides winners**: When two Mods touch the same hook, the downstream dependent wins. `hooks.wrap` stacks wrappers like an onion (`top Mod -> middle Mod -> base Mod`). If two unrelated sibling Mods edit the same hook, CCB logs a warning and suggests `hooks.wrap`.
3. **Max recursion depth is `64`**: Guards against infinite hook loops and reports the full call chain when exceeded.

### Valid hook IDs and official prefixes

Hook IDs must match `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`, and the prefix before `:` must match the defining Mod's canonical prefix:

| Runtime `mod_id` | Official prefix |
| --- | --- |
| `ccb` | `dda` |
| `mindovermatter` | `mom` |
| `xedra_evolved` | `xedra` |
| `Isolation_Protocol` | `isolation_protocol` |
| `desertpack` | `desert_region` |
| `perk_melee_system` | `perk_melee` |
| `xedra_evolved_innawoods` | `xedrawood` |
| Any other Mod ID | lowercased `mod_id` |

---

## 2. Picking a Hook Kind

| Kind (`kind`) | How to invoke | `when` check | Supports `wrap` | Best for |
| --- | --- | --- | --- | --- |
| `"action"` | `hooks.call(id, p?, opts?)` | Optional (preview / explicit `hooks.query` only) | Yes | State-changing actions, spells, dialogue outcomes |
| `"query"` | `hooks.query(id, p?, opts?)` | Optional (gates `run`) | Yes | Read-only checks and numeric queries |
| `"event"` | `hooks.emit(id, p?)` | Not allowed | Not allowed (use `hooks.on`) | One-to-many notifications |

> **Common pitfall**: `hooks.call(id, p)` on an `"action"` hook **never** skips `run` based on `when`, so internal failure branches keep running. Call `hooks.query(action_id, p)` explicitly when checking preconditions.

---

## 3. Core `ccb_hooks` Functions by Example

### 3.1 Define a hook (`hooks.define`)

`params` is **required** (use `{}` when there are no parameters). Supported types include `"any"`, `"nil"`, `"boolean"`, `"number"`, `"integer"`, `"string"`, `"table"`, `"character"`, `"avatar"`, `"npc"`, `"monster"`, `"creature"`, `"item"`, `"vehicle"`, `"point"`, `"tripoint"`, `"coord"`, `"duration"`, `"time_point"`, `"game_id"`, `"unit"`, and `"zone"`, plus optional `?`, unions `"a|b"`, or `{ type = "...", required = boolean }`.

```lua
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:camp.heal_tick",
    kind = "action",
    params = { actor = "character", amount = "integer?" },
    when = function(p) return p.actor:is_valid() end,
    run = function(p)
        -- Apply healing; supply a default when amount is omitted
        local amt = p.amount or 5
        return amt
    end,
}
```

### 3.2 Replace (`override`) or wrap (`wrap`)

Use `override` to replace `when` and/or `run` (partial overrides keep the lower-priority half). Prefer **`wrap`** so multiple add-on Mods stack cleanly:

```lua
hooks.wrap("my_mod:camp.heal_tick", function(next_fn, p)
    p.amount = (p.amount or 5) + 2
    return next_fn(p)
end)

-- Partial override: replaces run while keeping the existing when predicate
hooks.override("my_mod:camp.heal_tick", {
    run = function(p) return (p.amount or 5) * 2 end,
})
```

### 3.3 Broadcast and listen (`hooks.on` / `hooks.emit`)

```lua
hooks.define { id = "my_mod:storm.changed", kind = "event", params = { active = "boolean" } }

hooks.on("my_mod:storm.changed", function(p)
    ccb.services.message(p.active and "Storm started" or "Storm ended")
end)

hooks.emit("my_mod:storm.changed", { active = true })
```

### 3.4 Dispatch and pure queries (`hooks.call` / `hooks.query`)

- Pass `{ optional = true }` **after** `hooks_frozen` when a target hook may not be installed: `call` returns `nil`, and `query` returns `false` (before `hooks_frozen` it still errors).
- **`hooks.query` forbids side effects**: calling `services.random.*`, `services.message*`, variable writes, `ccb.state.*.set`, `tasks.*`, or `hooks.schedule` inside it raises an error immediately.

```lua
local can_run = hooks.query("my_mod:camp.heal_tick", { actor = avatar }, { optional = true })
if can_run then
    hooks.call("my_mod:camp.heal_tick", { actor = avatar, amount = 8 })
end
```

### 3.5 Delayed and recurring hooks (`hooks.schedule` / `hooks.every`)

- **`hooks.schedule(turns, hook_id, args?, opts?)`**: fires at least 1 turn later and supports cross-Mod hook IDs.
- **Automatic `actor` and `target` handling**: pass `args = { actor = char_h, target = mob_h }` directly; `ccb_hooks` lifts those two handles out of the saved payload and re-attaches fresh handles when the task runs. **Handles under any other key name are rejected during persistence.**
- `opts` accepts `scope` (defaults to `"character"` when an actor handle is present, else `"world"`), `actor`, `participants`, and `interval_turns`.

```lua
hooks.schedule(10, "my_mod:camp.heal_tick", {
    actor = avatar,
    amount = 6,
})
```

Register recurring tasks with `hooks.every`:

```lua
hooks.every {
    id = "my_mod:camp.heal_tick",
    scope = "character",
    interval = 60,
    deact_key = "my_mod_stop_heal",
    avatar_only = true,
}
```

- `scope = "world"` pairs `start_key` and `deact_key` to prevent duplicate scheduling on reload; returning `false` does **not** stop future ticks—use `deact_key` or `stop_when`.
- `scope = "character"` supports fixed or function `interval`, `legacy_due_key` for older saves, and `avatar_only` (default `true`).

### 3.6 Inspecting the winning provider

```lua
local info = hooks.provider_info("my_mod:camp.heal_tick")
if info then
    ccb.services.message("Winner: " .. info.run_owner_mod_id)
end
```

From the command line, dump every registered hook, winner chain, and sibling conflict:

```sh
ccb_headless --list-hooks --json
```

---

## 4. Built-In Lua Helpers (`require("std.<module>")`)

Four helper modules live under `data/lua/std/`:

- **`std.table`**: `shallow_copy(tbl)`, `merge_missing(dst, src)`, `merge_into(dst, src)`, `extend(dst, list)`, `contains(list, target)`, `is_empty(tbl)`.
- **`std.math`**: `apply_op(cur, val, op)` (`"="` / `"+="` / `"-="` / `"*="` / `"/="` / `"%="`), `round_half_away(v)`, `clamp(v, lo, hi)`, `rl_dist(a, b)` (2D Chebyshev distance on the same `z`; returns `999999` if invalid or different `z`), `time_since(point_turns, unit_div?)`, `time_until_named(kind, is_since?)`.
- **`std.variables`**: `safe_id(kind, name)`, `global_num(k, default?)`, `global_str(k, default?)`, `get_num(actor, k, default?)`, `get_num_opt(actor, k)`, `get_str(actor, k, default?)`, `set_var(scope, actor, k, val)`, `var_exists(scope, actor, k)`, `get_tripoint(scope, actor, k)`, `parse_tripoint_if_string(v)`, `adjust_tripoint_axis(scope, actor, k, axis, val, op?)`.
- **`std.task_migrations`**: `migrate_task(old_owner, old_handler, target, opts?)`, `migrate_world_every(...)`, `retire_task(old_owner, old_handler)`, `retire_tasks(entries)` (plus `install_default_migrations()`, invoked automatically on load).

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

## 5. Direct Content Callbacks & Spell Numeric Formulas

These game triggers bind directly to `ccb.runtime.handler(id, fn)` (forward to `hooks.call` / `hooks.query` / `hooks.emit` inside the handler if you want cross-Mod extensibility):

| Domain | Content field / method | Payload and return value |
| --- | --- | --- |
| **Spells** | `impact_handler` / `:lua_impact(id)`, `caster_when`, `target_when` | Per-tile impact: `{ caster, target_creature?, spell, target, level }`; predicates return `boolean` |
| **Examine tile/furniture** | `:on_examine(id)` / `examine_handler` | `{ target_kind, target_id, terrain_id, furniture_id, character, position }` |
| **Items** | `:on_use`, `:on_tick`, `:on_consume` | `{ item, character?, position }` (`on_use` returns move cost; `on_tick` returns positive int retention policy) |
| **Addictions** | `AddictionType:tick_policy(id)` | `{ addiction_type_id, intensity, sated_turns, character }`; must return `boolean` |
| **Vehicle parts** | `VehiclePart { on_activate = id }` | `{ part_id, part_index, character, vehicle, mount }` |
| **Overmap tiles/specials** | `on_entry`, `on_exit`, `condition_handler`, `on_place` | Uses `abs_omt` coordinates; `condition_handler` must return `boolean` |
| **Snippets** | `SnippetCategory` entry `on_examine = id` | `{ snippet_id, category_id, item_type_id, character }` |

**Spell & magic-type formulas**: legacy JSON math formulas are gone. Bind `get_level_formula`, `exp_for_level_formula`, `casting_xp_formula`, `failure_chance_formula`, `failure_cost`, `failure_experience`, and `on_failure` on `define_magic_type` / `MagicType` (or per-spell overrides on `define_spell` / `Spell`). Lookup order is **spell handler → `magic_type` handler → built-in default**. Return one non-negative finite number (levels/XP `<= 2147483647`; clamp `failure_chance` to `[0.0, 1.0]`).

---

## 6. Common Built-In World Event Hooks & Tips

Core `dda` scripts expose portal storms, delayed map expansions, and mission finishes as hooks so add-ons can extend them without copying scripts:

| Hook ID | Kind | Parameters | Purpose |
| --- | --- | --- | --- |
| `dda:portal_storm.start` / `stop` | `"action"` | `{ actor = "creature?" / "character?" }` | Start or end a portal storm |
| `dda:portal_storm.begin_early` / `finish_early` | `"action"` | `{ actor = "character?" }` | Early warning and storm center setup |
| `dda:portal_storm.worsen` / `cycle` | `"action"` | `{ actor = "character?" }` | Escalate intensity or run periodic checks |
| `dda:portal_storm.cycle_interval` | `"action"` | `{}` | Return next storm delay (uses RNG, so `action`) |
| `dda:portal_storm.end_due` | `"action"` | `{ actor = "character?" }` | Scheduled storm end callback |
| `dda:lixa_hallway.unfold_hallway` | `"action"` | `{ actor = "character", stage = "integer" }` | Delayed LIXA hallway expansion |
| `dda:mission_construction.finish_isherwood_wall` | `"action"` | `{ actor = "character?" }` | Delayed wall completion callback |

**Practical tips**:
- Prefer **`hooks.wrap`** on shared hooks so sibling Mods coexist cleanly.
- Use `kind = "action"` whenever an interval calculation calls `services.random`.
- When migrating old `ccb.tasks.after*` tasks, register `std.task_migrations.migrate_task(old_owner, old_handler, new_hook_id)` in `<Mod>/migrations/task_handlers.lua` (`dda`'s `old_owner` is `"ccb"`).

<details>
<summary>For engine contributors: dual-path dispatch and handle rebinding internals</summary>

- **Same-state fast path**: When winning `when`, `run`, and all `wrappers` (or `event` listeners) live in the caller's `sol::state`, `ccb_hooks.lua` compiles a local Lua closure at `hooks_frozen` with zero C++ boundary overhead.
- **Cross-state dispatch**: When providers span multiple `sol::state` instances, C++ `HookRegistry` dispatches by integer `slot_id` and advances `next(p)`. Both paths enforce `max_hook_depth = 64` (`hook_registry.h:29`).
- **Task handle rebinding**: `hooks.schedule` detects `userdata` exposing `.is_valid` and `.identity_generation`, lifts `actor` / `target` into C++ `actor_handle` / `participant_handles`, and injects `HookReboundHandle` at fire time without mutating saved `task.payload`.
- **Purity guard**: `purity_guard` rejects `services.random.*`, `services.message*`, `services.variables.set*`, `services.state.*.set`, `tasks.*`, and `hooks.schedule` during `hooks.query`.

</details>
