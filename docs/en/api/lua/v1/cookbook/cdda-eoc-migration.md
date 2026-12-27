---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.cdda-eoc-migration
title: Migrating from CDDA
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
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/main.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
source_symbols:
- ModDefinition
- EffectType
- define_item
source_queries:
- CcbCharactersApi
- CcbPlatformTasks
source_fingerprint: 9bd488b0e30984736f6516d0a1d30e83cda47769ef028a2d9d97ff2fed339a19
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b7fc4b9f16cdb83f2b57f6438a4c4567d6813a7d067f6d2107d61db93371d584
prerequisites:
- api.lua.platform-v1.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/cdda-eoc-migration/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/cdda-eoc-migration/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.cdda-eoc-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.cdda-eoc-migration%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Migrating from CDDA

CCB has completely removed `effect_on_condition` (EOC) and legacy `game.*` global scripts. Gameplay logic that previously required deeply nested JSON condition trees, stringified math formulas, and `run_eocs` chains is now authored directly against `local ccb = require("ccb")` using standard Lua control flow and typed domain services.

This guide explains how CCB's runtime model differs from CDDA EOCs, maps every major JSON/EOC construct to its Lua Platform v1 counterpart, and walks through events, variables, delayed queues, item actions, and dialogue adjustments.

---

## Core Migration Model

Before translating individual EOC files, keep four architectural shifts in mind:

1. **Strict load-phase vs runtime-phase split**: Content definitions (`ccb.content.*`), named callbacks (`ccb.runtime.handler`), and event/hook subscriptions (`ccb.runtime.on`, `ccb.runtime.hook`) must all be registered while your Mod loads (`main.lua` or ordered `*.data.lua`). New handlers and content IDs cannot be registered mid-game.
2. **No implicit `u` or `npc` global talkers**: CDDA EOCs rely on an implicit global `alpha` (`u`) and `beta` (`npc`) dialogue stack, which breaks easily in multiplayer and asynchronous timers. CCB passes explicit, generation-checked `GameHandle` values to every callback (`ctx.character` on item use, `task.actor` in scheduled tasks, `ctx:speaker()` and `ctx:interlocutor()` in dialogue).
3. **Explicit `CcbResult` checks instead of silent skips**: When an EOC fails to consume an item or resolve a target, it often aborts silently. Mutating `ccb.services.*` functions return `{ ok = boolean, value = ..., error = { code, message } }` so your script can show clear player feedback or branch cleanly.
4. **Save-integrated state and automatic handle rebinding**: `ccb.state` and `ccb.tasks` persist automatically with the world save. Never store a live `GameHandle` in a Lua module global or inside a task `payload` table—pass live entities through `actor` and `participants` on `ccb.tasks.after`, and the engine will persist stable IDs and rebind fresh handles after reload.

---

## Side-by-Side Mapping

