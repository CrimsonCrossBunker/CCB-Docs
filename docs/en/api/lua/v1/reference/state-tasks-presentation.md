---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.state-tasks-presentation
title: State, Tasks, and Presentation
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
translation_source_fingerprint: ca26b3ba67ecb44db12203d61e58c24284632b0ce5a1525ad54d4065747b605c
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

# State, Tasks, and Presentation

> Generated from CCB Lua Platform v1 contracts and LuaLS declarations; do not edit by hand.
> Verified commit: `190733344837853438b0954ab27d54926f060802` · [Mod API Dictionary](../index.md) · [Cheatsheet](../cheatsheet.md) · [Hooks & Events Dictionary](../hooks-reference.md) · [Platform Overview](../overview.md) · [Complete Class, Function & A–Z Index](class-index.md)
> **Companion tutorials:** [State, Tasks & Non-blocking UI](../../../../mods/scripting-and-services.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=17 volume_functions=32 -->
**Machine source:** `data/lua/reference/ccb_platform_api_v1.json`, `data/lua/types/ccb_platform_v1.d.lua`

**Contract summary:** 1494 classes, 2098 functions, 55 type aliases, 183 native export roots (411 registration files); this volume covers 17 classes and 32 functions.

**Dictionary Volumes:** [Entrypoint and Core Types](entrypoint-and-core.md) · [Content Definitions and Builders (ccb.content)](content.md) · [Runtime and Event Payloads (ccb.runtime)](runtime-and-events.md) · [Domain Services (ccb.services)](services.md) · [NPC Dialogue System (ccb.dialogue)](dialogue.md) · **State, Tasks, and Presentation** · [Complete Class, Function & A–Z Index](class-index.md)

This volume documents Mod-scoped persistent key-value storage `ccb.state` (`world` / `character`), persistent turn-based tasks `ccb.tasks`, and interactive UI/canvas APIs under `ccb.presentation`.

## State, Tasks & Presentation at a Glance

| Service | Type | Functions |
| --- | --- | --- |
| <code>ccb.state.world / character</code> | [<code>CcbPlatformStateScope</code>](#ccbplatformstatescope) | 3 |
| <code>ccb.tasks</code> | [<code>CcbPlatformTasks</code>](#ccbplatformtasks) | 11 |
| <code>ccb.presentation</code> | [<code>CcbPlatformPresentation</code>](#ccbplatformpresentation) | 9 |
| <code>PlatformCanvasContext</code> | [<code>PlatformCanvasContext</code>](#platformcanvascontext) | 9 |

## Types and API Reference

### CcbPlatformState

<!-- ccb-lua-class:CcbPlatformState -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13150)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>CcbPlatformStateScope</code> | none |
| <code>world</code> | <code>CcbPlatformStateScope</code> | none |

### CcbPlatformStateScope

<!-- ccb-lua-class:CcbPlatformStateScope -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13131</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13131)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformStateScope.get --><code>CcbPlatformStateScope.get(key, fallback)</code> | <code>key</code>: <code>string</code><br><code>fallback?</code>: <code>boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]</code> | <code>boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&#124;nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformStateScope.keys --><code>CcbPlatformStateScope.keys(after_key, requested_limit)</code> | <code>after_key?</code>: <code>string</code> — Exclusive bytewise cursor, not required to identify an existing key.<br><code>requested_limit?</code>: <code>integer</code> — 1..200; defaults to 20. | <code>CcbPlatformStateKeyPage</code> | Read-only discovery for this Mod's selected scope after world_ready. Each call observes current state; restart pagination if keys change between calls. |
| <!-- ccb-lua-function:CcbPlatformStateScope.set --><code>CcbPlatformStateScope.set(key, value)</code> | <code>key</code>: <code>string</code><br><code>value</code>: <code>boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&#124;nil</code> | <code>nil</code> | none |

### CcbPlatformStateKeyPage

<!-- ccb-lua-class:CcbPlatformStateKeyPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13122</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13122)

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

### CcbPlatformTasks

<!-- ccb-lua-class:CcbPlatformTasks -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13215</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13215)

