---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.native-hooks-and-events
title: Events & Hooks
language: en
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/types/ccb_hooks.d.lua
- data/lua/ccb_hooks.lua
- data/lua/types/ccb_platform_v1.d.lua
- src/scripting/lua_platform/hook_registry.h
source_symbols:
- ccb_hooks.define
- ccb_hooks.override
- ccb_hooks.wrap
- ccb_hooks.on
- ccb_hooks.provider_info
- hooks_frozen
- sibling_conflicts
- CcbNativeHookOptions
source_queries: []
source_fingerprint: ae000dae3f46521fe4b3687e4bf08db47a96107a73267ef5b7a281a678f48222
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9cd5089d13843e0cc58abd48b4f6ef4c03bba61a0a5486f4fa92d1243f3c63dd
prerequisites:
- mods.scripting-and-services
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/native-hooks-and-events/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/native-hooks-and-events/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/native-hooks-and-events/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/native-hooks-and-events/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/hook_registry.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.native-hooks-and-events%29%3A+&body=Document+ID%3A+mods.native-hooks-and-events%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Game Events and Hooks

Your `main.lua` file executes once from top to bottom while the game loads Mods. To run code when a new world starts, when a character finishes crafting a rifle, right before a lethal blow kills the player, or when another Mod runs a custom ritual, you attach callbacks to CCB's event and hook systems.

CCB splits event handling into three clean mechanisms:

1. **Lifecycle and bus events via `ccb.runtime.on`**: react to world startup, save/load transitions, final avatar death, and global C++ event-bus notifications.
2. **Engine action hooks via `ccb.runtime.hook`**: tap into 62 synchronous engine points either to observe completed actions or to intercept and override upcoming behavior.
3. **Cross-Mod extension hooks via `require("ccb_hooks")`**: expose extension points from your own Mod or safely wrap, override, and listen to another Mod's features without editing its files.

Full dictionaries: [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md) · [Runtime & Events](../api/lua/v1/reference/runtime-and-events.md) · [Native Hooks Guide](../api/lua/v1/reference/native-hooks.md).

---

## Three Ways to Hook

Whenever CCB starts or loads a session, all active Mods step through the same deterministic lifecycle:

1. **Bootstrap registration**: CCB executes each Mod's `main.lua` in dependency order, collecting `ccb.runtime.handler`, `ccb.runtime.on`, `ccb.runtime.hook`, and `ccb_hooks` declarations.
2. **Hook freeze (`hooks_frozen`)**: once every `main.lua` finishes and before entering the world, CCB locks the cross-Mod hook registry and resolves winners and wrapper chains.
3. **World readiness (`character_ready` / `world_ready`)**: actors and world state are live; `ccb.state`, `ccb.tasks`, and runtime `ccb.services` calls are now active.
4. **Live turn simulation**: gameplay dispatches `ccb.runtime.hook`, `game:<event_type>` notifications, and `ccb_hooks.call` / `query` / `emit`.
5. **Save and teardown (`before_save` / `after_save` / `shutdown`)**: progress is persisted or torn down (a live script hot-reload also fires `shutdown` on old runtimes and `world_ready` with `reloaded = true` on replacement runtimes).

Use the table below to pick the right mechanism for a feature:

| Mechanism | Triggered by | Can alter default action? | Execution order | Max recursion |
| --- | --- | --- | --- | --- |
| `ccb.runtime.on` | C++ lifecycle & global event bus | Only `game:befor_installs_cbm` may return `false` to cancel | Active Mod load order, then subscription order | `16` |
| `ccb.runtime.hook` | 62 synchronous C++ engine hook points | `observe` is post-facto; `intercept` returns control tables | Descending `priority` (default `0`), ties by Mod load order | `16` |
| `require("ccb_hooks")` | Mod scripts calling `call` / `query` / `emit` | Supports `wrap` onion layers and `override` replacement | Downstream dependent Mod wins; `wrap` runs outer-to-inner | `64` |

---

## Lifecycle and Game Events

