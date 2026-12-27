---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.hooks-state-and-coop
title: Hooks, State & Co-op
language: en
status: active
doc_type: how-to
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
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/ccb_runtime_helpers.lua
- src/scripting/lua_platform/lua_platform_hooks.cpp
- src/domains/character/player_session_state.h
- data/mods/Sky_Island/island_heart.lua
- data/mods/Sky_Island/island_defenses.lua
- src/scripting/lua_platform/rt_hooks/hook_specs.cpp
source_symbols:
- on_character_try_move
- on_creature_melee_attacked
- on_avatar_fatal
source_queries:
- CcbPlatformState
- services.types.null
- stale_avatar_identity
source_fingerprint: 21aaeeafeaa5aec78eceb0b1ead08ec392e72d70c432c2090ad205450d2acb6c
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e62804451f2f6b994fe0cd817b2000167992884766e63646702cc99de66d7887
prerequisites:
- api.lua.platform-v1.lifecycle-and-architecture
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/hooks-state-and-coop/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/hooks-state-and-coop/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/hooks-state-and-coop/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/hooks-state-and-coop/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/ccb_runtime_helpers.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_runtime_helpers.lua
- path: src/scripting/lua_platform/lua_platform_hooks.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_hooks.cpp
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: data/mods/Sky_Island/island_heart.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Sky_Island/island_heart.lua
- path: data/mods/Sky_Island/island_defenses.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Sky_Island/island_defenses.lua
- path: src/scripting/lua_platform/rt_hooks/hook_specs.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/rt_hooks/hook_specs.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.hooks-state-and-coop%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.hooks-state-and-coop%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Hooks, State & Co-op

Production-grade Lua Mods in CCB rely on three pillars: **reacting to or intercepting engine events cleanly**, **persisting structured save state across version upgrades**, and **preserving per-player ownership and replay determinism in multiplayer co-op**. This manual explains CCB's three event and hook mechanisms, the exact serialization and migration contract of `CcbPlatformState`, and the determinism rules for RNG and UI prompts.

---

## Runtime Event Architecture

CCB exposes three distinct event and hook channels depending on what you are extending:

| Mechanism & Entrypoint | Event Source | Interception & Returns | Primary Use Cases |
| --- | --- | --- | --- |
| `ccb.runtime.on` | World/character/save lifecycle & native `game:<event>` bus | Read-only except `game:befor_installs_cbm` | Save initialization, schema migrations, achievement/event bus listeners, and post-death cleanup. |
| `ccb.runtime.hook` | 62 built-in synchronous engine hooks | 47 `observe` read-only, 15 `intercept` mutable | Vetoing movement or fatal blows, overriding skill UI info, or injecting monster examine actions. |
| `require("ccb_hooks")` | Mod-authored cross-Mod extension points | Full `"action"`, `"query"`, `"event"` & onion `wrap` | Exposing Mod APIs so expansion Mods layer logic in dependency order without overwriting files. |

Named handlers referenced by `ccb.runtime.on` and `ccb.runtime.hook` are registered first via `ccb.runtime.handler(id, fn, payload_version?)` (`payload_version` versions persistent task payloads; pass `1` or omit it for event/hook handlers).

---

## Lifecycle Event Subscriptions

`ccb.runtime.on(event_name, handler_id)` subscribes to session, save/load, and character lifecycle boundaries, as well as C++ event-bus broadcasts prefixed with `game:`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_on_char_ready", function(payload)
    -- Verify the live Character handle on every character creation or save load
    local actor = payload.actors and payload.actors.character
    if not actor or not actor:is_valid() then return end
    -- new_character is true only on initial creation (false on reload); persist flag per character
    if payload.new_character and ccb.state.character.get("starter_kit") == nil then
        ccb.state.character.set("starter_kit", true)
        ccb.services.characters.add_msg_if_player(actor, "%s", "Cleanwater telemetry linked to your character.")
    end
end, 1)