**Methods and Functions (11):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformTasks.after --><code>CcbPlatformTasks.after(turns, handler_id, payload, payload_version, scope, actor, participants)</code> | <code>turns</code>: <code>integer</code> — Non-negative delay in game turns.<br><code>handler_id</code>: <code>string</code><br><code>payload?</code>: <code>table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> — Persistent scalar or dense-array payload; live GameHandle values are rejected and never stored.<br><code>payload_version?</code>: <code>integer</code><br><code>scope?</code>: <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code><br><code>actor?</code>: <code>GameHandle</code> — Exact live Character, Item, Monster, or Vehicle handle; only the stable actor identity is persisted and the live handle is callback-transient.<br><code>participants?</code>: <code>table&lt;string, GameHandle&gt;</code> — Optional required participant handles keyed by unique role names; at most 4 participants. Role names must match ASCII `[A-Za-z_][A-Za-z0-9_]{0,31}`. | <code>integer</code> — task_id | none |
| <!-- ccb-lua-function:CcbPlatformTasks.after_avatar_turn --><code>CcbPlatformTasks.after_avatar_turn(turns, handler_id)</code> | <code>turns</code>: <code>integer</code> — Signed delay in turns, within the game calendar.<br><code>handler_id</code>: <code>string</code> — Registered named handler. | <code>nil</code> | Append a saved callback to the shared avatar-turn queue, after local character tasks. Each call adds an independent entry; an already-due callback runs on the next queue pass. The callback receives the current avatar as character and the original absolute due_turn. |
| <!-- ccb-lua-function:CcbPlatformTasks.after_character_turn --><code>CcbPlatformTasks.after_character_turn(character, turns, handler_id, data)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>turns</code>: <code>integer</code> — Signed delay in turns whose absolute due turn fits the game calendar. Past due turns are retained without clamping.<br><code>handler_id</code>: <code>string</code> — Registered handler with payload fields `character` and `due_turn`.<br><code>data?</code>: <code>table&lt;string,boolean&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> — Copied saved callback data, returned as payload.data. Each value uses the saved-value bridge's 512-node, eight-level array and 8192-byte string bounds. Boolean and integer types, explicit NullValue slots and absolute map-square coordinates are preserved; live handles and functions are rejected. | <code>nil</code> | Schedule a saved callback on the Character's own turn. The callback receives the exact Character and its original absolute due turn. A callback queued during a turn pass for the current or a past turn runs on the next pass, including nested queue dispatch. |
| <!-- ccb-lua-function:CcbPlatformTasks.cancel --><code>CcbPlatformTasks.cancel(task_id)</code> | <code>task_id</code>: <code>integer</code> | <code>boolean</code> — cancelled | Cancels a pending task, including one due this turn whose callback has not started. |
| <!-- ccb-lua-function:CcbPlatformTasks.ensure_avatar_turn --><code>CcbPlatformTasks.ensure_avatar_turn(turns, handler_id)</code> | <code>turns</code>: <code>integer</code> — Signed delay in turns, within the game calendar.<br><code>handler_id</code>: <code>string</code> — Registered handler receiving the current avatar as character and the absolute due_turn. | <code>nil</code> | Keep one saved callback per Mod and handler on the avatar turn, after their local tasks. An existing callback keeps its deadline. An already-due callback runs on the next global queue pass. |
| <!-- ccb-lua-function:CcbPlatformTasks.every --><code>CcbPlatformTasks.every(interval_turns, handler_id, payload, payload_version, scope, actor, participants)</code> | <code>interval_turns</code>: <code>integer</code><br><code>handler_id</code>: <code>string</code><br><code>payload?</code>: <code>table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> — Persistent scalar or dense-array payload; live GameHandle values are rejected and never stored.<br><code>payload_version?</code>: <code>integer</code><br><code>scope?</code>: <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code><br><code>actor?</code>: <code>GameHandle</code> — Exact live Character, Item, Monster, or Vehicle handle; only the stable actor identity is persisted and the live handle is callback-transient.<br><code>participants?</code>: <code>table&lt;string, GameHandle&gt;</code> — Optional required participant handles keyed by unique role names; at most 4 participants. Role names must match ASCII `[A-Za-z_][A-Za-z0-9_]{0,31}`. | <code>integer</code> — task_id | none |
| <!-- ccb-lua-function:CcbPlatformTasks.get --><code>CcbPlatformTasks.get(id)</code> | <code>id</code>: <code>integer</code> | <code>CcbPlatformTaskSnapshot&#124;nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformTasks.has_avatar_turn --><code>CcbPlatformTasks.has_avatar_turn(handler_id)</code> | <code>handler_id</code>: <code>string</code> | <code>boolean</code> | Check whether this Mod already has the named callback on the avatar turn queue. |
| <!-- ccb-lua-function:CcbPlatformTasks.has_character_turn --><code>CcbPlatformTasks.has_character_turn(character, handler_id)</code> | <code>character</code>: <code>GameHandle</code> — Exact live Character.<br><code>handler_id</code>: <code>string</code> — Named handler whose queued entries are queried. | <code>boolean</code> — queued | Inspect this Mod's saved queue on the exact Character, including tasks restored from a save. Does not search other characters or the shared avatar queue; it does not enqueue or consume a task. |
| <!-- ccb-lua-function:CcbPlatformTasks.list --><code>CcbPlatformTasks.list(handler_id, scope, requested_limit)</code> | <code>handler_id?</code>: <code>string</code><br><code>scope?</code>: <code>string</code><br><code>requested_limit?</code>: <code>integer</code> | <code>CcbPlatformTaskPage</code> | none |
| <!-- ccb-lua-function:CcbPlatformTasks.next --><code>CcbPlatformTasks.next(handler_id, scope)</code> | <code>handler_id</code>: <code>string</code><br><code>scope?</code>: <code>string</code> | <code>CcbPlatformTaskSnapshot&#124;nil</code> | none |