Before subscribing to an event with `ccb.runtime.on(event_name, handler_id)`, register a named handler via `ccb.runtime.handler(id, callback, payload_version)`. Although `ccb.runtime.on` also accepts a direct function, named handlers keep `Lua Errors` tracebacks clear and integrate cleanly with hot reload.

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_on_world_ready", function(event)
    if not event or event.reloaded then
        return
    end
    if event.new_game then
        ccb.services.message("New world ready. Good luck out there!")
    else
        ccb.services.message("Welcome back to the wasteland.")
    end
end, 1)

ccb.runtime.on("world_ready", "sample_on_world_ready")
```

- **`ccb.runtime.handler(id, callback, payload_version?)`**: registers a callback inside your Mod's namespace. `id` is a non-empty string; `payload_version` is an optional positive integer (defaults to `1`) used when validating persisted tasks.
- **`ccb.runtime.on(event_name, handler_id)`**: subscribes a named handler (or callback function) to a lifecycle or `game:` bus event.

Built-in lifecycle events and their argument tables:

| Event name | When it fires | Payload fields passed to callback |
| --- | --- | --- |
| `hooks_frozen` | After all `main.lua` files run, before world readiness | Internal frozen hook snapshot (consumed by `ccb_hooks`) |
| `character_ready` | Once per native character initialization or save load | `actors.character` (`GameHandle`), `new_character` (`boolean`) |
| `world_ready` | World is live (and after live script hot-reload) | `new_game` (`true` on fresh world, `false` on load), `reloaded` (`true` on hot reload) |
| `character_conditions_changed` | After native mutation/trait or bionic changes | `actors.character` (`GameHandle`) |
| `before_save` | Right before CCB writes Mod persistent state | None (flush any transient Lua counters into `ccb.state` here) |
| `after_save` | Right after save completion | Save status metadata |
| `avatar_death` | After rescue hooks fail, before the death camera | `character_id`, `position` (`TripointCoord`), `dimension`, `whole_body_effects` (no live handle) |
| `shutdown` | Before leaving the world or swapping runtimes on hot reload | None |

### Built-In Game Bus Events

In addition to the eight lifecycle events above, `ccb.runtime.on` can subscribe to any engine event-bus notification prefixed with `game:` (matching C++ `event_type` names such as `game:character_gains_effect`, `game:character_kills_monster`, `game:character_gender_changed`, and `game:befor_installs_cbm`).

Standard `game:<event_type>` callbacks receive a `PlatformNativeEventPayload` table:

- `data` (`table<string, any>`): copied native event fields (skill IDs, bionic IDs, damage amounts, coordinates).
- `data_types` (`table<string, string>`): native type tag for each entry in `data` (such as `"character_id"`, `"bionic_id"`, `"bool"`).
- `actors` (`table<string, GameHandle>`): live handles for participating creatures (such as `actors.character` or `actors.installer`); handles for already-dead actors remain non-writable.
- `participants` (`table<string, PlatformNativeEventParticipant>`): detached talker snapshots carrying `kind`, `dead`, and monster `species`.

Most `game:` events fire after the fact and ignore return values. The key exception is **`game:befor_installs_cbm`** (spelled `befor` without an `e`), which fires before surgery costs or bionic installation and lets a handler veto the attempt by returning `false`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("guard_cbm_install", function(event)
    local bionic_id = event and event.data and event.data.bionic
    if bionic_id == "bio_power_storage_mkII" and not event.data.autodoc then
        ccb.services.messages.add("This capacitor requires an Autodoc couch!", "warning")
        return false
    end
    return true
end, 1)

ccb.runtime.on("game:befor_installs_cbm", "guard_cbm_install")
```

- Returning `false` stops remaining subscribers immediately and cancels installation; returning `true`, `nil`, or nothing lets native checks proceed.
- Handler errors or non-boolean returns are logged to `Lua Errors` and ignored rather than silently blocking gameplay.

---

## Engine Action Hooks