| Legacy CDDA JSON / EOC Concept | CCB Lua Platform v1 API | Key Migration Rule |
| --- | --- | --- |
| `modinfo.json` | Root `main.lua` + optional `mod.lua` | Folders under `data/mods/` are auto-discovered; set `ordered_data_files = true` in `mod.lua` when mixing `*.data.lua` with JSON |
| `type: "TOOL"` / `"ARMOR"` static JSON | `ccb.content.Item` or `define_item` | Use fluent builders + `ccb.content.add(...)` in `main.lua`, or ordered `define_*` calls in `*.data.lua` |
| `eoc_type: "ACTIVATION"` + `run_eocs` | Plain Lua module functions or `require("ccb_hooks").call` | Call ordinary Lua functions inside one Mod; expose cross-Mod extension points with `ccb_hooks` |
| `eoc_type: "EVENT"` + `required_event` | `ccb.runtime.on("world_ready" \| "game:<event>", id)` | Unified subscription API for lifecycle milestones and all C++ `event_bus` events |
| `eoc_type: "PREVENT_DEATH"` interception | `ccb.runtime.hook("on_avatar_fatal", id, opts)` | Control cross-Mod order via `priority`; return `{ allow = false }` or `false` to veto |
| `run_eocs` + `time_in_future` / `queue_eocs` | `ccb.tasks.after` / `after_character_turn` / `hooks.schedule` | Persisted automatically across saves; bind entities via `actor` and `participants` |
| `eoc_type: "RECURRING"` / `"GLOBAL"` | `ccb.tasks.every` / `ccb.runtime.character_recurring` / `hooks.every` | Fixed interval via `tasks.every`, dynamic per-character interval via `character_recurring`, cross-Mod periodic hooks via `hooks.every` |
| `u_val` / `npc_val` / `global_val` / `math` | `ccb.state.{character,world}` or `ccb.services.variables` | Use `ccb.state` for Mod-private structured data; use `services.variables` when sharing keys with static dialogue or HUD widgets |
| `condition` (`and` / `or` / `not` / `u_has_*`) | Lua `if` / `and` / `or` + `ccb.services.*` queries | Replace nested JSON trees with standard Lua; use `ccb.content.dialogue_predicates` in `*.data.lua` |
| `effect` (`u_add_effect` / `u_consume_item`, etc.) | `ccb.services.{effects,inventory,needs,world,relocation}` | Pass typed `GameId` and `TimeDuration` values built via `services.types.id` and `services.time.duration` |
| Item `use_action` invoking an EOC | `ItemDefinition:on_use(handler_id)` | Callback receives `ctx` (`character`, `item`, `position`) and returns integer charges/action result |
| `talk_topic` inline EOC conditions & effects | `ccb.content.define_dialogue_topic` or `ccb.dialogue.*` | Extend topics statically in `*.data.lua` with `define_dialogue_topic`, or dynamically in `main.lua` with `ccb.dialogue` |

---

## Event and Hook Triggers

In CDDA, `eoc_type: "EVENT"` blurred three distinct jobs: world initialization, observe-only game notifications, and synchronous action interception. CCB separates notifications into `ccb.runtime.on` and synchronous modifiable/cancellable hooks into `ccb.runtime.hook`.

### Lifecycle and Game Events

Legacy `EVENT` EOC listening for `character_gains_effect` (no longer parsed in CCB):

```json
{
  "type": "effect_on_condition",
  "id": "EOC_TONIC_GAINED",
  "eoc_type": "EVENT",
  "required_event": "character_gains_effect",
  "condition": { "compare_string": [ "nano_recovery", { "context_val": "effect" } ] },
  "effect": [ { "u_message": "Nano-recovery pulse online!" } ]
}
```

CCB Lua equivalent in `main.lua`:

```lua
local ccb = require("ccb")

-- Register named handlers during Mod load; argument 3 is the saved task payload_version (defaults to 1)
ccb.runtime.handler("my_welcome", function()
    ccb.services.message("Welcome to Cleanwater Protocol!")
end, 1)

ccb.runtime.handler("my_on_gain_effect", function(event)
    -- event.data holds copied scalar event fields; filter out unrelated effect IDs early
    if event.data.effect ~= "nano_recovery" then return end
    local actor = event.actors.character
    -- Always verify :is_valid() before calling live services in case the actor died or unloaded
    if actor and actor:is_valid() then
        -- Prints only when actor is the player avatar; NPCs silently no-op
        ccb.services.characters.add_msg_if_player(actor, "%s", "Nano-recovery pulse online!")
    end
end, 1)

-- Subscribe to lifecycle milestones and C++ event_bus notifications in main.lua
ccb.runtime.on("world_ready", "my_welcome")
ccb.runtime.on("game:character_gains_effect", "my_on_gain_effect")
```

