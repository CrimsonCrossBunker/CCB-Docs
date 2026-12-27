---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.hooks-reference
title: Native Hooks & Events Dictionary (ccb_hooks)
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
- data/lua/types/ccb_hooks.d.lua
- data/lua/ccb_hooks.lua
- src/scripting/lua_platform/hook_registry.cpp
- src/scripting/lua_platform/hook_registry.h
- src/scripting/lua_platform/rt_hooks/hook_specs.cpp
- data/lua/std/table.lua
- data/lua/std/math.lua
- data/lua/std/variables.lua
- data/lua/std/task_migrations.lua
source_symbols:
- CcbHooksSdk
- CcbHookDefineOptions
source_queries:
- max_hook_depth
source_fingerprint: 8eaa3ea21e44c7195ac91a61885912ef3c34fdc7737599b8e82122cb28336711
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 72bbd2ac0cdcccaa37892a3283791e4d30c76f334be4416e8476126b726b31c3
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/hooks-reference/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/hooks-reference/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/hooks-reference/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/hooks-reference/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: src/scripting/lua_platform/hook_registry.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/hook_registry.cpp
- path: src/scripting/lua_platform/hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/hook_registry.h
- path: src/scripting/lua_platform/rt_hooks/hook_specs.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/rt_hooks/hook_specs.cpp
- path: data/lua/std/table.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/table.lua
- path: data/lua/std/math.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/math.lua
- path: data/lua/std/variables.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/variables.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.hooks-reference%29%3A+&body=Document+ID%3A+api.lua.v1.hooks-reference%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Native Hooks & Events Dictionary (ccb_hooks)

Look up every built-in game event you can hook (`ccb.runtime.hook`), cross-Mod hook helpers (`require("ccb_hooks")`), and the built-in `std.*` utility modules.

[Mod API Dictionary](index.md) · [Cheatsheet](cheatsheet.md) · [A–Z Index](reference/class-index.md) · Tutorials: [Native Hooks & Events](../../../mods/native-hooks-and-events.md) · [Debugging & Testing](../../../mods/debugging-and-testing.md)

<!-- ccb-hooks-summary: classes=7 functions=10 engine_hooks=62 -->
<a id="hook-sdk-overview"></a>

## What you can do here

Use `require("ccb_hooks")` to define your own game event hooks so other Mods can override or wrap your logic, and call them safely once every Mod finishes loading. Maximum nesting depth is `MAX_HOOK_DEPTH = 64`.

> For deeper rules and magic formula handlers, see [Game Event Hooks Deep Dive](reference/native-hooks.md). For a hands-on walkthrough, see [Events & Hooks Tutorial](../../../mods/native-hooks-and-events.md).

<a id="official-prefix-map"></a>

## Official Mod Hook Prefix Map

Hook IDs follow `prefix:group.name` (for example `my_mod:sample.greet`). Mods not listed below simply use their lowercased Mod ID as the prefix.

| Lowercased Mod ID | Hook Prefix |
| --- | --- |
| <code>ccb</code> | <code>dda</code> |
| <code>mindovermatter</code> | <code>mom</code> |
| <code>xedra_evolved</code> | <code>xedra</code> |
| <code>isolation_protocol</code> | <code>isolation_protocol</code> |
| <code>desertpack</code> | <code>desert_region</code> |
| <code>perk_melee_system</code> | <code>perk_melee</code> |
| <code>xedra_evolved_innawoods</code> | <code>xedrawood</code> |

<a id="param-schema-types"></a>

## Allowed Parameter Type Names

Extracted from the parameter check table in `data/lua/ccb_hooks.lua`. Add `?` to make a field optional, or use `|` to allow more than one type.

