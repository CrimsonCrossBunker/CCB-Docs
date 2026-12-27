---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.native-hooks-and-events
title: Hooks, Save State & Co-op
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
translation_source_fingerprint: 780fb55d1a42cd05ecc847109ffb8ffe0f42c01453caac59567b7e4fca70d049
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

# Hooks, Save State & Co-op

Your `main.lua` file executes once from top to bottom while CCB loads Mods. To react automatically when a new world starts, when a rifle finishes crafting, right before a lethal blow kills the player, or when another Mod fires a custom ritual — while keeping old saves working across Mod updates and keeping multiplayer co-op and replays 100% deterministic — you combine four platform pillars:

1. **Lifecycle & native event bus**: subscribe via `ccb.runtime.on` and publish native events onto the C++ event bus via `ccb.services.native_events`.
2. **Engine action hooks via `ccb.runtime.hook`**: tap into 62 synchronous engine points either to observe completed transitions or to intercept and override upcoming actions.
3. **Cross-Mod extension hooks via `require("ccb_hooks")`**: expose your own Mod's extension points or wrap, override, and listen to other Mods cleanly.
4. **Save migration, serialization & deterministic RNG**: upgrade `ccb.state` and `ccb.tasks` across Mod releases, encode canonical snapshots with `ccb.services.serde`, and roll replay/co-op-safe randomness with `ccb.services.random`.

Full dictionaries: [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md) · [Runtime & Events](../api/lua/v1/reference/runtime-and-events.md) · [Native Hooks Guide](../api/lua/v1/reference/native-hooks.md) · [Time, UI & Utilities Reference](../api/lua/v1/reference/services-utility.md).

---

## Three Ways to Hook

Whenever CCB starts or loads a session, all active Mods step through the same deterministic lifecycle:

1. **Bootstrap registration**: CCB executes each Mod's `main.lua` in dependency order, collecting `ccb.runtime.handler`, `ccb.runtime.on`, `ccb.runtime.hook`, `migrate_task_payload`, and `ccb_hooks` declarations.
2. **Hook freeze (`hooks_frozen`)**: once every `main.lua` finishes and before entering the world, CCB locks the cross-Mod hook registry and resolves winners and wrapper chains.
3. **World readiness (`character_ready` / `world_ready`)**: actors and world state are live; `ccb.state`, `ccb.tasks`, and runtime `ccb.services` calls are now active.
4. **Live turn simulation**: gameplay dispatches `ccb.runtime.hook`, `game:<event_type>` notifications, `ccb.services.native_events.emit`, and `ccb_hooks.call` / `query` / `emit`.
5. **Save and teardown (`before_save` / `after_save` / `shutdown`)**: progress is persisted or torn down (a live script hot-reload also fires `shutdown` on old runtimes and `world_ready` with `reloaded = true` on replacement runtimes).

Use the table below to pick the right mechanism for a feature:

| Mechanism | Triggered by | Can alter default action? | Execution order | Max recursion |
| --- | --- | --- | --- | --- |
| `ccb.runtime.on` | C++ lifecycle & global event bus | Only `game:befor_installs_cbm` may return `false` to cancel | Active Mod load order, then subscription order | `16` |
| `ccb.runtime.hook` | 62 synchronous C++ engine hook points | `observe` is post-facto; `intercept` returns control tables | Descending `priority` (default `0`), ties by Mod load order | `16` |
| `require("ccb_hooks")` | Mod scripts calling `call` / `query` / `emit` | Supports `wrap` onion layers and `override` replacement | Downstream dependent Mod wins; `wrap` runs outer-to-inner | `64` |

---

## Lifecycle and Game Events

Before subscribing to an event with `ccb.runtime.on(event_name, handler_id)`, register a named handler via `ccb.runtime.handler(id, callback, payload_version)`. Named handlers keep `Lua Errors` tracebacks clear and swap cleanly on hot reload.