Use `ccb.runtime.hook(hook_name, handler_id, options?)` to step into combat, movement, crafting, dialogue, or map generation. All 62 checked hook names are documented in the [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md#engine-script-hooks).

- `hook_name` (`string`, required): exact hook name from the engine catalog; unknown names fail immediately during loading.
- `handler_id` (`string`, required): handler registered via `ccb.runtime.handler`.
- `options` (`CcbNativeHookOptions`, optional): `{ priority = integer }`, defaulting to `0`. **Higher numbers run first** across all Mods (negative priorities run later); ties follow Mod load order and subscription order.
- **Dispatch snapshot rule**: each firing snapshots its subscriber list up front, so any `ccb.runtime.hook` registration performed inside a callback takes effect starting on subsequent dispatches.

Alongside hook-specific fields (`character`, `monster`, `recipe`, and so on), CCB attaches four metadata keys to every hook table:

- `payload.hook` (`string`): name of the hook currently firing.
- `payload.cancellable` (`boolean`): `true` when the hook honors `allow = false` cancellation.
- `payload.results` (`table`): cumulative result state from earlier higher-priority handlers (`allowed`, `handled`, `text`, `result`, `results`).
- `payload.prev` (`any`): return value from the previous handler in your own Mod runtime (`nil` if none).

Every engine hook operates in either **`observe`** mode or **`intercept`** mode.

### Observe Mode Hooks

`observe` hooks fire **after** an engine transition finishes. Use them to track stats, grant bonus rewards, post messages, or chain follow-up effects. Common `observe` hooks include `on_craft_result`, `on_monster_upgraded`, `on_creature_melee_attacked`, `on_mon_death`, `on_shoot`, and `on_weather_changed`.

```lua
local ccb = require("ccb")

ccb.runtime.handler("track_crafts", function(payload)
    if not payload or not payload.character or not payload.character:is_valid() then
        return
    end
    local count = (payload.batch or 1)
    local total = ccb.state.character.get("crafts_total", 0) + count
    ccb.state.character.set("crafts_total", total)
end, 1)

ccb.runtime.hook("on_craft_result", "track_crafts", { priority = 10 })
```

Here is a second `observe` example watching in-place monster upgrades (`grow_at_age` and `half_life`), which preserve `ccb.services.variables` on the upgraded monster:

```lua
local ccb = require("ccb")

ccb.runtime.handler("warn_monster_upgrade", function(payload)
    local mon = payload and payload.monster
    if not mon or not mon:is_valid() then
        return
    end
    local to_name = tostring(payload.to_type)
    ccb.services.messages.add("Alert: a nearby creature evolved into " .. to_name .. "!", "warning")
end, 1)

ccb.runtime.hook("on_monster_upgraded", "warn_monster_upgrade")
```

- **Do not return booleans from `observe` hooks**: `observe` hooks cannot cancel actions. Returning `false` logs `signal hook ignored a boolean result` in `Lua Errors` so you spot the mistake early; return nothing or `nil`.

### Intercept Mode Overrides

`intercept` hooks fire **before** an engine action commits or **while UI/worldgen candidates are being assembled**, allowing your callback to return a table that overrides engine behavior.

Fourteen of the 62 engine hooks use `intercept` mode, supporting six override fields:

| Return field | `intercept` hooks supporting it | Override and aggregation rule |
| --- | --- | --- |
| `allow = false` (or bare `return false`) | `on_avatar_fatal`, `on_npc_fatal`, `on_character_try_move`, `on_player_try_move`, `on_npc_try_move`, `on_monster_try_move`, `on_elevator_try_use`, `on_try_npc_interaction`, `on_try_monster_interaction` | Logical AND: the first `false` stops lower-priority handlers and cancels the action. On `on_avatar_fatal` / `on_npc_fatal`, vital body parts are restored to at least `1` HP. |
| `result = "TOPIC_ID"` (or bare string) | `on_dialogue_start`, `on_dialogue_option` | Up to `512` bytes; replaces the opening dialogue topic or the next topic after picking a reply. |
| `handled = true` | `on_character_display_skill_action` | Logical OR: marks the skill-screen action as handled by Lua and skips default native handling. |
| `text = "Details"` | `on_character_display_skill_info` | Up to `32768` total bytes; non-empty `text` strings from multiple handlers join with `\n`. |
| `entries = { ... }` | `on_monster_get_examine_menu_entries` | Up to `64` entries per handler and `128` total (deduplicated by `id`). Each entry is `{ id = "...", label = "...", enabled = true }` (`id` ≤ 96 bytes, `label` ≤ 512 bytes); selecting one fires `on_monster_examine_menu_entry`. |
| `results = { ... }` | `on_make_mapgen_factory_list` | Up to `64` non-empty strings per handler (each ≤ 512 bytes) and `256` total (deduplicated) to filter or append mapgen factory IDs. |

Adding `stop = true` to any returned control table halts dispatch to lower-priority handlers immediately.

Example 1 — rescue the player from fatal damage once per calendar day with `on_avatar_fatal`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("daily_lifesaver", function(payload)
    local today = ccb.services.time.day()
    if ccb.state.character.get("lifesaver_day", -1) == today then
        return nil
    end
    ccb.state.character.set("lifesaver_day", today)
    ccb.services.messages.add("An emergency shield absorbs the lethal blow!", "good")
    return { allow = false }
end, 1)

ccb.runtime.hook("on_avatar_fatal", "daily_lifesaver", { priority = 100 })
```

Example 2 — inject a custom action into the monster examine menu with `on_monster_get_examine_menu_entries` and handle selection in `on_monster_examine_menu_entry`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("add_monster_menu", function()
    return {
        entries = {
            { id = "sample_scan", label = "Collect tissue sample", enabled = true },
        },
    }
end, 1)

ccb.runtime.handler("run_monster_menu", function(payload)
    if payload and payload.entry == "sample_scan" then
        ccb.services.message("Tissue sample collected.")
    end
end, 1)

ccb.runtime.hook("on_monster_get_examine_menu_entries", "add_monster_menu")
ccb.runtime.hook("on_monster_examine_menu_entry", "run_monster_menu")
```

---

## Cross-Mod Extension Hooks

`ccb.runtime.hook` covers the engine's 62 fixed C++ points. When you build your own purification, magic, or faction mechanic and want **other Mods to wrap your formulas, override behavior, or subscribe to custom broadcasts**, load the pure-Lua hook SDK via `require("ccb_hooks")` (LuaLS types live in `data/lua/types/ccb_hooks.d.lua`).

### Naming and Freeze Timing

Every cross-Mod hook ID uses `<prefix>:<domain>.<action>` (`^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`, lowercase ASCII letters, digits, underscores, and dots), where `<prefix>` matches the defining Mod:

| Defining `mod_id` | Canonical prefix | Example hook ID |
| --- | --- | --- |
| `ccb` | `dda` | `dda:portal_storm.start` |
| `mindovermatter` | `mom` | `mom:telepathy.scan` |
| `xedra_evolved` | `xedra` | `xedra:dream.harvest` |
| `Isolation_Protocol` | `isolation_protocol` | `isolation_protocol:stage.advance` |
| `desertpack` | `desert_region` | `desert_region:heat.tick` |
| `perk_melee_system` | `perk_melee` | `perk_melee:stamina.refund` |
| `xedra_evolved_innawoods` | `xedrawood` | `xedrawood:forage.roll` |
| Any other Mod | Lowercased `mod_id` | `water_core:purifier.cleanse` |

**The `hooks_frozen` boundary**:

- Every registration call (`define`, `override`, `wrap`, `on`, `every`) **must** run while `main.lua` (or a file it `require`s at load time) executes. Registering after `hooks_frozen` raises an error.
- Every dispatch or schedule call (`call`, `query`, `emit`, `schedule`) **must** run inside live callbacks after `hooks_frozen`; calling them at the top level of `main.lua` raises `cannot dispatch hook '...' before hooks_frozen`.

### Defining and Registering

`hooks.define(spec)` supports three hook `kind`s with distinct side-effect and precondition rules:

| `kind` | Dispatch call | Side effects / RNG allowed? | How `when` behaves | How other Mods extend |
| --- | --- | --- | --- | --- |
| `"action"` | `hooks.call` | **Yes** | Evaluated only when callers explicitly run `hooks.query(id, p)`; **never** short-circuits `hooks.call` | `wrap`, `override` |
| `"query"` | `hooks.query` | **No** (enforced by purity guard) | Evaluated before `run`; falsey `when` short-circuits immediately | `wrap`, `override` |
| `"event"` | `hooks.emit` | **Yes** | Omits both `when` and `run` | `hooks.on` listeners |

> **Purity guard rule**: while `hooks.query` is running (including checking an `action` hook's `when` predicate), CCB blocks `services.random.*`, `services.message*`, `ccb.state.*.set`, `services.variables.set*`, `ccb.tasks.*`, and `hooks.schedule`. Any hook that rolls RNG must use `kind = "action"`.

Fields accepted by `hooks.define(spec)`:

- `id` (`string`, required): canonical hook ID matching your Mod's prefix.
- `kind` (`'action'|'query'|'event'`, required): hook category.
- `params` (`table`, required): parameter schema table (pass `{}` for parameterless hooks). Supported schema types include `"any"`, `"boolean"`, `"number"`, `"integer"`, `"string"`, `"table"`, `"character"`, `"avatar"`, `"npc"`, `"monster"`, `"creature"`, `"item"`, `"vehicle"`, `"vehicle_part"`, `"camp"`, `"point"`, `"tripoint"`, `"coord"`, `"duration"`, `"time_point"`, `"game_id"`, `"unit"`, and `"zone"`. Append `?` for optional fields (`"integer?"`), join alternatives with `|` (`"character|monster"`), or pass `{ type = "integer", required = false }`.
- `when` (`fun(p): boolean`, optional): pure precondition predicate (disallowed on `event`).
- `run` (`fun(p): ...`, required for `action` and `query`, disallowed on `event`): primary implementation.

Three registration helpers let your Mod or downstream Mods attach to a defined hook:

- **`hooks.wrap(id, function(next_fn, p) ... end)`**: wraps an `action` or `query` body so you can tweak `p` before calling `next_fn(p)` or transform its return values afterward. **Prefer `wrap` for add-ons** so multiple sibling Mods stack cleanly.
- **`hooks.override(id, { when = ..., run = ... })`**: replaces `when`, `run`, or both on an existing `action` or `query`. Partial overrides (passing only `{ run = fn }`) preserve the lower-priority `when` predicate.
- **`hooks.on(id, function(p) ... end)`**: subscribes a listener to an `event` hook.

### Calling and Scheduling

Once the world is ready, use these five functions to run or schedule hooks:

- **`hooks.call(id, p?, opts?)`**: invokes an `action` hook and returns whatever `run` returns (calling a `query` hook delegates to `hooks.query`; calling an `event` hook errors).
- **`hooks.query(id, p?, opts?)`**: runs a `query` hook or evaluates an `action` hook's `when` predicate inside the read-only purity guard.
- **`opts = { optional = true }`**: safe soft-dependency flag for optional companion Mods. When no Mod registered `id`, `hooks.call` returns `nil` and `hooks.query` returns `false` without raising an error.
- **`hooks.emit(id, p?)`**: synchronously notifies every `hooks.on` listener subscribed to an `event` hook.
- **`hooks.schedule(turns, hook_id, args?, opts?)`**: schedules a persistent cross-Mod hook call at least `1` turn in the future and returns integer `task_id`. Live `GameHandle` values placed in `args.actor` or `args.target` are automatically lifted into save-safe participant bindings and rebound back into `p.actor` / `p.target` on firing (other keys in `args` still reject live `GameHandle` values).
- **`hooks.every(spec)`**: registers a save-persistent recurring hook during `main.lua` loading. `spec` accepts `id`, `scope` (`"world"` or `"character"`), `interval` (turn integer or calculator function), plus optional `start_key`, `deact_key`, `stop_when` (`world` scope), `avatar_only` (`character` scope, defaults to `true`), and `args`.

### Priority and Conflicts

At `hooks_frozen`, CCB resolves multi-Mod registrations deterministically:

1. **`override` follows the Mod dependency DAG**: if `water_plus` declares `water_core` in `dependencies`, `water_plus` wins cleanly. If two **unrelated sibling Mods** both `override` the same hook, CCB logs a `Sibling Conflicts` warning and deterministically picks the **later-loaded** Mod.
2. **`wrap` composes an outer-to-inner onion chain**: wrappers layer around the winning `run` in load and registration order — the **last-registered wrapper runs outermost first**, passing control inward each time `next_fn(p)` is called.
3. **`hooks.on` runs in load order**: event listeners fire synchronously in Mod load and registration order.
4. **Zero-overhead single-Mod fast path**: whenever `when`, `run`, and all wrappers live in the same Mod (`single_state == true`), `ccb_hooks` compiles a direct Lua closure chain with zero C++ cross-state marshalling.

Here is a practical two-Mod setup. Base Mod `water_core` defines an extensible `cleanse` action and a `cleansed` broadcast event in `main.lua`:

```lua
local hooks = require("ccb_hooks")

hooks.define({
    id = "water_core:purifier.cleanse",
    kind = "action",
    params = { actor = "character", liters = "integer?" },
    when = function(p) return p.actor:is_valid() end,
    run = function(p)
        local out = p.liters or 1
        hooks.emit("water_core:purifier.cleansed", { actor = p.actor, liters = out })
        return out
    end,
})

hooks.define({
    id = "water_core:purifier.cleansed",
    kind = "event",
    params = { actor = "character", liters = "integer" },
})
```

Companion Mod `water_plus` doubles purification output via `wrap` and listens to `cleansed` via `on` — without touching `water_core`'s files:

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.wrap("water_core:purifier.cleanse", function(next_fn, p)
    p.liters = (p.liters or 1) * 2
    return next_fn(p)
end)

hooks.on("water_core:purifier.cleansed", function(p)
    ccb.services.message(string.format("High-flow filter purified %d L of water.", p.liters))
end)
```

At runtime, check eligibility with `hooks.query` first, then run `hooks.call`:

```lua
local hooks = require("ccb_hooks")

local function use_purifier(actor)
    if not hooks.query("water_core:purifier.cleanse", { actor = actor }) then
        return
    end
    local liters = hooks.call("water_core:purifier.cleanse", { actor = actor, liters = 2 })
    local bonus = hooks.query("other_addon:purifier.bonus", { actor = actor }, { optional = true })
    return liters, bonus
end
```

To inspect who owns or wraps any hook after loading:

- **In Lua**: `local info = hooks.provider_info("water_core:purifier.cleanse")` returns `owner_mod_id`, `when_owner_mod_id`, `run_owner_mod_id`, `single_state`, and `kind`.
- **In the Debug Console**: open the `Hooks` tab to view `Sibling Conflicts`, `Provider Chain`, `Wrappers`, and `Listeners`.
- **From the CLI**: run `./ccb_headless --list-hooks --json` to dump the resolved hook table as JSON.

---

## Common Pitfalls

- **Always verify `:is_valid()` on handles**: chain explosions or higher-priority callbacks can kill or unload an actor mid-turn before your handler runs.
- **Remember `action.when` does not block `hooks.call`**: `hooks.call` always runs the `run` chain directly; call `hooks.query(id, p)` explicitly when you want a precondition check.
- **Keep `query` and `when` strictly read-only**: RNG rolls, messages, variable/state writes, and task scheduling throw immediately inside the purity guard.
- **Never register hooks inside `world_ready`**: all `ccb_hooks` definitions, wrappers, overrides, and listeners must register during `main.lua` bootstrap before `hooks_frozen`.

Next up — branching NPC conversations and custom rooms on the overmap: **[NPC Dialogue & Mapgen](./dialogue-and-mapgen.md)**.