<code>any</code>, <code>nil</code>, <code>boolean</code>, <code>bool</code>, <code>number</code>, <code>integer</code>, <code>int</code>, <code>string</code>, <code>table</code>, <code>function</code>, <code>userdata</code>, <code>handle</code>, <code>game_handle</code>, <code>creature</code>, <code>character</code>, <code>avatar</code>, <code>npc</code>, <code>monster</code>, <code>item</code>, <code>vehicle</code>, <code>vehicle_part</code>, <code>camp</code>, <code>point</code>, <code>tripoint</code>, <code>coord</code>, <code>duration</code>, <code>time_duration</code>, <code>time_point</code>, <code>game_id</code>, <code>unit</code>, <code>unit_value</code>, <code>zone</code>, <code>null</code>

<a id="sdk-classes-and-types"></a>

## `ccb_hooks` Option Tables & Types

### CcbHookCallOptions

<!-- ccb-hook-class:CcbHookCallOptions -->
**Defined at:** [<code>data/lua/types/ccb_hooks.d.lua:40</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L40)

| Field | Type | Description |
| --- | --- | --- |
| <code>optional?</code> | <code>boolean</code> | When true, return nil/false if no provider is registered after hooks_frozen. |

### CcbHookDefineOptions

<!-- ccb-hook-class:CcbHookDefineOptions -->
**Defined at:** [<code>data/lua/types/ccb_hooks.d.lua:5</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L5)

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Canonical hook ID (`<prefix>:<domain>.<action>` matching defining Mod prefix). |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | none |
| <code>params</code> | <code>table&lt;string, string&#124;{ type: string, required?: boolean }&gt;</code> | Required parameter schema map. |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | Pure preview/precondition predicate; never short-circuits `hooks.call` for `action`. |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | Required body for `action` and `query`; omitted for `event`. |

### CcbHookEveryOptions

<!-- ccb-hook-class:CcbHookEveryOptions -->
**Defined at:** [<code>data/lua/types/ccb_hooks.d.lua:22</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L22)

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Target hook ID to invoke periodically. |
| <code>scope</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | none |
| <code>interval</code> | <code>integer&#124;fun(p: table&lt;string, any&gt;): integer</code> | Turns between firings. |
| <code>start_key?</code> | <code>string</code> | World state key preventing duplicate scheduling on save load (e.g. `eoc_glob_started:...`). |
| <code>deact_key?</code> | <code>string</code> | World or character deactivation flag key (e.g. `eoc_deact:...`). |
| <code>legacy_due_key?</code> | <code>string</code> | Saved legacy `__ccb_recurring_<uint64>` due key for `character` scope. |
| <code>stop_when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | Optional world-scope termination predicate. |
| <code>avatar_only?</code> | <code>boolean</code> | Character-scope filter (defaults to true). |
| <code>args?</code> | <code>table&lt;string, any&gt;</code> | Optional static arguments for world-scope firings. |

### CcbHookOverrideOptions

<!-- ccb-hook-class:CcbHookOverrideOptions -->
**Defined at:** [<code>data/lua/types/ccb_hooks.d.lua:12</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L12)

| Field | Type | Description |
| --- | --- | --- |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | none |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | none |

### CcbHookProviderInfo

<!-- ccb-hook-class:CcbHookProviderInfo -->
**Defined at:** [<code>data/lua/types/ccb_hooks.d.lua:33</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L33)

| Field | Type | Description |
| --- | --- | --- |
| <code>owner_mod_id</code> | <code>string</code> | none |
| <code>when_owner_mod_id</code> | <code>string</code> | none |
| <code>run_owner_mod_id</code> | <code>string</code> | none |
| <code>single_state</code> | <code>boolean</code> | none |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | none |

### CcbHookScheduleOptions

<!-- ccb-hook-class:CcbHookScheduleOptions -->
**Defined at:** [<code>data/lua/types/ccb_hooks.d.lua:16</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L16)

| Field | Type | Description |
| --- | --- | --- |
| <code>scope?</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | Defaults to `'character'` when `actor` is set, else `'world'`. |
| <code>actor?</code> | <code>GameHandle</code> | none |
| <code>participants?</code> | <code>table&lt;string, GameHandle&gt;</code> | none |
| <code>interval_turns?</code> | <code>integer</code> | none |

### CcbHooksSdk

<!-- ccb-hook-class:CcbHooksSdk -->
**Defined at:** [<code>data/lua/types/ccb_hooks.d.lua:43</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L43)

