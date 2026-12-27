---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-utility
title: Time, UI & Utilities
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
translation_source_fingerprint: 89fd222be63d50115b88543aa615aa19d1c3fbe0c6cc55b460e9822761e7ba96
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-utility/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-utility/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-utility/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-utility/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-utility%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-utility%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Time, UI & Utilities

Time, units, randomness, constants, enums, variables, serde, messages, sound, tilesets, and queries.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Mod Layout & Load Rules](../../../../mods/layout-and-loading.md) · [Menus, Canvas UI & Sound](../../../../mods/ui-canvas-and-media.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=42 volume_functions=113 -->

> **Quick tip:** Most action calls return a `CcbResult` with `ok = true/false`. Queries like `nearby` / `visible_monsters` return a plain list on success, and `{ ok = false, error = ... }` only on error. See [Return Values & Pitfalls](services-contracts.md).

**Roll a deterministic random number and show a message**

```lua
local ccb = require("ccb")
-- Roll 1..6 via deterministic RNG (avoid math.random so replays stay in sync)
local res = ccb.services.random.int(1, 6)
if res.ok then
    ccb.services.message("Rolled: " .. tostring(res.value))
end
```

## Modules in this Page

| Sub-module | What it does | Functions |
| --- | --- | --- |
| [<code>ccb.services.time</code>](#ccbtimeapi) | Create durations, read the clock, and advance game time | 13 |
| [<code>ccb.services.units</code>](#ccbunitsapi) | Create and list weight, volume, and other game units | 3 |
| [<code>ccb.services.random</code>](#ccbplatformrandomapi) | Roll deterministic random numbers, chances, and samples | 10 |
| [<code>ccb.services.constants</code>](#ccbconstantsapi) | Read a snapshot of game constants | 1 |
| [<code>ccb.services.variables</code>](#ccbvariablesapi) | Read and write global, character, or dialogue variables | 19 |
| [<code>ccb.services.enums</code>](#ccbenumsapi) | Inspect game enum types, allowed values, and notes | 5 |
| [<code>ccb.services.types</code>](#ccbtypesapi) | Build typed IDs for items, monsters, effects, and more | 2 |
| [<code>ccb.services.registry</code>](#ccbregistryapi) | Look up registered game content definitions and counts | 5 |
| [<code>ccb.services.serde</code>](#ccbserdeapi) | Encode and decode simple Lua data for storage | 3 |
| [<code>ccb.services.mods</code>](#ccbmodsapi) | Check which Mods are active in the current save | 2 |
| [<code>ccb.services.options</code>](#ccboptionsapi) | Read current game option values | 1 |
| [<code>ccb.services.safety</code>](#ccbsafetyapi) | Read safety limits and state snapshots | 1 |
| [<code>ccb.services.messages</code>](#ccbplatformmessagesapi) | Post log messages and inspect recent message history | 4 |
| [<code>ccb.services.sound</code>](#ccbplatformsoundapi) | Play sound effects, ambient audio, or world noises | 6 |
| [<code>ccb.services.tileset</code>](#ccbplatformtilesetapi) | Query limits or register custom tileset entries | 2 |
| [<code>ccb.services.gameplay</code>](#ccbplatformgameplayapi) | Shortcuts for string, Mod, environment, and option queries | 0 |
| [<code>ccb.services.native_events</code>](runtime-and-events.md#ccbplatformnativeeventsapi) | Emit a native game event notification | 1 |

## Modules & Functions

### `ccb.services.time` {#ccbtimeapi}

<!-- ccb-lua-class:CcbTimeApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:357</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L357)

Data structure for ccb time api.

**Functions & Methods (13):**

<!-- ccb-lua-function:CcbTimeApi.advance -->
#### `ccb.services.time.advance(duration, expected)` {#ccbtimeapi-advance}

Perform the advance operation on `CcbTimeApi`.

- **Parameters**
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Positive duration to advance.
    - `expected` ([<code>TimePoint</code>](entrypoint-and-core.md#timepoint), optional) — Optional optimistic-concurrency expected current time.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains previous, current, delta, and simulated_turns.

<!-- ccb-lua-function:CcbTimeApi.before_time_starts -->
#### `ccb.services.time.before_time_starts()` {#ccbtimeapi-before_time_starts}

Perform the before time starts operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) — Native before-time-starts sentinel.

<!-- ccb-lua-function:CcbTimeApi.calendar -->
#### `ccb.services.time.calendar()` {#ccbtimeapi-calendar}

Perform the calendar operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code> — Detached calendar configuration snapshot (season length, start points, eternal day/night/season flags).

<!-- ccb-lua-function:CcbTimeApi.duration -->
#### `ccb.services.time.duration(value, unit)` {#ccbtimeapi-duration}

Perform the duration operation on `CcbTimeApi`.

- **Parameters**
    - `value` (<code>integer</code>) — Whole units within the native signed-int turn range after conversion.
    - `unit` (<code>string</code>) — Supported native time unit.
- **Returns**
    - [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)

<!-- ccb-lua-function:CcbTimeApi.duration_from_turns -->
#### `ccb.services.time.duration_from_turns(turns)` {#ccbtimeapi-duration_from_turns}

Convert fractional turns using native truncation toward zero; zero and negative values are preserved. Reject nonfinite values or a truncated result outside native signed-int bounds.

- **Parameters**
    - `turns` (<code>number</code>) — Value for turns.
- **Returns**
    - [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)
- **Example** (Create a 30-turn duration)

  ```lua
  local ccb = require("ccb")
  -- Convert 30 turns into a TimeDuration value for effects or clock APIs
  local dur = ccb.services.time.duration_from_turns(30)
  ```

<!-- ccb-lua-function:CcbTimeApi.infinite_duration -->
#### `ccb.services.time.infinite_duration()` {#ccbtimeapi-infinite_duration}

Perform the infinite duration operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) — Native indefinitely-long duration, matching authored infinite durations.

<!-- ccb-lua-function:CcbTimeApi.limits -->
#### `ccb.services.time.limits()` {#ccbtimeapi-limits}

Perform the limits operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code> — Bounded time-mutation limits and turn bounds.

<!-- ccb-lua-function:CcbTimeApi.now -->
#### `ccb.services.time.now()` {#ccbtimeapi-now}

Perform the now operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) — Current native calendar time.

<!-- ccb-lua-function:CcbTimeApi.point -->
#### `ccb.services.time.point(turn)` {#ccbtimeapi-point}

Perform the point operation on `CcbTimeApi`.

- **Parameters**
    - `turn` (<code>integer</code>) — Native signed-int turn.
- **Returns**
    - [<code>TimePoint</code>](entrypoint-and-core.md#timepoint)

<!-- ccb-lua-function:CcbTimeApi.reschedule -->
#### `ccb.services.time.reschedule(key, duration)` {#ccbtimeapi-reschedule}

Perform the reschedule operation on `CcbTimeApi`.

- **Parameters**
    - `key` (<code>string</code>) — Timed-event key to reschedule.
    - `duration` ([<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)) — Relative reschedule offset.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbTimeApi.set_now -->
#### `ccb.services.time.set_now(point, expected)` {#ccbtimeapi-set_now}

Perform the set now operation on `CcbTimeApi`.

- **Parameters**
    - `point` ([<code>TimePoint</code>](entrypoint-and-core.md#timepoint)) — Target calendar time point.
    - `expected` ([<code>TimePoint</code>](entrypoint-and-core.md#timepoint), optional) — Optional optimistic-concurrency expected current time.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains previous, current, delta, and simulated_turns.

<!-- ccb-lua-function:CcbTimeApi.snapshot -->
#### `ccb.services.time.snapshot(point)` {#ccbtimeapi-snapshot}

Perform the snapshot operation on `CcbTimeApi`.

- **Parameters**
    - `point` ([<code>TimePoint</code>](entrypoint-and-core.md#timepoint), optional) — Target point; defaults to the current calendar time.
- **Returns**
    - <code>table</code> — Detached calendar snapshot for the time point.

<!-- ccb-lua-function:CcbTimeApi.turn_zero -->
#### `ccb.services.time.turn_zero()` {#ccbtimeapi-turn_zero}

Perform the turn zero operation on `CcbTimeApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) — Native turn zero.

### `ccb.services.units` {#ccbunitsapi}

<!-- ccb-lua-class:CcbUnitsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16411)

Data structure for ccb units api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbUnitsApi.kinds -->
#### `ccb.services.units.kinds()` {#ccbunitsapi-kinds}

Perform the kinds operation on `CcbUnitsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Supported native unit family kinds.

<!-- ccb-lua-function:CcbUnitsApi.new -->
#### `ccb.services.units.new(kind, value, unit)` {#ccbunitsapi-new}

Perform the new operation on `CcbUnitsApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Native unit family kind (e.g. 'mass', 'volume', 'energy', 'angle', 'length').
    - `value` (<code>integer|number</code>) — Numeric magnitude.
    - `unit` (<code>string</code>) — Unit name belonging to `kind`.
- **Returns**
    - [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)

<!-- ccb-lua-function:CcbUnitsApi.units -->
#### `ccb.services.units.units(kind)` {#ccbunitsapi-units}

Perform the units operation on `CcbUnitsApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Native unit family kind.
- **Returns**
    - <code>string[]</code> — Supported unit names for `kind`.

### `ccb.services.random` {#ccbplatformrandomapi}

<!-- ccb-lua-class:CcbPlatformRandomApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20101</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20101) · **Inherits:** [<code>CcbRandomApi</code>](#ccbrandomapi)

Data structure for ccb platform random api.

**Functions & Methods (10):**

<!-- ccb-lua-function:CcbPlatformRandomApi.chance -->
#### `ccb.services.random.chance(numerator, denominator)` {#ccbplatformrandomapi-chance}

Perform the chance operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `numerator` (<code>integer</code>) — Value for numerator.
    - `denominator` (<code>integer</code>) — Positive denominator up to 1000000000.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformRandomApi.contested -->
#### `ccb.services.random.contested(check, difficulty, die_size)` {#ccbplatformrandomapi-contested}

Roll on this Mod's isolated deterministic stream; unlike native_int, this does not advance the shared game RNG.

- **Parameters**
    - `check` (<code>number</code>) — Finite check value.
    - `difficulty` (<code>number</code>) — Finite difficulty value.
    - `die_size` (<code>integer</code>, optional) — Inclusive upper bound in 1..1000000000; defaults to 10.
- **Returns**
    - <code>boolean</code> — success True when `random(1, die_size) + check > difficulty`.

<!-- ccb-lua-function:CcbPlatformRandomApi.int -->
#### `ccb.services.random.int(minimum, maximum)` {#ccbplatformrandomapi-int}

Perform the int operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `minimum` (<code>integer</code>) — Inclusive lower bound in native signed integer range -2147483648..2147483647.
    - `maximum` (<code>integer</code>) — Inclusive upper bound in native signed integer range -2147483648..2147483647.
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:CcbPlatformRandomApi.native_float -->
#### `ccb.services.random.native_float(minimum, maximum)` {#ccbplatformrandomapi-native_float}

Draw through native rng_float during a runtime or save-reconstruction enchantment callback. Reversed bounds are swapped. Equal finite bounds still consume a native draw. A NaN or infinite bound emits a native diagnostic and returns zero without drawing.

- **Parameters**
    - `minimum` (<code>number</code>) — Native floating-point range endpoint.
    - `maximum` (<code>number</code>) — Native floating-point range endpoint.
- **Returns**
    - <code>number</code>

<!-- ccb-lua-function:CcbPlatformRandomApi.native_int -->
#### `ccb.services.random.native_int(minimum, maximum)` {#ccbplatformrandomapi-native_int}

Draw through the native global game RNG during a runtime or save-reconstruction enchantment callback.

- **Parameters**
    - `minimum` (<code>integer</code>) — Inclusive lower bound in native signed integer range -2147483648..2147483647.
    - `maximum` (<code>integer</code>) — Inclusive upper bound in native signed integer range -2147483648..2147483647.
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:CcbPlatformRandomApi.native_probability -->
#### `ccb.services.random.native_probability(numerator, denominator)` {#ccbplatformrandomapi-native_probability}

Draw through native x_in_y using the shared game RNG, including in save-reconstruction enchantment callbacks. Always consumes one native floating-point draw and compares it to numerator / denominator.

- **Parameters**
    - `numerator` (<code>number</code>) — Native operand, passed through without clamping.
    - `denominator` (<code>number</code>) — Native operand, passed through without clamping.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformRandomApi.one_in -->
#### `ccb.services.random.one_in(denominator)` {#ccbplatformrandomapi-one_in}

Perform the one in operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `denominator` (<code>number</code>) — Truncated toward zero into -2147483648..2147483647; values at or below one always succeed.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformRandomApi.probability -->
#### `ccb.services.random.probability(numerator, denominator)` {#ccbplatformrandomapi-probability}

Perform the probability operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `numerator` (<code>number</code>) — Value for numerator.
    - `denominator` (<code>number</code>) — Positive finite denominator with `0 <= numerator <= denominator`.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformRandomApi.sample_integers -->
#### `ccb.services.random.sample_integers(minimum, maximum, count, with_replacement)` {#ccbplatformrandomapi-sample_integers}

Perform the sample integers operation on `CcbPlatformRandomApi`.

- **Parameters**
    - `minimum` (<code>integer</code>) — Inclusive lower bound.
    - `maximum` (<code>integer</code>) — Inclusive upper bound.
    - `count` (<code>integer</code>) — Number of results from 0 through 1024.
    - `with_replacement` (<code>boolean</code>, optional) — Defaults to false.
- **Returns**
    - <code>integer[]</code> — values Dense sampled values; unique unless replacement was requested.

<!-- ccb-lua-function:CcbPlatformRandomApi.weighted_index -->
#### `ccb.services.random.weighted_index(weights)` {#ccbplatformrandomapi-weighted_index}

Pick an original 1-based row using native weighted_int_list semantics and the shared game RNG. Rows with nonpositive weights are ignored. Dense rows are limited only by the native Lua integer index range, and the positive total must not exceed 2147483647. A zero-total list returns nil after one global RNG draw; a single positive row also consumes one draw.

- **Parameters**
    - `weights` (<code>integer[]</code>) — Dense ordered array of native signed integers.
- **Returns**
    - <code>integer|nil</code> — index Original 1-based row selected, or nil when no row has positive weight.

### `CcbRandomApi` {#ccbrandomapi}

<!-- ccb-lua-class:CcbRandomApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20093)

Data structure for ccb random api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbRandomApi.real -->
#### `CcbRandomApi.real(minimum, maximum)` {#ccbrandomapi-real}

Perform the real operation on `CcbRandomApi`.

- **Parameters**
    - `minimum` (<code>number</code>) — Inclusive lower bound.
    - `maximum` (<code>number</code>) — Inclusive upper bound.
- **Returns**
    - <code>number</code> — Random real number drawn from `[minimum, maximum]`.

### `ccb.services.constants` {#ccbconstantsapi}

<!-- ccb-lua-class:CcbConstantsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16272</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16272)

Data structure for ccb constants api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbConstantsApi.snapshot -->
#### `ccb.services.constants.snapshot()` {#ccbconstantsapi-snapshot}

Perform the snapshot operation on `CcbConstantsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code> — Detached engine constants snapshot (map sizes, z-levels, coordinate scales, timing).

### `ccb.services.variables` {#ccbvariablesapi}

<!-- ccb-lua-class:CcbVariablesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19108</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19108)

Data structure for ccb variables api.

**Functions & Methods (19):**

<!-- ccb-lua-function:CcbVariablesApi.copy -->
#### `ccb.services.variables.copy(source_owner, source_key, destination_owner, destination_key)` {#ccbvariablesapi-copy}

Copy native values without converting arrays, nulls, coordinates, or full-length strings through Lua. Both owners are validated before mutation; missing sources write a stored empty value. An active write callback is required. Use nil owners for the global variable store.

- **Parameters**
    - `source_owner` (<code>GameHandle|CcbDialogueParticipant|nil</code>) — Value for source owner.
    - `source_key` (<code>string</code>) — Native GameHandle/global storage key; callback-context key limits do not apply.
    - `destination_owner` (<code>GameHandle|CcbDialogueParticipant|nil</code>) — Value for destination owner.
    - `destination_key` (<code>string</code>) — Native GameHandle/global storage key; callback-context key limits do not apply.
- **Returns**
    - [<code>CcbVariableCopyResult</code>](#ccbvariablecopyresult)

<!-- ccb-lua-function:CcbVariablesApi.get -->
#### `ccb.services.variables.get(owner, key)` {#ccbvariablesapi-get}

Perform the get operation on `CcbVariablesApi`.

- **Parameters**
    - `owner` (<code>GameHandle|CcbDialogueParticipant</code>) — Explicit live variable-owning creature, item, vehicle, or computer talker.
    - `key` (<code>string</code>) — Native actor/item/vehicle/computer storage key; callback-context key limits do not apply.
- **Returns**
    - [<code>CcbVariableReadResult</code>](#ccbvariablereadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_context_number -->
#### `ccb.services.variables.get_context_number(context, key, options)` {#ccbvariablesapi-get_context_number}

Read the numeric type of a callback slot. Boolean values use native numeric storage (1 or 0). NullValue yields zero without a diagnostic; strings, arrays and absolute map-square coordinates emit the native type diagnostic and yield zero. Array contents are not traversed. With strict=true, incompatible types return variable_type_mismatch without traversing array contents or emitting a type diagnostic.

- **Parameters**
    - `context` (<code>table&lt;string, any&gt;|nil</code>) — Value for context.
    - `key` (<code>string</code>) — Raw key, including empty, long and embedded-NUL bytes.
    - `options` ([<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbVariableNumberReadResult</code>](#ccbvariablenumberreadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_context_string -->
#### `ccb.services.variables.get_context_string(context, key)` {#ccbvariablesapi-get_context_string}

Read the string type of a callback data slot, preserving missing versus explicit NullValue. Strings retain all bytes. Numbers/booleans, arrays and absolute map-square coordinates emit the same native diag_value string-type diagnostic and return an empty string; NullValue is empty without a diagnostic. Only the outer storage type is queried: Lua tables are array-typed here, and their contents are not copied or validated.

- **Parameters**
    - `context` (<code>table&lt;string, any&gt;|nil</code>) — Callback data; nil means all keys are missing.
    - `key` (<code>string</code>) — Raw storage key; empty, long, control and embedded-NUL bytes are allowed.
- **Returns**
    - [<code>CcbVariableStringReadResult</code>](#ccbvariablestringreadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_context_tripoint -->
#### `ccb.services.variables.get_context_tripoint(context, key)` {#ccbvariablesapi-get_context_tripoint}

Read only the coordinate type of a callback slot; accepted coordinates must be absolute map squares. NullValue yields zero without a diagnostic. Numeric/boolean, string and table values emit the Native type diagnostic and yield zero. Tables are queried as the Native array type without traversing their contents.

- **Parameters**
    - `context` (<code>table&lt;string, any&gt;|nil</code>) — Nil means all keys are missing.
    - `key` (<code>string</code>) — Raw callback storage key.
- **Returns**
    - [<code>CcbVariableTripointReadResult</code>](#ccbvariabletripointreadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_global -->
#### `ccb.services.variables.get_global(key)` {#ccbvariablesapi-get_global}

Perform the get global operation on `CcbVariablesApi`.

- **Parameters**
    - `key` (<code>string</code>) — Native global storage key; callback-context key limits do not apply.
- **Returns**
    - [<code>CcbVariableReadResult</code>](#ccbvariablereadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_global_number -->
#### `ccb.services.variables.get_global_number(key, options)` {#ccbvariablesapi-get_global_number}

Read the native numeric type directly, including legacy conversion and type diagnostics. A stored incompatible type emits its native diagnostic and yields zero; no array snapshot limits apply. With strict=true, incompatible types return a structured error instead of emitting a type diagnostic and yielding zero. Legacy conversion retains native caching and diagnostics in either mode.

- **Parameters**
    - `key` (<code>string</code>) — Raw native global key.
    - `options` ([<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbVariableNumberReadResult</code>](#ccbvariablenumberreadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_global_string -->
#### `ccb.services.variables.get_global_string(key)` {#ccbvariablesapi-get_global_string}

Read the native string type directly without converting the full stored value through Lua. Preserves native legacy-string conversion and type-mismatch diagnostics; array snapshot limits do not apply.

- **Parameters**
    - `key` (<code>string</code>) — Native global storage key; full byte sequences are preserved.
- **Returns**
    - [<code>CcbVariableStringReadResult</code>](#ccbvariablestringreadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_global_tripoint -->
#### `ccb.services.variables.get_global_tripoint(key)` {#ccbvariablesapi-get_global_tripoint}

Read a Native global coordinate with the same conversion, presence and diagnostics as get_tripoint.

- **Parameters**
    - `key` (<code>string</code>) — Raw native global storage key.
- **Returns**
    - [<code>CcbVariableTripointReadResult</code>](#ccbvariabletripointreadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_number -->
#### `ccb.services.variables.get_number(owner, key, options)` {#ccbvariablesapi-get_number}

Read an actor, item or vehicle variable directly as a native number, retaining handle validation. Strict reads distinguish type errors from zero/missing; handle errors remain their original error codes.

- **Parameters**
    - `owner` (<code>GameHandle|CcbDialogueParticipant</code>) — Creature, item, vehicle, or computer variable owner.
    - `key` (<code>string</code>) — Raw native storage key.
    - `options` ([<code>CcbVariableNumberReadOptions</code>](#ccbvariablenumberreadoptions), optional) — Value for options.
- **Returns**
    - [<code>CcbVariableNumberReadResult</code>](#ccbvariablenumberreadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_string -->
#### `ccb.services.variables.get_string(owner, key)` {#ccbvariablesapi-get_string}

Read an actor, item, or vehicle variable as the native string type without converting the full stored value through Lua. Preserves native legacy-string conversion and type-mismatch diagnostics; array snapshot limits do not apply.

- **Parameters**
    - `owner` (<code>GameHandle|CcbDialogueParticipant</code>) — Creature, item, vehicle, or computer variable owner.
    - `key` (<code>string</code>) — Native storage key; full byte sequences are preserved.
- **Returns**
    - [<code>CcbVariableStringReadResult</code>](#ccbvariablestringreadresult)

<!-- ccb-lua-function:CcbVariablesApi.get_tripoint -->
#### `ccb.services.variables.get_tripoint(owner, key)` {#ccbvariablesapi-get_tripoint}

Read a stored Native coordinate, retaining legacy-string conversion and type-mismatch diagnostics. Explicit empty values yield the native zero coordinate; incompatible values yield zero with their native diagnostic. Ordinary strings are not parsed as legacy coordinates; unrelated arrays are not traversed or snapshotted.

- **Parameters**
    - `owner` (<code>GameHandle|CcbDialogueParticipant</code>) — Creature, item, vehicle, or computer variable owner; retains handle lifetime checks.
    - `key` (<code>string</code>) — Raw native key; empty, long and embedded-NUL bytes are supported.
- **Returns**
    - [<code>CcbVariableTripointReadResult</code>](#ccbvariabletripointreadresult)

<!-- ccb-lua-function:CcbVariablesApi.remove -->
#### `ccb.services.variables.remove(owner, key, options)` {#ccbvariablesapi-remove}

Perform the remove operation on `CcbVariablesApi`.

- **Parameters**
    - `owner` (<code>GameHandle|CcbDialogueParticipant</code>) — Explicit live variable-owning creature, item, vehicle, or computer talker.
    - `key` (<code>string</code>) — Native actor/item/vehicle/computer storage key; callback-context key limits do not apply.
    - `options` (<code>CcbVariableMutationOptions?</code>) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains removed; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.remove_global -->
#### `ccb.services.variables.remove_global(key, options)` {#ccbvariablesapi-remove_global}

Perform the remove global operation on `CcbVariablesApi`.

- **Parameters**
    - `key` (<code>string</code>) — Native global storage key; callback-context key limits do not apply.
    - `options` (<code>CcbVariableMutationOptions?</code>) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains removed; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.resolve -->
#### `ccb.services.variables.resolve(context, actor, scope, key, participants)` {#ccbvariablesapi-resolve}

For u/npc scope the supplied actor is the owner; scope does not select a dialogue participant. Optional participants select alpha for u and beta for npc, including indirect references. When supplied, an absent participant means missing; otherwise actor remains the explicit owner. All lookup keys, including callback context and var references, use raw native string semantics. Empty, long, ASCII-control and embedded-NUL keys are allowed, including indirect targets.

- **Parameters**
    - `context` (<code>table&lt;string, any&gt;|nil</code>) — Callback data for context/var references.
    - `actor` (<code>GameHandle|CcbDialogueParticipant|nil</code>) — Explicit owner for actor references.
    - `scope` (<code>&#x27;u&#x27;|&#x27;npc&#x27;|&#x27;global&#x27;|&#x27;context&#x27;|&#x27;var&#x27;</code>) — Value for scope.
    - `key` (<code>string</code>) — Raw native storage key for the selected scope.
    - `participants` (<code>{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?</code>) — Value for participants.
- **Returns**
    - [<code>CcbVariableReadResult</code>](#ccbvariablereadresult)

<!-- ccb-lua-function:CcbVariablesApi.set -->
#### `ccb.services.variables.set(owner, key, value, options)` {#ccbvariablesapi-set}

Write phases and an active callback are required for variable mutations. Actor/global nil writes store an empty native value with exists=true; remove deletes the key. Top-level native strings preserve all bytes; strings in arrays remain bounded. Top-level numbers preserve IEEE double values, including infinity and NaN.

- **Parameters**
    - `owner` (<code>GameHandle|CcbDialogueParticipant</code>) — Explicit live variable-owning creature, item, vehicle, or computer talker.
    - `key` (<code>string</code>) — Native actor/item/vehicle/computer storage key; callback-context key limits do not apply.
    - `value` (<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>) — Value for value.
    - `options` (<code>CcbVariableMutationOptions?</code>) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains existed and after; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.set_global -->
#### `ccb.services.variables.set_global(key, value, options)` {#ccbvariablesapi-set_global}

Top-level native strings preserve all bytes; strings in arrays remain bounded. Top-level numbers preserve IEEE double values, including infinity and NaN.

- **Parameters**
    - `key` (<code>string</code>) — Native global storage key; callback-context key limits do not apply.
    - `value` (<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>) — Value for value.
    - `options` (<code>CcbVariableMutationOptions?</code>) — Value for options.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains existed and after; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.set_resolved -->
#### `ccb.services.variables.set_resolved(context, actor, scope, key, value, participants, options)` {#ccbvariablesapi-set_resolved}

For context scope, nil clears the entry; services.types.null retains an empty value. resolve returns exists=true,value=nil for that explicit empty value. Native u/npc/global targets, including var-indirection targets ending there, preserve top-level string bytes. Context writes and nested array strings retain the existing bounded diag-value conversion. All lookup keys, including callback context and var references, use raw native string semantics. Empty, long, ASCII-control and embedded-NUL keys are allowed, including indirect targets. When include_before is false, the prior snapshot is omitted for every scope, including context.

- **Parameters**
    - `context` (<code>table&lt;string, any&gt;|nil</code>) — Value for context.
    - `actor` (<code>GameHandle|CcbDialogueParticipant|nil</code>) — Explicit owner, including indirect actor references.
    - `scope` (<code>&#x27;u&#x27;|&#x27;npc&#x27;|&#x27;global&#x27;|&#x27;context&#x27;|&#x27;var&#x27;</code>) — Value for scope.
    - `key` (<code>string</code>) — Raw native storage key for the selected scope.
    - `value` (<code>boolean|number|string|TripointCoord|NullValue|any[]|nil</code>) — Value for value.
    - `participants` (<code>{alpha: (GameHandle|CcbDialogueParticipant)?, beta: (GameHandle|CcbDialogueParticipant)?}?</code>) — Same participant selection as resolve.
    - `options` (<code>CcbVariableMutationOptions?</code>) — Same snapshot behavior as set/remove. If passing options without participants, pass nil for participants.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult) — result `value` contains existed and after; before is present by default and omitted when include_before=false.

<!-- ccb-lua-function:CcbVariablesApi.set_string_notifying -->
#### `ccb.services.variables.set_string_notifying(character, key, value)` {#ccbvariablesapi-set_string_notifying}

Store a native Character string and emit its variable-changed event during a writable callback.

- **Parameters**
    - `character` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact live Character.
    - `key` (<code>string</code>) — Raw native storage key.
    - `value` (<code>string</code>) — Value for value.
- **Returns**
    - Nothing (side-effect only)

### `ccb.services.enums` {#ccbenumsapi}

<!-- ccb-lua-class:CcbEnumsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16278)

Data structure for ccb enums api.

**Functions & Methods (5):**

<!-- ccb-lua-function:CcbEnumsApi.describe -->
#### `ccb.services.enums.describe(kind)` {#ccbenumsapi-describe}

Perform the describe operation on `CcbEnumsApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Native enum kind name.
- **Returns**
    - <code>table</code> — Detached descriptor for the enum kind.

<!-- ccb-lua-function:CcbEnumsApi.has -->
#### `ccb.services.enums.has(kind, name)` {#ccbenumsapi-has}

Perform the has operation on `CcbEnumsApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Native enum kind name.
    - `name` (<code>string</code>) — Enum value name to test.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbEnumsApi.kinds -->
#### `ccb.services.enums.kinds()` {#ccbenumsapi-kinds}

Perform the kinds operation on `CcbEnumsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Supported native enum kind names.

<!-- ccb-lua-function:CcbEnumsApi.value -->
#### `ccb.services.enums.value(kind, name)` {#ccbenumsapi-value}

Perform the value operation on `CcbEnumsApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Native enum kind name.
    - `name` (<code>string</code>) — Enum value name.
- **Returns**
    - [<code>GameEnum</code>](entrypoint-and-core.md#gameenum)

<!-- ccb-lua-function:CcbEnumsApi.values -->
#### `ccb.services.enums.values(kind, offset, limit)` {#ccbenumsapi-values}

Perform the values operation on `CcbEnumsApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Native enum kind name.
    - `offset` (<code>integer</code>, optional) — Non-negative page offset.
    - `limit` (<code>integer</code>, optional) — Bounded page limit.
- **Returns**
    - <code>table</code> — Detached bounded page of enum value names.

### `ccb.services.types` {#ccbtypesapi}

<!-- ccb-lua-class:CcbTypesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19085)

Data structure for ccb types api.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>null</code> | [<code>NullValue</code>](entrypoint-and-core.md#nullvalue) | Immutable empty value retained across scalar payloads and saves. |

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbTypesApi.id -->
#### `ccb.services.types.id(kind, value)` {#ccbtypesapi-id}

Construct a typed ID; use is_valid() to inspect whether its definition exists.

- **Parameters**
    - `kind` (<code>string</code>) — Supported native ID kind.
    - `value` (<code>string</code>) — Stable ID text.
- **Returns**
    - [<code>GameId</code>](entrypoint-and-core.md#gameid)
- **Example** (Build a validated typed GameId)

  ```lua
  local ccb = require("ccb")
  -- Build typed GameIds for an item type and an effect type
  local item_id = ccb.services.types.id("itype", "scrap")
  local eff_id = ccb.services.types.id("effect_type", "poison")
  ```

<!-- ccb-lua-function:CcbTypesApi.id_kinds -->
#### `ccb.services.types.id_kinds()` {#ccbtypesapi-id_kinds}

Perform the id kinds operation on `CcbTypesApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Supported native ID kinds.

### `ccb.services.registry` {#ccbregistryapi}

<!-- ccb-lua-class:CcbRegistryApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20863</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20863)

Data structure for ccb registry api.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>definitions</code> | [<code>CcbRegistryDefinitionsApi</code>](#ccbregistrydefinitionsapi) | Configuration field for definitions. |

**Functions & Methods (5):**

<!-- ccb-lua-function:CcbRegistryApi.get -->
#### `ccb.services.registry.get(kind, id)` {#ccbregistryapi-get}

Perform the get operation on `CcbRegistryApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Value for kind.
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>CcbRegistryRawSnapshot?</code> — snapshot

<!-- ccb-lua-function:CcbRegistryApi.kinds -->
#### `ccb.services.registry.kinds()` {#ccbregistryapi-kinds}

Perform the kinds operation on `CcbRegistryApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Supported raw registry kind names.

<!-- ccb-lua-function:CcbRegistryApi.list -->
#### `ccb.services.registry.list(kind, options)` {#ccbregistryapi-list}

Perform the list operation on `CcbRegistryApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Value for kind.
    - `options` ([<code>CcbRegistryQuery</code>](#ccbregistryquery), optional) — Value for options.
- **Returns**
    - <code>table</code> — page Item entries include `book_skill` when `details` is true and the book teaches a skill.

<!-- ccb-lua-function:CcbRegistryApi.monster_default_faction -->
#### `ccb.services.registry.monster_default_faction(id)` {#ccbregistryapi-monster_default_faction}

Read the native monster definition's default faction as raw text. Unknown IDs retain the native factory diagnostic and fallback definition.

- **Parameters**
    - `id` (<code>string</code>) — Raw monster ID, including empty, NUL-containing and long names; no snapshot ID validation.
- **Returns**
    - <code>string</code> — faction Native default faction ID text.

<!-- ccb-lua-function:CcbRegistryApi.revision -->
#### `ccb.services.registry.revision()` {#ccbregistryapi-revision}

Perform the revision operation on `CcbRegistryApi`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code> — Monotonic registry revision counter.

### `CcbRegistryDefinitionsApi` {#ccbregistrydefinitionsapi}

<!-- ccb-lua-class:CcbRegistryDefinitionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20837</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20837)

Data structure for ccb registry definitions api.

**Functions & Methods (6):**

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.describe -->
#### `CcbRegistryDefinitionsApi.describe(kind)` {#ccbregistrydefinitionsapi-describe}

Perform the describe operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Supported typed GameId definition kind.
- **Returns**
    - <code>table</code> — Detached descriptor for the definition kind.

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.exists -->
#### `CcbRegistryDefinitionsApi.exists(id)` {#ccbregistrydefinitionsapi-exists}

Perform the exists operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Value for id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.get -->
#### `CcbRegistryDefinitionsApi.get(id)` {#ccbregistrydefinitionsapi-get}

Perform the get operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - `id` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — Value for id.
- **Returns**
    - <code>CcbRegistryTypedSnapshot?</code> — snapshot

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.kinds -->
#### `CcbRegistryDefinitionsApi.kinds()` {#ccbregistrydefinitionsapi-kinds}

Perform the kinds operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Supported typed GameId definition kinds.

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.list -->
#### `CcbRegistryDefinitionsApi.list(kind, options)` {#ccbregistrydefinitionsapi-list}

Perform the list operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - `kind` (<code>string</code>) — Value for kind.
    - `options` ([<code>CcbRegistryQuery</code>](#ccbregistryquery), optional) — Value for options.
- **Returns**
    - <code>table</code> — page Item entries include `book_skill` when `details` is true and the book teaches a skill.

<!-- ccb-lua-function:CcbRegistryDefinitionsApi.revision -->
#### `CcbRegistryDefinitionsApi.revision()` {#ccbregistrydefinitionsapi-revision}

Perform the revision operation on `CcbRegistryDefinitionsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code> — Monotonic registry revision counter.

### `ccb.services.serde` {#ccbserdeapi}

<!-- ccb-lua-class:CcbSerdeApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16341</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16341)

Data structure for ccb serde api.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>format</code> | <code>string</code> | Serialization format identifier (`'ccb_lua_value'`). |
| <code>version</code> | <code>integer</code> | Serialization format version. |
| <code>max_bytes</code> | <code>integer</code> | Maximum serialized document size in bytes. |
| <code>max_depth</code> | <code>integer</code> | Maximum table nesting depth. |
| <code>max_nodes</code> | <code>integer</code> | Maximum total serialized value nodes. |
| <code>max_table_entries</code> | <code>integer</code> | Maximum entries in one serialized table. |

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbSerdeApi.decode -->
#### `ccb.services.serde.decode(input)` {#ccbserdeapi-decode}

Perform the decode operation on `CcbSerdeApi`.

- **Parameters**
    - `input` (<code>string</code>) — Serialized document produced by `services.serde.encode`.
- **Returns**
    - <code>CcbLuaValue</code> — Decoded Lua/Platform value.

<!-- ccb-lua-function:CcbSerdeApi.encode -->
#### `ccb.services.serde.encode(value)` {#ccbserdeapi-encode}

Perform the encode operation on `CcbSerdeApi`.

- **Parameters**
    - `value` (<code>CcbLuaValue</code>) — Detached Lua/Platform value to serialize.
- **Returns**
    - <code>string</code> — Deterministic serialized representation.

<!-- ccb-lua-function:CcbSerdeApi.types -->
#### `ccb.services.serde.types()` {#ccbserdeapi-types}

Perform the types operation on `CcbSerdeApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Supported serializable Platform value type names.

### `ccb.services.mods` {#ccbmodsapi}

<!-- ccb-lua-class:CcbModsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16318</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16318)

Data structure for ccb mods api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbModsApi.active -->
#### `ccb.services.mods.active()` {#ccbmodsapi-active}

Perform the active operation on `CcbModsApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Active mod identifiers in load order.

<!-- ccb-lua-function:CcbModsApi.is_active -->
#### `ccb.services.mods.is_active(id)` {#ccbmodsapi-is_active}

Perform the is active operation on `CcbModsApi`.

- **Parameters**
    - `id` (<code>string</code>) — Mod identifier.
- **Returns**
    - <code>boolean</code>

### `ccb.services.options` {#ccboptionsapi}

<!-- ccb-lua-class:CcbOptionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16328)

Data structure for ccb options api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbOptionsApi.get -->
#### `ccb.services.options.get(name)` {#ccboptionsapi-get}

Perform the get operation on `CcbOptionsApi`.

- **Parameters**
    - `name` (<code>string</code>) — Native option key name.
- **Returns**
    - <code>string</code> — Serialized native option value.

### `ccb.services.safety` {#ccbsafetyapi}

<!-- ccb-lua-class:CcbSafetyApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16335)

Data structure for ccb safety api.

**Functions & Methods (1):**

<!-- ccb-lua-function:CcbSafetyApi.snapshot -->
#### `ccb.services.safety.snapshot()` {#ccbsafetyapi-snapshot}

Perform the snapshot operation on `CcbSafetyApi`.

- **Parameters**
    - None
- **Returns**
    - <code>table</code> — Detached safe-mode and danger-state snapshot.

### `ccb.services.messages` {#ccbplatformmessagesapi}

<!-- ccb-lua-class:CcbPlatformMessagesApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7668</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7668)

Data structure for ccb platform messages api.

**Functions & Methods (4):**

<!-- ccb-lua-function:CcbPlatformMessagesApi.add -->
#### `ccb.services.messages.add(message, type)` {#ccbplatformmessagesapi-add}

Perform the add operation on `CcbPlatformMessagesApi`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
    - `type` (<code>CcbPlatformMessageType</code>, optional) — One of the native message severity names; defaults to neutral.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_from_outdoors -->
#### `ccb.services.messages.add_from_outdoors(message, type)` {#ccbplatformmessagesapi-add_from_outdoors}

Perform the add from outdoors operation on `CcbPlatformMessagesApi`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
    - `type` (<code>CcbPlatformMessageType</code>, optional) — Value for type.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformMessagesApi.add_if_audible -->
#### `ccb.services.messages.add_if_audible(message, type)` {#ccbplatformmessagesapi-add_if_audible}

Perform the add if audible operation on `CcbPlatformMessagesApi`.

- **Parameters**
    - `message` (<code>string</code>) — Value for message.
    - `type` (<code>CcbPlatformMessageType</code>, optional) — Value for type.
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformMessagesApi.recent -->
#### `ccb.services.messages.recent(limit)` {#ccbplatformmessagesapi-recent}

Perform the recent operation on `CcbPlatformMessagesApi`.

- **Parameters**
    - `limit` (<code>integer</code>, optional) — Maximum recent message entries to return.
- **Returns**
    - <code>table</code> — Detached recent message history entries.

### `ccb.services.sound` {#ccbplatformsoundapi}

<!-- ccb-lua-class:CcbPlatformSoundApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7712</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7712)

Data structure for ccb platform sound api.

**Functions & Methods (6):**

<!-- ccb-lua-function:CcbPlatformSoundApi.channels -->
#### `ccb.services.sound.channels()` {#ccbplatformsoundapi-channels}

Perform the channels operation on `CcbPlatformSoundApi`.

- **Parameters**
    - None
- **Returns**
    - <code>string[]</code> — Supported ambient sound channel names.

<!-- ccb-lua-function:CcbPlatformSoundApi.emit -->
#### `ccb.services.sound.emit(position, volume, category, description, ambient, id, variant)` {#ccbplatformsoundapi-emit}

Talker tags are not interpolated by this service.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Loaded absolute map-square position.
    - `volume` (<code>integer</code>) — Native gameplay sound volume, 0..1000.
    - `category` (<code>CcbPlatformSoundCategory</code>) — Native gameplay sound category.
    - `description` (<code>string</code>) — Already localized caption; non-NUL and at most 4096 bytes.
    - `ambient` (<code>boolean</code>, optional) — Whether the sound is ambient; defaults to false.
    - `id` (<code>string</code>, optional) — Optional native sound-effect id, 1..128 bytes.
    - `variant` (<code>string</code>, optional) — Optional native variant id, 1..128 bytes.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformSoundApi.play -->
#### `ccb.services.sound.play(id, variant, volume, options)` {#ccbplatformsoundapi-play}

Perform the play operation on `CcbPlatformSoundApi`.

- **Parameters**
    - `id` (<code>string</code>) — Native sound-effect id, 1..128 bytes.
    - `variant` (<code>string</code>) — Native variant id, 1..128 bytes.
    - `volume` (<code>integer</code>) — Playback volume, 0..128.
    - `options` ([<code>CcbSoundPlayOptions</code>](#ccbsoundplayoptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformSoundApi.play_ambient -->
#### `ccb.services.sound.play_ambient(id, variant, volume, options)` {#ccbplatformsoundapi-play_ambient}

Perform the play ambient operation on `CcbPlatformSoundApi`.

- **Parameters**
    - `id` (<code>string</code>) — Native ambient sound-effect id, 1..128 bytes.
    - `variant` (<code>string</code>) — Native variant id, 1..128 bytes.
    - `volume` (<code>integer</code>) — Playback volume, 0..128.
    - `options` ([<code>CcbSoundAmbientOptions</code>](#ccbsoundambientoptions), optional) — Value for options.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformSoundApi.play_from_outdoors -->
#### `ccb.services.sound.play_from_outdoors(id, variant, volume)` {#ccbplatformsoundapi-play_from_outdoors}

Below-surface playback uses the Platform positive-depth probability gate. The audio-only random direction uses this Platform runtime's RNG and does not preserve the native RNG sequence.

- **Parameters**
    - `id` (<code>string</code>) — Native sound-effect id, 1..128 bytes.
    - `variant` (<code>string</code>) — Native variant id, 1..128 bytes.
    - `volume` (<code>integer</code>, optional) — Playback volume, 0..128; omission uses 80.
- **Returns**
    - <code>boolean</code> — Whether playback passed the service gates; this does not confirm backend audio output.

<!-- ccb-lua-function:CcbPlatformSoundApi.play_if_audible -->
#### `ccb.services.sound.play_if_audible(id, variant, volume, native_direction)` {#ccbplatformsoundapi-play_if_audible}

Perform the play if audible operation on `CcbPlatformSoundApi`.

- **Parameters**
    - `id` (<code>string</code>) — Native sound-effect id, 1..128 bytes.
    - `variant` (<code>string</code>) — Native variant id, 1..128 bytes.
    - `volume` (<code>integer</code>, optional) — Playback volume, 0..128; omission uses 80.
    - `native_direction` (<code>boolean</code>, optional) — Draw the playback direction from the shared native RNG when true. Defaults to the Mod's RNG.
- **Returns**
    - <code>boolean</code> — Whether playback passed the player's hearing gate; this does not confirm backend audio output.

### `ccb.services.tileset` {#ccbplatformtilesetapi}

<!-- ccb-lua-class:CcbPlatformTilesetApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7797</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7797)

Data structure for ccb platform tileset api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbPlatformTilesetApi.limits -->
#### `ccb.services.tileset.limits()` {#ccbplatformtilesetapi-limits}

Perform the limits operation on `CcbPlatformTilesetApi`.

- **Parameters**
    - None
- **Returns**
    - <code>any</code>

<!-- ccb-lua-function:CcbPlatformTilesetApi.register -->
#### `ccb.services.tileset.register(descriptor)` {#ccbplatformtilesetapi-register}

Tiles and subtiles in `descriptor` accept optional `subtile_scale? boolean` alongside `rotates`, `multitile`, `animated`, `height_3d`, `fg`, `bg`, `additional_tiles`.

- **Parameters**
    - `descriptor` (<code>table</code>) — Value for descriptor.
- **Returns**
    - <code>any</code>

### `ccb.services.gameplay` {#ccbplatformgameplayapi}

<!-- ccb-lua-class:CcbPlatformGameplayApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20317</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20317)

Data structure for ccb platform gameplay api.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strings</code> | [<code>CcbPlatformStringPredicates</code>](#ccbplatformstringpredicates) | Configuration field for strings. |
| <code>mods</code> | [<code>CcbPlatformModQueries</code>](#ccbplatformmodqueries) | Configuration field for mods. |
| <code>environment</code> | [<code>CcbPlatformEnvironmentQueries</code>](#ccbplatformenvironmentqueries) | Configuration field for environment. |
| <code>options</code> | [<code>CcbPlatformGameplayOptionsApi</code>](#ccbplatformgameplayoptionsapi) | Configuration field for options. |

### `CcbPlatformGameplayOptionsApi` {#ccbplatformgameplayoptionsapi}

<!-- ccb-lua-class:CcbPlatformGameplayOptionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7631)

Data structure for ccb platform gameplay options api.

**Functions & Methods (5):**

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get -->
#### `CcbPlatformGameplayOptionsApi.get(id)` {#ccbplatformgameplayoptionsapi-get}

Perform the get operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (<code>string</code>) — Existing or unknown bounded native option name.
- **Returns**
    - <code>CcbGameplayOptionSnapshot?</code> — Nil when the option is unknown.

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_number -->
#### `CcbPlatformGameplayOptionsApi.get_number(id)` {#ccbplatformgameplayoptionsapi-get_number}

Perform the get number operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (<code>string</code>) — Raw native option name.
- **Returns**
    - <code>number</code> — Native numeric value, including integer and boolean conversions. Unknown or incompatible options use native diagnostics and defaults.

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.get_string -->
#### `CcbPlatformGameplayOptionsApi.get_string(id)` {#ccbplatformgameplayoptionsapi-get_string}

Perform the get string operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (<code>string</code>) — Raw native option name passed through without validation.
- **Returns**
    - <code>string</code> — Native string slot; unknown names and non-string types retain native diagnostics.

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.has -->
#### `CcbPlatformGameplayOptionsApi.has(id)` {#ccbplatformgameplayoptionsapi-has}

Perform the has operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformGameplayOptionsApi.value -->
#### `CcbPlatformGameplayOptionsApi.value(id)` {#ccbplatformgameplayoptionsapi-value}

Perform the value operation on `CcbPlatformGameplayOptionsApi`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>string?</code> — Native serialized value, or nil for an unknown option.

### `CcbPlatformEnvironmentQueries` {#ccbplatformenvironmentqueries}

<!-- ccb-lua-class:CcbPlatformEnvironmentQueries -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7612</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7612)

Data structure for ccb platform environment queries.

**Functions & Methods (19):**

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.add_field_area -->
#### `CcbPlatformEnvironmentQueries.add_field_area(position, field_id, options)` {#ccbplatformenvironmentqueries-add_field_area}

Placement uses only the active map's existing submaps and does not load maps or z-levels. Radius is capped at 32767 for bounded integer distance; larger legacy radii remain TODO.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center; native field placement considers exactly this z-level.
    - `field_id` (<code>string</code>) — Field type id; unknown ids return 0 without placement.
    - `options` ([<code>CcbPlatformFieldAreaOptions</code>](services-world.md#ccbplatformfieldareaoptions), optional) — Value for options.
- **Returns**
    - <code>integer</code> — accepted_squares Number of current-map squares whose native map::add_field call succeeded.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.clear_saved_dimension -->
#### `CcbPlatformEnvironmentQueries.clear_saved_dimension(dimension)` {#ccbplatformenvironmentqueries-clear_saved_dimension}

Perform the clear saved dimension operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `dimension` (<code>string</code>) — Value for dimension.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.dimension -->
#### `CcbPlatformEnvironmentQueries.dimension()` {#ccbplatformenvironmentqueries-dimension}

Perform the dimension operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - None
- **Returns**
    - <code>string</code> — dimension_id Stable id of the currently active dimension.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.field_exists -->
#### `CcbPlatformEnvironmentQueries.field_exists(position, field_id, alive_only)` {#ccbplatformenvironmentqueries-field_exists}

Perform the field exists operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate.
    - `field_id` (<code>string</code>) — Bounded non-empty field type id.
    - `alive_only` (<code>boolean</code>, optional) — Defaults to true. Pass false to also inspect entries awaiting field cleanup.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_has_flag -->
#### `CcbPlatformEnvironmentQueries.furniture_has_flag(position, flag)` {#ccbplatformenvironmentqueries-furniture_has_flag}

positions return false.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate inside the active map.
    - `flag` (<code>string</code>) — Bounded non-empty furniture flag id; unknown ids and out-of-bounds
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.furniture_id -->
#### `CcbPlatformEnvironmentQueries.furniture_id(position)` {#ccbplatformenvironmentqueries-furniture_id}

(mirrors the legacy map_furniture_id handler, so out-of-bounds resolves to the null furniture id).

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate; no inbounds gate
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_divable -->
#### `CcbPlatformEnvironmentQueries.is_divable(position)` {#ccbplatformenvironmentqueries-is_divable}

Check for swimmable deep water using the native map's terrain and furniture flags.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_indoor_tile -->
#### `CcbPlatformEnvironmentQueries.is_indoor_tile(position)` {#ccbplatformenvironmentqueries-is_indoor_tile}

returns false (mirroring the legacy map_is_outside handler).

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate; out-of-bounds
- **Returns**
    - <code>boolean</code> — True when the tile is indoors or under cover.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_night -->
#### `CcbPlatformEnvironmentQueries.is_night()` {#ccbplatformenvironmentqueries-is_night}

the legacy EOC "is_day" state); ordinary Lua code may negate it directly.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code> — is_night True while the sun is at or below civil dawn (i.e. it is not

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_outside -->
#### `CcbPlatformEnvironmentQueries.is_outside(position)` {#ccbplatformenvironmentqueries-is_outside}

Perform the is outside operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate; out-of-bounds positions return true, matching map::is_outside.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.is_passable -->
#### `CcbPlatformEnvironmentQueries.is_passable(position)` {#ccbplatformenvironmentqueries-is_passable}

Perform the is passable operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate.
- **Returns**
    - <code>boolean</code> — Native map passability, including furniture.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.line_of_sight -->
#### `CcbPlatformEnvironmentQueries.line_of_sight(from, to, range, with_fields)` {#ccbplatformenvironmentqueries-line_of_sight}

Perform the line of sight operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `from` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate; the source may be outside the active map.
    - `to` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate; map::sees returns false when the target is outside the active map.
    - `range` (<code>number</code>) — Finite value whose truncation toward zero fits native int. A negative native range disables the distance limit.
    - `with_fields` (<code>boolean</code>, optional) — Defaults to true; false ignores fields when checking transparency.
- **Returns**
    - <code>boolean</code> — visible

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.marlossify -->
#### `CcbPlatformEnvironmentQueries.marlossify(position)` {#ccbplatformenvironmentqueries-marlossify}

Apply native Marloss fungal spread at this tile, including its game RNG draws.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.safe_mode_dangerous -->
#### `CcbPlatformEnvironmentQueries.safe_mode_dangerous(direction)` {#ccbplatformenvironmentqueries-safe_mode_dangerous}

direction dangerous (mirrors the legacy u_safe_mode_trigger handler).

- **Parameters**
    - `direction` (<code>string</code>) — One of N/NE/E/SE/S/SW/W/NW (cardinal direction).
- **Returns**
    - <code>boolean</code> — Whether the avatar's safe-mode visibility marks that

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_furniture -->
#### `CcbPlatformEnvironmentQueries.set_furniture(position, furniture_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_furniture}

Only squares on the requested z-level are considered. Without z-level support, native map setters resolve legal non-current z writes against the active map storage. The call does not load maps or generate map data.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center with z inside native map bounds; out-of-bounds z returns 0. set_furniture never infers a position from an EOC alpha/beta talker.
    - `furniture_id` (<code>string</code>) — Registered furniture id; use f_null to clear furniture.
    - `radius` (<code>number</code>, optional) — Defaults to 1. Finite value truncated toward zero; the result must be in 0..32767 map squares. The native EOC parser has no explicit upper bound, but larger circles can overflow its integer distance calculation.
    - `square` (<code>boolean</code>, optional) — Defaults to false; false uses the native circle rule trig_dist < radius + 0.5, true uses a square.
    - `avoid_creatures` (<code>boolean</code>, optional) — Defaults to false; true skips squares containing a creature, matching map::furn_set.
- **Returns**
    - <code>integer</code> — accepted_squares Number of current-map squares whose furn_set call succeeded, including unchanged furniture.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_terrain -->
#### `CcbPlatformEnvironmentQueries.set_terrain(position, terrain_id, radius, square, avoid_creatures)` {#ccbplatformenvironmentqueries-set_terrain}

Only squares on the requested z-level are considered. Without z-level support, native map setters resolve legal non-current z writes against the active map storage. The call does not load maps or generate map data.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center with z inside native map bounds; out-of-bounds z returns 0. set_terrain never infers a position from an EOC alpha/beta talker.
    - `terrain_id` (<code>string</code>) — Registered terrain id.
    - `radius` (<code>number</code>, optional) — Defaults to 1. Finite value truncated toward zero; the result must be in 0..32767 map squares. Larger radii can overflow native integer distance calculations.
    - `square` (<code>boolean</code>, optional) — Defaults to false; false uses the native circle rule trig_dist < radius + 0.5, true uses a square.
    - `avoid_creatures` (<code>boolean</code>, optional) — Defaults to false; true skips squares containing a creature, matching map::ter_set.
- **Returns**
    - <code>integer</code> — changed_squares Number of current-map squares whose terrain changed.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.set_trap_area -->
#### `CcbPlatformEnvironmentQueries.set_trap_area(position, trap_id, radius, square)` {#ccbplatformenvironmentqueries-set_trap_area}

The call uses only active-map coordinates and never loads maps or submaps. It preserves the requested z-level and native setter behavior; out-of-map XY candidates are skipped because map::trap_set silently ignores them. The string is not length-limited or NUL-filtered.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square center; out-of-bounds z returns 0.
    - `trap_id` (<code>string</code>) — Native trap-id string. tr_null clears a placed trap; unknown byte strings retain native invalid-ID diagnostics and null-id fallback.
    - `radius` (<code>number</code>, optional) — Defaults to 1 and truncates toward zero like the native double-to-int conversion. The truncated value must fit a native int and center +/- radius must remain within native iterator arithmetic. Circle mode supports -46340..46340 because native trig_dist squares int coordinate differences; square mode may use larger native-safe radii.
    - `square` (<code>boolean</code>, optional) — Defaults to false; false uses native trig_dist < radius + 0.5, true uses a square. Negative radii visit no squares in either mode.
- **Returns**
    - <code>integer</code> — attempted_squares Number of in-map map::trap_set calls, including same-id resets and attempts refused by built-in terrain traps.

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_has_flag -->
#### `CcbPlatformEnvironmentQueries.terrain_has_flag(position, flag)` {#ccbplatformenvironmentqueries-terrain_has_flag}

Perform the terrain has flag operation on `CcbPlatformEnvironmentQueries`.

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate.
    - `flag` (<code>string</code>) — Bounded non-empty terrain flag id.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:CcbPlatformEnvironmentQueries.terrain_id -->
#### `CcbPlatformEnvironmentQueries.terrain_id(position)` {#ccbplatformenvironmentqueries-terrain_id}

(mirrors the legacy map_terrain_id handler, so out-of-bounds resolves to the null terrain id).

- **Parameters**
    - `position` ([<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)) — Absolute map-square coordinate; no inbounds gate
- **Returns**
    - <code>string</code>

### `CcbPlatformModQueries` {#ccbplatformmodqueries}

<!-- ccb-lua-class:CcbPlatformModQueries -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:16581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16581)

Data structure for ccb platform mod queries.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbPlatformModQueries.is_active_in_world -->
#### `CcbPlatformModQueries.is_active_in_world(mod_id)` {#ccbplatformmodqueries-is_active_in_world}

Perform the is active in world operation on `CcbPlatformModQueries`.

- **Parameters**
    - `mod_id` (<code>string</code>) — Bounded non-empty native Mod id; `dda` is treated as the `ccb` core alias.
- **Returns**
    - <code>boolean</code> — True only when the canonical ID appears in the world's active Mod order.

<!-- ccb-lua-function:CcbPlatformModQueries.is_loaded -->
#### `CcbPlatformModQueries.is_loaded(mod_id)` {#ccbplatformmodqueries-is_loaded}

Perform the is loaded operation on `CcbPlatformModQueries`.

- **Parameters**
    - `mod_id` (<code>string</code>) — Value for mod id.
- **Returns**
    - <code>boolean</code> — loaded Includes active Lua-first Platform Mods and the world's active Mod order.

<!-- ccb-lua-function:CcbPlatformModQueries.load_order -->
#### `CcbPlatformModQueries.load_order(id)` {#ccbplatformmodqueries-load_order}

Perform the load order operation on `CcbPlatformModQueries`.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - <code>any</code>

### `CcbPlatformStringPredicates` {#ccbplatformstringpredicates}

<!-- ccb-lua-class:CcbPlatformStringPredicates -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20187</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20187)

Data structure for ccb platform string predicates.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbPlatformStringPredicates.all_equal -->
#### `CcbPlatformStringPredicates.all_equal(values)` {#ccbplatformstringpredicates-all_equal}

Perform the all equal operation on `CcbPlatformStringPredicates`.

- **Parameters**
    - `values` (<code>string[]</code>) — At least one string.
- **Returns**
    - <code>boolean</code> — all_match

<!-- ccb-lua-function:CcbPlatformStringPredicates.any_equal -->
#### `CcbPlatformStringPredicates.any_equal(values)` {#ccbplatformstringpredicates-any_equal}

Perform the any equal operation on `CcbPlatformStringPredicates`.

- **Parameters**
    - `values` (<code>string[]</code>) — At least two strings.
- **Returns**
    - <code>boolean</code> — duplicate_found

## Option & Snapshot Tables (20)

#### `CcbGameplayOptionSnapshot` {#ccbgameplayoptionsnapshot}

<!-- ccb-lua-class:CcbGameplayOptionSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7618</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7618)

Data structure for ccb gameplay option snapshot.

**Fields (10):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |
| <code>type</code> | <code>string</code> | Native option type, such as string_select, string_input, bool, int, or float. |
| <code>value</code> | <code>string</code> | Native serialized value; not the localized display text. |
| <code>display_value</code> | <code>string</code> | Localized value shown to players. |
| <code>default_value</code> | <code>string</code> | Native default description. |
| <code>name</code> | <code>string</code> | Localized menu text. |
| <code>description</code> | <code>string</code> | Localized tooltip. |
| <code>page</code> | <code>string</code> | Native options page. |
| <code>hidden</code> | <code>boolean</code> | Boolean flag for hidden. |
| <code>prerequisite_satisfied</code> | <code>boolean</code> | Boolean flag for prerequisite satisfied. |

#### `CcbRegistryQuery` {#ccbregistryquery}

<!-- ccb-lua-class:CcbRegistryQuery -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20816</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20816)

Data structure for ccb registry query.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | Integer value for offset. |
| <code>limit?</code> | <code>integer</code> | Integer value for limit. |
| <code>query?</code> | <code>string</code> | String or ID for query. |
| <code>details?</code> | <code>boolean</code> | Boolean flag for details. |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | Default id; native retains registry enumeration order before filtering and pagination. |

#### `CcbRegistryRawSnapshot` {#ccbregistryrawsnapshot}

<!-- ccb-lua-class:CcbRegistryRawSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20828) · **Inherits:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

Data structure for ccb registry raw snapshot.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | String or ID for id. |

#### `CcbRegistrySnapshot` {#ccbregistrysnapshot}

<!-- ccb-lua-class:CcbRegistrySnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20823</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20823)

Data structure for ccb registry snapshot.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>string</code> | String or ID for kind. |
| <code>name?</code> | <code>string</code> | String or ID for name. |
| <code>book_skill?</code> | <code>string</code> | Raw skill ID, present only for books that teach a skill. |

#### `CcbRegistryTypedSnapshot` {#ccbregistrytypedsnapshot}

<!-- ccb-lua-class:CcbRegistryTypedSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20831</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20831) · **Inherits:** [<code>CcbRegistrySnapshot</code>](#ccbregistrysnapshot)

Data structure for ccb registry typed snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | Typed game ID for id. |
| <code>value</code> | <code>string</code> | String or ID for value. |
| <code>valid</code> | <code>true</code> | Configuration field for valid. |
| <code>detail_level</code> | <code>&quot;snapshot&quot;&#124;&quot;identity&quot;</code> | Configuration field for detail level. |

#### `CcbSoundAmbientOptions` {#ccbsoundambientoptions}

<!-- ccb-lua-class:CcbSoundAmbientOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7706</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7706)

Data structure for ccb sound ambient options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>channel?</code> | <code>string</code> | Ambient channel id from `services.sound.channels()`. |
| <code>fade_in_ms?</code> | <code>integer</code> | Fade-in duration in milliseconds. |
| <code>pitch?</code> | <code>number</code> | Playback pitch multiplier. |
| <code>loops?</code> | <code>integer</code> | Loop count. |

#### `CcbSoundPlayOptions` {#ccbsoundplayoptions}

<!-- ccb-lua-class:CcbSoundPlayOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:7701</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7701)

Data structure for ccb sound play options.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>angle_degrees?</code> | <code>number</code> | Optional playback angle in degrees. |
| <code>pitch_min?</code> | <code>number</code> | Minimum random pitch multiplier. |
| <code>pitch_max?</code> | <code>number</code> | Maximum random pitch multiplier. |

#### `CcbTimeSnapshot` {#ccbtimesnapshot}

<!-- ccb-lua-class:CcbTimeSnapshot -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:20637</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20637)

Data structure for ccb time snapshot.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>turn</code> | <code>integer</code> | Integer value for turn. |
| <code>year</code> | <code>integer</code> | Integer value for year. |
| <code>season_id</code> | <code>string</code> | String or ID for season id. |
| <code>season_name</code> | <code>string</code> | String or ID for season name. |

#### `CcbVariableCopyResult` {#ccbvariablecopyresult}

<!-- ccb-lua-class:CcbVariableCopyResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19118</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19118) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable copy result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableCopyValue</code>](#ccbvariablecopyvalue) | Configuration field for value. |

#### `CcbVariableCopyValue` {#ccbvariablecopyvalue}

<!-- ccb-lua-class:CcbVariableCopyValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19114)

Data structure for ccb variable copy value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>source_exists</code> | <code>boolean</code> | Boolean flag for source exists. |
| <code>destination_existed</code> | <code>boolean</code> | Boolean flag for destination existed. |

#### `CcbVariableMutationOptions` {#ccbvariablemutationoptions}

<!-- ccb-lua-class:CcbVariableMutationOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19105)

Data structure for ccb variable mutation options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>include_before?</code> | <code>boolean</code> | Include the prior value in the result (default true). False omits `value.before` and skips converting the prior value to Lua. |

#### `CcbVariableNumberReadOptions` {#ccbvariablenumberreadoptions}

<!-- ccb-lua-class:CcbVariableNumberReadOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19199)

Data structure for ccb variable number read options.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>strict?</code> | <code>boolean</code> | Default false. True returns a variable_type_mismatch error for incompatible stored types, preserving valid zero and missing keys. |

#### `CcbVariableNumberReadResult` {#ccbvariablenumberreadresult}

<!-- ccb-lua-class:CcbVariableNumberReadResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19196</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19196) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable number read result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableNumberReadValue</code>](#ccbvariablenumberreadvalue) | Configuration field for value. |

#### `CcbVariableNumberReadValue` {#ccbvariablenumberreadvalue}

<!-- ccb-lua-class:CcbVariableNumberReadValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19192</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19192)

Data structure for ccb variable number read value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected native storage key is present. |
| <code>value?</code> | <code>number</code> | Native numeric read; explicit empty values yield zero, missing keys yield nil. |

#### `CcbVariableReadResult` {#ccbvariablereadresult}

<!-- ccb-lua-class:CcbVariableReadResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19102) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable read result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableReadValue</code>](#ccbvariablereadvalue) | Configuration field for value. |

#### `CcbVariableReadValue` {#ccbvariablereadvalue}

<!-- ccb-lua-class:CcbVariableReadValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19098</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19098)

Data structure for ccb variable read value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the requested variable is present. |
| <code>value?</code> | <code>any</code> | Stored value; empty array slots use NullValue. Top-level empty and missing values are nil; use exists to distinguish. |

#### `CcbVariableStringReadResult` {#ccbvariablestringreadresult}

<!-- ccb-lua-class:CcbVariableStringReadResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19167) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable string read result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableStringReadValue</code>](#ccbvariablestringreadvalue) | Configuration field for value. |

#### `CcbVariableStringReadValue` {#ccbvariablestringreadvalue}

<!-- ccb-lua-class:CcbVariableStringReadValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19163)

Data structure for ccb variable string read value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected storage key is present. |
| <code>value?</code> | <code>string</code> | Native string value; stored empty or incompatible values return the native empty string, while missing keys return nil. |

#### `CcbVariableTripointReadResult` {#ccbvariabletripointreadresult}

<!-- ccb-lua-class:CcbVariableTripointReadResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19233</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19233) · **Inherits:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

Data structure for ccb variable tripoint read result.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbVariableTripointReadValue</code>](#ccbvariabletripointreadvalue) | Configuration field for value. |

#### `CcbVariableTripointReadValue` {#ccbvariabletripointreadvalue}

<!-- ccb-lua-class:CcbVariableTripointReadValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:19229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19229)

Data structure for ccb variable tripoint read value.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>exists</code> | <code>boolean</code> | Whether the selected native storage key is present. |
| <code>value?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Native absolute map-square coordinate; missing keys yield nil. |