-- Subscribe to character_ready (trailing 1 is the handler payload_version)
ccb.runtime.on("character_ready", "my_on_char_ready")
```

Built-in `ccb.runtime.on` event names and payload contracts:

- **`hooks_frozen`**: Fires once after every active Mod's `main.lua` finishes executing, right before entering the world. Locks the `ccb_hooks` registry permanently.
- **`world_ready`**: Fires once the live world runtime is attached. **`ccb.state.world`, `.keys()` pagination, and persistent tasks only become usable after `world_ready`.**
- **`character_ready`**: Fires once per Character initialization or save load. Supplies the live handle in `payload.actors.character` and sets `payload.new_character` (`true` on creation, `false` on save load).
- **`character_conditions_changed`**: Fires synchronously after native trait or bionic additions/removals, supplying `payload.actors.character`.
- **`before_save` / `after_save` / `shutdown`**: Save serialization and world teardown boundaries.
- **`avatar_death`**: Fires once after all rescue hooks (`on_avatar_fatal`) decline to save the player and before the death camera opens. Receives `PlatformAvatarDeathPayload` (`character_id`, `position`, `dimension`, `whole_body_effects` map) **with no live actor handle**.
- **Native event bus (`game:<event>`)**: Receives `PlatformNativeEventPayload` (`data`, `data_types`, live `actors`, and explicit `participants`). Two specialized `game:*` subscriptions have dedicated contracts:
  - `game:befor_installs_cbm`: **The sole cancellable `game:*` event**. Runs before CBM surgery costs; returning **`false` vetoes installation immediately and stops dispatch** (`true` or `nil` lets native checks continue).
  - `game:character_gender_changed`: Notifies synchronously after a runtime net gender change (skipped during construction, loading, character creation, and initial multiplayer snapshots).

For per-Character recurring turn timers whose due turn persists automatically on each Character across save/load, use `ccb.runtime.character_recurring(effect_handler, interval_handler)`, where `interval_handler` returns an integer interval in `1..31536000` turns. Full signatures live in [Runtime & Events Reference](../reference/runtime-and-events.md).

---

## Native Engine Hooks

`ccb.runtime.hook(hook_name, handler_id, { priority = integer })` attaches to the engine's 62 synchronous simulation hooks—**47 read-only `observe` hooks** and **15 mutable `intercept` hooks**.

### Observe Hooks & Priority

`priority` is a signed integer **defaulting to `0`, where higher numbers run first** across all active Mods. Ties preserve Mod load order followed by subscription order within the Mod. Every dispatch snapshots its subscriber list upfront, so any `runtime.hook` registration made mid-callback takes effect starting on subsequent dispatches.

`observe` hooks notify you synchronously without altering control flow; any return value is ignored:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_track_melee", function(payload)
    -- Guard handle liveness and count hits only for Character subtypes (avatar or NPC)
    local attacker = payload.attacker
    if not attacker or not attacker:is_valid() then return end
    if attacker.subtype == "avatar" or attacker.subtype == "npc" then
        -- Fallback defaults to 0 when absent; writes stay isolated to this Character
        local hits = ccb.state.character.get("my_melee_hits", 0) + 1
        ccb.state.character.set("my_melee_hits", hits)
    end
end, 1)

-- observe hooks ignore return values; priority defaults to 0 (higher integers run first)
ccb.runtime.hook("on_creature_melee_attacked", "my_track_melee", { priority = 0 })
```

### Intercept Return Contracts

The 15 `intercept` hooks read structured fields from your handler's return value to cancel actions, rescue dying characters, or customize UI text. For `allow`-gated hooks such as `on_character_try_move`, returning `false` or `{ allow = false }` vetoes the action:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_block_move", function(payload)
    -- Let movement proceed (return true) if the moving Character handle is no longer valid
    local mover = payload.character
    if not mover or not mover:is_valid() then return true end
    -- Read per-character anchor flag (default false) and return { allow = false } to veto movement
    if ccb.state.character.get("my_anchored", false) then
        ccb.services.characters.add_msg_if_player(mover, "%s", "Gravity anchors hold you in place.")
        return { allow = false }
    end
    return true
end, 1)

-- Priority 10 runs ahead of default priority-0 subscribers
ccb.runtime.hook("on_character_try_move", "my_block_move", { priority = 10 })
```

On the synchronous fatal-damage boundary (`on_avatar_fatal` and `on_npc_fatal`), returning `{ allow = false }` (or `false`) prevents death by restoring every vital body part to at least `1` HP and clearing fatal killer credit:

```lua
ccb.runtime.handler("my_second_wind", function(payload)
    -- Skip if a higher-priority Mod (> 100) already rescued the player so we do not burn our one-time save
    if payload.results and payload.results.allowed == false then return true end
    local actor = payload.character
    if not actor or not actor:is_valid() then return true end
    if not ccb.state.character.get("my_saved_once", false) then
        ccb.state.character.set("my_saved_once", true)
        ccb.services.characters.add_msg_if_player(actor, "%s", "Your emergency stabilizer absorbs the fatal blow!")
        -- Returning { allow = false } prevents death and restores vital body parts to >= 1 HP
        return { allow = false }
    end
    return true
end, 1)

