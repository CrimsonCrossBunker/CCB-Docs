---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.runtime-and-events
title: Runtime & Event Data
language: en
status: active
doc_type: generated-api
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/reference/ccb_platform_api_v1.json
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- CcbPlatformV1
- ModDefinition
source_queries: []
source_fingerprint: 319bc9dc97be7e8e8782cebe3c1fbfb2a47a80571a14c49d66fe0f2ddc92a81f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4396e02d9aa943d330df65e753130aa52950d252fd685919b368203881f1f265
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: Generated from CCB Lua Platform v1 contracts; CCB contributors retain source attribution.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/runtime-and-events/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/runtime-and-events/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.runtime-and-events%29%3A+&body=Document+ID%3A+api.lua.v1.reference.runtime-and-events%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Runtime & Event Data

Everything under `ccb.runtime` for registering named callbacks, listening to game events, hooking engine actions, and inspecting event data.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Hooks, Save State & Co-op](../../../../mods/native-hooks-and-events.md) · [Debug, Hot-Reload & Testing](../../../../mods/debugging-and-testing.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=70 volume_functions=41 -->

> For all 62 engine events, cross-Mod hooks (`require("ccb_hooks")`), and the `std.*` helper modules, visit [Game Events & Hooks](../hooks-reference.md) and [Hooks & Std Modules](native-hooks.md).

## Modules in this Page: `ccb.runtime`

| Function | Parameters | Returns | What it does |
| --- | --- | --- | --- |
| <code>ccb.runtime.call_character(id, character)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler; receives one GameHandle.<br><code>character</code>: <code>GameHandle</code> — Exact live avatar or NPC owned by the calling runtime. | <code>nil</code> | Call the last active Mod's named behavior with the exact live Character. The Character is rebound to the provider's runtime; no Lua userdata is shared between states. Provider lookup follows active Mod order and hot reload on every call. Handler errors propagate. Requires a live runtime callback; missing, stale or non-Character targets fail without selecting another actor. |
| <code>ccb.runtime.call_creature(id, creature)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler; receives one GameHandle or nil.<br><code>creature?</code>: <code>GameHandle</code> — Exact live avatar, NPC or monster; nil preserves an absent actor. | <code>nil</code> | Call the last active Mod's named behavior with an exact live Creature, or an explicit absent actor. Handles are rebound to the provider; missing, stale or non-Creature handles fail without selecting another actor. Nil clears the provider's implicit actor for this callback. Character-only services reject monster actors. Provider lookup follows active Mod order and hot reload. Requires a live runtime callback; errors propagate. |
| <code>ccb.runtime.call_number(id, ...)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler.<br><code>...</code>: <code>number</code> — Finite numeric arguments. | <code>number</code> | Calls the last active Mod's named handler with copied numeric arguments. Available inside runtime callbacks, including detached save reconstruction. Provider lookup follows active Mod order on every call and follows hot reload. Errors, missing handlers and nonnumeric or nonfinite results raise an error. |
| <code>ccb.runtime.character_recurring(effect_handler, interval_handler)</code> | <code>effect_handler</code>: <code>string</code> — Registered handler receiving PlatformCharacterRecurringPayload.<br><code>interval_handler</code>: <code>string</code> — Registered handler receiving PlatformCharacterRecurringPayload and returning integer turns. | <code>nil</code> | Register one per-Character recurring policy. The effect handler runs only when the Character-local due turn is reached; the interval handler runs on initial enrollment and after every due effect and must return 1..31536000 integral turns. Due state is stored on each Character and survives save/load. |
| <code>ccb.runtime.dialogue_topic(topic_id, handler_id)</code> | <code>topic_id</code>: <code>string</code> — Native dialogue topic id.<br><code>handler_id</code>: <code>string</code> — Named Platform handler returning a line or response array. | <code>nil</code> | Render a low-level Lua-owned topic inside the native NPC dialogue window. The named handler receives CcbPlatformDialogueRenderHook for both phases. A topic id cannot also be registered with ccb.dialogue.register_topic. |
| <code>ccb.runtime.handler(id, callback, payload_version)</code> | <code>id</code>: <code>string</code> — Value for id.<br><code>callback</code>: <code>fun(...: any): any</code> — Value for callback.<br><code>payload_version?</code>: <code>integer</code> — Value for payload version. | <code>nil</code> | Perform the handler operation on `CcbPlatformRuntime`. |
| <code>ccb.runtime.hook(hook_name, handler_id, options)</code> | <code>hook_name</code>: <code>string</code> — Native synchronous hook name from the checked hook catalog.<br><code>handler_id</code>: <code>string</code> — Named Platform handler.<br><code>options?</code>: <code>CcbNativeHookOptions</code> — Optional ordering within this hook; handler payload versions are independent. | <code>nil</code> | Each dispatch snapshots its subscriber order; registrations made by callbacks begin on later dispatches. `on_monster_upgraded` receives CcbMonsterUpgradedHookPayload synchronously after each native upgrade step (including `grow_at_age` and `half_life`), while preserving the monster's native `services.variables`. |
| <code>ccb.runtime.migrate_task_handler(old_owner, old_handler, fn)</code> | <code>old_owner</code>: <code>string</code> — Value for old owner.<br><code>old_handler</code>: <code>string</code> — Value for old handler.<br><code>fn?</code>: <code>fun(task: PlatformTaskHandlerRewriteInput): (PlatformTaskHandlerRewriteOutput&#124;boolean&#124;nil)</code> — Value for fn. | <code>nil</code> | Register a load-time task migration or silent retirement rule executed before invalid task retirement. Passing nil (or returning nil, false, or { retire = true }) drops obsolete saved tasks silently without player popups. |
| <code>ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, callback)</code> | <code>handler_id</code>: <code>string</code> — Value for handler id.<br><code>from_version</code>: <code>integer</code> — Value for from version.<br><code>to_version</code>: <code>integer</code> — Value for to version.<br><code>callback</code>: <code>fun(payload: table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;, migration: PlatformTaskMigration): table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> — Value for callback. | <code>nil</code> | Supply migrations before tasks with different payload versions are processed. Missing handlers or failed payload migrations discard the affected persistent tasks, including on script reload. Detailed reasons go to debug.log; the message log summarizes discarded task counts. |
| <code>ccb.runtime.on(event_name, handler_id)</code> | <code>event_name</code>: <code>string</code> — `world_ready`, `hooks_frozen`, `before_save`, `after_save`, `shutdown`, `character_ready`, `character_conditions_changed`, `avatar_death`, `game:befor_installs_cbm`, `game:character_gender_changed`, or `game:<event>`.<br><code>handler_id</code>: <code>string&#124;fun(payload?: any): any</code> — Value for handler id. | <code>nil</code> | Character lifecycle events supply the live actor in `payload.actors.character`. `character_ready` also sets `payload.new_character` and runs once per native initialization or load. Early load notifications are delivered at world readiness. `character_conditions_changed` runs after native trait or bionic changes. `avatar_death` receives PlatformAvatarDeathPayload after rescue hooks, before messages are disabled. It runs once before the death camera, with no live actor handle. `game:befor_installs_cbm` receives CcbPlatformBeforInstallsCbmEvent before installation costs or surgery. Returning false cancels the attempt; true, nil, or no return allows native checks to continue. The first false stops dispatch. Errors and invalid return types are logged and ignored. Other event returns are ignored. The permission is not rechecked during an ongoing operation. `game:character_gender_changed` receives CcbPlatformCharacterGenderChangedEvent synchronously after a net gender change. Handler returns cannot cancel the change or stop other observers. Construction, loading, character creation, and initial multiplayer snapshots do not notify. Later local replica changes notify locally; this subscription does not itself transmit network events. |

## Modules & Functions

### `ccb.runtime` {#ccbplatformruntime}

<!-- ccb-lua-class:CcbPlatformRuntime -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12699</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12699)

Data structure for ccb platform runtime.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbPlatformRuntime.call_character -->
#### `ccb.runtime.call_character(id, character)` {#ccbplatformruntime-call_character}

Call the last active Mod's named behavior with the exact live Character. The Character is rebound to the provider's runtime; no Lua userdata is shared between states. Provider lookup follows active Mod order and hot reload on every call. Handler errors propagate. Requires a live runtime callback; missing, stale or non-Character targets fail without selecting another actor.

- **Parameters**
    - `id` (<code>string</code>) — Handler registered with runtime.handler; receives one GameHandle.
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live avatar or NPC owned by the calling runtime.
- **Returns**
    - <code>nil</code> — Handler results are ignored.

<!-- ccb-lua-function:CcbPlatformRuntime.call_creature -->
#### `ccb.runtime.call_creature(id, creature)` {#ccbplatformruntime-call_creature}

Call the last active Mod's named behavior with an exact live Creature, or an explicit absent actor. Handles are rebound to the provider; missing, stale or non-Creature handles fail without selecting another actor. Nil clears the provider's implicit actor for this callback. Character-only services reject monster actors. Provider lookup follows active Mod order and hot reload. Requires a live runtime callback; errors propagate.

- **Parameters**
    - `id` (<code>string</code>) — Handler registered with runtime.handler; receives one GameHandle or nil.
    - `creature` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Exact live avatar, NPC or monster; nil preserves an absent actor.
- **Returns**
    - <code>nil</code> — Handler results are ignored.

<!-- ccb-lua-function:CcbPlatformRuntime.call_number -->
#### `ccb.runtime.call_number(id, ...)` {#ccbplatformruntime-call_number}

Calls the last active Mod's named handler with copied numeric arguments. Available inside runtime callbacks, including detached save reconstruction. Provider lookup follows active Mod order on every call and follows hot reload. Errors, missing handlers and nonnumeric or nonfinite results raise an error.

- **Parameters**
    - `id` (<code>string</code>) — Handler registered with runtime.handler.
    - `...` (<code>number</code>) — Finite numeric arguments.
- **Returns**
    - <code>number</code> — value Exactly one finite numeric result.

<!-- ccb-lua-function:CcbPlatformRuntime.character_recurring -->
#### `ccb.runtime.character_recurring(effect_handler, interval_handler)` {#ccbplatformruntime-character_recurring}

Register one per-Character recurring policy. The effect handler runs only when the Character-local due turn is reached; the interval handler runs on initial enrollment and after every due effect and must return 1..31536000 integral turns. Due state is stored on each Character and survives save/load.

- **Parameters**
    - `effect_handler` (<code>string</code>) — Registered handler receiving PlatformCharacterRecurringPayload.
    - `interval_handler` (<code>string</code>) — Registered handler receiving PlatformCharacterRecurringPayload and returning integer turns.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformRuntime.dialogue_topic -->
#### `ccb.runtime.dialogue_topic(topic_id, handler_id)` {#ccbplatformruntime-dialogue_topic}

Render a low-level Lua-owned topic inside the native NPC dialogue window. The named handler receives CcbPlatformDialogueRenderHook for both phases. A topic id cannot also be registered with ccb.dialogue.register_topic.

- **Parameters**
    - `topic_id` (<code>string</code>) — Native dialogue topic id.
    - `handler_id` (<code>string</code>) — Named Platform handler returning a line or response array.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformRuntime.handler -->
