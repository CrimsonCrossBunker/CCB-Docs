---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.state-tasks-presentation
title: State, Tasks & UI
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
translation_source_fingerprint: f69de6c3bf5e5ea3f569ea2a115147f7c6b893cc0c6a4ee66ba1747df168c129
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/state-tasks-presentation/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/state-tasks-presentation/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/state-tasks-presentation/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/state-tasks-presentation/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.state-tasks-presentation%29%3A+&body=Document+ID%3A+api.lua.v1.reference.state-tasks-presentation%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# State, Tasks & UI

Three essentials for interactive Mods: saving data (`ccb.state`), turn timers (`ccb.tasks`), and menus, prompts, or a mini canvas (`ccb.presentation`).

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Menus, Canvas UI & Sound](../../../../mods/ui-canvas-and-media.md) · [Hooks, Save State & Co-op](../../../../mods/native-hooks-and-events.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=17 volume_functions=32 -->

## Saved Data, Timers & UI at a Glance

| Entrypoint | Type | Functions |
| --- | --- | --- |
| <code>ccb.state.world / character</code> | [<code>CcbPlatformStateScope</code>](#ccbplatformstatescope) | 3 |
| <code>ccb.tasks</code> | [<code>CcbPlatformTasks</code>](#ccbplatformtasks) | 11 |
| <code>ccb.presentation</code> | [<code>CcbPlatformPresentation</code>](#ccbplatformpresentation) | 9 |
| <code>PlatformCanvasContext</code> | [<code>PlatformCanvasContext</code>](#platformcanvascontext) | 9 |

## Modules & Functions

### `CcbPlatformStateScope` {#ccbplatformstatescope}

<!-- ccb-lua-class:CcbPlatformStateScope -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13131</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13131)

Data structure for ccb platform state scope.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbPlatformStateScope.get -->
#### `CcbPlatformStateScope.get(key, fallback)` {#ccbplatformstatescope-get}

Perform the get operation on `CcbPlatformStateScope`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
    - `fallback` (<code>boolean|integer|number|string|NullValue|TripointCoord|any[]</code>, optional) — Value for fallback.
- **Returns**
    - <code>boolean|integer|number|string|NullValue|TripointCoord|any[]|nil</code>
- **Example** (Read a saved key with a fallback)

  ```lua
  local ccb = require("ccb")
  -- Read a character-scoped saved key, falling back to 0 when absent
  local count = ccb.state.character.get("my_mod.crafts", 0)
  ```

<!-- ccb-lua-function:CcbPlatformStateScope.keys -->
#### `CcbPlatformStateScope.keys(after_key, requested_limit)` {#ccbplatformstatescope-keys}

Read-only discovery for this Mod's selected scope after world_ready. Each call observes current state; restart pagination if keys change between calls.

- **Parameters**
    - `after_key` (<code>string</code>, optional) — Exclusive bytewise cursor, not required to identify an existing key.
    - `requested_limit` (<code>integer</code>, optional) — 1..200; defaults to 20.
- **Returns**
    - [<code>CcbPlatformStateKeyPage</code>](#ccbplatformstatekeypage)
- **Example** (List saved keys page by page)

  ```lua
  local ccb = require("ccb")
  -- Fetch the first page of up to 50 character-scoped state keys
  local page = ccb.state.character.keys(nil, 50)
  for _, key in ipairs(page.items) do
      ccb.services.message(key)
  end
  ```

<!-- ccb-lua-function:CcbPlatformStateScope.set -->
#### `CcbPlatformStateScope.set(key, value)` {#ccbplatformstatescope-set}

Perform the set operation on `CcbPlatformStateScope`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
    - `value` (<code>boolean|integer|number|string|NullValue|TripointCoord|any[]|nil</code>) — Value for value.
- **Returns**
    - Nothing (side-effect only)
- **Example** (Write a persistent counter)

  ```lua
  local ccb = require("ccb")
  -- Persist world-scoped data (never store live GameHandles or functions)
  ccb.state.world.set("my_mod.counter", 1)
  ccb.state.world.set("my_mod.obsolete", nil) -- Passing nil deletes the key
  ```

### `ccb.tasks` {#ccbplatformtasks}

<!-- ccb-lua-class:CcbPlatformTasks -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13215</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13215)

Data structure for ccb platform tasks.

**Functions & Methods (11):**

<!-- ccb-lua-function:CcbPlatformTasks.after -->
#### `ccb.tasks.after(turns, handler_id, payload, payload_version, scope, actor, participants)` {#ccbplatformtasks-after}

Perform the after operation on `CcbPlatformTasks`.

- **Parameters**
    - `turns` (<code>integer</code>) — Non-negative delay in game turns.
    - `handler_id` (<code>string</code>) — Value for handler id.
    - `payload` (<code>table&lt;string, boolean|integer|number|string|NullValue|TripointCoord|any[]&gt;</code>, optional) — Persistent scalar or dense-array payload; live GameHandle values are rejected and never stored.
    - `payload_version` (<code>integer</code>, optional) — Value for payload version.
    - `scope` (<code>&#x27;character&#x27;|&#x27;world&#x27;</code>, optional) — Value for scope.
    - `actor` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Exact live Character, Item, Monster, or Vehicle handle; only the stable actor identity is persisted and the live handle is callback-transient.
    - `participants` (<code>table&lt;string, GameHandle&gt;</code>, optional) — Optional required participant handles keyed by unique role names; at most 4 participants. Role names must match ASCII `[A-Za-z_][A-Za-z0-9_]{0,31}`.
- **Returns**
    - <code>integer</code> — task_id
- **Example** (Run a callback 10 turns later)

  ```lua
  local ccb = require("ccb")
  -- Schedule a save-persistent character timer firing 10 turns from now
  local avatar = ccb.services.handles.avatar()
  if avatar:is_valid() then
      local task_id = ccb.tasks.after(10, "my_timer_done", { step = 1 }, 1, "character", avatar)
  end
  ```

<!-- ccb-lua-function:CcbPlatformTasks.after_avatar_turn -->
#### `ccb.tasks.after_avatar_turn(turns, handler_id)` {#ccbplatformtasks-after_avatar_turn}

Append a saved callback to the shared avatar-turn queue, after local character tasks. Each call adds an independent entry; an already-due callback runs on the next queue pass. The callback receives the current avatar as character and the original absolute due_turn.

- **Parameters**
    - `turns` (<code>integer</code>) — Signed delay in turns, within the game calendar.
    - `handler_id` (<code>string</code>) — Registered named handler.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformTasks.after_character_turn -->
#### `ccb.tasks.after_character_turn(character, turns, handler_id, data)` {#ccbplatformtasks-after_character_turn}

Schedule a saved callback on the Character's own turn. The callback receives the exact Character and its original absolute due turn. A callback queued during a turn pass for the current or a past turn runs on the next pass, including nested queue dispatch.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `turns` (<code>integer</code>) — Signed delay in turns whose absolute due turn fits the game calendar. Past due turns are retained without clamping.
    - `handler_id` (<code>string</code>) — Registered handler with payload fields `character` and `due_turn`.
    - `data` (<code>table&lt;string,boolean|number|string|NullValue|TripointCoord|any[]&gt;</code>, optional) — Copied saved callback data, returned as payload.data. Each value uses the saved-value bridge's 512-node, eight-level array and 8192-byte string bounds. Boolean and integer types, explicit NullValue slots and absolute map-square coordinates are preserved; live handles and functions are rejected.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformTasks.cancel -->
#### `ccb.tasks.cancel(task_id)` {#ccbplatformtasks-cancel}

Cancels a pending task, including one due this turn whose callback has not started.

- **Parameters**
    - `task_id` (<code>integer</code>) — Value for task id.
- **Returns**
    - <code>boolean</code> — cancelled
- **Example** (Cancel a scheduled task)

  ```lua
  local ccb = require("ccb")
  -- Cancel a pending or recurring task using its returned task_id
  local removed = ccb.tasks.cancel(task_id)
  ```

<!-- ccb-lua-function:CcbPlatformTasks.ensure_avatar_turn -->
#### `ccb.tasks.ensure_avatar_turn(turns, handler_id)` {#ccbplatformtasks-ensure_avatar_turn}

Keep one saved callback per Mod and handler on the avatar turn, after their local tasks. An existing callback keeps its deadline. An already-due callback runs on the next global queue pass.

- **Parameters**
    - `turns` (<code>integer</code>) — Signed delay in turns, within the game calendar.
    - `handler_id` (<code>string</code>) — Registered handler receiving the current avatar as character and the absolute due_turn.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformTasks.every -->
#### `ccb.tasks.every(interval_turns, handler_id, payload, payload_version, scope, actor, participants)` {#ccbplatformtasks-every}

Perform the every operation on `CcbPlatformTasks`.

- **Parameters**
    - `interval_turns` (<code>integer</code>) — Value for interval turns.
    - `handler_id` (<code>string</code>) — Value for handler id.
    - `payload` (<code>table&lt;string, boolean|integer|number|string|NullValue|TripointCoord|any[]&gt;</code>, optional) — Persistent scalar or dense-array payload; live GameHandle values are rejected and never stored.
    - `payload_version` (<code>integer</code>, optional) — Value for payload version.
    - `scope` (<code>&#x27;character&#x27;|&#x27;world&#x27;</code>, optional) — Value for scope.
    - `actor` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle), optional) — Exact live Character, Item, Monster, or Vehicle handle; only the stable actor identity is persisted and the live handle is callback-transient.
    - `participants` (<code>table&lt;string, GameHandle&gt;</code>, optional) — Optional required participant handles keyed by unique role names; at most 4 participants. Role names must match ASCII `[A-Za-z_][A-Za-z0-9_]{0,31}`.
- **Returns**
    - <code>integer</code> — task_id
- **Example** (Repeat a callback every 30 turns)

  ```lua
  local ccb = require("ccb")
  -- Schedule a world-scoped recurring task every 30 turns
  local task_id = ccb.tasks.every(30, "my_periodic_tick", {}, 1, "world")
  ```

<!-- ccb-lua-function:CcbPlatformTasks.get -->
#### `ccb.tasks.get(id)` {#ccbplatformtasks-get}

Perform the get operation on `CcbPlatformTasks`.

- **Parameters**
    - `id` (<code>integer</code>) — Value for id.
- **Returns**
    - <code>CcbPlatformTaskSnapshot|nil</code>

<!-- ccb-lua-function:CcbPlatformTasks.has_avatar_turn -->
#### `ccb.tasks.has_avatar_turn(handler_id)` {#ccbplatformtasks-has_avatar_turn}

Check whether this Mod already has the named callback on the avatar turn queue.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformTasks.has_character_turn -->
#### `ccb.tasks.has_character_turn(character, handler_id)` {#ccbplatformtasks-has_character_turn}

Inspect this Mod's saved queue on the exact Character, including tasks restored from a save. Does not search other characters or the shared avatar queue; it does not enqueue or consume a task.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `handler_id` (<code>string</code>) — Named handler whose queued entries are queried.
- **Returns**
    - <code>boolean</code> — queued

<!-- ccb-lua-function:CcbPlatformTasks.list -->
#### `ccb.tasks.list(handler_id, scope, requested_limit)` {#ccbplatformtasks-list}

Perform the list operation on `CcbPlatformTasks`.

- **Parameters**
    - `handler_id` (<code>string</code>, optional) — Value for handler id.
    - `scope` (<code>string</code>, optional) — Value for scope.
    - `requested_limit` (<code>integer</code>, optional) — Value for requested limit.
- **Returns**
    - [<code>CcbPlatformTaskPage</code>](#ccbplatformtaskpage)

<!-- ccb-lua-function:CcbPlatformTasks.next -->
#### `ccb.tasks.next(handler_id, scope)` {#ccbplatformtasks-next}

Perform the next operation on `CcbPlatformTasks`.

- **Parameters**
    - `handler_id` (<code>string</code>) — Value for handler id.
    - `scope` (<code>string</code>, optional) — Value for scope.
- **Returns**
    - <code>CcbPlatformTaskSnapshot|nil</code>

### `ccb.presentation` {#ccbplatformpresentation}

<!-- ccb-lua-class:CcbPlatformPresentation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13368</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13368)

Data structure for ccb platform presentation.

**Functions & Methods (9):**

<!-- ccb-lua-function:CcbPlatformPresentation.canvas -->
#### `ccb.presentation.canvas(options, draw)` {#ccbplatformpresentation-canvas}

Runtime callbacks in a ready world only. Uses native ImGui/tileset rendering, fits logical pixels to the display, and does not advance game turns. Nested canvases are rejected. Callback errors close the window, invalidate the frame and propagate; music is restored on every exit.

- **Parameters**
    - `options` ([<code>PlatformCanvasOptions</code>](#platformcanvasoptions)) — Value for options.
    - `draw` (<code>fun(context: PlatformCanvasContext)</code>) — Frame-local drawing and interaction callback; do not retain the context.
- **Returns**
    - <code>boolean</code> — available False without a graphical renderer; the callback is never invoked in that case.
- **Example** (Open a tiny canvas with a close button)

  ```lua
  local ccb = require("ccb")
  -- Open a 260x140 custom canvas rendering a background, label, and close button
  ccb.presentation.canvas({ title = "Demo", width = 260, height = 140 }, function(ctx)
      if ctx:key_pressed("escape") then ctx:close() return end
      ctx:rect(0, 0, 260, 140, 20, 24, 32, 255)
      ctx:text(16, 16, "Hello, Canvas!", 255, 255, 255, 255)
      if ctx:button("close", "Close", 16, 56, 80, 28, false) then ctx:close() end
  end)
  ```

<!-- ccb-lua-function:CcbPlatformPresentation.choose -->
#### `ccb.presentation.choose(prompt, entries)` {#ccbplatformpresentation-choose}

Perform the choose operation on `CcbPlatformPresentation`.

- **Parameters**
    - `prompt` (<code>string</code>) — Value for prompt.
    - `entries` (<code>PlatformChoice[]</code>) — Dense one-based array, including an empty menu; holes and non-integer keys are rejected. Limited only by native signed-int menu indexing, not a fixed script entry quota.
- **Returns**
    - <code>string|nil</code> — selected_id
- **Example** (Show a two-option choice menu)

  ```lua
  local ccb = require("ccb")
  -- Show a replay-safe choice menu; returns the chosen id (or nil if cancelled)
  local choice = ccb.presentation.choose("What next?", {
      { id = "yes", label = "Continue" },
      { id = "no", label = "Cancel" },
  })
  if choice == "yes" then ccb.services.message("Continuing!") end
  ```

<!-- ccb-lua-function:CcbPlatformPresentation.confirm -->
#### `ccb.presentation.confirm(question)` {#ccbplatformpresentation-confirm}

Perform the confirm operation on `CcbPlatformPresentation`.

- **Parameters**
    - `question` (<code>string</code>) — Value for question.
- **Returns**
    - <code>boolean</code> — confirmed
- **Example** (Ask a yes/no confirmation question)

  ```lua
  local ccb = require("ccb")
  -- Ask for confirmation; returns true only when the player confirms
  if ccb.presentation.confirm("Are you sure?") then
      ccb.services.message("Confirmed!")
  end
  ```

<!-- ccb-lua-function:CcbPlatformPresentation.input_text -->
#### `ccb.presentation.input_text(prompt, options)` {#ccbplatformpresentation-input_text}

Perform the input text operation on `CcbPlatformPresentation`.

- **Parameters**
    - `prompt` (<code>string</code>) — Value for prompt.
    - `options` ([<code>PlatformTextInputOptions</code>](#platformtextinputoptions), optional) — Value for options.
- **Returns**
    - <code>string|nil</code> — text
- **Example** (Prompt the player for text)

  ```lua
  local ccb = require("ccb")
  -- Prompt for up to 24 characters; returns nil if the player cancels
  local name = ccb.presentation.input_text("Enter a name", { max_length = 24 })
  if name then ccb.services.message("Renamed to: " .. name) end
  ```

<!-- ccb-lua-function:CcbPlatformPresentation.notice -->
#### `ccb.presentation.notice(message)` {#ccbplatformpresentation-notice}

Perform the notice operation on `CcbPlatformPresentation`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformPresentation.notice_any_key -->
#### `ccb.presentation.notice_any_key(message)` {#ccbplatformpresentation-notice_any_key}

Perform the notice any key operation on `CcbPlatformPresentation`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformPresentation.notice_large -->
#### `ccb.presentation.notice_large(message)` {#ccbplatformpresentation-notice_large}

Perform the notice large operation on `CcbPlatformPresentation`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformPresentation.notice_top -->
#### `ccb.presentation.notice_top(message)` {#ccbplatformpresentation-notice_top}

Perform the notice top operation on `CcbPlatformPresentation`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformPresentation.play_sound -->
#### `ccb.presentation.play_sound(file, volume)` {#ccbplatformpresentation-play_sound}

Play an existing Mod-relative audio asset from a runtime callback. Canonical paths must stay inside the owning Mod. No-op without sound support.

- **Parameters**
    - `file` (<code>string</code>) — Relative audio path, at most 1024 bytes.
    - `volume` (<code>integer</code>, optional) — Native volume 0..128, default 100.
- **Returns**
    - Nothing (side-effect only)

### `PlatformCanvasContext` {#platformcanvascontext}

<!-- ccb-lua-class:PlatformCanvasContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13299</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13299)

Data structure for platform canvas context.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>width</code> | <code>integer</code> | Logical pixel width (not the scaled window width); read-only. |
| <code>height</code> | <code>integer</code> | Logical pixel height; read-only. |
| <code>elapsed_ms</code> | <code>integer</code> | Monotonic real milliseconds since opening; read-only. |
| <code>delta_ms</code> | <code>integer</code> | Real milliseconds since the previous frame, capped at 250; read-only. |

**Functions & Methods (9):**

<!-- ccb-lua-function:PlatformCanvasContext.button -->
#### `PlatformCanvasContext:button(id, label, x, y, width, height, request_focus)` {#platformcanvascontext-button}

Perform the button operation on `PlatformCanvasContext`.

- **Parameters**
    - `id` (<code>string</code>) — Stable nonempty button id up to 96 bytes; unique within the frame.
    - `label` (<code>string</code>) — Label up to 512 bytes.
    - `x` (<code>number</code>) — Value for x.
    - `y` (<code>number</code>) — Value for y.
    - `width` (<code>number</code>) — Positive width.
    - `height` (<code>number</code>) — Positive height.
    - `request_focus` (<code>boolean</code>, optional) — Request keyboard focus; default false.
- **Returns**
    - <code>boolean</code> — clicked

<!-- ccb-lua-function:PlatformCanvasContext.close -->
#### `PlatformCanvasContext:close()` {#platformcanvascontext-close}

Perform the close operation on `PlatformCanvasContext`.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformCanvasContext.is_open -->
#### `PlatformCanvasContext:is_open()` {#platformcanvascontext-is_open}

Every method and property rejects use after its frame callback returns.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code> — open

<!-- ccb-lua-function:PlatformCanvasContext.key_down -->
#### `PlatformCanvasContext:key_down(key)` {#platformcanvascontext-key_down}

Check whether a normalized key name is currently held down while the canvas is focused. Supported names (case-insensitive): w/a/s/d, up/down/left/right, space, enter, escape, tab, shift, ctrl, e, r, q, f, 1..9. Unknown names safely return false.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - <code>boolean</code> — down

<!-- ccb-lua-function:PlatformCanvasContext.key_pressed -->
#### `PlatformCanvasContext:key_pressed(key)` {#platformcanvascontext-key_pressed}

Check whether a normalized key name transitioned to pressed on this frame (edge-triggered). Supported names match key_down. Unknown names safely return false.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - <code>boolean</code> — pressed

<!-- ccb-lua-function:PlatformCanvasContext.mouse -->
#### `PlatformCanvasContext:mouse()` {#platformcanvascontext-mouse}

Return a detached snapshot table of mouse state mapped to canvas logical pixel coordinates.

- **Parameters**
    - None
- **Returns**
    - [<code>PlatformCanvasMouseState</code>](class-index.md#platformcanvasmousestate) — mouse

<!-- ccb-lua-function:PlatformCanvasContext.rect -->
#### `PlatformCanvasContext:rect(x, y, width, height, r, g, b, a)` {#platformcanvascontext-rect}

Primitives share a 4096-operation limit per frame and are clipped to the canvas. Coordinates are finite, within +/-8192; sizes within 0..8192. Colors use finite 0..1 RGBA.

- **Parameters**
    - `x` (<code>number</code>) — Value for x.
    - `y` (<code>number</code>) — Value for y.
    - `width` (<code>number</code>) — Value for width.
    - `height` (<code>number</code>) — Value for height.
    - `r` (<code>number</code>) — Value for r.
    - `g` (<code>number</code>) — Value for g.
    - `b` (<code>number</code>) — Value for b.
    - `a` (<code>number</code>) — Value for a.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformCanvasContext.sprite -->
#### `PlatformCanvasContext:sprite(id, x, y, width, height)` {#platformcanvascontext-sprite}

Perform the sprite operation on `PlatformCanvasContext`.

- **Parameters**
    - `id` (<code>string</code>) — Registered tileset tile id, at most 256 bytes.
    - `x` (<code>number</code>) — Value for x.
    - `y` (<code>number</code>) — Value for y.
    - `width` (<code>number</code>) — Value for width.
    - `height` (<code>number</code>) — Value for height.
- **Returns**
    - <code>boolean</code> — drawn False when the tile or texture is unavailable.

<!-- ccb-lua-function:PlatformCanvasContext.text -->
#### `PlatformCanvasContext:text(x, y, value, r, g, b, a)` {#platformcanvascontext-text}

Perform the text operation on `PlatformCanvasContext`.

- **Parameters**
    - `x` (<code>number</code>) — Value for x.
    - `y` (<code>number</code>) — Value for y.
    - `value` (<code>string</code>) — Text up to 4096 bytes; no NUL.
    - `r` (<code>number</code>) — Value for r.
    - `g` (<code>number</code>) — Value for g.
    - `b` (<code>number</code>) — Value for b.
    - `a` (<code>number</code>) — Value for a.
- **Returns**
    - Nothing (side-effect only)

## Option & Snapshot Tables (13)

#### `CcbPlatformState` {#ccbplatformstate}

<!-- ccb-lua-class:CcbPlatformState -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13150)

Data structure for ccb platform state.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | [<code>CcbPlatformStateScope</code>](#ccbplatformstatescope) | Configuration field for character. |
| <code>world</code> | [<code>CcbPlatformStateScope</code>](#ccbplatformstatescope) | Configuration field for world. |

#### `CcbPlatformStateKeyPage` {#ccbplatformstatekeypage}

<!-- ccb-lua-class:CcbPlatformStateKeyPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13122</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13122)

Data structure for ccb platform state key page.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | Copied keys in bytewise lexicographic order; values are not included. |
| <code>total</code> | <code>integer</code> | Number of keys in this Mod and scope at snapshot time. |
| <code>matched</code> | <code>integer</code> | Keys strictly after the cursor, including this page. |
| <code>returned</code> | <code>integer</code> | Number of keys in items. |
| <code>limit</code> | <code>integer</code> | Requested page limit. |
| <code>truncated</code> | <code>boolean</code> | More keys matched than fit in this page. |
| <code>next_after?</code> | <code>string</code> | Exclusive cursor for the next page; nil on the last page. |

#### `PlatformTaskPayload` {#platformtaskpayload}

<!-- ccb-lua-class:PlatformTaskPayload -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13154)

Data structure for platform task payload.

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | Integer value for id. |
| <code>due_turn</code> | <code>integer</code> | Integer value for due turn. |
| <code>overdue_turns</code> | <code>integer</code> | Integer value for overdue turns. |
| <code>recurring</code> | <code>boolean</code> | Boolean flag for recurring. |
| <code>interval_turns</code> | <code>integer</code> | Integer value for interval turns. |
| <code>next_due_turn?</code> | <code>integer</code> | Integer value for next due turn. |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | Configuration field for owner. |
| <code>owner_mod_id</code> | <code>string</code> | Exact owning Platform Mod id. |
| <code>actor?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | Transient callback-only exact live Character, Item, Monster, or Vehicle handle; never persisted in the payload. |
| <code>actor_kind?</code> | <code>&#x27;character&#x27;&#124;&#x27;item&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;vehicle&#x27;</code> | Transient callback-only actor kind; nil when there is no actor. |
| <code>actor_character_id?</code> | <code>integer</code> | Transient callback-only stable Character id; nil for an Item, Monster, Vehicle, or absent actor. |
| <code>actor_item_uid?</code> | <code>integer</code> | Transient callback-only stable Item uid; nil for a Character, Monster, Vehicle, or absent actor. |
| <code>actor_monster_uid?</code> | <code>integer</code> | Transient callback-only stable Monster uid; nil for a Character, Item, Vehicle, or absent actor. |
| <code>actor_vehicle_uid?</code> | <code>integer</code> | Transient callback-only stable Vehicle uid; nil for a Character, Item, Monster, or absent actor. |
| <code>participants</code> | <code>table&lt;string, GameHandle&gt;</code> | Transient callback-only exact live required participant handles keyed by role; never persisted in the payload. |
| <code>payload_version</code> | <code>integer</code> | Integer value for payload version. |
| <code>payload</code> | <code>table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> | Persistent scalar or dense-array payload; live GameHandle values are rejected and never stored. |

#### `PlatformTaskMigration` {#platformtaskmigration}

<!-- ccb-lua-class:PlatformTaskMigration -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13105)

Data structure for platform task migration.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | Integer value for task id. |
| <code>handler_id</code> | <code>string</code> | String or ID for handler id. |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | Configuration field for owner. |
| <code>from_version</code> | <code>integer</code> | Integer value for from version. |
| <code>to_version</code> | <code>integer</code> | Integer value for to version. |

#### `CcbPlatformTaskSnapshot` {#ccbplatformtasksnapshot}

<!-- ccb-lua-class:CcbPlatformTaskSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13182)

Detached task data: later cancellation or scheduling does not change this snapshot.

**Fields (22):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | Integer value for id. |
| <code>handler</code> | <code>string</code> | String or ID for handler. |
| <code>due_turn</code> | <code>integer</code> | Integer value for due turn. |
| <code>remaining_turns</code> | <code>integer</code> | Integer value for remaining turns. |
| <code>overdue_turns</code> | <code>integer</code> | Integer value for overdue turns. |
| <code>recurring</code> | <code>boolean</code> | Boolean flag for recurring. |
| <code>interval_turns</code> | <code>integer</code> | Integer value for interval turns. |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | Configuration field for owner. |
| <code>owner_mod_id</code> | <code>string</code> | Exact owning Platform Mod id. |
| <code>actor_kind?</code> | <code>&#x27;character&#x27;&#124;&#x27;item&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;vehicle&#x27;</code> | Actor identity kind; nil when there is no actor. |
| <code>actor_character_id?</code> | <code>integer</code> | Stable Character id; nil unless actor_kind is 'character'. |
| <code>actor_item_uid?</code> | <code>integer</code> | Stable Item uid; nil unless actor_kind is 'item'. |
| <code>actor_item_pending</code> | <code>boolean</code> | True when an Item actor is absent from the bounded loaded lookup; the task retries after 3600 turns without invoking its handler or scheduling its next recurring cycle. |
| <code>actor_monster_uid?</code> | <code>integer</code> | Stable Monster uid; nil unless actor_kind is 'monster'. |
| <code>actor_monster_pending</code> | <code>boolean</code> | True when a Monster actor is absent from the loaded creature lookup; the task retries after 3600 turns without invoking its handler or scheduling its next recurring cycle. |
| <code>actor_vehicle_uid?</code> | <code>integer</code> | Stable Vehicle uid; nil unless actor_kind is 'vehicle'. |
| <code>actor_vehicle_pending</code> | <code>boolean</code> | True when a Vehicle actor is absent from the loaded map lookup; the task retries after 3600 turns without invoking its handler or scheduling its next recurring cycle. |
| <code>participants</code> | <code>table&lt;string, CcbPlatformTaskParticipantDescriptor&gt;</code> | Required participant descriptors keyed by validated role name; if any participant is pending, the whole task retries after 3600 turns without invoking its handler or scheduling its next recurring cycle. |
| <code>payload_version</code> | <code>integer</code> | Integer value for payload version. |
| <code>handler_available</code> | <code>boolean</code> | Boolean flag for handler available. |
| <code>payload_current</code> | <code>boolean</code> | Boolean flag for payload current. |
| <code>payload</code> | <code>table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> | Mapping table for payload. |

#### `CcbPlatformTaskPage` {#ccbplatformtaskpage}

<!-- ccb-lua-class:CcbPlatformTaskPage -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13206</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13206)

Data structure for ccb platform task page.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbPlatformTaskSnapshot[]</code> | Array list for items. |
| <code>total</code> | <code>integer</code> | Integer value for total. |
| <code>returned</code> | <code>integer</code> | Integer value for returned. |
| <code>limit</code> | <code>integer</code> | Integer value for limit. |
| <code>truncated</code> | <code>boolean</code> | Boolean flag for truncated. |

#### `CcbPlatformTaskParticipantDescriptor` {#ccbplatformtaskparticipantdescriptor}

<!-- ccb-lua-class:CcbPlatformTaskParticipantDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13173</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13173)

Data structure for ccb platform task participant descriptor.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;&#124;&#x27;item&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;vehicle&#x27;</code> | Persisted participant identity kind. |
| <code>character_id?</code> | <code>integer</code> | Stable Character id; nil unless kind is 'character'. |
| <code>item_uid?</code> | <code>integer</code> | Stable Item uid; nil unless kind is 'item'. |
| <code>monster_uid?</code> | <code>integer</code> | Stable Monster uid; nil unless kind is 'monster'. |
| <code>vehicle_uid?</code> | <code>integer</code> | Stable Vehicle uid; nil unless kind is 'vehicle'. |
| <code>pending</code> | <code>boolean</code> | True when this required participant is unavailable; the whole task retries after 3600 turns without invoking its handler or scheduling its next recurring cycle. |

#### `PlatformCanvasOptions` {#platformcanvasoptions}

<!-- ccb-lua-class:PlatformCanvasOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13281</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13281)

Data structure for platform canvas options.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | Nonempty title, at most 256 bytes. |
| <code>width?</code> | <code>integer</code> | Logical pixel width, 1..2048; default 960. |
| <code>height?</code> | <code>integer</code> | Logical pixel height, 1..2048; default 720. |
| <code>fps?</code> | <code>integer</code> | Target frame rate, integer 15..120; default 60 (~16ms frame pacing). |
| <code>allow_quit?</code> | <code>boolean</code> | Allow the native close control and QUIT action; default true. Otherwise the callback must provide a close button. |
| <code>music?</code> | <code>string</code> | Existing audio file relative to the owning Mod. Canonical paths must remain inside that Mod; temporary music is restored on exit. |

#### `PlatformChoice` {#platformchoice}

<!-- ccb-lua-class:PlatformChoice -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13267)

Data structure for platform choice.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position?</code> | <code>Tripoint</code> | Loaded abs_ms map marker. Supply for every entry or none. |
| <code>id</code> | <code>string</code> | Stable value returned to Lua when selected. |
| <code>label</code> | <code>string</code> | Player-facing label. |
| <code>description?</code> | <code>string</code> | Optional longer explanation. |
| <code>enabled?</code> | <code>boolean</code> | Whether the choice can be selected; defaults to true. |

#### `PlatformTextInputOptions` {#platformtextinputoptions}

<!-- ccb-lua-class:PlatformTextInputOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13274)