### PlatformTaskPayload

<!-- ccb-lua-class:PlatformTaskPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13154</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13154)

**Fields (17):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | none |
| <code>due_turn</code> | <code>integer</code> | none |
| <code>overdue_turns</code> | <code>integer</code> | none |
| <code>recurring</code> | <code>boolean</code> | none |
| <code>interval_turns</code> | <code>integer</code> | none |
| <code>next_due_turn?</code> | <code>integer</code> | none |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | none |
| <code>owner_mod_id</code> | <code>string</code> | Exact owning Platform Mod id. |
| <code>actor?</code> | <code>GameHandle</code> | Transient callback-only exact live Character, Item, Monster, or Vehicle handle; never persisted in the payload. |
| <code>actor_kind?</code> | <code>&#x27;character&#x27;&#124;&#x27;item&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;vehicle&#x27;</code> | Transient callback-only actor kind; nil when there is no actor. |
| <code>actor_character_id?</code> | <code>integer</code> | Transient callback-only stable Character id; nil for an Item, Monster, Vehicle, or absent actor. |
| <code>actor_item_uid?</code> | <code>integer</code> | Transient callback-only stable Item uid; nil for a Character, Monster, Vehicle, or absent actor. |
| <code>actor_monster_uid?</code> | <code>integer</code> | Transient callback-only stable Monster uid; nil for a Character, Item, Vehicle, or absent actor. |
| <code>actor_vehicle_uid?</code> | <code>integer</code> | Transient callback-only stable Vehicle uid; nil for a Character, Item, Monster, or absent actor. |
| <code>participants</code> | <code>table&lt;string, GameHandle&gt;</code> | Transient callback-only exact live required participant handles keyed by role; never persisted in the payload. |
| <code>payload_version</code> | <code>integer</code> | none |
| <code>payload</code> | <code>table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> | Persistent scalar or dense-array payload; live GameHandle values are rejected and never stored. |

### PlatformTaskMigration

<!-- ccb-lua-class:PlatformTaskMigration -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13105)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | none |
| <code>handler_id</code> | <code>string</code> | none |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | none |
| <code>from_version</code> | <code>integer</code> | none |
| <code>to_version</code> | <code>integer</code> | none |

### CcbPlatformTaskSnapshot

<!-- ccb-lua-class:CcbPlatformTaskSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13182</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13182)

Detached task data: later cancellation or scheduling does not change this snapshot.