- **`ccb.runtime.handler(id, callback, payload_version?)`**: Registers a named callback owned by your Mod. `payload_version` is an optional positive integer (defaults to `1`) used when migrating saved task payloads across Mod updates via `migrate_task_payload`.
- **`ccb.runtime.on(event_name, handler_id)`**: Subscribes a named handler ID (or direct Lua function) to lifecycle or game-bus events:
    - **World lifecycle**: `"world_ready"`, `"hooks_frozen"`, `"before_save"`, `"after_save"`, `"shutdown"`.
    - **Character lifecycle**: `"character_ready"` (`payload.actors.character` holds the live handle; `payload.new_character` is boolean), `"character_conditions_changed"` (after trait or bionic changes), and `"avatar_death"` (fires once after rescue hooks fail and before the death camera, receiving a detached `PlatformAvatarDeathPayload` with `character_id`, `position`, `dimension`, and `whole_body_effects`).
    - **Game event bus (`"game:<event>"`)**: Receives `PlatformNativeEventPayload` with `event.data` (copied scalar fields such as `effect` or `itype`), `event.data_types`, `event.actors` (live `GameHandle` map such as `event.actors.character`), and `event.participants`. Special case: `"game:befor_installs_cbm"` runs synchronously before surgery costs and cancels installation when a handler returns `false`.

### Synchronous Veto Hooks

Legacy `PREVENT_DEATH` EOC:

```json
{
  "type": "effect_on_condition",
  "id": "EOC_PREVENT_DEATH",
  "eoc_type": "PREVENT_DEATH",
  "effect": [ { "u_message": "Totem shattered—death prevented!" } ]
}
```

CCB Lua synchronous hook:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_prevent_death", function(payload)
    -- Read Mod-isolated per-character state (returns fallback false when unset)
    if ccb.state.character.get("totem_used", false) then
        return true -- Allow normal fatal processing to continue
    end
    ccb.state.character.set("totem_used", true)
    -- Confirm the character handle at the fatal-damage boundary is still valid before messaging
    if payload.character and payload.character:is_valid() then
        ccb.services.characters.add_msg_if_player(
            payload.character, "%s", "Totem shattered—death prevented!"
        )
    end
    -- Returning { allow = false } vetoes death and restores all vital body parts to >= 1 HP
    return { allow = false }
end, 1)

-- priority defaults to 0; 100 runs this rescue hook ahead of default-priority observers
ccb.runtime.hook("on_avatar_fatal", "my_prevent_death", { priority = 100 })
```

- **`ccb.runtime.hook(hook_name, handler_id, options?)`**: Subscribes to any of the 62 checked engine hooks documented in the [Native Hooks & Events Dictionary](../hooks-reference.md).
- **`options.priority`**: Signed integer defaulting to `0`. Higher values run first across all active Mods; ties preserve Mod load order and subscription order.
- **Veto semantics**: On cancellable hooks (`payload.cancellable == true`), returning `false` or `{ allow = false }` cancels the native outcome (for `on_avatar_fatal`, restoring every vital body part to at least `1` HP). Later subscribers can inspect `payload.results.allowed`.

---

## Variables and Saved State

CDDA EOCs flatten every variable into strings or floats inside `u_val` and `global_val` (`"math": ["u_x += 1"]`). CCB offers two complementary persistence layers: **Mod-isolated structured state (`ccb.state`)** and **shared native entity variables (`ccb.services.variables`)**.

### Mod-Scoped Saved State

Legacy EOC math expressions:

```json
[
  { "math": [ "u_tonic_charges = u_tonic_charges + 1" ] },
  { "math": [ "global_purifier_stage = 2" ] }
]
```

CCB `ccb.state` equivalent (automatically namespaced to your Mod so keys never collide with other Mods):

```lua
local ccb = require("ccb")
local cstate = ccb.state.character
local wstate = ccb.state.world

-- Read per-player counter (returns fallback 0 when unset; isolated per player in co-op)
local charges = cstate.get("tonic_charges", 0)
-- Store typed integers directly without stringified math formulas; pass nil to delete a key
cstate.set("tonic_charges", charges + 1)