```lua
local ccb = require("ccb")

-- Guard against event.reloaded so live hot-reloads do not repeat one-time greeting messages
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

Built-in lifecycle events and their argument tables:

| Event name | When it fires | Payload fields passed to callback |
| --- | --- | --- |
| `hooks_frozen` | After all `main.lua` files run, before world readiness | Internal frozen hook snapshot (consumed by `ccb_hooks`) |
| `character_ready` | Once per native character initialization or save load | `actors.character` (`GameHandle`), `new_character` (`boolean`) |
| `world_ready` | World is live (and after live script hot-reload) | `new_game` (`true` on fresh world, `false` on load), `reloaded` (`true` on hot reload) |
| `character_conditions_changed` | After native mutation/trait or bionic changes | `actors.character` (`GameHandle`) |
| `before_save` | Right before CCB writes Mod persistent state | None (flush transient Lua counters into `ccb.state` here) |
| `after_save` | Right after save completion | Save status metadata |
| `avatar_death` | After rescue hooks fail, before the death camera | `character_id`, `position` (`TripointCoord`), `dimension`, `whole_body_effects` (no live handle) |
| `shutdown` | Before leaving the world or swapping runtimes on hot reload | None |

### Subscribing to Game Bus Events

In addition to the eight lifecycle events above, `ccb.runtime.on` can subscribe to any engine event-bus notification prefixed with `game:` (matching C++ `event_type` names such as `game:character_gains_effect`, `game:character_kills_monster`, `game:character_gender_changed`, and `game:befor_installs_cbm`).

Standard `game:<event_type>` callbacks receive a `PlatformNativeEventPayload` table containing `data` (copied native event fields), `data_types`, `actors` (live `GameHandle`s when alive), and `participants`.

Most `game:` events fire after the fact and ignore return values. The key exception is **`game:befor_installs_cbm`** (spelled `befor` without an `e`), which fires before surgery costs or bionic installation and lets a handler veto the attempt by returning `false`:

```lua
local ccb = require("ccb")

-- Veto CBM surgery before consumables are spent unless performed on an Autodoc couch
ccb.runtime.handler("guard_cbm_install", function(event)
    local bionic_id = event and event.data and event.data.bionic
    if bionic_id == "bio_power_storage_mkII" and not event.data.autodoc then
        ccb.services.messages.add("This capacitor requires an Autodoc couch!", "warning")
        -- Returning false aborts remaining listeners and cancels installation
        return false
    end
    return true
end, 1)

ccb.runtime.on("game:befor_installs_cbm", "guard_cbm_install")
```

### Emitting Native Bus Events

Your Mod can also **publish** standard native events onto the C++ event bus inside any writable runtime callback using **`ccb.services.native_events.emit(type_name, requested_args?)`**. Dispatched events immediately feed native statistics (`ccb.services.statistics`), achievement trackers, memorials, and every Mod subscribed to `game:<type_name>`:

```lua
local ccb = require("ccb")

local function broadcast_relay_takeover()
    -- Zero-field native events omit requested_args and return true once dispatched
    ccb.services.native_events.emit("causes_resonance_cascade")

    -- Parameterized events take a dense 1..N array matching the native event's exact field arity
    local sent = ccb.services.native_events.emit("camp_taken_over", {
        "wasteland_scavengers",
        "your_followers",
        "East Water Relay",
        false,
    })
    if sent then
        ccb.services.message("Camp takeover published to native statistics and achievements.")
    end