ccb.runtime.hook("on_avatar_fatal", "my_second_wind", { priority = 100 })
```

> [!TIP]
> Check `payload.results.allowed == false` inside lower-priority `intercept` handlers! If an earlier high-priority Mod already vetoed movement or rescued the player, you avoid burning your own Mod's cooldown redundantly.

All 15 `intercept` hooks group into six return-field contracts (returning `nil`, `true`, or `{}` leaves prior results untouched):

| Return Field | Applicable `intercept` Hooks | Effect on Engine Execution |
| --- | --- | --- |
| `allow` (also accepted as `allowed` or bare boolean `false`) | `on_avatar_fatal`, `on_npc_fatal`, `on_character_try_move`, `on_player_try_move`, `on_npc_try_move`, `on_monster_try_move`, `on_elevator_try_use`, `on_try_monster_interaction`, `on_try_npc_interaction` | Returning `false` or `{ allow = false }` cancels the movement/interaction or prevents fatal death (restoring vital parts to ≥ 1 HP). |
| `handled` | `on_character_display_skill_action` | `{ handled = true }` marks the skill menu action as consumed by Lua. |
| `text` | `on_character_display_skill_info` | `{ text = "..." }` overrides or supplies skill panel description text. |
| `result` | `on_dialogue_start`, `on_dialogue_option` | Redirects the opening dialogue topic or selected response destination. |
| `entries` | `on_monster_get_examine_menu_entries` | Supplies custom examine menu options handled later by `on_monster_examine_menu_entry`. |
| `results` | `on_make_mapgen_factory_list` | Filters or reorders candidate mapgen factories before selection. |

Inspect every hook's exact payload fields in the [Hooks & Events Reference](../hooks-reference.md).

---

## Cross-Mod Hook SDK

Ad-hoc global Lua tables break as soon as two expansion Mods patch the same feature. CCB ships the pure-Lua Native Hook SDK (`require("ccb_hooks")`) so Mods can expose typed extension points and layer wrappers deterministically.

### Defining & Wrapping Hooks

All `ccb_hooks` declarations (`define`, `override`, `wrap`, `on`, `every`) **must run during `main.lua` bootstrap before `hooks_frozen`** (mutating after `hooks_frozen`, or dispatching before `hooks_frozen`, raises an immediate error):

- **Canonical Hook IDs**: Must match `` `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$` ``, where the prefix before `:` matches the defining Mod's canonical prefix (for example `dda:` for base `ccb`, or lowercase `<mod_id>:` for third-party Mods).
- **Hook kinds (`kind`) & required `params` schema**:
  - `"action"`: State-mutating hook requiring `params` and `run(p)`, with an optional `when(p)` preview predicate. Invoked via `hooks.call(id, p, opts?)`. **Crucial rule: `hooks.call` on an `"action"` never short-circuits on `when`** (preserving failure-feedback branches inside `run`); call `hooks.query(id, p)` explicitly whenever you want to evaluate `when`.
  - `"query"`: Pure read-only calculation requiring `params` and `run(p)` (plus optional `when(p)`, which *does* short-circuit `run` when falsy). Enforces native purity in dev mode (forbidding world writes or `hooks.schedule`). Invoked via `hooks.query(id, p, opts?)`.
  - `"event"`: One-to-many synchronous broadcast (`run` and `when` are forbidden). Subscribers attach via `hooks.on(id, fn)` and emitters broadcast via `hooks.emit(id, p)`.

Here a base Mod defines a customizable action hook:

```lua
-- Base Mod (my_core/main.lua): expose a typed action hook before hooks_frozen
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_core:relay.purify_dose",
    kind = "action",
    -- actor is required; trailing ? marks bonus as an optional integer (defaults to 0 below)
    params = { actor = "character", bonus = "integer?" },
    when = function(p) return p.actor:is_valid() end,
    run = function(p)
        local amount = 10 + (p.bonus or 0)
        return amount
    end,
}
```

Downstream add-on Mods extend that behavior non-destructively with `hooks.wrap` (or replace `when` / `run` with `hooks.override`):

```lua
-- Expansion Mod (my_addon/main.lua): layer an onion wrapper without copying base files
local hooks = require("ccb_hooks")