-- Persist world-wide progress automatically namespaced to this Mod ID
wstate.set("purifier_stage", 2)
```

- **Scopes**: `ccb.state.world` persists per world save; `ccb.state.character` isolates values per player character automatically in co-op sessions.
- **`get(key, fallback?)`**: Returns `fallback` when unset (or `nil` if `fallback` is omitted).
- **`set(key, value)`**: Stores booleans, integers, numbers, strings, `TripointCoord` values, or dense arrays; pass `nil` to delete a key. **Live `GameHandle` values and functions are rejected.**
- **`keys(after_key?, requested_limit?)`**: Enumerates saved keys in bytewise lexicographic order after `world_ready`. `requested_limit` ranges from `1` to `200` (default `20`), and `page.next_after` supplies the exclusive cursor for the next page.

### Native Entity Variables

When a variable must be read by declarative dialogue rules (`StaticDialogueVariable`), sidebar HUD widgets (`"character_variable"` / `"global_variable"`), or sibling Mods, store it through `ccb.services.variables`:

```lua
local ccb = require("ccb")
local vars = ccb.services.variables

local function bump_npc_trust_flag(npc_handle)
    -- Verify the NPC handle is still live and generation-valid before touching native storage
    if not npc_handle or not npc_handle:is_valid() then return end
    local cur = 0
    local r = vars.get_number(npc_handle, "quest_stage")
    -- Check both r.ok (valid entity call) and r.value.exists (key is actually present on this NPC)
    if r.ok and r.value.exists then
        cur = r.value.value
    end
    -- Write entity and global variables readable by static dialogue predicates and HUD widgets
    vars.set(npc_handle, "quest_stage", cur + 1)
    vars.set_global("cleanwater_beacon_online", "1")
end
```

- **Supported targets**: `vars.get*`, `vars.set`, and `vars.remove` accept any live `GameHandle` (avatar, NPC, monster, item, vehicle) or computer terminal participant table. World-level variables use `get_global`, `get_global_number`, `get_global_string`, `get_global_tripoint`, `set_global`, and `remove_global`.
- **Read result shape**: Read calls return `CcbResult` where `r.value` is `{ exists = boolean, value = ... }`. Always check both `r.ok` and `r.value.exists` (or use the `get_num` / `global_num` wrappers in `require("std.variables")`).

---

## Queues and Recurring Timers

CDDA's `queue_eocs`, `time_in_future`, and `eoc_type: "RECURRING"` map to CCB's persistent task scheduler (`ccb.tasks`) and per-character recurring policies (`ccb.runtime.character_recurring`).

### Delayed Task Queues

Legacy delayed EOC:

```json
{
  "type": "effect_on_condition",
  "id": "EOC_DELAY_PULSE",
  "effect": [
    { "run_eocs": [ "EOC_FOLLOWUP" ], "time_in_future": "10 s" }
  ]
}
```

CCB `ccb.tasks.after` equivalent (modeled after `Lua_First_Example/runtime/nano_tonic.lua`):

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_tonic_tick", function(task)
    -- Always check :is_valid() on rebound task.actor after delayed or reloaded execution
    if not task.actor or not task.actor:is_valid() then return end
    -- Restore 100 stamina points and verify CcbResult.ok before chaining the next pulse
    local mod = ccb.services.needs.modify(task.actor, { stamina = 100 })
    if not mod.ok then return end
    if task.payload.remaining > 1 then
        -- Delay 10 turns (1 turn = 1 second); pass task.actor via the actor slot (arg 6),
        -- never inside payload, with payload_version = 1 and scope = "character"
        ccb.tasks.after(
            10, "my_tonic_tick",
            { remaining = task.payload.remaining - 1 },
            1, "character", task.actor
        )
    end
end, 1)

-- Start the initial 10-turn (10-second) countdown from an item or event callback:
-- local id = ccb.tasks.after(10, "my_tonic_tick", { remaining = 3 }, 1, "character", actor)
```