end
```

`ccb.services.native_events.emit` contract and validation rules:

- `type_name` (`string`, `1..128` bytes): registered native `event_type` name without the `game:` prefix (inspect registered event names and field schemas via `ccb.services.statistics.event_types()`; unknown names throw an argument error).
- `requested_args` (`any[]`, optional): dense `1..N` array (up to `64` entries, no `nil` holes; pass `ccb.services.types.null` for an explicit empty value) accepting strings, finite numbers, booleans, `tripoint_abs_ms` coordinates, and bounded nested arrays.
- **Exact arity check**: the length of `requested_args` must match the native event's field count; on an arity mismatch, `emit` returns `false` cleanly without sending a malformed event to the bus.

---

## Engine Action Hooks

Use `ccb.runtime.hook(hook_name, handler_id, options?)` to step into combat, movement, crafting, dialogue, or map generation. All 62 checked hook names are cataloged in the [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md#engine-script-hooks).

- `options` (`CcbNativeHookOptions`, optional): `{ priority = integer }`, defaulting to `0`. **Higher numbers run first** across all Mods (negative priorities run later); ties follow Mod load order and subscription order.
- Alongside hook-specific fields (`character`, `monster`, `recipe`), CCB attaches `payload.hook`, `payload.cancellable`, `payload.results`, and `payload.prev`.

Every engine hook operates in either **`observe`** mode or **`intercept`** mode.

### Observe Mode Hooks

`observe` hooks fire **after** an engine transition finishes (`on_craft_result`, `on_monster_upgraded`, `on_creature_melee_attacked`, `on_mon_death`, `on_shoot`, `on_weather_changed`). Do not return booleans from `observe` hooks — return nothing or `nil`:

```lua
local ccb = require("ccb")

-- Track completed crafts; observe hooks cannot cancel actions, so return nothing
ccb.runtime.handler("track_crafts", function(payload)
    if not payload or not payload.character or not payload.character:is_valid() then
        return
    end
    -- batch reports how many items finished in this craft batch (defaults to 1)
    local count = (payload.batch or 1)
    local total = ccb.state.character.get("crafts_total", 0) + count
    ccb.state.character.set("crafts_total", total)
end, 1)

ccb.runtime.hook("on_craft_result", "track_crafts", { priority = 10 })
```

Watching in-place monster upgrades (`grow_at_age` and `half_life`), which preserve `ccb.services.variables` on the upgraded monster:

```lua
local ccb = require("ccb")

ccb.runtime.handler("warn_monster_upgrade", function(payload)
    local mon = payload and payload.monster
    -- Confirm the upgraded monster handle remains live inside the reality bubble
    if not mon or not mon:is_valid() then
        return
    end
    local to_name = tostring(payload.to_type)
    ccb.services.messages.add("Alert: a nearby creature evolved into " .. to_name .. "!", "warning")
end, 1)

ccb.runtime.hook("on_monster_upgraded", "warn_monster_upgrade")
```

### Intercept Mode Overrides

`intercept` hooks fire **before** an engine action commits or **while UI/worldgen candidates are being assembled**, allowing your callback to return a control table:

| Return field | `intercept` hooks supporting it | Override and aggregation rule |
| --- | --- | --- |
| `allow = false` (or bare `return false`) | `on_avatar_fatal`, `on_npc_fatal`, `on_character_try_move`, `on_player_try_move`, `on_npc_try_move`, `on_monster_try_move`, `on_elevator_try_use`, `on_try_npc_interaction`, `on_try_monster_interaction` | Logical AND: the first `false` stops lower-priority handlers and cancels the action. On `on_avatar_fatal` / `on_npc_fatal`, vital body parts restore to at least `1` HP. |
| `result = "TOPIC_ID"` (or bare string) | `on_dialogue_start`, `on_dialogue_option` | Up to `512` bytes; replaces the opening dialogue topic or the next topic after picking a reply. |
| `handled = true` | `on_character_display_skill_action` | Logical OR: marks the skill-screen action as handled by Lua and skips default native handling. |
| `text = "Details"` | `on_character_display_skill_info` | Up to `32768` total bytes; non-empty `text` strings from multiple handlers join with `\n`. |
| `entries = { ... }` | `on_monster_get_examine_menu_entries` | Up to `64` entries per handler and `128` total (deduplicated by `id`). Each entry is `{ id = "...", label = "...", enabled = true }`; selecting one fires `on_monster_examine_menu_entry`. |
| `results = { ... }` | `on_make_mapgen_factory_list` | Up to `64` non-empty strings per handler and `256` total (deduplicated) to filter or append mapgen factory IDs. |

Adding `stop = true` to any returned control table halts dispatch to lower-priority handlers immediately.

Example 1 — rescue the player from fatal damage once per calendar day with `on_avatar_fatal`:

```lua
local ccb = require("ccb")