<a id="sdk-functions"></a>

## `ccb_hooks.*` Functions

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-hook-function:ccb_hooks.define --><code>ccb_hooks.define(spec)</code> | <code>spec</code>: <code>CcbHookDefineOptions</code> | <code>nil</code> | Define a Mod-owned Native Hook during Mod loading (before `hooks_frozen`). |
| <!-- ccb-hook-function:ccb_hooks.override --><code>ccb_hooks.override(id, spec)</code> | <code>id</code>: <code>string</code><br><code>spec</code>: <code>CcbHookOverrideOptions</code> | <code>nil</code> | Override `when` and/or `run` on an existing Hook during Mod loading. |
| <!-- ccb-hook-function:ccb_hooks.wrap --><code>ccb_hooks.wrap(id, fn)</code> | <code>id</code>: <code>string</code><br><code>fn</code>: <code>fun(next_fn: fun(p?: table&lt;string, any&gt;): ..., p: table&lt;string, any&gt;): ...</code> | <code>nil</code> | Wrap an `action` or `query` Hook with `function(next, p) ... end` during Mod loading. |
| <!-- ccb-hook-function:ccb_hooks.on --><code>ccb_hooks.on(id, fn)</code> | <code>id</code>: <code>string</code><br><code>fn</code>: <code>fun(p: table&lt;string, any&gt;)</code> | <code>nil</code> | Subscribe a listener `function(p)` to an `event` Hook during Mod loading. |
| <!-- ccb-hook-function:ccb_hooks.call --><code>ccb_hooks.call(id, p, opts)</code> | <code>id</code>: <code>string</code><br><code>p?</code>: <code>table&lt;string, any&gt;</code><br><code>opts?</code>: <code>CcbHookCallOptions</code> | <code>...</code> | Dispatch an `action` Hook (never short-circuits on `when`; delegates `query` hooks to `hooks.query`). |
| <!-- ccb-hook-function:ccb_hooks.query --><code>ccb_hooks.query(id, p, opts)</code> | <code>id</code>: <code>string</code><br><code>p?</code>: <code>table&lt;string, any&gt;</code><br><code>opts?</code>: <code>CcbHookCallOptions</code> | <code>...</code> | Evaluate a `query` Hook or an `action` Hook's `when` predicate inside native purity checks. |
| <!-- ccb-hook-function:ccb_hooks.emit --><code>ccb_hooks.emit(id, p)</code> | <code>id</code>: <code>string</code><br><code>p?</code>: <code>table&lt;string, any&gt;</code> | <code>nil</code> | Emit an `event` Hook synchronously to all ordered listeners. |
| <!-- ccb-hook-function:ccb_hooks.schedule --><code>ccb_hooks.schedule(turns, hook_id, args, opts)</code> | <code>turns</code>: <code>integer</code><br><code>hook_id</code>: <code>string</code><br><code>args?</code>: <code>table&lt;string, any&gt;</code><br><code>opts?</code>: <code>CcbHookScheduleOptions</code> | <code>integer</code> | Schedule a Hook via persistent `__ccb_hook_task` (supports cross-mod Hook targets). |
| <!-- ccb-hook-function:ccb_hooks.every --><code>ccb_hooks.every(spec)</code> | <code>spec</code>: <code>CcbHookEveryOptions</code> | <code>nil</code> | Register a persistent recurring Hook schedule (`world` or `character` scope). |
| <!-- ccb-hook-function:ccb_hooks.provider_info --><code>ccb_hooks.provider_info(id)</code> | <code>id</code>: <code>string</code> | <code>CcbHookProviderInfo&#124;nil</code> | Return resolved provider metadata populated at `hooks_frozen`. |

<a id="engine-script-hooks"></a>

## Built-in Engine Event Hooks (`ccb.runtime.hook`) (62)

Every engine event you can attach a handler to. `observe` events only notify you; `intercept` events let you return the listed fields to block or change the result.