**Fields (22):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | none |
| <code>handler</code> | <code>string</code> | none |
| <code>due_turn</code> | <code>integer</code> | none |
| <code>remaining_turns</code> | <code>integer</code> | none |
| <code>overdue_turns</code> | <code>integer</code> | none |
| <code>recurring</code> | <code>boolean</code> | none |
| <code>interval_turns</code> | <code>integer</code> | none |
| <code>owner</code> | <code>&#x27;character&#x27;&#124;&#x27;world&#x27;</code> | none |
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
| <code>payload_version</code> | <code>integer</code> | none |
| <code>handler_available</code> | <code>boolean</code> | none |
| <code>payload_current</code> | <code>boolean</code> | none |
| <code>payload</code> | <code>table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> | none |

### CcbPlatformTaskPage

<!-- ccb-lua-class:CcbPlatformTaskPage -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13206</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13206)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>items</code> | <code>CcbPlatformTaskSnapshot[]</code> | none |
| <code>total</code> | <code>integer</code> | none |
| <code>returned</code> | <code>integer</code> | none |
| <code>limit</code> | <code>integer</code> | none |
| <code>truncated</code> | <code>boolean</code> | none |

### CcbPlatformTaskParticipantDescriptor

<!-- ccb-lua-class:CcbPlatformTaskParticipantDescriptor -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13173</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13173)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;&#124;&#x27;item&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;vehicle&#x27;</code> | Persisted participant identity kind. |
| <code>character_id?</code> | <code>integer</code> | Stable Character id; nil unless kind is 'character'. |
| <code>item_uid?</code> | <code>integer</code> | Stable Item uid; nil unless kind is 'item'. |
| <code>monster_uid?</code> | <code>integer</code> | Stable Monster uid; nil unless kind is 'monster'. |
| <code>vehicle_uid?</code> | <code>integer</code> | Stable Vehicle uid; nil unless kind is 'vehicle'. |
| <code>pending</code> | <code>boolean</code> | True when this required participant is unavailable; the whole task retries after 3600 turns without invoking its handler or scheduling its next recurring cycle. |

### CcbPlatformPresentation

<!-- ccb-lua-class:CcbPlatformPresentation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13368</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13368)

**Methods and Functions (9):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformPresentation.canvas --><code>CcbPlatformPresentation.canvas(options, draw)</code> | <code>options</code>: <code>PlatformCanvasOptions</code><br><code>draw</code>: <code>fun(context: PlatformCanvasContext)</code> — Frame-local drawing and interaction callback; do not retain the context. | <code>boolean</code> — available False without a graphical renderer; the callback is never invoked in that case. | Runtime callbacks in a ready world only. Uses native ImGui/tileset rendering, fits logical pixels to the display, and does not advance game turns. Nested canvases are rejected. Callback errors close the window, invalidate the frame and propagate; music is restored on every exit. |
| <!-- ccb-lua-function:CcbPlatformPresentation.choose --><code>CcbPlatformPresentation.choose(prompt, entries)</code> | <code>prompt</code>: <code>string</code><br><code>entries</code>: <code>PlatformChoice[]</code> — Dense one-based array, including an empty menu; holes and non-integer keys are rejected. Limited only by native signed-int menu indexing, not a fixed script entry quota. | <code>string&#124;nil</code> — selected_id | none |
| <!-- ccb-lua-function:CcbPlatformPresentation.confirm --><code>CcbPlatformPresentation.confirm(question)</code> | <code>question</code>: <code>string</code> | <code>boolean</code> — confirmed | none |
| <!-- ccb-lua-function:CcbPlatformPresentation.input_text --><code>CcbPlatformPresentation.input_text(prompt, options)</code> | <code>prompt</code>: <code>string</code><br><code>options?</code>: <code>PlatformTextInputOptions</code> | <code>string&#124;nil</code> — text | none |
| <!-- ccb-lua-function:CcbPlatformPresentation.notice --><code>CcbPlatformPresentation.notice(message)</code> | <code>message</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformPresentation.notice_any_key --><code>CcbPlatformPresentation.notice_any_key(message)</code> | <code>message</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformPresentation.notice_large --><code>CcbPlatformPresentation.notice_large(message)</code> | <code>message</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformPresentation.notice_top --><code>CcbPlatformPresentation.notice_top(message)</code> | <code>message</code>: <code>string</code> | <code>any</code> | none |
| <!-- ccb-lua-function:CcbPlatformPresentation.play_sound --><code>CcbPlatformPresentation.play_sound(file, volume)</code> | <code>file</code>: <code>string</code> — Relative audio path, at most 1024 bytes.<br><code>volume?</code>: <code>integer</code> — Native volume 0..128, default 100. | <code>nil</code> | Play an existing Mod-relative audio asset from a runtime callback. Canonical paths must stay inside the owning Mod. No-op without sound support. |