-- priority = 100 runs this rescue shield ahead of default-priority fatal listeners
ccb.runtime.handler("daily_lifesaver", function(payload)
    local today = ccb.services.time.day()
    if ccb.state.character.get("lifesaver_day", -1) == today then
        return nil
    end
    ccb.state.character.set("lifesaver_day", today)
    ccb.services.messages.add("An emergency shield absorbs the lethal blow!", "good")
    -- allow = false prevents death and clamps vital limbs back to at least 1 HP
    return { allow = false }
end, 1)

ccb.runtime.hook("on_avatar_fatal", "daily_lifesaver", { priority = 100 })
```

Example 2 — inject a custom action into the monster examine menu with `on_monster_get_examine_menu_entries` and handle selection in `on_monster_examine_menu_entry`:

```lua
local ccb = require("ccb")

-- Return up to 64 custom examine menu entries (id <= 96 bytes, deduplicated by id)
ccb.runtime.handler("add_monster_menu", function()
    return {
        entries = {
            { id = "sample_scan", label = "Collect tissue sample", enabled = true },
        },
    }
end, 1)

-- Run collection logic when the player picks our entry id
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

When you build your own purification, magic, or camp mechanic and want **other Mods to wrap your formulas, override behavior, or subscribe to custom broadcasts**, load `require("ccb_hooks")` (`data/lua/types/ccb_hooks.d.lua`).

### Naming and Freeze Boundary

Every cross-Mod hook ID uses `<prefix>:<domain>.<action>` (`^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`), where `<prefix>` matches the defining Mod (`dda` for core `ccb`, or lowercased `mod_id` such as `water_core:purifier.cleanse` for custom Mods).

- **Register before `hooks_frozen`**: `define`, `override`, `wrap`, `on`, and `every` must run while `main.lua` loads.
- **Dispatch after `hooks_frozen`**: `call`, `query`, `emit`, and `schedule` run inside live callbacks after `hooks_frozen`.

### Defining Wrapping and Calling

`hooks.define(spec)` supports three categories: `"action"` (invoked via `hooks.call`, allows mutations and RNG), `"query"` (invoked via `hooks.query`, enforced by a strict read-only purity guard blocking `random`, `message`, `state`/`variables` writes, and `tasks`), and `"event"` (broadcast via `hooks.emit` to `hooks.on` listeners).

Base Mod `water_core` defines an extensible `cleanse` action and a `cleansed` broadcast event in `main.lua`:

```lua
local hooks = require("ccb_hooks")

-- Define an extensible action; "integer?" marks liters as an optional integer parameter
hooks.define({
    id = "water_core:purifier.cleanse",
    kind = "action",
    params = { actor = "character", liters = "integer?" },
    -- when is evaluated only via explicit hooks.query calls; it does not block hooks.call
    when = function(p) return p.actor:is_valid() end,
    run = function(p)
        local out = p.liters or 1
        hooks.emit("water_core:purifier.cleansed", { actor = p.actor, liters = out })
        return out
    end,
})

-- Define a broadcast event hook (event hooks omit when/run and notify hooks.on subscribers)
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

-- Onion wrapper: double p.liters before forwarding control inward via next_fn(p)
hooks.wrap("water_core:purifier.cleanse", function(next_fn, p)
    p.liters = (p.liters or 1) * 2
    return next_fn(p)
end)

-- Subscribe to the post-cleanse broadcast event
hooks.on("water_core:purifier.cleansed", function(p)
    ccb.services.message(string.format("High-flow filter purified %d L of water.", p.liters))
end)
```

At runtime, check eligibility with `hooks.query` first, then run `hooks.call`, passing `{ optional = true }` for soft companion-Mod hooks:

```lua
local hooks = require("ccb_hooks")

local function use_purifier(actor)
    -- Explicitly evaluate the action's pure when predicate before dispatching hooks.call
    if not hooks.query("water_core:purifier.cleanse", { actor = actor }) then
        return
    end
    local liters = hooks.call("water_core:purifier.cleanse", { actor = actor, liters = 2 })
    -- optional = true returns false safely when other_addon is not enabled in the world
    local bonus = hooks.query("other_addon:purifier.bonus", { actor = actor }, { optional = true })
    return liters, bonus
end
```

- For delayed or recurring cross-Mod hooks, use `hooks.schedule(turns, hook_id, args?, opts?)` (`args.actor` and `args.target` lift into save-safe participant bindings automatically) and load-time `hooks.every(spec)`. Inspect resolved ownership via `hooks.provider_info(id)` or `./ccb_headless --list-hooks --json`.

---

## Save Migration and Serialization

As your Mod evolves across releases, players will load existing saves created on earlier versions of your scripts. CCB gives you structured migration hooks for `ccb.state` and `ccb.tasks` alongside deterministic value serialization via `ccb.services.serde`.

### Migrating Saved State and Timers

Track an integer `"schema_version"` inside `ccb.state.world` (or `ccb.state.character`) to upgrade stored fields on `world_ready`, and register `ccb.runtime.migrate_task_payload` (plus `ccb.runtime.migrate_task_handler` for renamed or retired timer IDs) at load time in `main.lua` so queued `ccb.tasks` timers in older saves upgrade seamlessly:

```lua
local ccb = require("ccb")

-- Upgrade pending v1 timer payloads in old saves to v2 (convert liters into milliliters ml)
ccb.runtime.migrate_task_payload("my_mod_purify_batch", 1, 2, function(old_payload)
    local liters = (old_payload and old_payload.liters) or 1
    return {
        volume_ml = liters * 1000,
        filter_tier = "standard",
    }
end)

-- Passing nil retires a removed timer handler silently so old saves drop it without warnings
ccb.runtime.migrate_task_handler("my_mod", "legacy_unused_timer", nil)

-- Upgrade ccb.state.world keys in place from schema v1 to v2 when a save loads
ccb.runtime.handler("my_mod_migrate_state", function()
    local ver = ccb.state.world.get("schema_version", 1)
    if ver < 2 then
        local old_liters = ccb.state.world.get("stored_water_liters", 0)
        ccb.state.world.set("stored_water_ml", old_liters * 1000)
        ccb.state.world.set("stored_water_liters", nil)
        ccb.state.world.set("schema_version", 2)
    end
end, 1)

ccb.runtime.on("world_ready", "my_mod_migrate_state")
```

### Deterministic Value Serialization

Need to encode a detached table (including nested tables, dense arrays, `tripoint_abs_ms` coordinates, and `types.null` slots) into a canonical, byte-deterministic string — for change detection, deep cloning, or storing structured payloads inside a native string variable? Use **`ccb.services.serde`**:

```lua
local ccb = require("ccb")
local serde = ccb.services.serde

local function snapshot_relay_config()
    local config = {
        anchor = ccb.services.coords.tripoint_abs_ms(120, 145, 0),
        slots = { "core_a", ccb.services.types.null, "core_c" },
        pressure_kpa = 180,
    }
    -- encode canonicalizes table key order so equal values always produce identical bytes
    local blob = serde.encode(config)
    assert(#blob <= serde.max_bytes, "serialized config exceeded platform quota")

    -- decode reconstructs an independent deep copy preserving TripointCoord and NullValue
    local restored = serde.decode(blob)
    return blob, restored
end
```

`ccb.services.serde` constants and methods:

- **Format & quota constants**: `serde.format` (`'ccb_lua_value'`), `serde.version`, `serde.max_bytes`, `serde.max_depth`, `serde.max_nodes`, and `serde.max_table_entries`.
- **Functions**: `serde.encode(value)`, `serde.decode(input)`, and `serde.types()` (returns supported serializable Platform type names). Like `ccb.state`, `serde.encode` rejects live `GameHandle`s, functions, metatables, and cyclic tables.