hooks.wrap("my_core:relay.purify_dose", function(next_fn, p)
    -- Adjust input parameters, delegate to the inner layer via next_fn(p), then double the output
    p.bonus = (p.bonus or 0) + 5
    local result = next_fn(p)
    return result * 2
end)
```

### Ordering & Recursion Limits

At `hooks_frozen`, `ccb_hooks` resolves the Mod dependency graph and compiles fast dispatch chains:

- **Dependency-ordered priority & onion wrapping**: Downstream Mods override upstream Mods. Multiple `hooks.wrap` registrations compose into an onion chain (`Topmost Dependent Mod → Middle Mod → Base Mod`), each calling `next_fn(p)` to invoke the inner layer. If two **unrelated sibling Mods** both `hooks.override` the same hook, the registry raises a conflict diagnostic prompting authors to use `hooks.wrap`. Event listeners (`hooks.on`) fire in Mod load and registration order.
- **Optional dispatch & persistent hook timers**: Pass `{ optional = true }` when calling an optional integration Mod—`hooks.call(id, p, { optional = true })` returns `nil` and `hooks.query(id, p, { optional = true })` returns `false` when no provider is loaded. Use `hooks.schedule(turns, hook_id, args, opts)` and `hooks.every(spec)` for save-persisted cross-Mod timers, and `hooks.provider_info(id)` to inspect winning owner metadata.
- **Recursion guard (`MAX_DEPTH = 64`)**: Total hook depth across C++ and Lua frames (`entry_depth + local_depth`) is capped at **`64`**. Exceeding `64` immediately throws a depth-overflow error containing the full call stack so mutual hook loops cannot hang or crash the process. Full SDK details live in [Native Hooks & Standard Library](../reference/native-hooks.md).

---

## Persistent State Storage

Local Lua variables vanish on reload or script hot-reload. Durable Mod data belongs in `CcbPlatformState` (`ccb.state.world` and `ccb.state.character`), which isolates storage along two scopes:

- **`ccb.state.world`**: Namespaced per owning Mod (`mod_id`) and shared across the entire save world.
- **`ccb.state.character`**: Namespaced by **both Character identity and owning Mod (`mod_id`)**, saved directly with that Character (avatar or NPC). Inside character-bound callbacks, `ccb.state.character` automatically targets the active callback Character. To read or write a specific live Character's state from an unbound context, invoke a handler via `ccb.runtime.call_character(handler_id, target_char)`. If an explicitly bound callback Character has died or expired, `state.character` throws an error rather than silently leaking writes onto another player!

### Serializable Types & Quotas

Both `.set(key, value)` and `.get(key, fallback?)` copy values across a strict C++ validation boundary:

| Lua Value Type | Allowed? | Exact Serialization Rules & Limits |
| --- | --- | --- |
| `boolean` / `integer` / `number` | Yes | Integers store as 64-bit signed values; floats **must be finite** (`NaN`, `math.huge`, and `-math.huge` raise an error). |
| `string` | Yes | Up to **64 KiB** (`65536` bytes) per string; top-level `key` must be non-empty and at most **256 bytes**. |
| `TripointCoord` | `abs_ms` only | **Must be an absolute map-square coordinate** (`tripoint_abs_ms`, `origin == "abs"` and `scale == "ms"`); project `omt` or relative coordinates with `:project_to("ms")` first. |
| `NullValue` (`services.types.null`) | Yes | Explicit JSON `null` sentinel that keeps top-level keys or dense array slots alive. |
| Dense 1-based array `table` | Yes | **Contiguous integer keys `1..N` only**; at most **512 total nodes** and **8 nesting levels** per value; cyclic tables are rejected. |
| String-keyed map `table` | **No** | Passing `{ a = 1 }` or mixed keys to `state.*.set` fails with `requires dense array keys`; store structured fields under prefixed state keys (e.g. `"quest:stage"`). |
| `GameHandle` / Tokens / Closures | **Never** | Live entity handles, map/mission tokens, functions, threads, and arbitrary userdata are rejected immediately. |

**Per-scope storage quotas**: Each Mod's `state.world` (and each Character's `state.character` slice for that Mod) allows up to **`1024` keys** and **`512 KiB` total serialized storage**. Note that `state.get(key, fallback)` validates `fallback` against these exact same rules even when `key` is absent.

### Forbidden Handles & NullValue

Why are `GameHandle` values and tokens banned from persistent state? Every `GameHandle` embeds transient runtime and entity `identity_generation` counters. Reloading a save, unloading a reality-bubble creature, or swapping controlled bodies bumps the generation and invalidates old handles with `stale_avatar_identity`. Persist durable references instead:

- **Locations**: Store `TripointCoord` (`abs_ms`).
- **Content prototypes**: Store `GameId.value` strings and reconstruct with `services.types.id(kind, str)`.
- **Delayed entity operations**: Pass live handles via the `actor` and `participants` parameters of `ccb.tasks.after(turns, handler, payload, ver, scope, actor, participants)`—the engine persists stable native Character IDs or Item/Monster/Vehicle UIDs automatically and rehydrates fresh transient handles when the task fires (retrying after `3600` turns if a required participant is unloaded).

Also distinguish `nil` deletion from explicit `ccb.services.types.null`:

```lua
local ccb = require("ccb")
local null = ccb.services.types.null