- **`ccb.tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`**:
    - `turns` (`integer`): Non-negative delay in game turns (`1` turn = `1` second).
    - `handler_id` (`string`): Named callback registered via `ccb.runtime.handler` in this Mod.
    - `payload` (`table`, optional): Serializable table of scalars, `TripointCoord`, or dense arrays. Never embed a `GameHandle` inside `payload`.
    - `payload_version` (`integer`, optional): Schema version integer, defaulting to `1`.
    - `scope` (`'character'|'world'`, optional): Persistence owner scope.
    - `actor` (`GameHandle`, optional): Live Character, Item, Monster, or Vehicle handle. Only its stable identity is saved; at fire time CCB injects a fresh handle as `task.actor`.
    - `participants` (`table<string, GameHandle>`, optional): Up to `4` required participant handles keyed by ASCII role names (`^[A-Za-z_][A-Za-z0-9_]{0,31}$`), restored as `task.participants.<role>`. If a required Item, Monster, or Vehicle is outside the loaded reality bubble when due, the task automatically retries after `3600` turns without dropping or advancing its cycle.
- **Character-turn queues**: To run strictly on a character's own turn pass, use `ccb.tasks.after_character_turn(character, turns, handler_id, data?)` (queryable via `has_character_turn`), or deduplicate on the shared avatar turn queue with `ccb.tasks.ensure_avatar_turn(turns, handler_id)`.
- **Cancellation and inspection**: `ccb.tasks.cancel(task_id)` cancels a pending task before execution; `ccb.tasks.get(id)`, `ccb.tasks.list(handler_id?, scope?, limit?)`, and `ccb.tasks.next(handler_id, scope?)` return detached task snapshots.

### Recurring Background Loops

Choose among three recurring mechanisms depending on how the timer is owned:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_aura_effect", function(p)
    -- Verify the Character handle is still valid when due, then reduce sleepiness by 2
    if p.character and p.character:is_valid() then
        ccb.services.characters.adjust(p.character, { sleepiness = -2 })
    end
end, 1)

ccb.runtime.handler("my_aura_interval", function(p)
    -- Wait 60 turns (1 min) on initial enrollment, then 120 turns (2 min) after each tick;
    -- must return an integer turn count in 1..31536000
    return p.first_schedule and 60 or 120
end, 1)