---

## Replay and Co-op Determinism

CCB supports **deterministic replays (`--replay-play`)** and **multiplayer co-op**. Keeping every peer and replay run lockstep-identical across thousands of turns comes down to two rules:

1. **Route every player decision through replayable prompts**: use `ccb.presentation.*`, `ccb.services.interaction.*`, and `ccb.services.targeting.*` (all backed by CCB's recorded `ChoiceSpec` protocol), and never branch simulation state on wall-clock time, frame counters, or local UI hover coordinates.
2. **Draw every gameplay roll from `ccb.services.random`**: engine-managed RNG state persists across save/load and hot-reload, guaranteeing identical roll sequences from the same seed.

### Deterministic Random Streams

`ccb.services.random` exposes **two deterministic RNG streams** (available inside live runtime callbacks, and blocked inside `hooks.query` purity guards):

- **Mod-isolated deterministic stream (recommended default)**: each Mod owns a private, save-persisted RNG engine! Enabling extra Mods or rolling extra UI flavor lines never shifts another Mod's rolls or perturbs vanilla combat/mapgen RNG:
  - `random.int(min, max)` (inclusive integer) and `random.real(min, max)` (inclusive float).
  - `random.chance(num, den)` (integer numerator, positive denominator `<= 1,000,000,000`), `random.one_in(den)` (`<= 1` always succeeds), and `random.probability(num, den)` (`0 <= num <= den`).
  - `random.sample_integers(min, max, count, with_replacement?)`: samples `0..1024` integers (`with_replacement` defaults to `false` for unique sampling without replacement).
  - `random.contested(check, difficulty, die_size?)`: contested roll (`die_size` defaults to `10`; returns `true` when `random(1, die_size) + check > difficulty`).
- **Shared native global game RNG**: when a mechanic or enchantment formula intentionally advances the core simulation RNG sequence, call `random.native_int(min, max)`, `random.native_float(min, max)`, `random.native_probability(num, den)`, or `random.weighted_index(weights)` (picks a 1-based row from dense `integer[]` weights, ignoring rows `<= 0`).

```lua
local ccb = require("ccb")
local rng = ccb.services.random

local function roll_salvage_cache(mechanic_level)
    -- Roll on this Mod's isolated stream: succeeds when 1d10 + mechanic_level > difficulty 8
    if not rng.contested(mechanic_level, 8, 10) then
        ccb.services.message("The rusted latch holds firm.")
        return
    end

    -- Sample 2 unique compartment indices from 1..6 without replacement
    local picked_slots = rng.sample_integers(1, 6, 2, false)

    -- Pick a 1-based loot tier from [scrap = 60, filter = 30, nano-cell = 10]
    local tier = rng.weighted_index({ 60, 30, 10 }) or 1
    ccb.services.messages.add(
        string.format("Opened compartments #%d and #%d (tier %d loot)!", picked_slots[1], picked_slots[2], tier),
        "good"
    )
end
```

---

## Common Pitfalls

- **Always verify `:is_valid()` on handles**: chain explosions or higher-priority callbacks can kill or unload an actor mid-turn before your handler runs.
- **Remember `action.when` does not block `hooks.call`**: `hooks.call` always runs the `run` chain directly; call `hooks.query(id, p)` explicitly when you want a precondition check.
- **Keep `query` and `when` strictly read-only**: `services.random.*`, messages, variable/state writes, and task scheduling throw immediately inside the purity guard.
- **Register hooks and task migrations during `main.lua` bootstrap**: `ccb_hooks` definitions and `migrate_task_payload` calls must run before `hooks_frozen` / save loading.

Next up — branching NPC conversations, lore journals, mission chains, and custom rooms on the overmap: **[Dialogue Trees, Lore & Missions](dialogue-and-mapgen.md)**.