Data structure for platform text input options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>initial?</code> | <code>string</code> | Initial editable value. |
| <code>description?</code> | <code>string</code> | Help text displayed with the input. |
| <code>width?</code> | <code>integer</code> | Input width from zero through 240 cells; zero uses the native default. |
| <code>max_length?</code> | <code>integer</code> | Maximum Unicode characters, from one through 32768. |
| <code>only_digits?</code> | <code>boolean</code> | Reject non-digit input. |

#### `PlatformInteractionNumberInputResult` {#platforminteractionnumberinputresult}

<!-- ccb-lua-class:PlatformInteractionNumberInputResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13508</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13508)

Data structure for platform interaction number input result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Boolean flag for accepted. |
| <code>cancelled</code> | <code>boolean</code> | Boolean flag for cancelled. |
| <code>value</code> | <code>integer</code> | Entered number when accepted, or the supplied default when cancelled. |

#### `PlatformInteractionTextInputOptions` {#platforminteractiontextinputoptions}

<!-- ccb-lua-class:PlatformInteractionTextInputOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13490</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13490)

Data structure for platform interaction text input options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>default?</code> | <code>string</code> | Raw initial editable value; defaults to empty. No extra byte or NUL restriction is imposed. |
| <code>description?</code> | <code>string&#124;fun():string</code> | Raw help text or a provider evaluated after the popup label. |
| <code>identifier?</code> | <code>string&#124;fun():string</code> | Raw history identifier or a provider evaluated after help text. |
| <code>width?</code> | <code>integer</code> | Native signed-int width; defaults to 40. The native popup handles layout. |
| <code>width_text?</code> | <code>string</code> | Add this raw text's byte length to width using the native popup's integer conversion; defaults to empty. It need not equal the displayed label. |

#### `PlatformInteractionTextInputResult` {#platforminteractiontextinputresult}

<!-- ccb-lua-class:PlatformInteractionTextInputResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13497</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13497)

Data structure for platform interaction text input result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | Boolean flag for accepted. |
| <code>cancelled</code> | <code>boolean</code> | Boolean flag for cancelled. |
| <code>value</code> | <code>string</code> | Entered text when accepted; default text when cancelled. |