### PlatformCanvasOptions

<!-- ccb-lua-class:PlatformCanvasOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13281</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13281)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | Nonempty title, at most 256 bytes. |
| <code>width?</code> | <code>integer</code> | Logical pixel width, 1..2048; default 960. |
| <code>height?</code> | <code>integer</code> | Logical pixel height, 1..2048; default 720. |
| <code>fps?</code> | <code>integer</code> | Target frame rate, integer 15..120; default 60 (~16ms frame pacing). |
| <code>allow_quit?</code> | <code>boolean</code> | Allow the native close control and QUIT action; default true. Otherwise the callback must provide a close button. |
| <code>music?</code> | <code>string</code> | Existing audio file relative to the owning Mod. Canonical paths must remain inside that Mod; temporary music is restored on exit. |

### PlatformCanvasContext

<!-- ccb-lua-class:PlatformCanvasContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13299</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13299)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>width</code> | <code>integer</code> | Logical pixel width (not the scaled window width); read-only. |
| <code>height</code> | <code>integer</code> | Logical pixel height; read-only. |
| <code>elapsed_ms</code> | <code>integer</code> | Monotonic real milliseconds since opening; read-only. |
| <code>delta_ms</code> | <code>integer</code> | Real milliseconds since the previous frame, capped at 250; read-only. |

**Methods and Functions (9):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:PlatformCanvasContext.button --><code>PlatformCanvasContext:button(id, label, x, y, width, height, request_focus)</code> | <code>id</code>: <code>string</code> — Stable nonempty button id up to 96 bytes; unique within the frame.<br><code>label</code>: <code>string</code> — Label up to 512 bytes.<br><code>x</code>: <code>number</code><br><code>y</code>: <code>number</code><br><code>width</code>: <code>number</code> — Positive width.<br><code>height</code>: <code>number</code> — Positive height.<br><code>request_focus?</code>: <code>boolean</code> — Request keyboard focus; default false. | <code>boolean</code> — clicked | none |
| <!-- ccb-lua-function:PlatformCanvasContext.close --><code>PlatformCanvasContext:close()</code> | none | <code>nil</code> | none |
| <!-- ccb-lua-function:PlatformCanvasContext.is_open --><code>PlatformCanvasContext:is_open()</code> | none | <code>boolean</code> — open | Every method and property rejects use after its frame callback returns. |
| <!-- ccb-lua-function:PlatformCanvasContext.key_down --><code>PlatformCanvasContext:key_down(key)</code> | <code>key</code>: <code>string</code> | <code>boolean</code> — down | Check whether a normalized key name is currently held down while the canvas is focused. Supported names (case-insensitive): w/a/s/d, up/down/left/right, space, enter, escape, tab, shift, ctrl, e, r, q, f, 1..9. Unknown names safely return false. |
| <!-- ccb-lua-function:PlatformCanvasContext.key_pressed --><code>PlatformCanvasContext:key_pressed(key)</code> | <code>key</code>: <code>string</code> | <code>boolean</code> — pressed | Check whether a normalized key name transitioned to pressed on this frame (edge-triggered). Supported names match key_down. Unknown names safely return false. |
| <!-- ccb-lua-function:PlatformCanvasContext.mouse --><code>PlatformCanvasContext:mouse()</code> | none | <code>PlatformCanvasMouseState</code> — mouse | Return a detached snapshot table of mouse state mapped to canvas logical pixel coordinates. |
| <!-- ccb-lua-function:PlatformCanvasContext.rect --><code>PlatformCanvasContext:rect(x, y, width, height, r, g, b, a)</code> | <code>x</code>: <code>number</code><br><code>y</code>: <code>number</code><br><code>width</code>: <code>number</code><br><code>height</code>: <code>number</code><br><code>r</code>: <code>number</code><br><code>g</code>: <code>number</code><br><code>b</code>: <code>number</code><br><code>a</code>: <code>number</code> | <code>nil</code> | Primitives share a 4096-operation limit per frame and are clipped to the canvas. Coordinates are finite, within +/-8192; sizes within 0..8192. Colors use finite 0..1 RGBA. |
| <!-- ccb-lua-function:PlatformCanvasContext.sprite --><code>PlatformCanvasContext:sprite(id, x, y, width, height)</code> | <code>id</code>: <code>string</code> — Registered tileset tile id, at most 256 bytes.<br><code>x</code>: <code>number</code><br><code>y</code>: <code>number</code><br><code>width</code>: <code>number</code><br><code>height</code>: <code>number</code> | <code>boolean</code> — drawn False when the tile or texture is unavailable. | none |
| <!-- ccb-lua-function:PlatformCanvasContext.text --><code>PlatformCanvasContext:text(x, y, value, r, g, b, a)</code> | <code>x</code>: <code>number</code><br><code>y</code>: <code>number</code><br><code>value</code>: <code>string</code> — Text up to 4096 bytes; no NUL.<br><code>r</code>: <code>number</code><br><code>g</code>: <code>number</code><br><code>b</code>: <code>number</code><br><code>a</code>: <code>number</code> | <code>nil</code> | none |