| Hook Name | Mode | Arguments | Return Fields |
| --- | --- | --- | --- |
| <!-- ccb-native-hook:on_avatar_fatal --><code>on_avatar_fatal</code> | intercept (can modify) | <code>character</code>, <code>killer</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_bionic_activated --><code>on_bionic_activated</code> | observe (read-only) | <code>character</code>, <code>bionic</code>, <code>bionic_uid</code>, <code>activation_cost_millijoules</code> | none |
| <!-- ccb-native-hook:on_bionic_deactivated --><code>on_bionic_deactivated</code> | observe (read-only) | <code>character</code>, <code>bionic</code>, <code>bionic_uid</code>, <code>deactivation_cost_millijoules</code> | none |
| <!-- ccb-native-hook:on_bionic_processed --><code>on_bionic_processed</code> | observe (read-only) | <code>character</code>, <code>bionic</code>, <code>bionic_uid</code>, <code>over_time_energy_millijoules</code> | none |
| <!-- ccb-native-hook:on_character_death --><code>on_character_death</code> | observe (read-only) | <code>character</code>, <code>killer</code> | none |
| <!-- ccb-native-hook:on_character_display_skill_action --><code>on_character_display_skill_action</code> | intercept (can modify) | <code>character</code>, <code>skill</code>, <code>action</code> | <code>handled</code> |
| <!-- ccb-native-hook:on_character_display_skill_info --><code>on_character_display_skill_info</code> | intercept (can modify) | <code>character</code>, <code>skill</code> | <code>text</code> |
| <!-- ccb-native-hook:on_character_effect --><code>on_character_effect</code> | observe (read-only) | <code>character</code>, <code>effect</code>, <code>body_part</code>, <code>intensity</code> | none |
| <!-- ccb-native-hook:on_character_effect_added --><code>on_character_effect_added</code> | observe (read-only) | <code>character</code>, <code>effect</code>, <code>body_part</code>, <code>intensity</code> | none |
| <!-- ccb-native-hook:on_character_effect_removed --><code>on_character_effect_removed</code> | observe (read-only) | <code>character</code>, <code>effect</code>, <code>body_part</code> | none |
| <!-- ccb-native-hook:on_character_reset_stats --><code>on_character_reset_stats</code> | observe (read-only) | <code>character</code> | none |
| <!-- ccb-native-hook:on_character_try_move --><code>on_character_try_move</code> | intercept (can modify) | <code>character</code>, <code>from</code>, <code>to</code>, <code>movement_mode</code>, <code>via_ramp</code>, <code>mounted</code>, <code>mount</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_control_npc --><code>on_control_npc</code> | observe (read-only) | <code>avatar</code>, <code>npc</code>, <code>debug</code> | none |
| <!-- ccb-native-hook:on_craft_result --><code>on_craft_result</code> | observe (read-only) | <code>character</code>, <code>recipe</code>, <code>result</code>, <code>batch</code> | none |
| <!-- ccb-native-hook:on_creature_blocked --><code>on_creature_blocked</code> | observe (read-only) | <code>creature</code>, <code>source</code>, <code>damage_blocked</code> | none |
| <!-- ccb-native-hook:on_creature_do_turn --><code>on_creature_do_turn</code> | observe (read-only) | <code>creature</code> | none |
| <!-- ccb-native-hook:on_creature_dodged --><code>on_creature_dodged</code> | observe (read-only) | <code>creature</code>, <code>source</code> | none |
| <!-- ccb-native-hook:on_creature_loaded --><code>on_creature_loaded</code> | observe (read-only) | <code>creature</code> | none |
| <!-- ccb-native-hook:on_creature_melee_attacked --><code>on_creature_melee_attacked</code> | observe (read-only) | <code>attacker</code>, <code>target</code>, <code>weapon</code> | none |
| <!-- ccb-native-hook:on_creature_performed_technique --><code>on_creature_performed_technique</code> | observe (read-only) | <code>creature</code>, <code>target</code>, <code>technique</code> | none |
| <!-- ccb-native-hook:on_creature_spawn --><code>on_creature_spawn</code> | observe (read-only) | <code>creature</code>, <code>source</code> | none |
| <!-- ccb-native-hook:on_dialogue_end --><code>on_dialogue_end</code> | observe (read-only) | <code>speaker</code>, <code>interlocutor</code>, <code>last_topic</code>, <code>by_radio</code>, <code>reason</code> | none |
| <!-- ccb-native-hook:on_dialogue_option --><code>on_dialogue_option</code> | intercept (can modify) | <code>speaker</code>, <code>interlocutor</code>, <code>current_topic</code>, <code>selected_topic</code>, <code>by_radio</code>, <code>reason</code> | <code>result</code> |
| <!-- ccb-native-hook:on_dialogue_start --><code>on_dialogue_start</code> | intercept (can modify) | <code>speaker</code>, <code>interlocutor</code>, <code>initial_topic</code>, <code>by_radio</code>, <code>reason</code> | <code>result</code> |
| <!-- ccb-native-hook:on_elevator_try_use --><code>on_elevator_try_use</code> | intercept (can modify) | <code>character</code>, <code>position</code>, <code>destination</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_explosion_start --><code>on_explosion_start</code> | observe (read-only) | <code>position</code>, <code>power</code>, <code>source</code> | none |
| <!-- ccb-native-hook:on_game_load --><code>on_game_load</code> | observe (read-only) | none | none |
| <!-- ccb-native-hook:on_game_save --><code>on_game_save</code> | observe (read-only) | none | none |
| <!-- ccb-native-hook:on_game_started --><code>on_game_started</code> | observe (read-only) | none | none |
| <!-- ccb-native-hook:on_make_mapgen_factory_list --><code>on_make_mapgen_factory_list</code> | intercept (can modify) | <code>candidates</code> | <code>results</code> |
| <!-- ccb-native-hook:on_mapgen_postprocess --><code>on_mapgen_postprocess</code> | observe (read-only) | <code>context</code> | none |
| <!-- ccb-native-hook:on_mission_end --><code>on_mission_end</code> | observe (read-only) | <code>mission</code>, <code>success</code> | none |
| <!-- ccb-native-hook:on_mission_start --><code>on_mission_start</code> | observe (read-only) | <code>mission</code> | none |
| <!-- ccb-native-hook:on_mon_death --><code>on_mon_death</code> | observe (read-only) | <code>monster</code>, <code>killer</code> | none |
| <!-- ccb-native-hook:on_mon_effect --><code>on_mon_effect</code> | observe (read-only) | <code>monster</code>, <code>effect</code>, <code>body_part</code>, <code>intensity</code> | none |
| <!-- ccb-native-hook:on_mon_effect_added --><code>on_mon_effect_added</code> | observe (read-only) | <code>monster</code>, <code>effect</code>, <code>body_part</code>, <code>intensity</code> | none |
| <!-- ccb-native-hook:on_mon_effect_removed --><code>on_mon_effect_removed</code> | observe (read-only) | <code>monster</code>, <code>effect</code>, <code>body_part</code> | none |
| <!-- ccb-native-hook:on_monster_do_turn --><code>on_monster_do_turn</code> | observe (read-only) | <code>monster</code> | none |
| <!-- ccb-native-hook:on_monster_examine_menu_entry --><code>on_monster_examine_menu_entry</code> | observe (read-only) | <code>character</code>, <code>monster</code>, <code>entry</code> | none |
| <!-- ccb-native-hook:on_monster_get_examine_menu_entries --><code>on_monster_get_examine_menu_entries</code> | intercept (can modify) | <code>character</code>, <code>monster</code> | <code>entries</code> |
| <!-- ccb-native-hook:on_monster_loaded --><code>on_monster_loaded</code> | observe (read-only) | <code>monster</code> | none |
| <!-- ccb-native-hook:on_monster_spawn --><code>on_monster_spawn</code> | observe (read-only) | <code>monster</code>, <code>source</code> | none |
| <!-- ccb-native-hook:on_monster_tame --><code>on_monster_tame</code> | observe (read-only) | <code>character</code>, <code>monster</code> | none |
| <!-- ccb-native-hook:on_monster_try_move --><code>on_monster_try_move</code> | intercept (can modify) | <code>monster</code>, <code>from</code>, <code>to</code>, <code>force</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_monster_upgraded --><code>on_monster_upgraded</code> | observe (read-only) | <code>monster</code>, <code>from_type</code>, <code>to_type</code>, <code>position</code>, <code>reason</code> | none |
| <!-- ccb-native-hook:on_mortar_fired --><code>on_mortar_fired</code> | observe (read-only) | <code>character</code>, <code>source</code>, <code>target</code>, <code>furniture</code>, <code>ammunition</code> | none |
| <!-- ccb-native-hook:on_mutation_activated --><code>on_mutation_activated</code> | observe (read-only) | <code>character</code>, <code>mutation</code> | none |
| <!-- ccb-native-hook:on_mutation_deactivated --><code>on_mutation_deactivated</code> | observe (read-only) | <code>character</code>, <code>mutation</code> | none |
| <!-- ccb-native-hook:on_mutation_processed --><code>on_mutation_processed</code> | observe (read-only) | <code>character</code>, <code>mutation</code>, <code>activation_cost</code>, <code>cooldown_turns</code> | none |
| <!-- ccb-native-hook:on_npc_do_turn --><code>on_npc_do_turn</code> | observe (read-only) | <code>npc</code> | none |
| <!-- ccb-native-hook:on_npc_fatal --><code>on_npc_fatal</code> | intercept (can modify) | <code>character</code>, <code>killer</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_npc_interaction --><code>on_npc_interaction</code> | observe (read-only) | <code>avatar</code>, <code>npc</code> | none |
| <!-- ccb-native-hook:on_npc_loaded --><code>on_npc_loaded</code> | observe (read-only) | <code>npc</code> | none |
| <!-- ccb-native-hook:on_npc_spawn --><code>on_npc_spawn</code> | observe (read-only) | <code>npc</code>, <code>source</code> | none |
| <!-- ccb-native-hook:on_npc_try_move --><code>on_npc_try_move</code> | intercept (can modify) | <code>npc</code>, <code>from</code>, <code>to</code>, <code>movement_mode</code>, <code>via_ramp</code>, <code>mounted</code>, <code>mount</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_player_try_move --><code>on_player_try_move</code> | intercept (can modify) | <code>player</code>, <code>from</code>, <code>to</code>, <code>movement_mode</code>, <code>via_ramp</code>, <code>mounted</code>, <code>mount</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_shoot --><code>on_shoot</code> | observe (read-only) | <code>character</code>, <code>weapon</code>, <code>target</code>, <code>shots</code> | none |
| <!-- ccb-native-hook:on_throw --><code>on_throw</code> | observe (read-only) | <code>character</code>, <code>item</code>, <code>target</code> | none |
| <!-- ccb-native-hook:on_try_monster_interaction --><code>on_try_monster_interaction</code> | intercept (can modify) | <code>avatar</code>, <code>monster</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_try_npc_interaction --><code>on_try_npc_interaction</code> | intercept (can modify) | <code>avatar</code>, <code>npc</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_weather_changed --><code>on_weather_changed</code> | observe (read-only) | <code>before</code>, <code>after</code> | none |
| <!-- ccb-native-hook:on_weather_updated --><code>on_weather_updated</code> | observe (read-only) | <code>weather</code>, <code>temperature</code>, <code>windpower</code> | none |