#### `ccb.runtime.handler(id, callback, payload_version)` {#ccbplatformruntime-handler}

Perform the handler operation on `CcbPlatformRuntime`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `callback` (<code>fun(...: any): any</code>) — Value for callback.
    - `payload_version` (<code>integer</code>, optional) — Value for payload version.
- **Returns**
    - Nothing (side-effect only)
- **Example** (Register a named handler)

  ```lua
  local ccb = require("ccb")
  -- Register a named callback (version 1 supports clean task/save migration)
  ccb.runtime.handler("welcome", function()
      ccb.services.message("Mod ready!")
  end, 1)
  ```

<!-- ccb-lua-function:CcbPlatformRuntime.hook -->
#### `ccb.runtime.hook(hook_name, handler_id, options)` {#ccbplatformruntime-hook}

Each dispatch snapshots its subscriber order; registrations made by callbacks begin on later dispatches. `on_monster_upgraded` receives CcbMonsterUpgradedHookPayload synchronously after each native upgrade step (including `grow_at_age` and `half_life`), while preserving the monster's native `services.variables`.

- **Parameters**
    - `hook_name` (<code>string</code>) — Native synchronous hook name from the checked hook catalog.
    - `handler_id` (<code>string</code>) — Named Platform handler.
    - `options` ([<code>CcbNativeHookOptions</code>](#ccbnativehookoptions), optional) — Optional ordering within this hook; handler payload versions are independent.
- **Returns**
    - Nothing (side-effect only)
- **Example** (Register a handler and attach on_avatar_fatal)

  ```lua
  local ccb = require("ccb")
  -- Intercept fatal damage: return allow = false to prevent death when a totem is active
  ccb.runtime.handler("totem_save", function(payload)
      if ccb.state.character.get("has_totem", false) then
          return { allow = false }
      end
  end, 1)
  ccb.runtime.hook("on_avatar_fatal", "totem_save", { priority = 10 })
  ```

<!-- ccb-lua-function:CcbPlatformRuntime.migrate_task_handler -->
#### `ccb.runtime.migrate_task_handler(old_owner, old_handler, fn)` {#ccbplatformruntime-migrate_task_handler}

Register a load-time task migration or silent retirement rule executed before invalid task retirement. Passing nil (or returning nil, false, or { retire = true }) drops obsolete saved tasks silently without player popups.

- **Parameters**
    - `old_owner` (<code>string</code>) — Value for old owner.
    - `old_handler` (<code>string</code>) — Value for old handler.
    - `fn` (<code>fun(task: PlatformTaskHandlerRewriteInput): (PlatformTaskHandlerRewriteOutput|boolean|nil)</code>, optional) — Value for fn.
- **Returns**
    - Nothing (side-effect only)
- **Example** (Silently retire a removed legacy task on load)

  ```lua
  local ccb = require("ccb")
  -- Passing nil retires scheduled tasks pointing to removed legacy handler names
  ccb.runtime.migrate_task_handler("my_mod", "old_timer_fn", nil)
  ```

<!-- ccb-lua-function:CcbPlatformRuntime.migrate_task_payload -->
#### `ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, callback)` {#ccbplatformruntime-migrate_task_payload}

Supply migrations before tasks with different payload versions are processed. Missing handlers or failed payload migrations discard the affected persistent tasks, including on script reload. Detailed reasons go to debug.log; the message log summarizes discarded task counts.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
    - `from_version` (<code>integer</code>) — Value for from version.
    - `to_version` (<code>integer</code>) — Value for to version.
    - `callback` (<code>fun(payload: table&lt;string, boolean|integer|number|string|NullValue|TripointCoord|any[]&gt;, migration: PlatformTaskMigration): table&lt;string, boolean|integer|number|string|NullValue|TripointCoord|any[]&gt;</code>) — Value for callback.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformRuntime.on -->
#### `ccb.runtime.on(event_name, handler_id)` {#ccbplatformruntime-on}

Character lifecycle events supply the live actor in `payload.actors.character`. `character_ready` also sets `payload.new_character` and runs once per native initialization or load. Early load notifications are delivered at world readiness. `character_conditions_changed` runs after native trait or bionic changes. `avatar_death` receives PlatformAvatarDeathPayload after rescue hooks, before messages are disabled. It runs once before the death camera, with no live actor handle. `game:befor_installs_cbm` receives CcbPlatformBeforInstallsCbmEvent before installation costs or surgery. Returning false cancels the attempt; true, nil, or no return allows native checks to continue. The first false stops dispatch. Errors and invalid return types are logged and ignored. Other event returns are ignored. The permission is not rechecked during an ongoing operation. `game:character_gender_changed` receives CcbPlatformCharacterGenderChangedEvent synchronously after a net gender change. Handler returns cannot cancel the change or stop other observers. Construction, loading, character creation, and initial multiplayer snapshots do not notify. Later local replica changes notify locally; this subscription does not itself transmit network events.

- **Parameters**
    - `event_name` (<code>string</code>) — `world_ready`, `hooks_frozen`, `before_save`, `after_save`, `shutdown`, `character_ready`, `character_conditions_changed`, `avatar_death`, `game:befor_installs_cbm`, `game:character_gender_changed`, or `game:<event>`.
    - `handler_id` (<code>string|fun(payload?: any): any</code>) — Value for handler id.
- **Returns**
    - Nothing (side-effect only)
- **Example** (Subscribe to world_ready)

  ```lua
  local ccb = require("ccb")
  -- Run the registered "welcome" handler once the game world finishes loading
  ccb.runtime.on("world_ready", "welcome")
  ```

### `ccb.services.native_events` {#ccbplatformnativeeventsapi}

<!-- ccb-lua-class:CcbPlatformNativeEventsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7658</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7658)

Data structure for ccb platform native events api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbPlatformNativeEventsApi.emit -->
#### `ccb.services.native_events.emit(type_name, requested_args)` {#ccbplatformnativeeventsapi-emit}

Strings pass through byte-for-byte; other values use native diag_value serialization: finite numbers, booleans (1/0), absolute map-square TripointCoord, and dense arrays bounded to 512 nodes, 8 nested levels and 8192 bytes per nested string. The entry count must match the registered event's native field count.

- **Parameters**
    - `type_name` (<code>string</code>) — Registered native event type name, 1..128 bytes.
    - `requested_args` (<code>any[]</code>, optional) — Dense 1-based values; at most 64 entries. Use services.types.null for an explicit empty value.
- **Returns**
    - <code>boolean</code> — True after dispatch, false when the native event arity does not match.

### `CcbHooksNative` {#ccbhooksnative}

<!-- ccb-lua-class:CcbHooksNative -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22073)

Data structure for ccb hooks native.

**Functions & Methods (22):**

<!-- ccb-lua-function:CcbHooksNative.call_by_id -->
#### `CcbHooksNative.call_by_id(id, p, caller_chain)` {#ccbhooksnative-call_by_id}

Perform the call by id operation on `CcbHooksNative`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `p` (<code>table&lt;string, any&gt;</code>) — Value for p.
    - `caller_chain` (<code>string[]</code>, optional) — Value for caller chain.
- **Returns**
    - <code>...</code>

<!-- ccb-lua-function:CcbHooksNative.call_slot -->
#### `CcbHooksNative.call_slot(slot_id, p, caller_chain)` {#ccbhooksnative-call_slot}

Perform the call slot operation on `CcbHooksNative`.

- **Parameters**
    - `slot_id` (<code>integer</code>) — Value for slot id.
    - `p` (<code>table&lt;string, any&gt;</code>) — Value for p.
    - `caller_chain` (<code>string[]</code>, optional) — Value for caller chain.
- **Returns**
    - <code>...</code>

<!-- ccb-lua-function:CcbHooksNative.emit_by_id -->
#### `CcbHooksNative.emit_by_id(id, p, caller_chain)` {#ccbhooksnative-emit_by_id}

Perform the emit by id operation on `CcbHooksNative`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `p` (<code>table&lt;string, any&gt;</code>) — Value for p.
    - `caller_chain` (<code>string[]</code>, optional) — Value for caller chain.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.emit_slot -->
#### `CcbHooksNative.emit_slot(slot_id, p, caller_chain)` {#ccbhooksnative-emit_slot}

Perform the emit slot operation on `CcbHooksNative`.

- **Parameters**
    - `slot_id` (<code>integer</code>) — Value for slot id.
    - `p` (<code>table&lt;string, any&gt;</code>) — Value for p.
    - `caller_chain` (<code>string[]</code>, optional) — Value for caller chain.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.eval_when_by_id -->
#### `CcbHooksNative.eval_when_by_id(id, p, caller_chain)` {#ccbhooksnative-eval_when_by_id}

Perform the eval when by id operation on `CcbHooksNative`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `p` (<code>table&lt;string, any&gt;</code>) — Value for p.
    - `caller_chain` (<code>string[]</code>, optional) — Value for caller chain.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbHooksNative.eval_when_slot -->
#### `CcbHooksNative.eval_when_slot(slot_id, p, caller_chain)` {#ccbhooksnative-eval_when_slot}

Perform the eval when slot operation on `CcbHooksNative`.

- **Parameters**
    - `slot_id` (<code>integer</code>) — Value for slot id.
    - `p` (<code>table&lt;string, any&gt;</code>) — Value for p.
    - `caller_chain` (<code>string[]</code>, optional) — Value for caller chain.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbHooksNative.is_dev_mode -->
#### `CcbHooksNative.is_dev_mode()` {#ccbhooksnative-is_dev_mode}

Perform the is dev mode operation on `CcbHooksNative`.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbHooksNative.is_frozen -->
#### `CcbHooksNative.is_frozen()` {#ccbhooksnative-is_frozen}

Perform the is frozen operation on `CcbHooksNative`.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbHooksNative.max_depth -->
#### `CcbHooksNative.max_depth()` {#ccbhooksnative-max_depth}

Perform the max depth operation on `CcbHooksNative`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:CcbHooksNative.normalize_prefix -->
#### `CcbHooksNative.normalize_prefix(mod_id)` {#ccbhooksnative-normalize_prefix}

Perform the normalize prefix operation on `CcbHooksNative`.

- **Parameters**
    - `mod_id` (<code>string</code>) — Value for mod id.
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:CcbHooksNative.query_by_id -->
#### `CcbHooksNative.query_by_id(id, p, caller_chain)` {#ccbhooksnative-query_by_id}

Perform the query by id operation on `CcbHooksNative`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `p` (<code>table&lt;string, any&gt;</code>) — Value for p.
    - `caller_chain` (<code>string[]</code>, optional) — Value for caller chain.
- **Returns**
    - <code>...</code>

<!-- ccb-lua-function:CcbHooksNative.query_slot -->
#### `CcbHooksNative.query_slot(slot_id, p, caller_chain)` {#ccbhooksnative-query_slot}

Perform the query slot operation on `CcbHooksNative`.

- **Parameters**
    - `slot_id` (<code>integer</code>) — Value for slot id.
    - `p` (<code>table&lt;string, any&gt;</code>) — Value for p.
    - `caller_chain` (<code>string[]</code>, optional) — Value for caller chain.