### PlatformChoice

<!-- ccb-lua-class:PlatformChoice -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13267)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>position?</code> | <code>Tripoint</code> | Loaded abs_ms map marker. Supply for every entry or none. |
| <code>id</code> | <code>string</code> | Stable value returned to Lua when selected. |
| <code>label</code> | <code>string</code> | Player-facing label. |
| <code>description?</code> | <code>string</code> | Optional longer explanation. |
| <code>enabled?</code> | <code>boolean</code> | Whether the choice can be selected; defaults to true. |

### PlatformTextInputOptions

<!-- ccb-lua-class:PlatformTextInputOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13274</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13274)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>initial?</code> | <code>string</code> | Initial editable value. |
| <code>description?</code> | <code>string</code> | Help text displayed with the input. |
| <code>width?</code> | <code>integer</code> | Input width from zero through 240 cells; zero uses the native default. |
| <code>max_length?</code> | <code>integer</code> | Maximum Unicode characters, from one through 32768. |
| <code>only_digits?</code> | <code>boolean</code> | Reject non-digit input. |

### PlatformInteractionNumberInputResult

<!-- ccb-lua-class:PlatformInteractionNumberInputResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13508</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13508)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | none |
| <code>cancelled</code> | <code>boolean</code> | none |
| <code>value</code> | <code>integer</code> | Entered number when accepted, or the supplied default when cancelled. |

### PlatformInteractionTextInputOptions

<!-- ccb-lua-class:PlatformInteractionTextInputOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13490</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13490)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>default?</code> | <code>string</code> | Raw initial editable value; defaults to empty. No extra byte or NUL restriction is imposed. |
| <code>description?</code> | <code>string&#124;fun():string</code> | Raw help text or a provider evaluated after the popup label. |
| <code>identifier?</code> | <code>string&#124;fun():string</code> | Raw history identifier or a provider evaluated after help text. |
| <code>width?</code> | <code>integer</code> | Native signed-int width; defaults to 40. The native popup handles layout. |
| <code>width_text?</code> | <code>string</code> | Add this raw text's byte length to width using the native popup's integer conversion; defaults to empty. It need not equal the displayed label. |

### PlatformInteractionTextInputResult

<!-- ccb-lua-class:PlatformInteractionTextInputResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13497</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13497)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | none |
| <code>cancelled</code> | <code>boolean</code> | none |
| <code>value</code> | <code>string</code> | Entered text when accepted; default text when cancelled. |