ccb.runtime.handler("my_null_demo", function()
    -- 1) Top-level nil deletes the key; null keeps the key with an explicit empty value
    ccb.state.world.set("boss_slain_at", null)
    ccb.state.world.set("obsolete_flag", nil)

    -- 2) Empty slots inside a dense array MUST use null; nil creates a hole and errors!
    ccb.state.character.set("slot_loadout", { "water_clean", null, "bandage" })
end, 1)
```

### Pagination & State Migrations

To discover prefixed keys after `world_ready`, iterate lexicographically using `.keys(after_key?, limit?)` (`after_key` is an exclusive bytewise cursor; `limit` is `1..200`, **default `20`**):

```lua
local ccb = require("ccb")

local function scan_all_world_keys()
    -- Call only after world_ready; cursor = nil starts at the first key (limit is 1..200, default 20)
    local cursor = nil
    while true do
        local page = ccb.state.world.keys(cursor, 100)
        for _, key in ipairs(page.items) do
            local val = ccb.state.world.get(key)
            if val == ccb.services.types.null then
                ccb.services.message("Explicit null key: " .. key)
            end
        end
        -- Stop once all remaining keys fit in the page (truncated == false)
        if not page.truncated or not page.next_after then break end
        cursor = page.next_after
    end
end
```

> [!NOTE]
> Each `.keys()` call observes live state. If you add or delete keys while scanning, restart pagination from `nil` so keys are neither skipped nor visited twice.

When evolving your Mod's save format across releases, combine **explicit state schema versions** (checked in `world_ready` / `character_ready`) with **persistent task payload migrations**:

```lua
local ccb = require("ccb")

-- 1) Migrate ccb.state.world schema on world_ready (fallback 0 when schema_version is absent)
ccb.runtime.handler("my_migrate_world_state", function()
    local ver = ccb.state.world.get("schema_version", 0)
    if ver < 2 then
        local old_count = ccb.state.world.get("relay_count", 0)
        -- Pack into a dense array, delete obsolete key with nil, and record version 2
        ccb.state.world.set("relay_stats", { old_count, 0 })
        ccb.state.world.set("relay_count", nil)
        ccb.state.world.set("schema_version", 2)
    end
end, 1)
ccb.runtime.on("world_ready", "my_migrate_world_state")

-- 2) Upgrade saved v1 scheduled task payloads before invoking the v2 handler
ccb.runtime.handler("my_decay_tick", function(task) end, 2)
ccb.runtime.migrate_task_payload("my_decay_tick", 1, 2, function(payload)
    return { stacks = payload.count or 1, tier = 1 }
end)
```

If an old release retired a scheduled task handler completely, call `ccb.runtime.migrate_task_handler(old_owner, old_handler, nil)` during `main.lua` bootstrap to drop obsolete saved tasks silently without warning popups. See [State, Tasks & Presentation Reference](../reference/state-tasks-presentation.md).

---

## Co-op Determinism & Prompts

CCB decouples a `Character` body in the world from the `PlayerSessionState` controlling it. Multiple players can inhabit the same world in co-op, and singleplayer sessions can swap controlled bodies via follower takeover.

### Actor Ownership Habits

Compare the broken singleplayer-only pattern against the co-op-safe pattern:

```lua
-- BAD: caches avatar at load time & writes per-player state into shared world state!
local ccb = require("ccb")
local cached_avatar = ccb.services.handles.avatar() -- Wrong: fails with stale_avatar_identity after reload/swap!

ccb.runtime.handler("my_bad_shield", function()
    ccb.state.world.set("shield_on", true) -- Wrong: Player A's toggle overwrites Player B!
    if cached_avatar and cached_avatar:is_valid() then
        ccb.services.message("Shield enabled") -- Wrong: global log instead of actor-targeted feedback!
    end
end, 1)
```

Read the live actor handle from the callback payload, store flags in `ccb.state.character`, and send player-scoped messages:

```lua
-- GOOD: reads fresh callback actor, writes to state.character & notifies only that player!
local ccb = require("ccb")