<a id="hook-payload-types"></a>

## Related Event Data Types (43)

These types live in `ccb_platform_v1.d.lua`; click any link to inspect its fields.

| Type Name | Volume | Fields | Source Line |
| --- | --- | --- | --- |
| [`ActivityPolicyPayload`](reference/runtime-and-events.md#activitypolicypayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 8 | <code>L4124</code> |
| [`AddictionTickPolicyPayload`](reference/runtime-and-events.md#addictiontickpolicypayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L3812</code> |
| [`AmmoImpactPolicyPayload`](reference/runtime-and-events.md#ammoimpactpolicypayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L3745</code> |
| [`BehaviorPolicyPayload`](reference/runtime-and-events.md#behaviorpolicypayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L2419</code> |
| [`CcbHooksNative`](reference/runtime-and-events.md#ccbhooksnative) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 0 | <code>L22073</code> |
| [`CcbMonsterDefinitionDeathPayload`](reference/runtime-and-events.md#ccbmonsterdefinitiondeathpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L21095</code> |
| [`CcbMonsterUpgradedHookPayload`](reference/runtime-and-events.md#ccbmonsterupgradedhookpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L12788</code> |
| [`CcbMountedChargeDamagePayload`](reference/runtime-and-events.md#ccbmountedchargedamagepayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 9 | <code>L4316</code> |
| [`CcbNativeHookCharacterRecurringSpec`](reference/runtime-and-events.md#ccbnativehookcharacterrecurringspec) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L22041</code> |
| [`CcbNativeHookDefineSpec`](reference/runtime-and-events.md#ccbnativehookdefinespec) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L22030</code> |
| [`CcbNativeHookFrozenEntry`](reference/runtime-and-events.md#ccbnativehookfrozenentry) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 13 | <code>L22054</code> |
| [`CcbNativeHookFrozenSnapshot`](reference/runtime-and-events.md#ccbnativehookfrozensnapshot) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L22069</code> |
| [`CcbNativeHookOptions`](reference/runtime-and-events.md#ccbnativehookoptions) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 1 | <code>L12785</code> |
| [`CcbNativeHookOverrideSpec`](reference/runtime-and-events.md#ccbnativehookoverridespec) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L22037</code> |
| [`CcbNativeHookScheduleOpts`](reference/runtime-and-events.md#ccbnativehookscheduleopts) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L22048</code> |
| [`CcbPlatformAbsoluteMapSquarePayload`](reference/entrypoint-and-core.md#ccbplatformabsolutemapsquarepayload) | [Entrypoint and Core Types](reference/entrypoint-and-core.md) | 4 | <code>L1104</code> |
| [`CcbPlatformAvatarFatalHook`](reference/runtime-and-events.md#ccbplatformavatarfatalhook) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L12684</code> |
| [`CcbPlatformBubbleMapSquarePayload`](reference/entrypoint-and-core.md#ccbplatformbubblemapsquarepayload) | [Entrypoint and Core Types](reference/entrypoint-and-core.md) | 4 | <code>L1098</code> |
| [`CcbPlatformDialogueEndHook`](reference/dialogue.md#ccbplatformdialogueendhook) | [NPC Dialogue System (ccb.dialogue)](reference/dialogue.md) | 5 | <code>L12677</code> |
| [`CcbPlatformDialogueOptionHook`](reference/dialogue.md#ccbplatformdialogueoptionhook) | [NPC Dialogue System (ccb.dialogue)](reference/dialogue.md) | 6 | <code>L12669</code> |
| [`CcbPlatformDialogueRenderHook`](reference/dialogue.md#ccbplatformdialoguerenderhook) | [NPC Dialogue System (ccb.dialogue)](reference/dialogue.md) | 8 | <code>L13074</code> |
| [`CcbPlatformDialogueStartHook`](reference/dialogue.md#ccbplatformdialoguestarthook) | [NPC Dialogue System (ccb.dialogue)](reference/dialogue.md) | 5 | <code>L12662</code> |
| [`CcbPlatformNpcFatalHook`](reference/runtime-and-events.md#ccbplatformnpcfatalhook) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L12692</code> |
| [`CcbTechniqueConditionPayload`](reference/runtime-and-events.md#ccbtechniqueconditionpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 22 | <code>L4366</code> |
| [`CcbTechniqueCooldownPayload`](reference/runtime-and-events.md#ccbtechniquecooldownpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L20018</code> |
| [`CcbTechniqueGrapplePayload`](reference/runtime-and-events.md#ccbtechniquegrapplepayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L4350</code> |
| [`CcbTechniquePositionPayload`](reference/runtime-and-events.md#ccbtechniquepositionpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 15 | <code>L4327</code> |
| [`CharacterModifierPayload`](reference/runtime-and-events.md#charactermodifierpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3831</code> |
| [`EmissionProfilePayload`](reference/runtime-and-events.md#emissionprofilepayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3337</code> |
| [`EndScreenConditionPayload`](reference/runtime-and-events.md#endscreenconditionpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L4087</code> |
| [`MissionPhasePayload`](reference/runtime-and-events.md#missionphasepayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L6964</code> |
| [`MonsterAttackPolicyPayload`](reference/runtime-and-events.md#monsterattackpolicypayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L2460</code> |
| [`MonsterAttackResultPayload`](reference/runtime-and-events.md#monsterattackresultpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L2467</code> |
| [`MutationActivationPayload`](reference/runtime-and-events.md#mutationactivationpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L7431</code> |
| [`PlatformAvatarDeathPayload`](reference/runtime-and-events.md#platformavatardeathpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12759</code> |
| [`PlatformCharacterRecurringPayload`](reference/runtime-and-events.md#platformcharacterrecurringpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12742</code> |
| [`PlatformDamageTypePayload`](reference/runtime-and-events.md#platformdamagetypepayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L6291</code> |
| [`PlatformNativeEventPayload`](reference/runtime-and-events.md#platformnativeeventpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12753</code> |
| [`PlatformTaskPayload`](reference/state-tasks-presentation.md#platformtaskpayload) | [State, Tasks, and Presentation](reference/state-tasks-presentation.md) | 17 | <code>L13154</code> |
| [`ShopkeeperWhitelistPayload`](reference/runtime-and-events.md#shopkeeperwhitelistpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L4956</code> |
| [`SnippetExaminePayload`](reference/runtime-and-events.md#snippetexaminepayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L4181</code> |
| [`WeatherConditionPayload`](reference/runtime-and-events.md#weatherconditionpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 13 | <code>L3976</code> |
| [`WeatherDebugActionPayload`](reference/runtime-and-events.md#weatherdebugactionpayload) | [Runtime and Event Payloads (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3995</code> |

<a id="std-modules"></a>

## Built-in Lua Utility Modules (`data/lua/std/*`)

| Module | Source Path | Exported Functions |
| --- | --- | --- |
| <code>std.table</code> | [<code>data/lua/std/table.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/table.lua) | <code>shallow_copy(tbl)</code>, <code>merge_missing(dst, src)</code>, <code>merge_into(dst, src)</code>, <code>extend(dst, list)</code>, <code>contains(list, target)</code>, <code>is_empty(tbl)</code> |
| <code>std.math</code> | [<code>data/lua/std/math.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/math.lua) | <code>apply_op(cur, val, op)</code>, <code>round_half_away(v)</code>, <code>clamp(v, lo, hi)</code>, <code>rl_dist(a, b)</code>, <code>time_since(point_turns, unit_div)</code>, <code>time_until_named(kind, is_since)</code> |
| <code>std.variables</code> | [<code>data/lua/std/variables.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/variables.lua) | <code>safe_id(kind, name)</code>, <code>global_num(key, default_val)</code>, <code>global_str(key, default_val)</code>, <code>get_num(actor, key, default_val)</code>, <code>get_num_opt(actor, key)</code>, <code>get_str(actor, key, default_val)</code>, <code>set_var(scope, actor, key, val)</code>, <code>var_exists(scope, actor, key)</code>, <code>get_tripoint(scope, actor, key)</code>, <code>parse_tripoint_if_string(v)</code>, <code>adjust_tripoint_axis(scope, actor, key, axis, val, op)</code> |
| <code>std.task_migrations</code> | [<code>data/lua/std/task_migrations.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua) | <code>migrate_task(old_owner, old_handler, target, opts)</code>, <code>migrate_world_every(old_owner, old_handler, hook_id, extra_args, target_owner)</code>, <code>retire_task(old_owner, old_handler)</code>, <code>retire_tasks(entries)</code>, <code>install_retired_shadow_reclaimer_tasks()</code>, <code>install_rc5_task_migrations()</code>, <code>install_default_migrations()</code> |