- **Returns**
    - <code>...</code>

<!-- ccb-lua-function:CcbHooksNative.register_character_recurring -->
#### `CcbHooksNative.register_character_recurring(opts)` {#ccbhooksnative-register_character_recurring}

Perform the register character recurring operation on `CcbHooksNative`.

- **Parameters**
    - `opts` ([<code>CcbNativeHookCharacterRecurringSpec</code>](#ccbnativehookcharacterrecurringspec)) — Value for opts.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.register_define -->
#### `CcbHooksNative.register_define(spec)` {#ccbhooksnative-register_define}

Perform the register define operation on `CcbHooksNative`.

- **Parameters**
    - `spec` ([<code>CcbNativeHookDefineSpec</code>](#ccbnativehookdefinespec)) — Value for spec.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.register_on -->
#### `CcbHooksNative.register_on(id, fn)` {#ccbhooksnative-register_on}

Perform the register on operation on `CcbHooksNative`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `fn` (<code>fun(p: table&lt;string, any&gt;)</code>) — Value for fn.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.register_override -->
#### `CcbHooksNative.register_override(id, spec)` {#ccbhooksnative-register_override}

Perform the register override operation on `CcbHooksNative`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `spec` ([<code>CcbNativeHookOverrideSpec</code>](#ccbnativehookoverridespec)) — Value for spec.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.register_wrap -->
#### `CcbHooksNative.register_wrap(id, fn)` {#ccbhooksnative-register_wrap}

Perform the register wrap operation on `CcbHooksNative`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
    - `fn` (<code>fun(next_fn: fun(p: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...</code>) — Value for fn.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.schedule_hook_task -->
#### `CcbHooksNative.schedule_hook_task(turns, hook_id, args, opts)` {#ccbhooksnative-schedule_hook_task}

Perform the schedule hook task operation on `CcbHooksNative`.

- **Parameters**
    - `turns` (<code>integer</code>) — Value for turns.
    - `hook_id` (<code>string</code>) — Value for hook id.
    - `args` (<code>table&lt;string, any&gt;</code>, optional) — Value for args.
    - `opts` ([<code>CcbNativeHookScheduleOpts</code>](#ccbnativehookscheduleopts), optional) — Value for opts.
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:CcbHooksNative.set_entry_depth_sink -->
#### `CcbHooksNative.set_entry_depth_sink(sink)` {#ccbhooksnative-set_entry_depth_sink}

Perform the set entry depth sink operation on `CcbHooksNative`.

- **Parameters**
    - `sink` (<code>fun(depth: integer, chain?: string[])</code>) — Value for sink.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.slot_of -->
#### `CcbHooksNative.slot_of(id)` {#ccbhooksnative-slot_of}

Perform the slot of operation on `CcbHooksNative`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>integer|nil</code>

<!-- ccb-lua-function:CcbHooksNative.throw_depth_error -->
#### `CcbHooksNative.throw_depth_error(chain, overflow_hook)` {#ccbhooksnative-throw_depth_error}

Perform the throw depth error operation on `CcbHooksNative`.

- **Parameters**
    - `chain` (<code>string[]|string</code>) — Value for chain.
    - `overflow_hook` (<code>string</code>, optional) — Value for overflow hook.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbHooksNative.with_purity -->
#### `CcbHooksNative.with_purity(fn)` {#ccbhooksnative-with_purity}

Perform the with purity operation on `CcbHooksNative`.

- **Parameters**
    - `fn` (<code>fun(): ...</code>) — Value for fn.
- **Returns**
    - <code>...</code>

### `ComputerAccessContext` {#computeraccesscontext}

<!-- ccb-lua-class:ComputerAccessContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6896</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6896)

Data structure for computer access context.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>access_denied</code> | <code>string</code> | String or ID for access denied. |
| <code>alerts</code> | <code>integer</code> | Integer value for alerts. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character handle; concrete Avatar/NPC subtypes are preserved. |
| <code>mission_id</code> | <code>integer</code> | Integer value for mission id. |
| <code>name</code> | <code>string</code> | String or ID for name. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 3D map coordinate for position. |
| <code>security</code> | <code>integer</code> | Integer value for security. |

**Functions & Methods (4):**

<!-- ccb-lua-function:ComputerAccessContext.get_value -->
#### `ComputerAccessContext:get_value(key)` {#computeraccesscontext-get_value}

Perform the get value operation on `ComputerAccessContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - <code>any</code> — Detached snapshot; nested empty slots use services.types.null; top-level empty or missing values return nil.

<!-- ccb-lua-function:ComputerAccessContext.message -->
#### `ComputerAccessContext:message(text)` {#computeraccesscontext-message}

Perform the message operation on `ComputerAccessContext`.

- **Parameters**
    - `text` (<code>string</code>) — Value for text.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ComputerAccessContext.remove_value -->
#### `ComputerAccessContext:remove_value(key)` {#computeraccesscontext-remove_value}

Perform the remove value operation on `ComputerAccessContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ComputerAccessContext.set_value -->
#### `ComputerAccessContext:set_value(key, value)` {#computeraccesscontext-set_value}

Perform the set value operation on `ComputerAccessContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
    - `value` (<code>any</code>) — Nil deletes the key; services.types.null stores an explicit empty value, including inside arrays.
- **Returns**
    - Nothing (side-effect only)

### `ItemUseContext` {#itemusecontext}

<!-- ccb-lua-class:ItemUseContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6489)

Non-copyable borrowed callback context. Every member becomes stale after the item-use handler returns or fails; saving the userdata does not extend its lease. The native bridge invokes the handler synchronously with the actual using Character when present, and with the exact item instance at its native location. If native code invokes the action without a Character and the native map context is available, the handler still runs with `character` and `player_name` set to nil; no avatar is substituted. Without that map context, the action fails closed before the Lua callback.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>player_name?</code> | <code>string</code> | Name of the actual using Character; nil when native code supplies no Character. |
| <code>item_id</code> | <code>string</code> | String or ID for item id. |
| <code>character?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Runtime-owner- and generation-safe handle for the actual using Character (alpha), or nil when native code supplies no Character; NPCs are preserved. |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Runtime-owner- and generation-safe handle for this exact used item instance (beta), retaining its native location hint. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Reality-bubble map-square (`bub`/`ms`) position of use. |
| <code>item_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Current absolute map-square position of the exact item. |
| <code>damage_level</code> | <code>integer</code> | The used item's native discrete damage level. |
| <code>charges</code> | <code>integer</code> | Integer value for charges. |

**Functions & Methods (4):**

<!-- ccb-lua-function:ItemUseContext.expand_text -->
#### `ItemUseContext:expand_text(text)` {#itemusecontext-expand_text}

Expand native snippet and dialogue tags with the actual using Character, the item and an id context value.

- **Parameters**
    - `text` (<code>string</code>) — Native text to expand.
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:ItemUseContext.message -->
#### `ItemUseContext:message(text, type)` {#itemusecontext-message}

The message uses the actual using Character's add_msg_if_player path; with no native Character, the call is a no-op before severity parsing.

- **Parameters**
    - `text` (<code>string</code>) — Value for text.
    - `type` (<code>CcbPlatformMessageType</code>, optional) — Optional native severity; defaults to neutral.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:ItemUseContext.require_wielded -->
#### `ItemUseContext:require_wielded()` {#itemusecontext-require_wielded}

Check whether the acting Character wields this exact item, showing the native activation message if needed.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:ItemUseContext.transform -->
#### `ItemUseContext:transform(target, active)` {#itemusecontext-transform}

Convert the exact used item with its callback carrier and invalidate its prior item handles.

- **Parameters**
    - `target` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
    - `active` (<code>boolean</code>, optional) — Defaults to false. Temperature-tracked items remain active.
- **Returns**
    - Nothing (side-effect only)

## Option & Snapshot Tables (65)

#### `ActivityPolicyPayload` {#activitypolicypayload}

<!-- ccb-lua-class:ActivityPolicyPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4124)

Data structure for activity policy payload.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activity_type_id</code> | <code>string</code> | String or ID for activity type id. |
| <code>phase</code> | <code>&#x27;do_turn&#x27;&#124;&#x27;completion&#x27;</code> | Configuration field for phase. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-checked character handle. |
| <code>moves_total</code> | <code>integer</code> | Integer value for moves total. |
| <code>moves_left</code> | <code>integer</code> | Integer value for moves left. |
| <code>index</code> | <code>integer</code> | Deprecated native activity state exposed only as a bounded snapshot. |
| <code>position</code> | <code>integer</code> | Deprecated native activity state exposed only as a bounded snapshot. |
| <code>name</code> | <code>string</code> | Deprecated native activity state exposed only as a bounded snapshot. |

#### `ActivityPolicyResult` {#activitypolicyresult}

<!-- ccb-lua-class:ActivityPolicyResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4134)

Data structure for activity policy result.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cancel?</code> | <code>boolean</code> | Cancel the current activity without entering native completion. |
| <code>moves_total?</code> | <code>integer</code> | Replace the non-negative total move budget. |
| <code>moves_left?</code> | <code>integer</code> | Replace the remaining move budget; a positive completion result extends the activity. |
| <code>index?</code> | <code>integer</code> | Replace the bounded legacy activity index. |
| <code>position?</code> | <code>integer</code> | Replace the bounded legacy activity position. |
| <code>name?</code> | <code>string</code> | Replace the bounded legacy activity name. |

#### `AddictionTickPolicyPayload` {#addictiontickpolicypayload}

<!-- ccb-lua-class:AddictionTickPolicyPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3812)

Data structure for addiction tick policy payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>addiction_type_id</code> | <code>string</code> | String or ID for addiction type id. |
| <code>intensity</code> | <code>integer</code> | Integer value for intensity. |
| <code>sated_turns</code> | <code>integer</code> | Integer value for sated turns. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-checked addicted character. |

#### `AmmoImpactPolicyPayload` {#ammoimpactpolicypayload}

<!-- ccb-lua-class:AmmoImpactPolicyPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3745</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3745)

Data structure for ammo impact policy payload.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>ammo_effect_id</code> | <code>string</code> | String or ID for ammo effect id. |
| <code>dealt_damage</code> | <code>integer</code> | Integer value for dealt damage. |
| <code>source</code> | <code>GameHandle&#124;nil</code> | Generation-checked source creature when present. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-checked target creature when present. |
| <code>position</code> | [<code>CcbPlatformBubbleMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformbubblemapsquarepayload) | Detached impact position. |
| <code>absolute_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Impact position as an absolute map-square coordinate. |

#### `BehaviorPolicyPayload` {#behaviorpolicypayload}

<!-- ccb-lua-class:BehaviorPolicyPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2419)

Data structure for behavior policy payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>behavior_id</code> | <code>string</code> | Behavior node currently being evaluated. |
| <code>argument</code> | <code>string</code> | Author-supplied policy argument. |
| <code>subject_kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;&#124;&#x27;none&#x27;</code> | Configuration field for subject kind. |
| <code>subject</code> | <code>GameHandle&#124;nil</code> | Generation-safe handle for the native AI subject. |

#### `CcbEnchantmentCalorieQuery` {#ccbenchantmentcaloriequery}

<!-- ccb-lua-class:CcbEnchantmentCalorieQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7209</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7209)

Data structure for ccb enchantment calorie query.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>day?</code> | <code>integer</code> | Nonnegative days ago; defaults to zero (today). |
| <code>kind?</code> | <code>&quot;total&quot;&#124;&quot;spent&quot;&#124;&quot;gained&quot;&#124;&quot;ingested&quot;</code> | Defaults to total. |

#### `CcbEnchantmentCharacterContext` {#ccbenchantmentcharactercontext}

<!-- ccb-lua-class:CcbEnchantmentCharacterContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7332)

Data structure for ccb enchantment character context.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character_inputs?</code> | [<code>CcbEnchantmentCharacterSnapshot</code>](#ccbenchantmentcharactersnapshot) | Detached inputs requested by the definition. |
| <code>speaker?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Available only after world_ready. |

#### `CcbEnchantmentCharacterCountQuery` {#ccbenchantmentcharactercountquery}

<!-- ccb-lua-class:CcbEnchantmentCharacterCountQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7204)

Data structure for ccb enchantment character count query.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native signed maximum distance from a character speaker in map tiles; defaults to 1000. |
| <code>attitude?</code> | <code>&quot;any&quot;&#124;&quot;allies&quot;&#124;&quot;not_allies&quot;&#124;&quot;hostile&quot;</code> | Defaults to any. The speaker is excluded by character ID. |
| <code>allow_hallucinations?</code> | <code>boolean</code> | Defaults to false. A non-character speaker only applies this filter. |

#### `CcbEnchantmentCharacterInputs` {#ccbenchantmentcharacterinputs}

<!-- ccb-lua-class:CcbEnchantmentCharacterInputs -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7213</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7213)

Data structure for ccb enchantment character inputs.

**Fields (54):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character_strings?</code> | <code>string[]</code> | String variables saved on the speaker, using keys without a scope prefix. |
| <code>mana?</code> | <code>boolean</code> | Request current native mana. |
| <code>active_traits?</code> | <code>string[]</code> | Traits whose powered mutation state is requested; false on non-character speakers. |
| <code>wielded_damage?</code> | <code>string[]</code> | Damage type IDs whose native wielded-item melee damage is requested; zero without a weapon. |
| <code>body_part_armor?</code> | <code>table&lt;string, string[]&gt;</code> | Body part IDs mapped to damage types whose native worn armor resistance is requested. |
| <code>attack_speed?</code> | <code>boolean</code> | Request the native attack cost for the character's currently used weapon. |
| <code>global_variable_defaults?</code> | <code>table&lt;string, number&gt;</code> | Finite fallbacks for absent world variables. Present values, including zero, retain their value. |
| <code>calorie_history?</code> | <code>table&lt;string, CcbEnchantmentCalorieQuery&gt;</code> | Native calorie diary reads keyed by name. Non-avatar speakers return zero. |
| <code>species?</code> | <code>string[]</code> | Native species membership to query on the speaker. |
| <code>wielded_skills?</code> | <code>string[]</code> | Skills tested against the speaker's wielded weapon. |
| <code>wielded_categories?</code> | <code>string[]</code> | Weapon categories tested against the speaker's wielded weapon. |
| <code>wielded_ammunition?</code> | <code>string[]</code> | Ammunition types tested against the speaker's wielded weapon. |
| <code>encumbrance?</code> | <code>string[]</code> | Body part IDs whose native encumbrance is requested. |
| <code>identity?</code> | <code>boolean</code> | Request whether the speaker is an avatar, NPC, character or monster. |
| <code>stat_bonuses?</code> | <code>boolean</code> | Request native strength, dexterity, intelligence and perception bonuses. |
| <code>artifact_resonance?</code> | <code>boolean</code> | Request the speaker's native artifact resonance. |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, string[]&gt;</code> | Body parts mapped to effects whose intensity is requested. |
| <code>nearby_characters?</code> | <code>table&lt;string, CcbEnchantmentCharacterCountQuery&gt;</code> | Counts keyed by name. |
| <code>hit_points?</code> | <code>string[]</code> | Body part IDs, or ALL, ALL_MAJOR and ALL_MINOR for native current-HP totals. |
| <code>max_hit_points?</code> | <code>string[]</code> | Body part IDs whose maximum HP is requested. |
| <code>known_proficiencies?</code> | <code>string[]</code> | Proficiencies whose learned state is requested. |
| <code>calorie_reserves?</code> | <code>boolean</code> | Request a character's stored and healthy calories. Unsupported speakers raise an error on access. |
| <code>base_stats?</code> | <code>boolean</code> | Request native maximum strength, dexterity, intelligence and perception. |
| <code>climate_heat?</code> | <code>boolean</code> | Request native warmth compensation used by thermal speed calculations. |
| <code>category_counts?</code> | <code>string[]</code> | Mutation categories whose currently held traits are counted with native ALL semantics. |
| <code>skills?</code> | <code>string[]</code> | Current native skill levels requested for any enchantment callback. |
| <code>physiology?</code> | <code>boolean</code> | Request hunger, thirst, sleepiness, focus, perceived pain and body size. |
| <code>fine_detail_vision?</code> | <code>boolean</code> | Request the native integer fine-detail vision modifier. |
| <code>stats?</code> | <code>boolean</code> | Request the speaker's current strength, dexterity, intelligence and perception. |
| <code>vitamins?</code> | <code>string[]</code> | Stored vitamin levels on a character, or effective vitamin amounts on a food item. |
| <code>effects?</code> | <code>string[]</code> | Whole-body effect IDs queried on the condition's speaker. |
| <code>traits?</code> | <code>string[]</code> | Trait IDs queried on the condition's speaker. |
| <code>worn_items?</code> | <code>string[]</code> | Worn item type IDs queried on the condition's speaker. |
| <code>worn_flags?</code> | <code>string[]</code> | Flags queried on the condition's worn items. |
| <code>wielded_flags?</code> | <code>string[]</code> | Flags queried on the speaker's wielded item. |
| <code>effect_intensities?</code> | <code>string[]</code> | Whole-body effects whose intensity is requested. |
| <code>character_variables?</code> | <code>string[]</code> | Numeric variables saved on the speaker, using keys without a scope prefix. |
| <code>global_variables?</code> | <code>string[]</code> | Numeric variables saved in the world. |
| <code>character_flags?</code> | <code>string[]</code> | Character flags queried on the speaker. |
| <code>proficiency_percentages?</code> | <code>string[]</code> | Proficiency IDs whose practice percentage is requested. |
| <code>spell_levels?</code> | <code>string[]</code> | Spell IDs whose current effective level is requested. |
| <code>spell_school_levels?</code> | <code>string[]</code> | School IDs whose highest effective spell level is requested. |
| <code>spell_school_level_sums?</code> | <code>string[]</code> | School IDs whose nonnegative effective spell levels are summed. |
| <code>move_mode?</code> | <code>boolean</code> | Request the speaker's movement mode ID. |
| <code>armed?</code> | <code>boolean</code> | Request whether the speaker has a weapon. |
| <code>pain?</code> | <code>boolean</code> | Request raw pain before painkiller reduction. |
| <code>morale?</code> | <code>boolean</code> | Request current morale. |
| <code>max_mana?</code> | <code>boolean</code> | Request current maximum mana. |
| <code>radiation?</code> | <code>boolean</code> | Request current radiation. |
| <code>kill_xp?</code> | <code>boolean</code> | Request current experience from kills. |
| <code>environment?</code> | [<code>CcbEnchantmentEnvironmentInputs</code>](#ccbenchantmentenvironmentinputs) | Configuration field for environment. |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | Body part IDs mapped to the effect IDs to test on each part. |
| <code>spell_school_counts?</code> | <code>string[]</code> | School IDs whose number of known spells is requested. |
| <code>nearby_monsters?</code> | <code>table&lt;string, CcbEnchantmentMonsterCountQuery&gt;</code> | Counts keyed by name. |

#### `CcbEnchantmentCharacterSnapshot` {#ccbenchantmentcharactersnapshot}

<!-- ccb-lua-class:CcbEnchantmentCharacterSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7269</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7269)

Data structure for ccb enchantment character snapshot.

**Fields (53):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character_strings?</code> | <code>table&lt;string, string&gt;</code> | Missing keys read as empty strings. Legacy conversions and type errors surface on access. |
| <code>mana?</code> | <code>integer</code> | Integer value for mana. |
| <code>active_traits?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for active traits. |
| <code>wielded_damage?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for wielded damage. |
| <code>body_part_armor?</code> | <code>table&lt;string, table&lt;string, number&gt;&gt;</code> | Mapping table for body part armor. |
| <code>attack_speed?</code> | <code>integer</code> | Native move points. |
| <code>calorie_history?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for calorie history. |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for species. |
| <code>wielded_skills?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for wielded skills. |
| <code>wielded_categories?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for wielded categories. |
| <code>wielded_ammunition?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for wielded ammunition. |
| <code>encumbrance?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for encumbrance. |
| <code>identity?</code> | <code>{ avatar: boolean, npc: boolean, character: boolean, monster: boolean }</code> | Configuration field for identity. |
| <code>stat_bonuses?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | Configuration field for stat bonuses. |
| <code>artifact_resonance?</code> | <code>integer</code> | Integer value for artifact resonance. |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, table&lt;string, integer&gt;&gt;</code> | Missing effects have intensity -1. |
| <code>nearby_characters?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for nearby characters. |
| <code>hit_points?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for hit points. |
| <code>max_hit_points?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for max hit points. |
| <code>known_proficiencies?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for known proficiencies. |
| <code>calorie_reserves?</code> | <code>{ stored: integer, healthy: integer }</code> | Values in kcal, before percentage conversion. |
| <code>base_stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | Configuration field for base stats. |
| <code>climate_heat?</code> | <code>integer</code> | Integer value for climate heat. |
| <code>category_counts?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for category counts. |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for skills. |
| <code>physiology?</code> | [<code>CcbEnchantmentPhysiologySnapshot</code>](#ccbenchantmentphysiologysnapshot) | Configuration field for physiology. |
| <code>fine_detail_vision?</code> | <code>integer</code> | Integer value for fine detail vision. |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | Configuration field for stats. |
| <code>vitamins?</code> | <code>table&lt;string, integer&gt;</code> | Requested vitamin amounts. Reading an unsupported speaker raises an error. |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for effects. |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for traits. |
| <code>worn_items</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for worn items. |
| <code>worn_flags</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for worn flags. |
| <code>wielded_flags</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for wielded flags. |
| <code>effect_intensities</code> | <code>table&lt;string, integer&gt;</code> | Missing effects have intensity -1. |
| <code>character_variables</code> | <code>table&lt;string, number&gt;</code> | Requested missing keys read as zero. Type errors surface on access. |
| <code>global_variables</code> | <code>table&lt;string, number&gt;</code> | Requested missing keys read as zero. Type errors surface on access. |
| <code>character_flags</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for character flags. |
| <code>proficiency_percentages</code> | <code>table&lt;string, number&gt;</code> | Practice percentages are on the 0–100 scale. |
| <code>spell_levels</code> | <code>table&lt;string, integer&gt;</code> | Unknown spells have level -1. |
| <code>spell_school_levels</code> | <code>table&lt;string, integer&gt;</code> | Level -1 when the speaker lacks the school trait or knows no spells in it. |
| <code>spell_school_level_sums</code> | <code>table&lt;string, integer&gt;</code> | Schools with no known spells have sum 0. |
| <code>move_mode?</code> | <code>string</code> | String or ID for move mode. |
| <code>armed?</code> | <code>boolean</code> | Boolean flag for armed. |
| <code>pain?</code> | <code>integer</code> | Integer value for pain. |
| <code>morale?</code> | <code>integer</code> | Integer value for morale. |
| <code>max_mana?</code> | <code>integer</code> | Integer value for max mana. |
| <code>radiation?</code> | <code>integer</code> | Integer value for radiation. |
| <code>kill_xp?</code> | <code>integer</code> | Integer value for kill xp. |
| <code>environment?</code> | [<code>CcbEnchantmentEnvironmentSnapshot</code>](#ccbenchantmentenvironmentsnapshot) | Configuration field for environment. |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | Mapping table for body part effects. |
| <code>spell_school_counts</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for spell school counts. |
| <code>nearby_monsters?</code> | <code>table&lt;string, integer&gt;</code> | Mapping table for nearby monsters. |

#### `CcbEnchantmentEnvironmentInputs` {#ccbenchantmentenvironmentinputs}

<!-- ccb-lua-class:CcbEnchantmentEnvironmentInputs -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7158</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7158)

Data structure for ccb enchantment environment inputs.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>furniture?</code> | <code>boolean</code> | Request the actor's local furniture ID. |
| <code>faction_camp?</code> | <code>boolean</code> | Test for a native camp at the actor's overmap XY position, including legacy camp terrain. |
| <code>moon_phase?</code> | <code>boolean</code> | Request the native lunar phase. |
| <code>turns_since_midnight?</code> | <code>boolean</code> | Request elapsed native turns since midnight. |
| <code>temperature_fahrenheit?</code> | <code>boolean</code> | Request weather temperature converted through the native Kelvin-to-Fahrenheit path. |
| <code>season?</code> | <code>boolean</code> | Request the current season ID. |
| <code>weather?</code> | <code>boolean</code> | Request the current weather type ID. |
| <code>dimension?</code> | <code>boolean</code> | Request the current world dimension ID. |
| <code>position_z?</code> | <code>boolean</code> | Request the actor's world z level. |
| <code>daylight?</code> | <code>boolean</code> | Request whether the current game time is outside night hours. |
| <code>outside?</code> | <code>boolean</code> | Request whether the actor is outdoors. |
| <code>terrain?</code> | <code>boolean</code> | Request the actor's local terrain ID. |
| <code>terrain_flags?</code> | <code>string[]</code> | Flags to test on the actor's local terrain only. |
| <code>fields?</code> | <code>string[]</code> | Field IDs to test on the actor's tile. |
| <code>divable?</code> | <code>boolean</code> | Request whether the actor's tile has swimmable deep water. |
| <code>overmap_terrain?</code> | <code>boolean</code> | Request the actor's overmap terrain ID without direction or connections. |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, integer&gt;</code> | Overmap terrain IDs without direction or connections, mapped to a nonnegative radius in overmap tiles. |
| <code>temperature_kelvin?</code> | <code>boolean</code> | Request current global weather temperature, in kelvin. |

#### `CcbEnchantmentEnvironmentSnapshot` {#ccbenchantmentenvironmentsnapshot}

<!-- ccb-lua-class:CcbEnchantmentEnvironmentSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7178</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7178)

Data structure for ccb enchantment environment snapshot.

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>furniture?</code> | <code>string</code> | String or ID for furniture. |
| <code>faction_camp?</code> | <code>boolean</code> | Queried lazily at the actor's captured overmap position. |
| <code>moon_phase?</code> | <code>integer</code> | Native lunar phase from 0 (new moon) through 7 (waning crescent). |
| <code>turns_since_midnight?</code> | <code>integer</code> | Integer value for turns since midnight. |
| <code>temperature_fahrenheit?</code> | <code>number</code> | Numeric value for temperature fahrenheit. |
| <code>season?</code> | <code>&quot;spring&quot;&#124;&quot;summer&quot;&#124;&quot;autumn&quot;&#124;&quot;winter&quot;</code> | Configuration field for season. |
| <code>weather?</code> | <code>string</code> | String or ID for weather. |
| <code>dimension?</code> | <code>string</code> | String or ID for dimension. |
| <code>position_z?</code> | <code>integer</code> | Integer value for position z. |
| <code>daylight?</code> | <code>boolean</code> | Boolean flag for daylight. |
| <code>outside?</code> | <code>boolean</code> | Boolean flag for outside. |
| <code>terrain?</code> | <code>string</code> | String or ID for terrain. |
| <code>terrain_flags?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for terrain flags. |
| <code>fields?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for fields. |
| <code>divable?</code> | <code>boolean</code> | Boolean flag for divable. |
| <code>overmap_terrain?</code> | <code>string</code> | Read from the actor's captured overmap position on access. |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, boolean&gt;</code> | Each requested search runs on access, including the actor's tile. |
| <code>temperature_kelvin?</code> | <code>number</code> | Numeric value for temperature kelvin. |

#### `CcbEnchantmentMonsterCountQuery` {#ccbenchantmentmonstercountquery}

<!-- ccb-lua-class:CcbEnchantmentMonsterCountQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7198</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7198)

Data structure for ccb enchantment monster count query.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Maximum distance from the actor in map tiles. Defaults to 1000. |
| <code>attitude?</code> | <code>&quot;hostile&quot;&#124;&quot;friendly&quot;&#124;&quot;both&quot;</code> | Defaults to native non-friendly monsters. |
| <code>species?</code> | <code>string[]</code> | Restrict the count to monsters in any listed species. |
| <code>types?</code> | <code>string[]</code> | Restrict the count to any listed monster type ID; intersects the species selection. |

#### `CcbEnchantmentNumericInputs` {#ccbenchantmentnumericinputs}

<!-- ccb-lua-class:CcbEnchantmentNumericInputs -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6916) · **Inherits:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

Data structure for ccb enchantment numeric inputs.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | Detached current stats of the native speaker, when present. |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | Detached effective skill levels requested via load_skills, truncated as in native dialogue. |
| <code>spell_levels?</code> | <code>table&lt;string, integer&gt;</code> | Detached effective levels requested via load_spell_levels, with -1 for an unknown spell. |

#### `CcbEnchantmentPhysiologySnapshot` {#ccbenchantmentphysiologysnapshot}

<!-- ccb-lua-class:CcbEnchantmentPhysiologySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7324)

Data structure for ccb enchantment physiology snapshot.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hunger</code> | <code>integer</code> | Integer value for hunger. |
| <code>thirst</code> | <code>integer</code> | Integer value for thirst. |
| <code>sleepiness</code> | <code>integer</code> | Integer value for sleepiness. |
| <code>focus</code> | <code>integer</code> | Integer value for focus. |
| <code>perceived_pain</code> | <code>integer</code> | Pain after painkiller reduction. |
| <code>body_size</code> | <code>integer</code> | Native creature size value. |

#### `CcbEnchantmentValueModifierOptions` {#ccbenchantmentvaluemodifieroptions}

<!-- ccb-lua-class:CcbEnchantmentValueModifierOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6921)

Data structure for ccb enchantment value modifier options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>add?</code> | <code>number</code> | Numeric value for add. |
| <code>multiply?</code> | <code>number</code> | Numeric value for multiply. |
| <code>add_handler?</code> | <code>string</code> | Named callback returning a finite additive modifier. |
| <code>multiply_handler?</code> | <code>string</code> | Named callback returning a finite multiplicative modifier. |
| <code>load_skills?</code> | <code>string[]</code> | Enables numeric evaluation during save reconstruction. Use an empty array for stats only. Before world_ready the callback uses detached stats and skills and world services are unavailable. |
| <code>load_spell_levels?</code> | <code>string[]</code> | Enables numeric evaluation during save reconstruction with detached stats and the requested spell levels. |

#### `CcbEnchantmentVisionContext` {#ccbenchantmentvisioncontext}

<!-- ccb-lua-class:CcbEnchantmentVisionContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7389</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7389) · **Inherits:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

Data structure for ccb enchantment vision context.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target_inputs?</code> | [<code>CcbEnchantmentVisionTargetSnapshot</code>](#ccbenchantmentvisiontargetsnapshot) | Requested facts for the detection and description handlers. |
| <code>interlocutor?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Available only after world_ready. |

#### `CcbEnchantmentVisionDescription` {#ccbenchantmentvisiondescription}

<!-- ccb-lua-class:CcbEnchantmentVisionDescription -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7345</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7345)

Data structure for ccb enchantment vision description.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>text</code> | <code>string&#124;LocalizedText</code> | Translatable text for text. |
| <code>target_inputs?</code> | [<code>CcbEnchantmentVisionTargetInputs</code>](#ccbenchantmentvisiontargetinputs) | Optional inputs specific to this description. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `CcbEnchantmentVisionOptions` {#ccbenchantmentvisionoptions}

<!-- ccb-lua-class:CcbEnchantmentVisionOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7393</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7393)

Data structure for ccb enchantment vision options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>distance?</code> | <code>number</code> | Detection range in map tiles. |
| <code>distance_handler?</code> | <code>string</code> | Registered handler whose numeric result sets the range. |
| <code>condition_handler?</code> | <code>string</code> | Registered handler deciding whether the vision detects the target. |
| <code>target_inputs?</code> | [<code>CcbEnchantmentVisionTargetInputs</code>](#ccbenchantmentvisiontargetinputs) | Inputs for the condition and description handlers. |
| <code>descriptions?</code> | <code>CcbEnchantmentVisionDescription[]</code> | Array list for descriptions. |
| <code>[string]</code> | <code>any</code> | Additional extension key/value entries. |

#### `CcbEnchantmentVisionTargetInputs` {#ccbenchantmentvisiontargetinputs}

<!-- ccb-lua-class:CcbEnchantmentVisionTargetInputs -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7357)

Data structure for ccb enchantment vision target inputs.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | Test whether the target's tile has swimmable deep water, using native map semantics. |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | Body part IDs mapped to effect IDs to test on the target. |
| <code>species?</code> | <code>string[]</code> | Array list for species. |
| <code>flags?</code> | <code>string[]</code> | Target creature or character flags to test. |
| <code>traits?</code> | <code>string[]</code> | Array list for traits. |
| <code>effects?</code> | <code>string[]</code> | Whole-body effects to test. |
| <code>line_of_sight?</code> | <code>boolean</code> | Request map line of sight from the observer, independent of light. |
| <code>warm?</code> | <code>boolean</code> | Request whether the target radiates heat. |
| <code>size?</code> | <code>boolean</code> | Request native size from 1 (tiny) to 5 (huge). |
| <code>npc?</code> | <code>boolean</code> | Request whether the target is an NPC. |
| <code>character?</code> | <code>boolean</code> | Request whether the target is a character. |
| <code>hostile?</code> | <code>boolean</code> | Request whether the target considers the player an enemy. |
| <code>anger?</code> | <code>boolean</code> | Request target anger. |
| <code>spell_count?</code> | <code>boolean</code> | Request the target's count of known spells. |

#### `CcbEnchantmentVisionTargetSnapshot` {#ccbenchantmentvisiontargetsnapshot}

<!-- ccb-lua-class:CcbEnchantmentVisionTargetSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7373</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7373)

Data structure for ccb enchantment vision target snapshot.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | Boolean flag for divable. |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | Mapping table for body part effects. |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for species. |
| <code>flags?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for flags. |
| <code>traits?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for traits. |
| <code>effects?</code> | <code>table&lt;string, boolean&gt;</code> | Mapping table for effects. |
| <code>line_of_sight?</code> | <code>boolean</code> | Boolean flag for line of sight. |
| <code>warm?</code> | <code>boolean</code> | Boolean flag for warm. |
| <code>size?</code> | <code>integer</code> | Integer value for size. |
| <code>npc?</code> | <code>boolean</code> | Boolean flag for npc. |
| <code>character?</code> | <code>boolean</code> | Boolean flag for character. |
| <code>hostile?</code> | <code>boolean</code> | Boolean flag for hostile. |
| <code>anger?</code> | <code>integer</code> | Integer value for anger. |
| <code>spell_count?</code> | <code>integer</code> | Integer value for spell count. |

#### `CcbMartialArtPhaseContext` {#ccbmartialartphasecontext}

<!-- ccb-lua-class:CcbMartialArtPhaseContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4504</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4504)

Data structure for ccb martial art phase context.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>martial_art_id</code> | <code>string</code> | Stable style ID. |
| <code>phase</code> | <code>CcbMartialArtPhase</code> | Configuration field for phase. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Character performing the action. |

#### `CcbMonsterDefinitionDeathPayload` {#ccbmonsterdefinitiondeathpayload}

<!-- ccb-lua-class:CcbMonsterDefinitionDeathPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21095</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21095)

Data structure for ccb monster definition death payload.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | Native id of the dying monster. |
| <code>monster</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Identity of the dying monster. Live-creature services still reject it. |
| <code>killer?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Native killer identity, when supplied. |
| <code>position</code> | [<code>CcbPlatformAbsoluteMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformabsolutemapsquarepayload) | Position of the dying monster. |
| <code>killer_position?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Killer's absolute map-square position, when supplied. |
| <code>get_number</code> | <code>fun(key: string): number?</code> | Read a number from the dying monster's native variables during this callback. A missing value returns nil. |

#### `CcbMonsterUpgradedHookPayload` {#ccbmonsterupgradedhookpayload}

<!-- ccb-lua-class:CcbMonsterUpgradedHookPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12788</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12788)

Data structure for ccb monster upgraded hook payload.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_monster_upgraded&#x27;</code> | Configuration field for hook. |
| <code>cancellable</code> | <code>boolean</code> | Always false for this observe-only hook. |
| <code>monster</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Live upgraded monster handle; in-place native upgrade preserves `services.variables`. |
| <code>from_type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster&gt; before this upgrade step. |
| <code>to_type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;monster&gt; after this upgrade step. |
| <code>position</code> | <code>{coordinate_space:&#x27;abs_ms&#x27;,x:integer,y:integer,z:integer}</code> | Copied absolute map-square coordinates; use services.coords.tripoint_abs_ms to construct a coordinate value for world services. |
| <code>reason</code> | <code>&#x27;age_grow&#x27;&#124;&#x27;half_life&#x27;</code> | Native upgrade trigger category. |

#### `CcbMountedChargeDamagePayload` {#ccbmountedchargedamagepayload}

<!-- ccb-lua-class:CcbMountedChargeDamagePayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4316</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4316)

Data structure for ccb mounted charge damage payload.

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | Stable native technique id. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact rider handle; no borrowed native pointers. |
| <code>weapon_id</code> | <code>string</code> | Wielded weapon type id. |
| <code>completed_steps</code> | <code>integer</code> | Completed charge movement steps before contact. |
| <code>mount_speed</code> | <code>number</code> | Current mount speed including animal walk/trot modifiers, not terrain or movement-cost penalties. |
| <code>running</code> | <code>boolean</code> | Whether the rider selected the running movement mode. |
| <code>damage_type</code> | <code>string</code> | Weapon charge damage type; only this component is scaled. |
| <code>multiplier_per_step</code> | <code>number</code> | Weapon charge bonus per reference-speed step. The core policy caps run-up at five steps and scales its bonus by mount_speed / 300. |
| <code>max_multiplier</code> | <code>number</code> | Weapon charge damage multiplier ceiling. |

#### `CcbNativeEventCreature` {#ccbnativeeventcreature}

<!-- ccb-lua-class:CcbNativeEventCreature -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12649</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12649)

Data structure for ccb native event creature.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | Configuration field for kind. |
| <code>dead</code> | <code>boolean</code> | Native death state captured for this event. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Absolute map-square position, including for a dead participant. |
| <code>species</code> | <code>string[]</code> | Species IDs for a monster participant. |

#### `CcbNativeHookCharacterRecurringSpec` {#ccbnativehookcharacterrecurringspec}

<!-- ccb-lua-class:CcbNativeHookCharacterRecurringSpec -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22041)

Data structure for ccb native hook character recurring spec.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hook_id</code> | <code>string</code> | String or ID for hook id. |
| <code>interval</code> | <code>integer&#124;fun(p: table&lt;string, any&gt;): integer</code> | Configuration field for interval. |
| <code>deact_key?</code> | <code>string</code> | String or ID for deact key. |
| <code>legacy_due_key?</code> | <code>string</code> | String or ID for legacy due key. |
| <code>avatar_only?</code> | <code>boolean</code> | Boolean flag for avatar only. |

#### `CcbNativeHookDefineSpec` {#ccbnativehookdefinespec}

<!-- ccb-lua-class:CcbNativeHookDefineSpec -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22030</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22030)

Data structure for ccb native hook define spec.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Canonical hook ID (`<prefix>:<domain>.<action>`). |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | Configuration field for kind. |
| <code>params</code> | <code>table&lt;string, any&gt;</code> | Parameter schema table (required; `{}` when parameterless). |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | Callback function for when. |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | Callback function for run. |

#### `CcbNativeHookFrozenEntry` {#ccbnativehookfrozenentry}

<!-- ccb-lua-class:CcbNativeHookFrozenEntry -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22054)

Data structure for ccb native hook frozen entry.

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>slot_id</code> | <code>integer</code> | Integer value for slot id. |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | Configuration field for kind. |
| <code>params</code> | <code>table&lt;string, any&gt;</code> | Mapping table for params. |
| <code>owner_mod_id</code> | <code>string</code> | String or ID for owner mod id. |
| <code>when_owner_mod_id</code> | <code>string</code> | String or ID for when owner mod id. |
| <code>run_owner_mod_id</code> | <code>string</code> | String or ID for run owner mod id. |
| <code>single_state</code> | <code>boolean</code> | Boolean flag for single state. |
| <code>when_fn?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | Callback function for when fn. |
| <code>run_fn?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | Callback function for run fn. |
| <code>wrappers?</code> | <code>(fun(next_fn: fun(p: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...)[]</code> | Array list for wrappers. |
| <code>listeners?</code> | <code>(fun(p: table&lt;string, any&gt;))[]</code> | Array list for listeners. |
| <code>has_conflicts</code> | <code>boolean</code> | Boolean flag for has conflicts. |

#### `CcbNativeHookFrozenSnapshot` {#ccbnativehookfrozensnapshot}

<!-- ccb-lua-class:CcbNativeHookFrozenSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22069)

Data structure for ccb native hook frozen snapshot.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>caller_mod_id</code> | <code>string</code> | String or ID for caller mod id. |
| <code>hooks</code> | <code>table&lt;string, CcbNativeHookFrozenEntry&gt;</code> | Mapping table for hooks. |

#### `CcbNativeHookOptions` {#ccbnativehookoptions}

<!-- ccb-lua-class:CcbNativeHookOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12785</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12785)

Data structure for ccb native hook options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>priority?</code> | <code>integer</code> | Native signed-int execution priority; defaults to zero. Higher priorities run first across Mods. Equal priorities retain Mod-load and subscription order. |

#### `CcbNativeHookOverrideSpec` {#ccbnativehookoverridespec}

<!-- ccb-lua-class:CcbNativeHookOverrideSpec -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22037</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22037)

Data structure for ccb native hook override spec.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | Callback function for when. |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | Callback function for run. |

#### `CcbNativeHookScheduleOpts` {#ccbnativehookscheduleopts}

<!-- ccb-lua-class:CcbNativeHookScheduleOpts -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:22048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L22048)

Data structure for ccb native hook schedule opts.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scope?</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | Configuration field for scope. |
| <code>actor?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Temporary handle (`GameHandle`) for actor. |
| <code>participants?</code> | <code>table&lt;string, GameHandle&gt;</code> | Mapping table for participants. |
| <code>interval_turns?</code> | <code>integer</code> | Integer value for interval turns. |

#### `CcbNpcDeathContext` {#ccbnpcdeathcontext}

<!-- ccb-lua-class:CcbNpcDeathContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:9478</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L9478)

Data structure for ccb npc death context.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>npc_template_id</code> | <code>string</code> | String or ID for npc template id. |
| <code>npc</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Temporary handle (`GameHandle`) for npc. |
| <code>killer?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Temporary handle (`GameHandle`) for killer. |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | Configuration field for position. |
| <code>prevent_death</code> | <code>fun()</code> | Restore vital HP through the native NPC death-prevention path. |
| <code>cast_spell</code> | <code>fun(spell:GameId)</code> | Cast a level-zero fake spell at the dying NPC's position. Pass a GameId&lt;spell&gt;. |

#### `CcbNpcShopConditionContext` {#ccbnpcshopconditioncontext}

<!-- ccb-lua-class:CcbNpcShopConditionContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:9525</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L9525)

Data structure for ccb npc shop condition context.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>avatar</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | The world's avatar. |
| <code>customer</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | The actual trade counterparty. Restocking uses the avatar. |
| <code>shopkeeper</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | The NPC whose policy is being evaluated. |
| <code>item?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Candidate item for a price rule. |
| <code>owner_id</code> | <code>string</code> | NPC class or faction ID. |
| <code>policy_kind</code> | <code>&quot;npc_class_shop_group&quot;&#124;&quot;npc_class_price_rule&quot;&#124;&quot;faction_price_rule&quot;&#124;&quot;shopkeeper_blacklist&quot;&#124;&quot;shopkeeper_whitelist&quot;&#124;&quot;shopkeeper_consumption_rate&quot;</code> | Configuration field for policy kind. |
| <code>selector_kind</code> | <code>&quot;item&quot;&#124;&quot;group&quot;&#124;&quot;category&quot;&#124;&quot;all&quot;</code> | Configuration field for selector kind. |
| <code>selector_id</code> | <code>string</code> | String or ID for selector id. |

#### `CcbPlatformAvatarFatalHook` {#ccbplatformavatarfatalhook}

<!-- ccb-lua-class:CcbPlatformAvatarFatalHook -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12684</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12684)

Data structure for ccb platform avatar fatal hook.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_avatar_fatal&#x27;</code> | Configuration field for hook. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Avatar at the synchronous fatal-damage boundary. |
| <code>killer?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Creature credited with the fatal damage, when still available. |
| <code>cancellable</code> | <code>true</code> | Returning false prevents death by restoring each vital body part to at least one HP. |
| <code>results</code> | <code>table</code> | A surviving Avatar's fatal-damage killer credit is cleared after the hook dispatch. Aggregate results from earlier handlers; `allowed` is false after a veto. |

#### `CcbPlatformNativeEvent` {#ccbplatformnativeevent}

<!-- ccb-lua-class:CcbPlatformNativeEvent -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12606</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12606)

Data structure for ccb platform native event.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Native event type without the `game:` prefix. |
| <code>turn</code> | <code>integer</code> | Absolute event turn. |
| <code>data</code> | <code>table&lt;string, boolean&#124;integer&#124;string&gt;</code> | Mapping table for data. |
| <code>data_types</code> | <code>table&lt;string, string&gt;</code> | Mapping table for data types. |
| <code>actors</code> | <code>table&lt;string, CcbDialogueParticipant&#124;CcbDetachedDialogueParticipant&gt;</code> | Live handles keyed by semantic native event fields. Character-id fields use names such as `character`, `attacker`, `killer`, or `victim`. `item` exists only for character_wields_item, character_wears_item, character_takeoff_item, and character_armor_destroyed when the native event actually carries an item_location talker. Only semantic event-field names and detached snapshots are exposed; no positional/avatar fallback or compatibility aliases are added. |
| <code>participants</code> | <code>{ speaker?: CcbNativeEventCreature, interlocutor?: CcbNativeEventCreature }</code> | Configuration field for participants. |

#### `CcbPlatformNpcFatalHook` {#ccbplatformnpcfatalhook}

<!-- ccb-lua-class:CcbPlatformNpcFatalHook -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12692</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12692)

Data structure for ccb platform npc fatal hook.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_npc_fatal&#x27;</code> | Configuration field for hook. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | NPC at the synchronous fatal-damage boundary. |
| <code>killer?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Creature credited with the fatal damage, when available. |
| <code>cancellable</code> | <code>true</code> | Returning false prevents death by restoring each vital body part to at least one HP. |
| <code>results</code> | <code>table</code> | Aggregate results from earlier handlers; `allowed` is false after a veto. |

#### `CcbTechniqueApplicationContext` {#ccbtechniqueapplicationcontext}

<!-- ccb-lua-class:CcbTechniqueApplicationContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21271</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21271)

Data structure for ccb technique application context.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | String or ID for technique id. |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Attacking Character. |
| <code>target</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Target Creature. |
| <code>repeat_index</code> | <code>integer</code> | One-based repetition currently being applied. |
| <code>repeat_count</code> | <code>integer</code> | Total repetitions. |
| <code>total_damage?</code> | <code>number</code> | Adjusted damage before applying it to the target. |
| <code>weapon_id?</code> | <code>string</code> | Current weapon type if present. |

#### `CcbTechniqueCombatContext` {#ccbtechniquecombatcontext}

<!-- ccb-lua-class:CcbTechniqueCombatContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:21262</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21262)

Data structure for ccb technique combat context.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Attacking Character. |
| <code>target</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Target Creature. |
| <code>attacker_size</code> | <code>integer</code> | Native creature size ordinal. |
| <code>target_size</code> | <code>integer</code> | Native creature size ordinal. |
| <code>attacker_strength</code> | <code>integer</code> | Current attacker's strength. |
| <code>target_grab_strength</code> | <code>integer</code> | Monster grab strength, or zero for a Character. |
| <code>target_bodytype</code> | <code>string</code> | Native target creature bodytype ID. |

#### `CcbTechniqueConditionPayload` {#ccbtechniqueconditionpayload}

<!-- ccb-lua-class:CcbTechniqueConditionPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4366)

Data structure for ccb technique condition payload.

**Fields (22):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | Stable native technique id. |
| <code>phase</code> | <code>&#x27;menu&#x27;&#124;&#x27;start&#x27;&#124;&#x27;continue&#x27;&#124;&#x27;target&#x27;</code> | Native activation phase. Target eligibility is checked during manual selection/execution and automatic candidate evaluation. |
| <code>target?</code> | [<code>CcbTechniqueTargetSnapshot</code>](#ccbtechniquetargetsnapshot) | Present only when a creature target is being checked. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character being evaluated. |
| <code>weapon_id</code> | <code>string</code> | Wielded item id, or an empty string when unarmed. |
| <code>moves</code> | <code>integer</code> | Current native move points. |
| <code>stamina</code> | <code>integer</code> | Current native stamina. |
| <code>mounted</code> | <code>boolean</code> | Whether the Character is mounted. |
| <code>mount_kind</code> | <code>&#x27;none&#x27;&#124;&#x27;animal&#x27;&#124;&#x27;mech&#x27;</code> | Native mount category. |
| <code>activity_active</code> | <code>boolean</code> | Whether a native activity is active. |
| <code>activity_id</code> | <code>string</code> | Current native activity id, or an empty string when inactive. |
| <code>grabbed</code> | <code>boolean</code> | Whether the avatar is grabbing terrain, furniture, or a vehicle. |
| <code>auto_moving</code> | <code>boolean</code> | Whether automatic movement is active. |
| <code>hauling</code> | <code>boolean</code> | Whether hauling is active. |
| <code>in_vehicle</code> | <code>boolean</code> | Native cached passenger state. |
| <code>controlling_vehicle</code> | <code>boolean</code> | Whether native vehicle control is active. |
| <code>crouching</code> | <code>boolean</code> | Whether the current movement mode is crouching. |
| <code>prone</code> | <code>boolean</code> | Whether the current movement mode is prone. |
| <code>in_shell</code> | <code>boolean</code> | Whether an active shell mutation encloses the Character. |
| <code>phase_movement</code> | <code>boolean</code> | Whether phase movement is active. |
| <code>can_attack</code> | <code>boolean</code> | False when a native CANNOT_ATTACK flag is present. |
| <code>can_move</code> | <code>boolean</code> | False when a native CANNOT_MOVE flag is present. |

#### `CcbTechniqueCooldownPayload` {#ccbtechniquecooldownpayload}

<!-- ccb-lua-class:CcbTechniqueCooldownPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20018)

Data structure for ccb technique cooldown payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | The handler returns exactly one finite number in 0..86400 game seconds, rounded up. Missing, erroring, or invalid handlers use the base cooldown. Duration handlers should be side-effect-free. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Typed character handle. |
| <code>weapon_id</code> | <code>string</code> | Empty when unarmed. |
| <code>base_cooldown_seconds</code> | <code>number</code> | Numeric value for base cooldown seconds. |

#### `CcbTechniqueGrapplePayload` {#ccbtechniquegrapplepayload}

<!-- ccb-lua-class:CcbTechniqueGrapplePayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4350)

Data structure for ccb technique grapple payload.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | Stable technique id. |
| <code>strength</code> | <code>integer</code> | Current attacker strength. |
| <code>unarmed_skill</code> | <code>number</code> | Current attacker Unarmed Combat level. |
| <code>size_difference</code> | <code>integer</code> | Target size category minus attacker size category. |
| <code>target_weight_kg</code> | <code>number</code> | Current target weight in kilograms. |
| <code>power</code> | <code>integer</code> | Configured grappling leverage percentage. |
| <code>base_stamina</code> | <code>integer</code> | Configured base stamina requirement. |

#### `CcbTechniqueGrapplePlan` {#ccbtechniquegrappleplan}

<!-- ccb-lua-class:CcbTechniqueGrapplePlan -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4359)

Data structure for ccb technique grapple plan.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | False rejects the action; other fields are required only when true. |
| <code>stamina_cost?</code> | <code>integer</code> | Nonnegative total stamina cost, at most INT_MAX. |
| <code>move_cost?</code> | <code>integer</code> | Positive move cost, at most INT_MAX. |
| <code>duration_turns?</code> | <code>integer</code> | Positive hold or knockdown duration, at most INT_MAX. Dragging does not refresh the hold. |
| <code>damage?</code> | <code>number</code> | Finite nonnegative bash damage before native armor, at most FLT_MAX; only applied by throws. |

#### `CcbTechniquePositionPayload` {#ccbtechniquepositionpayload}

<!-- ccb-lua-class:CcbTechniquePositionPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4327)

Data structure for ccb technique position payload.

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | Stable technique id. |
| <code>phase</code> | <code>&#x27;target&#x27;&#124;&#x27;execute&#x27;</code> | Selection preview or final execution; callbacks should be pure and must tolerate repeated previews. |
| <code>strength</code> | <code>integer</code> | Current attacker strength. |
| <code>melee_skill</code> | <code>number</code> | Current Melee level. |
| <code>unarmed_skill</code> | <code>number</code> | Current Unarmed Combat level. |
| <code>armed</code> | <code>boolean</code> | Whether a weapon is wielded. |
| <code>weapon_bash</code> | <code>number</code> | Wielded weapon bash damage, or zero. |
| <code>terrain</code> | <code>string</code> | Selected terrain id. |
| <code>furniture</code> | <code>string</code> | Selected furniture id. |
| <code>window</code> | <code>boolean</code> | Native window flag. |
| <code>door</code> | <code>boolean</code> | Native door flag. |
| <code>bashable</code> | <code>boolean</code> | Whether terrain or furniture is bashable. |
| <code>passable</code> | <code>boolean</code> | Whether the selected terrain/furniture tile is passable. |
| <code>bash_strength</code> | <code>integer</code> | Native bash strength threshold. |
| <code>bash_resistance</code> | <code>integer</code> | Native bash resistance. |

#### `CcbTechniquePositionPlan` {#ccbtechniquepositionplan}

<!-- ccb-lua-class:CcbTechniquePositionPlan -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4344)

Data structure for ccb technique position plan.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | False rejects without native costs; remaining fields are required only when true. |
| <code>stamina_cost?</code> | <code>integer</code> | Total stamina cost in [0, 1000000]. |
| <code>move_cost?</code> | <code>integer</code> | Total move cost in [1, 1000000]. |
| <code>bash_power?</code> | <code>integer</code> | Normal terrain-bash power in [0, 1000000]; zero performs an empty-space action without damage or combat experience. Never forces terrain destruction. |

#### `CcbTechniqueTargetSnapshot` {#ccbtechniquetargetsnapshot}

<!-- ccb-lua-class:CcbTechniqueTargetSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4389</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4389)

Data structure for ccb technique target snapshot.

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>creature</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact selected creature, not a borrowed native pointer. |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | Native creature category. |
| <code>hostile</code> | <code>boolean</code> | Whether the target is hostile to the acting Character. This does not restrict manual targeting. |
| <code>alive</code> | <code>boolean</code> | Whether the selected creature is alive. |
| <code>downed</code> | <code>boolean</code> | Whether the selected creature is downed or on the ground. |
| <code>flying</code> | <code>boolean</code> | Whether the monster is currently flying. |
| <code>bodytype</code> | <code>string</code> | Monster body type, or human for Characters. |
| <code>armed</code> | <code>boolean</code> | Whether the creature currently has a weapon. |
| <code>adjacent</code> | <code>boolean</code> | Native adjacency on the same z-level. |
| <code>weight_kg</code> | <code>number</code> | Current target weight in kilograms. |
| <code>size_difference</code> | <code>integer</code> | Target size category minus actor size category. |
| <code>gripped</code> | <code>boolean</code> | Whether any martial grappling grip is present. |
| <code>own_grip</code> | <code>boolean</code> | Whether the acting Character owns the grip. |

#### `CcbTileExamineContext` {#ccbtileexaminecontext}

<!-- ccb-lua-class:CcbTileExamineContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:8928</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8928)

Data structure for ccb tile examine context.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target_kind</code> | <code>&quot;terrain&quot;&#124;&quot;furniture&quot;</code> | Configuration field for target kind. |
| <code>target_id</code> | <code>string</code> | String or ID for target id. |
| <code>terrain_id</code> | <code>string</code> | String or ID for terrain id. |
| <code>furniture_id</code> | <code>string</code> | String or ID for furniture id. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Temporary handle (`GameHandle`) for character. |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | Absolute map-square position being examined. |

#### `CcbTrapTriggerContext` {#ccbtraptriggercontext}

<!-- ccb-lua-class:CcbTrapTriggerContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4547)

Data structure for ccb trap trigger context.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>trap_id</code> | <code>string</code> | Native triggered trap id. |
| <code>position</code> | <code>{coordinate_space:&#x27;abs_ms&#x27;,x:integer,y:integer,z:integer}</code> | Copied absolute map-square coordinates; use services.coords.tripoint_abs_ms to construct a coordinate value for world services. |
| <code>creature?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact triggering creature; absent for item/environment triggers. |
| <code>trigger_kind</code> | <code>&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;environment&#x27;</code> | Configuration field for trigger kind. |

#### `CharacterModifierPayload` {#charactermodifierpayload}

<!-- ccb-lua-class:CharacterModifierPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3831</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3831)

Data structure for character modifier payload.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>modifier_id</code> | <code>string</code> | String or ID for modifier id. |
| <code>skill_id</code> | <code>string</code> | Empty when the consumer did not provide a skill. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-checked character being evaluated. |

#### `EmissionProfilePayload` {#emissionprofilepayload}

<!-- ccb-lua-class:EmissionProfilePayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3337)

Data structure for emission profile payload.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>emission_id</code> | <code>string</code> | String or ID for emission id. |
| <code>position</code> | [<code>CcbPlatformBubbleMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformbubblemapsquarepayload) | Detached bubble map-square position of this emission. |
| <code>fallback</code> | [<code>EmissionProfile</code>](class-index.md#emissionprofile) | Immutable static fallback authored on the definition. |

#### `EndScreenConditionPayload` {#endscreenconditionpayload}

<!-- ccb-lua-class:EndScreenConditionPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4087</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4087)

Data structure for end screen condition payload.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>end_screen_id</code> | <code>string</code> | String or ID for end screen id. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-checked character handle. |
| <code>alive</code> | <code>boolean</code> | Whether the character is alive at end-screen evaluation. |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | Set of trait/mutation ids currently present on the character. |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | Set of active effect type ids currently present on the character. |
| <code>items</code> | <code>table&lt;string, boolean&gt;</code> | Set of carried item type ids with positive count/charges. |

#### `MissionPhasePayload` {#missionphasepayload}

<!-- ccb-lua-class:MissionPhasePayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6964</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6964)

Data structure for mission phase payload.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission</code> | [<code>MissionToken</code>](services-npcs.md#missiontoken) | Exact live mission instance. |
| <code>mission_type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | GameId&lt;mission_type&gt;. |
| <code>phase</code> | <code>&#x27;start&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | Configuration field for phase. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character supplied by the native mission phase. |
| <code>giver?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | NPC that issued this mission, when present at this phase. |

#### `MonsterAttackPolicyPayload` {#monsterattackpolicypayload}

<!-- ccb-lua-class:MonsterAttackPolicyPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2460)

Data structure for monster attack policy payload.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>attack_id</code> | <code>string</code> | Native attack id being invoked. |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-safe attacking monster handle. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe current target when one exists. |
| <code>attacker_size</code> | <code>integer</code> | Native size category. |
| <code>target_size?</code> | <code>integer</code> | Native size category when a target is present. |

#### `MonsterAttackResultPayload` {#monsterattackresultpayload}

<!-- ccb-lua-class:MonsterAttackResultPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:2467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2467)

Data structure for monster attack result payload.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | Native monster type id. |
| <code>attack_id</code> | <code>string</code> | Native attack id. |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-safe attacking monster. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe target. |
| <code>total_damage</code> | <code>integer</code> | Native damage after armor and blocks. |

#### `MutationActivationPayload` {#mutationactivationpayload}

<!-- ccb-lua-class:MutationActivationPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7431</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7431)

Data structure for mutation activation payload.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Exact Character performing the mutation action. |
| <code>mutation</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Native mutation ID. |

#### `PlatformAvatarDeathPayload` {#platformavatardeathpayload}

<!-- ccb-lua-class:PlatformAvatarDeathPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12759</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12759)

Data structure for platform avatar death payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character_id</code> | <code>integer</code> | Copied native avatar ID. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Copied absolute map-square position at final death. |
| <code>dimension</code> | <code>string</code> | Copied dimension ID at final death. |
| <code>whole_body_effects</code> | <code>table&lt;string, integer&gt;</code> | Whole-body effect IDs and their copied intensities at final death. |

#### `PlatformCharacterRecurringPayload` {#platformcharacterrecurringpayload}

<!-- ccb-lua-class:PlatformCharacterRecurringPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12742</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12742)

Data structure for platform character recurring payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-safe Character handle. |
| <code>first_schedule</code> | <code>boolean</code> | True while initializing this Character's first due turn. |
| <code>due_turn?</code> | <code>integer</code> | Absolute due turn when an effect is running. |
| <code>overdue_turns</code> | <code>integer</code> | Non-negative lateness at invocation. |

#### `PlatformDamageTypePayload` {#platformdamagetypepayload}

<!-- ccb-lua-class:PlatformDamageTypePayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:6291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L6291)

Data structure for platform damage type payload.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>damage_type_id</code> | <code>string</code> | String or ID for damage type id. |
| <code>phase</code> | <code>&#x27;on_hit&#x27;&#124;&#x27;on_damage&#x27;</code> | Configuration field for phase. |
| <code>source</code> | <code>GameHandle&#124;nil</code> | Generation-safe source creature handle. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe target creature handle. |
| <code>body_part</code> | <code>string</code> | Empty for `on_hit`. |
| <code>total_damage</code> | <code>number</code> | Premitigation damage for `on_damage`. |
| <code>damage_taken</code> | <code>number</code> | Applied damage for `on_damage`. |

#### `PlatformNativeEventParticipant` {#platformnativeeventparticipant}

<!-- ccb-lua-class:PlatformNativeEventParticipant -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12748</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12748)

Data structure for platform native event participant.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | Configuration field for kind. |
| <code>dead</code> | <code>boolean</code> | Native death state at event dispatch, even when the live handle is already unusable. |
| <code>species</code> | <code>string[]</code> | Complete native monster species; empty for other Creature kinds. |

#### `PlatformNativeEventPayload` {#platformnativeeventpayload}

<!-- ccb-lua-class:PlatformNativeEventPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12753)

Data structure for platform native event payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>data</code> | <code>table&lt;string,any&gt;</code> | Copied native event fields. |
| <code>data_types</code> | <code>table&lt;string,string&gt;</code> | Native type tags for data fields. |
| <code>actors</code> | <code>table&lt;string,any&gt;</code> | Live generation-bound handles and typed talkers; dead handles remain unusable. |
| <code>participants</code> | <code>table&lt;string,PlatformNativeEventParticipant&gt;</code> | Copied explicit Creature talkers under speaker/interlocutor; no inferred avatar participant. |

#### `ShopkeeperWhitelistPayload` {#shopkeeperwhitelistpayload}

<!-- ccb-lua-class:ShopkeeperWhitelistPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4956</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4956)

Data structure for shopkeeper whitelist payload.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | <code>table</code> | Detached item fields: id, category_id, comestible, food, medication, base_enjoyment, fresh, going_bad, and rotten. |
| <code>shopkeeper</code> | <code>table</code> | Detached NPC fields: name, class_id, and faction_id. |

#### `SnippetExaminePayload` {#snippetexaminepayload}

<!-- ccb-lua-class:SnippetExaminePayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:4181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L4181)

Data structure for snippet examine payload.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>snippet_id</code> | <code>string</code> | String or ID for snippet id. |
| <code>category_id</code> | <code>string</code> | String or ID for category id. |
| <code>item_type_id</code> | <code>string</code> | Stable type id of the item whose description exposed the snippet. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Generation-checked character handle. |

#### `WeatherConditionPayload` {#weatherconditionpayload}

<!-- ccb-lua-class:WeatherConditionPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3976</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3976)

Data structure for weather condition payload.

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>daylight</code> | <code>boolean</code> | Current game daylight, including dawn and dusk; matches native is_day. |
| <code>dimension</code> | <code>string</code> | Current dimension id. |
| <code>climate_match?</code> | <code>boolean</code> | Native station precipitation selection for this type; present only during climate-controlled selection. |
| <code>weather_type_id</code> | <code>string</code> | String or ID for weather type id. |
| <code>temperature_kelvin</code> | <code>number</code> | Numeric value for temperature kelvin. |
| <code>temperature_celsius</code> | <code>number</code> | Native conversion of the sampled temperature, retaining native float rounding. |
| <code>humidity</code> | <code>number</code> | Numeric value for humidity. |
| <code>pressure</code> | <code>number</code> | Numeric value for pressure. |
| <code>windpower</code> | <code>number</code> | Numeric value for windpower. |
| <code>wind_description</code> | <code>string</code> | String or ID for wind description. |
| <code>wind_direction</code> | <code>integer</code> | Integer value for wind direction. |
| <code>turn</code> | <code>integer</code> | Integer value for turn. |
| <code>location</code> | [<code>CcbPlatformAbsoluteMapSquarePayload</code>](entrypoint-and-core.md#ccbplatformabsolutemapsquarepayload) | Detached absolute map-square sample location. |

#### `WeatherDebugActionPayload` {#weatherdebugactionpayload}

<!-- ccb-lua-class:WeatherDebugActionPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:3995</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L3995)

Data structure for weather debug action payload.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weather_type_id</code> | <code>string</code> | String or ID for weather type id. |
| <code>phase</code> | <code>&#x27;enter&#x27;&#124;&#x27;leave&#x27;</code> | Configuration field for phase. |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Character using the debug menu. |