-- Pair the effect and interval handlers into a save-persistent per-Character recurring loop
ccb.runtime.character_recurring("my_aura_effect", "my_aura_interval")
```

- **`ccb.runtime.character_recurring(effect_handler, interval_handler)`**: Ideal replacement for character-scoped `RECURRING` EOCs with randomized or state-dependent intervals (`"recur": ["30 m", "2 h"]`). Due turns are stored directly on each Character across saves, and `interval_handler` returns an integer in `1..31536000`.
- **`ccb.tasks.every(interval_turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`**: Best for event-started fixed-interval timers where you keep the returned `task_id` and later stop it with `ccb.tasks.cancel(task_id)`.
- **`require("ccb_hooks").every(spec)`**: Best for world- or character-scoped recurring hooks that downstream add-on Mods should be able to `wrap` or `override`; see [Legacy Mod Migration](native-hooks-migration.md).

---

## Conditions and Item Actions

### Compound Condition Queries

Nested EOC `and` / `or` / `not` condition blocks become ordinary Lua boolean expressions backed by `ccb.services`:

```lua
local ccb = require("ccb")
local services = ccb.services

local function can_receive_blessing(actor)
    -- Guard against nil or stale handles before querying character state
    if not actor or not actor:is_valid() then return false end
    local snap = services.characters.snapshot(actor)
    -- Check snap.ok on CcbResult before reading focus (requires at least 40 focus)
    if not snap.ok or snap.value.focus < 40 then return false end

    -- Wrap raw IDs into typed GameId values required by mutation and effect services
    local mut = services.mutations.has(actor, services.types.id("mutation", "SPIRITUAL"))
    local poisoned = services.effects.has(actor, services.types.id("effect", "poison"))
    -- Check both .ok and boolean .value: must have SPIRITUAL and must not be poisoned
    return (mut.ok and mut.value == true) and not (poisoned.ok and poisoned.value == true)
end
```

- **Typed `GameId` construction**: Any service parameter typed as `GameId` (`effects`, `mutations`, `inventory`, `spells`, etc.) requires `ccb.services.types.id(kind, raw_id)`. When probing an optional ID from another Mod that might not be loaded, use `require("std.variables").safe_id(kind, raw_id)` (returns `nil` instead of throwing).
- **Short-circuit debugging**: Native Lua `and` / `or` / `not` short-circuits cleanly and lets you insert `ccb.log.info(...)` anywhere while debugging.

### Item Use and Effects

Instead of pointing an item's JSON `use_action` at an EOC, bind `:on_use(handler_id)` directly on your `ccb.content.Item` builder:

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_use_purifier_badge", function(ctx)
    local actor = ctx.character
    -- Return 0 charges consumed if invoked without a valid live Character handle
    if not actor or not actor:is_valid() then return 0 end
    local cell = services.types.id("item", "battery")
    local used = services.inventory.consume(actor, cell, 1)
    -- Check used.ok to confirm 1 battery was consumed; otherwise notify and abort cleanly
    if not used.ok then
        ctx:message("Low power: requires 1 battery.")
        return 0
    end
    local eff = services.types.id("effect", "purified_aura")
    -- Build a typed 60-turn (60-second) TimeDuration and verify effects.add succeeded
    local added = services.effects.add(actor, eff, services.time.duration(60, "turn"))
    if not added.ok then return 0 end
    ctx:message("Purification shield active for 60 turns.")
    return 1 -- Positive return reports 1 charge consumed to the native item-use flow
end, 1)
```

Attach the handler during content registration:

```lua
-- Construct the item in main.lua; pass display fields in options and explicit units via methods
local item = ccb.content.Item {
    id = "my_purifier_badge",
    name = "Purifier Shield Badge",
    description = "Consumes a battery to project a brief purification field.",
    symbol = "!", -- Defaults to "?" when omitted
}
item:mass_grams(120)     -- Mass in grams (g); use :mass_milligrams(mg) for sub-gram items
item:volume_ml(100)      -- Volume in milliliters (ml)
item:price_cents(1500)   -- Pre-Cataclysm value in cents (1500 = $15.00)
item:material("steel", 1)
-- Bind the handler ID; arg 2 sets the use-menu label (defaults to handler_id if omitted)
item:on_use("my_use_purifier_badge", "Activate purification shield")

ccb.content.add(item)
```

- **Callback context (`ctx`)**: Supplies `ctx.character` (activating `GameHandle`), `ctx.item` (activated item `GameHandle`), `ctx.position`, and `ctx:message(text)`.
- **Return value**: Return `0` when aborting without consuming charges on the activated item itself, or a positive integer for charges consumed.
- **Typed durations**: `services.time.duration(value, unit)` accepts native units (`"turn"`, `"second"`, `"minute"`, `"hour"`, `"day"`), replacing stringified `"60 s"` durations.

---

## Dialogue Topic Adjustments

CDDA Mods frequently embed inline EOC predicates and effects inside `talk_topic` responses. CCB provides two clean options depending on whether the responses are static or computed dynamically at runtime:

### Declarative Static Topics

To append conditional replies and standard outcomes onto an existing topic in Mod load order inside `*.data.lua`, use `ccb.content.define_dialogue_topic`:

```lua
local ccb = require("ccb")
-- dialogue_predicates and dialogue_actions are available while loading ordered *.data.lua files
local p = ccb.content.dialogue_predicates
local a = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_STRANGER_FRIENDLY",
    -- true (defaults to false) places added replies above built-in goodbye/exit lines
    insert_before_standard_exits = true,
    replies = {
        {
            text = ccb.content.text("Take this water purification tablet."),
            -- "speaker" always refers to the player initiating dialogue (legacy u)
            when = p.has_item("speaker", "water_purifier"),
            actions = {
                -- Hand over 1 tablet (count defaults to 1 if omitted) and add +2 faction trust
                a.transfer_items("water_purifier", 1),
                a.adjust_faction_trust(2),
            },
            next_topic = "TALK_DONE",
        },
    },
}
```

### Dynamic Runtime Topics

When lines or responses inspect complex Mod state, scan nearby creatures, or run custom Lua calculations, use `ccb.dialogue.register_topic` (new topic) or `ccb.dialogue.extend_topic` (append to an existing topic) inside `main.lua`:

```lua
local ccb = require("ccb")

-- Append dynamic responses to an existing topic in main.lua without clobbering vanilla replies
ccb.dialogue.extend_topic {
    id = "TALK_REFUGEE_GUARD_1",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "I cleared the outer patrol route.",
            condition = function(ctx)
                -- Check Mod world state (fallback false) and verify a live interlocutor (legacy npc) exists
                return ccb.state.world.get("patrol_cleared", false) == true
                    and ctx:has_interlocutor()
            end,
            on_action = function(ctx)
                -- Write native interlocutor variable during the writable on_action stage
                ctx:set_interlocutor_variable_string("patrol_ack", "yes")
            end,
            topic = "TALK_DONE", -- Defaults to "TALK_NONE" when omitted
        },
    },
}
```

- **Participant roles**: Across both declarative rules and `PlatformDialogueContext`, `"speaker"` always refers to **the player initiating dialogue** (legacy `u`), and `"interlocutor"` always refers to **the NPC, talkable monster, or computer terminal** (legacy `npc`).
- **Exclusivity rule**: Never register the same topic ID with both `ccb.dialogue.register_topic` and `ccb.runtime.dialogue_topic`, and avoid redefining the same primary topic across `define_dialogue_topic` and `register_topic`. Use `extend_topic` or declarative `replies` when adding options to vanilla topics. See [Dialogue Conditions & Actions](../reference/declarative-dialogue.md) for all 18 predicates and 24 actions.

---

## Common Migration Pitfalls

1. **Do not look for a JSON EOC fallback**: CCB does not parse `effect_on_condition` objects left in JSON files.
2. **Always check `CcbResult.ok` (and know the 3 spatial exceptions)**: Almost all mutating and entity-reading services return `CcbResult`, whereas `creatures.nearby`, `characters.nearby`, and `creatures.visible_monsters` return plain page tables on success and set `ok == false` only on error. See [Return Values & Pitfalls](../reference/services-contracts.md).
3. **Never cache `GameHandle` values across turns in module locals**: Entering vehicles, moving items across pockets, or unloading submaps advances `identity_generation`. Always read fresh handles from callback payloads or `ccb.services.handles.avatar()` and verify `handle:is_valid()`.
4. **Wrap typed IDs with `services.types.id`**: Passing raw strings where a service expects `GameId` raises an immediate argument error.
5. **Bump `payload_version` when changing saved task schemas**: If a Mod update alters fields passed to `ccb.tasks.after` or `ccb.tasks.every`, increment `payload_version` and register `ccb.runtime.migrate_task_payload(handler_id, from_v, to_v, fn)` so existing saves upgrade cleanly.
6. **Use `ccb_hooks` for shared cross-Mod extension points**: If add-on Mods used to override your EOC IDs, see [Legacy Mod Migration](native-hooks-migration.md) to expose typed hooks and migrate pending tasks in older saves.

> **Where to go next**: Browse all 68 domain service submodules in the [Services Overview](../reference/services.md), or look up all 62 synchronous engine hooks in the [Native Hooks & Events Dictionary](../hooks-reference.md).