ccb.runtime.handler("my_good_shield", function(payload)
    -- Fetch the live actor per callback and check :is_valid() to avoid stale_avatar_identity on reload/swap
    local actor = payload.character
    if not actor or not actor:is_valid() then return end
    ccb.state.character.set("shield_on", true)
    ccb.services.characters.add_msg_if_player(actor, "%s", "Your personal shield is active.")
end, 1)
```

Keep four ownership habits everywhere:

1. **Always pull the actor from the active callback**: `ctx.character` in `on_use`, `payload.character` in character/fatal/craft hooks (`payload.player` in `on_player_try_move`), `ctx:speaker()` / `ctx:interlocutor()` in dialogue, and `task.actor` in scheduled tasks.
2. **Never cache `GameHandle` across turns**: Generation counters advance on reload or body swap (`stale_avatar_identity`).
3. **Pass explicit actor handles to cross-entity services**: `services.missions`, `services.camps`, `services.factions.for_character`, and `services.trade` never guess an implicit global player.
4. **Always inspect `CcbResult.ok`**: Singleplayer-only operations fail gracefully with `res.error.code == "multiplayer"` in co-op sessions.

### Deterministic RNG & Prompts

Two mistakes break replay verification (`--replay-play`) and multiplayer synchronization: **calling unseeded Lua `math.random`** and **assuming UI prompts always block and return a non-nil selection**.

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_use_supply_crate", function(ctx)
    -- Item on_use returns charges consumed; return 0 when the user handle is invalid
    local actor = ctx.character
    if not actor or not actor:is_valid() then return 0 end

    local choice = ccb.presentation.choose("Unpack which emergency kit?", {
        { id = "water", label = "Purified Water Pack", description = "Grants 1-3 bottles of clean water" },
        { id = "med", label = "Field Trauma Kit", description = "Grants bandages" },
    })
    if choice == nil then return 0 end -- Esc, headless test, or non-interactive port: consume 0 charges!

    if choice == "water" then
        -- Use services.random.int (never math.random) so replays and co-op peers stay deterministic
        local count = ccb.services.random.int(1, 3)
        ccb.services.inventory.give(actor, ccb.services.types.id("item", "water_clean"), count)
    else
        ccb.services.inventory.give(actor, ccb.services.types.id("item", "bandage"), 2)
    end
    -- Consume 1 item charge after granting supplies
    return 1
end, 1)
```

Rules for deterministic randomness and prompt safety:

- **Use `ccb.services.random` exclusively for gameplay rolls**: Call `ccb.services.random.int(min, max)` (inclusive 32-bit signed integers), `ccb.services.random.real(min, max)` (inclusive real numbers), or `ccb.services.random.native_int(min, max)` (advances the native global game RNG, including during enchantment save-reconstruction callbacks); inside mapgen callbacks use `ScriptMapgenContext:random_int`. **Never use Lua's built-in `math.random` or `math.randomseed` for simulation outcomes**, or replays and co-op peers will desynchronize immediately. See [Time, UI & Utility Services](../reference/services-utility.md).
- **Handle cancellation and headless fallbacks on `ccb.presentation` & `services.interaction`**:
  - `ccb.presentation` (`choose`, `confirm`, `input_text`, `notice`, `play_sound`, `canvas`) is **only valid inside an active writable runtime callback**—never during module load or inside pure `query` / `when` evaluations.
  - Prompts route through replayable `ChoiceSpec` / scripting prompt ports. When the player presses Esc, during automated `ccb_headless` runs, or when no interactive UI port is attached: `presentation.choose` and `presentation.input_text` return **`nil`**, `presentation.confirm` returns **`false`**, and `presentation.canvas` returns **`false` without invoking `draw`**.
  - Always treat `nil` / `false` as a clean no-op abort (refunding charges or skipping state changes), and trigger prompts only from **player-initiated callbacks** (`on_use`, dialogue `on_action`, skill actions)—never from background monster or turn ticks.

> **Where to go next:** Dive deeper into two-phase loading, hot-reload isolation, and quotas in [Lifecycle & Architecture](../lifecycle-and-architecture.md), look up any of the 62 built-in hooks in the [Hooks & Events Reference](../hooks-reference.md), or port legacy CDDA JSON / EOC scripts using [Migrating from EOC to Lua](cdda-eoc-migration.md).
