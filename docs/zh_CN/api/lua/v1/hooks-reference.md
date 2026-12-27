---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.hooks-reference
title: 原生 Hooks 与事件字典 (ccb_hooks)
language: zh_CN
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
translation_source_fingerprint: 4cc19d84ad1fa5cb75659befd9696888ccd7f8bc9d13af53a2d935cb7ab930fd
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/hooks-reference/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.hooks-reference%29%3A+&body=Document+ID%3A+api.lua.v1.hooks-reference%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 原生 Hooks 与事件字典 (ccb_hooks)

> 本页由 CCB `data/lua/types/ccb_hooks.d.lua` 与引擎 Hook 源码自动生成，请勿手工编辑。
> 验证提交: `190733344837853438b0954ab27d54926f060802` · [Mod API 字典首页](index.md) · [速查表](cheatsheet.md) · [完整类、函数与 A–Z 索引](reference/class-index.md)
> **配套教程:** [原生 Hook 与事件驱动](../../../mods/native-hooks-and-events.md) · [调试与自动化测试](../../../mods/debugging-and-testing.md)

<!-- ccb-hooks-summary: classes=7 functions=10 engine_hooks=62 -->
**Hooks 契约统计:** `7` 个 SDK 类、`10` 个 SDK 函数、`33` 个参数 Schema 类型、`62` 个引擎原生钩子（47 `observe` / 15 `intercept`）、`4` 个 `data/lua/std/*` 工具模块。

<a id="hook-sdk-overview"></a>

## 概览与双轨索引

原生 Hook SDK 通过 `require("ccb_hooks")` 引入，提供加载期注册、`hooks_frozen` 冻结屏障、确定性依赖解析以及单状态快速闭包 / 跨状态槽位双路径分发。最大递归深度上限为 `MAX_HOOK_DEPTH = 64`。

> 进阶架构说明、L5 设计规则与魔法数值公式处理器请参阅 [原生 Hook 引擎深度参考](reference/native-hooks.md)；零基础实战请参阅 [原生 Hook 与事件驱动教程](../../../mods/native-hooks-and-events.md)。

<a id="official-prefix-map"></a>

## 官方 Mod ID 与 Hook 前缀映射

所有 Hook ID 须匹配 `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`；未列出的 Mod ID 默认使用小写化后的 `mod_id`。

| 小写 Mod ID | 规范 Hook 前缀 |
| --- | --- |
| <code>ccb</code> | <code>dda</code> |
| <code>mindovermatter</code> | <code>mom</code> |
| <code>xedra_evolved</code> | <code>xedra</code> |
| <code>isolation_protocol</code> | <code>isolation_protocol</code> |
| <code>desertpack</code> | <code>desert_region</code> |
| <code>perk_melee_system</code> | <code>perk_melee</code> |
| <code>xedra_evolved_innawoods</code> | <code>xedrawood</code> |

<a id="param-schema-types"></a>

## 支持的 params Schema 类型令牌

提取自 `data/lua/ccb_hooks.lua` 的 `TYPE_CHECKS` 表；支持 `?` 可选后缀与 `a|b` 联合语法。

<code>any</code>, <code>nil</code>, <code>boolean</code>, <code>bool</code>, <code>number</code>, <code>integer</code>, <code>int</code>, <code>string</code>, <code>table</code>, <code>function</code>, <code>userdata</code>, <code>handle</code>, <code>game_handle</code>, <code>creature</code>, <code>character</code>, <code>avatar</code>, <code>npc</code>, <code>monster</code>, <code>item</code>, <code>vehicle</code>, <code>vehicle_part</code>, <code>camp</code>, <code>point</code>, <code>tripoint</code>, <code>coord</code>, <code>duration</code>, <code>time_duration</code>, <code>time_point</code>, <code>game_id</code>, <code>unit</code>, <code>unit_value</code>, <code>zone</code>, <code>null</code>

<a id="sdk-classes-and-types"></a>

## ccb_hooks.d.lua SDK 类与选项表

### CcbHookCallOptions

<!-- ccb-hook-class:CcbHookCallOptions -->
**源码声明:** [<code>data/lua/types/ccb_hooks.d.lua:40</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L40)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>optional?</code> | <code>boolean</code> | When true, return nil/false if no provider is registered after hooks_frozen. |

### CcbHookDefineOptions

<!-- ccb-hook-class:CcbHookDefineOptions -->
**源码声明:** [<code>data/lua/types/ccb_hooks.d.lua:5</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L5)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Canonical hook ID (`<prefix>:<domain>.<action>` matching defining Mod prefix). |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | 无 |
| <code>params</code> | <code>table&lt;string, string&#124;{ type: string, required?: boolean }&gt;</code> | Required parameter schema map. |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | Pure preview/precondition predicate; never short-circuits `hooks.call` for `action`. |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | Required body for `action` and `query`; omitted for `event`. |

### CcbHookEveryOptions

<!-- ccb-hook-class:CcbHookEveryOptions -->
**源码声明:** [<code>data/lua/types/ccb_hooks.d.lua:22</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L22)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Target hook ID to invoke periodically. |
| <code>scope</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | 无 |
| <code>interval</code> | <code>integer&#124;fun(p: table&lt;string, any&gt;): integer</code> | Turns between firings. |
| <code>start_key?</code> | <code>string</code> | World state key preventing duplicate scheduling on save load (e.g. `eoc_glob_started:...`). |
| <code>deact_key?</code> | <code>string</code> | World or character deactivation flag key (e.g. `eoc_deact:...`). |
| <code>legacy_due_key?</code> | <code>string</code> | Saved legacy `__ccb_recurring_<uint64>` due key for `character` scope. |
| <code>stop_when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | Optional world-scope termination predicate. |
| <code>avatar_only?</code> | <code>boolean</code> | Character-scope filter (defaults to true). |
| <code>args?</code> | <code>table&lt;string, any&gt;</code> | Optional static arguments for world-scope firings. |

### CcbHookOverrideOptions

<!-- ccb-hook-class:CcbHookOverrideOptions -->
**源码声明:** [<code>data/lua/types/ccb_hooks.d.lua:12</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L12)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | <code>fun(p: table&lt;string, any&gt;): boolean</code> | 无 |
| <code>run?</code> | <code>fun(p: table&lt;string, any&gt;): ...</code> | 无 |

### CcbHookProviderInfo

<!-- ccb-hook-class:CcbHookProviderInfo -->
**源码声明:** [<code>data/lua/types/ccb_hooks.d.lua:33</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L33)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>owner_mod_id</code> | <code>string</code> | 无 |
| <code>when_owner_mod_id</code> | <code>string</code> | 无 |
| <code>run_owner_mod_id</code> | <code>string</code> | 无 |
| <code>single_state</code> | <code>boolean</code> | 无 |
| <code>kind</code> | <code>&#x27;action&#x27;&#124;&#x27;query&#x27;&#124;&#x27;event&#x27;</code> | 无 |

### CcbHookScheduleOptions

<!-- ccb-hook-class:CcbHookScheduleOptions -->
**源码声明:** [<code>data/lua/types/ccb_hooks.d.lua:16</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L16)

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scope?</code> | <code>&#x27;world&#x27;&#124;&#x27;character&#x27;</code> | Defaults to `'character'` when `actor` is set, else `'world'`. |
| <code>actor?</code> | <code>GameHandle</code> | 无 |
| <code>participants?</code> | <code>table&lt;string, GameHandle&gt;</code> | 无 |
| <code>interval_turns?</code> | <code>integer</code> | 无 |

### CcbHooksSdk

<!-- ccb-hook-class:CcbHooksSdk -->
**源码声明:** [<code>data/lua/types/ccb_hooks.d.lua:43</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua#L43)

<a id="sdk-functions"></a>

## ccb_hooks.* SDK 函数签名

| 函数签名 | 参数 | 返回值 | 说明 |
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

## 引擎原生钩子 (ccb.runtime.hook) (62)

提取自 `src/scripting/lua_platform/rt_hooks/hook_specs.cpp`；`observe` 仅观察，`intercept` 支持返回指定结果字段拦截或改写引擎行为。

| 钩子名称 | 模式 | 参数字段 | 返回结果字段 |
| --- | --- | --- | --- |
| <!-- ccb-native-hook:on_avatar_fatal --><code>on_avatar_fatal</code> | intercept（拦截） | <code>character</code>, <code>killer</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_bionic_activated --><code>on_bionic_activated</code> | observe（观察） | <code>character</code>, <code>bionic</code>, <code>bionic_uid</code>, <code>activation_cost_millijoules</code> | 无 |
| <!-- ccb-native-hook:on_bionic_deactivated --><code>on_bionic_deactivated</code> | observe（观察） | <code>character</code>, <code>bionic</code>, <code>bionic_uid</code>, <code>deactivation_cost_millijoules</code> | 无 |
| <!-- ccb-native-hook:on_bionic_processed --><code>on_bionic_processed</code> | observe（观察） | <code>character</code>, <code>bionic</code>, <code>bionic_uid</code>, <code>over_time_energy_millijoules</code> | 无 |
| <!-- ccb-native-hook:on_character_death --><code>on_character_death</code> | observe（观察） | <code>character</code>, <code>killer</code> | 无 |
| <!-- ccb-native-hook:on_character_display_skill_action --><code>on_character_display_skill_action</code> | intercept（拦截） | <code>character</code>, <code>skill</code>, <code>action</code> | <code>handled</code> |
| <!-- ccb-native-hook:on_character_display_skill_info --><code>on_character_display_skill_info</code> | intercept（拦截） | <code>character</code>, <code>skill</code> | <code>text</code> |
| <!-- ccb-native-hook:on_character_effect --><code>on_character_effect</code> | observe（观察） | <code>character</code>, <code>effect</code>, <code>body_part</code>, <code>intensity</code> | 无 |
| <!-- ccb-native-hook:on_character_effect_added --><code>on_character_effect_added</code> | observe（观察） | <code>character</code>, <code>effect</code>, <code>body_part</code>, <code>intensity</code> | 无 |
| <!-- ccb-native-hook:on_character_effect_removed --><code>on_character_effect_removed</code> | observe（观察） | <code>character</code>, <code>effect</code>, <code>body_part</code> | 无 |
| <!-- ccb-native-hook:on_character_reset_stats --><code>on_character_reset_stats</code> | observe（观察） | <code>character</code> | 无 |
| <!-- ccb-native-hook:on_character_try_move --><code>on_character_try_move</code> | intercept（拦截） | <code>character</code>, <code>from</code>, <code>to</code>, <code>movement_mode</code>, <code>via_ramp</code>, <code>mounted</code>, <code>mount</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_control_npc --><code>on_control_npc</code> | observe（观察） | <code>avatar</code>, <code>npc</code>, <code>debug</code> | 无 |
| <!-- ccb-native-hook:on_craft_result --><code>on_craft_result</code> | observe（观察） | <code>character</code>, <code>recipe</code>, <code>result</code>, <code>batch</code> | 无 |
| <!-- ccb-native-hook:on_creature_blocked --><code>on_creature_blocked</code> | observe（观察） | <code>creature</code>, <code>source</code>, <code>damage_blocked</code> | 无 |
| <!-- ccb-native-hook:on_creature_do_turn --><code>on_creature_do_turn</code> | observe（观察） | <code>creature</code> | 无 |
| <!-- ccb-native-hook:on_creature_dodged --><code>on_creature_dodged</code> | observe（观察） | <code>creature</code>, <code>source</code> | 无 |
| <!-- ccb-native-hook:on_creature_loaded --><code>on_creature_loaded</code> | observe（观察） | <code>creature</code> | 无 |
| <!-- ccb-native-hook:on_creature_melee_attacked --><code>on_creature_melee_attacked</code> | observe（观察） | <code>attacker</code>, <code>target</code>, <code>weapon</code> | 无 |
| <!-- ccb-native-hook:on_creature_performed_technique --><code>on_creature_performed_technique</code> | observe（观察） | <code>creature</code>, <code>target</code>, <code>technique</code> | 无 |
| <!-- ccb-native-hook:on_creature_spawn --><code>on_creature_spawn</code> | observe（观察） | <code>creature</code>, <code>source</code> | 无 |
| <!-- ccb-native-hook:on_dialogue_end --><code>on_dialogue_end</code> | observe（观察） | <code>speaker</code>, <code>interlocutor</code>, <code>last_topic</code>, <code>by_radio</code>, <code>reason</code> | 无 |
| <!-- ccb-native-hook:on_dialogue_option --><code>on_dialogue_option</code> | intercept（拦截） | <code>speaker</code>, <code>interlocutor</code>, <code>current_topic</code>, <code>selected_topic</code>, <code>by_radio</code>, <code>reason</code> | <code>result</code> |
| <!-- ccb-native-hook:on_dialogue_start --><code>on_dialogue_start</code> | intercept（拦截） | <code>speaker</code>, <code>interlocutor</code>, <code>initial_topic</code>, <code>by_radio</code>, <code>reason</code> | <code>result</code> |
| <!-- ccb-native-hook:on_elevator_try_use --><code>on_elevator_try_use</code> | intercept（拦截） | <code>character</code>, <code>position</code>, <code>destination</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_explosion_start --><code>on_explosion_start</code> | observe（观察） | <code>position</code>, <code>power</code>, <code>source</code> | 无 |
| <!-- ccb-native-hook:on_game_load --><code>on_game_load</code> | observe（观察） | 无 | 无 |
| <!-- ccb-native-hook:on_game_save --><code>on_game_save</code> | observe（观察） | 无 | 无 |
| <!-- ccb-native-hook:on_game_started --><code>on_game_started</code> | observe（观察） | 无 | 无 |
| <!-- ccb-native-hook:on_make_mapgen_factory_list --><code>on_make_mapgen_factory_list</code> | intercept（拦截） | <code>candidates</code> | <code>results</code> |
| <!-- ccb-native-hook:on_mapgen_postprocess --><code>on_mapgen_postprocess</code> | observe（观察） | <code>context</code> | 无 |
| <!-- ccb-native-hook:on_mission_end --><code>on_mission_end</code> | observe（观察） | <code>mission</code>, <code>success</code> | 无 |
| <!-- ccb-native-hook:on_mission_start --><code>on_mission_start</code> | observe（观察） | <code>mission</code> | 无 |
| <!-- ccb-native-hook:on_mon_death --><code>on_mon_death</code> | observe（观察） | <code>monster</code>, <code>killer</code> | 无 |
| <!-- ccb-native-hook:on_mon_effect --><code>on_mon_effect</code> | observe（观察） | <code>monster</code>, <code>effect</code>, <code>body_part</code>, <code>intensity</code> | 无 |
| <!-- ccb-native-hook:on_mon_effect_added --><code>on_mon_effect_added</code> | observe（观察） | <code>monster</code>, <code>effect</code>, <code>body_part</code>, <code>intensity</code> | 无 |
| <!-- ccb-native-hook:on_mon_effect_removed --><code>on_mon_effect_removed</code> | observe（观察） | <code>monster</code>, <code>effect</code>, <code>body_part</code> | 无 |
| <!-- ccb-native-hook:on_monster_do_turn --><code>on_monster_do_turn</code> | observe（观察） | <code>monster</code> | 无 |
| <!-- ccb-native-hook:on_monster_examine_menu_entry --><code>on_monster_examine_menu_entry</code> | observe（观察） | <code>character</code>, <code>monster</code>, <code>entry</code> | 无 |
| <!-- ccb-native-hook:on_monster_get_examine_menu_entries --><code>on_monster_get_examine_menu_entries</code> | intercept（拦截） | <code>character</code>, <code>monster</code> | <code>entries</code> |
| <!-- ccb-native-hook:on_monster_loaded --><code>on_monster_loaded</code> | observe（观察） | <code>monster</code> | 无 |
| <!-- ccb-native-hook:on_monster_spawn --><code>on_monster_spawn</code> | observe（观察） | <code>monster</code>, <code>source</code> | 无 |
| <!-- ccb-native-hook:on_monster_tame --><code>on_monster_tame</code> | observe（观察） | <code>character</code>, <code>monster</code> | 无 |
| <!-- ccb-native-hook:on_monster_try_move --><code>on_monster_try_move</code> | intercept（拦截） | <code>monster</code>, <code>from</code>, <code>to</code>, <code>force</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_monster_upgraded --><code>on_monster_upgraded</code> | observe（观察） | <code>monster</code>, <code>from_type</code>, <code>to_type</code>, <code>position</code>, <code>reason</code> | 无 |
| <!-- ccb-native-hook:on_mortar_fired --><code>on_mortar_fired</code> | observe（观察） | <code>character</code>, <code>source</code>, <code>target</code>, <code>furniture</code>, <code>ammunition</code> | 无 |
| <!-- ccb-native-hook:on_mutation_activated --><code>on_mutation_activated</code> | observe（观察） | <code>character</code>, <code>mutation</code> | 无 |
| <!-- ccb-native-hook:on_mutation_deactivated --><code>on_mutation_deactivated</code> | observe（观察） | <code>character</code>, <code>mutation</code> | 无 |
| <!-- ccb-native-hook:on_mutation_processed --><code>on_mutation_processed</code> | observe（观察） | <code>character</code>, <code>mutation</code>, <code>activation_cost</code>, <code>cooldown_turns</code> | 无 |
| <!-- ccb-native-hook:on_npc_do_turn --><code>on_npc_do_turn</code> | observe（观察） | <code>npc</code> | 无 |
| <!-- ccb-native-hook:on_npc_fatal --><code>on_npc_fatal</code> | intercept（拦截） | <code>character</code>, <code>killer</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_npc_interaction --><code>on_npc_interaction</code> | observe（观察） | <code>avatar</code>, <code>npc</code> | 无 |
| <!-- ccb-native-hook:on_npc_loaded --><code>on_npc_loaded</code> | observe（观察） | <code>npc</code> | 无 |
| <!-- ccb-native-hook:on_npc_spawn --><code>on_npc_spawn</code> | observe（观察） | <code>npc</code>, <code>source</code> | 无 |
| <!-- ccb-native-hook:on_npc_try_move --><code>on_npc_try_move</code> | intercept（拦截） | <code>npc</code>, <code>from</code>, <code>to</code>, <code>movement_mode</code>, <code>via_ramp</code>, <code>mounted</code>, <code>mount</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_player_try_move --><code>on_player_try_move</code> | intercept（拦截） | <code>player</code>, <code>from</code>, <code>to</code>, <code>movement_mode</code>, <code>via_ramp</code>, <code>mounted</code>, <code>mount</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_shoot --><code>on_shoot</code> | observe（观察） | <code>character</code>, <code>weapon</code>, <code>target</code>, <code>shots</code> | 无 |
| <!-- ccb-native-hook:on_throw --><code>on_throw</code> | observe（观察） | <code>character</code>, <code>item</code>, <code>target</code> | 无 |
| <!-- ccb-native-hook:on_try_monster_interaction --><code>on_try_monster_interaction</code> | intercept（拦截） | <code>avatar</code>, <code>monster</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_try_npc_interaction --><code>on_try_npc_interaction</code> | intercept（拦截） | <code>avatar</code>, <code>npc</code> | <code>allow</code> |
| <!-- ccb-native-hook:on_weather_changed --><code>on_weather_changed</code> | observe（观察） | <code>before</code>, <code>after</code> | 无 |
| <!-- ccb-native-hook:on_weather_updated --><code>on_weather_updated</code> | observe（观察） | <code>weather</code>, <code>temperature</code>, <code>windpower</code> | 无 |

<a id="hook-payload-types"></a>

## 关联 Hook 与 Payload 类型索引 (43)

以下类型来自 `ccb_platform_v1.d.lua`，点击直接跳转到对应字典分卷。

| 类型名称 | 所属分卷 | 字段数 | 源码行 |
| --- | --- | --- | --- |
| [`ActivityPolicyPayload`](reference/runtime-and-events.md#activitypolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 8 | <code>L4124</code> |
| [`AddictionTickPolicyPayload`](reference/runtime-and-events.md#addictiontickpolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L3812</code> |
| [`AmmoImpactPolicyPayload`](reference/runtime-and-events.md#ammoimpactpolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L3745</code> |
| [`BehaviorPolicyPayload`](reference/runtime-and-events.md#behaviorpolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L2419</code> |
| [`CcbHooksNative`](reference/runtime-and-events.md#ccbhooksnative) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 0 | <code>L22073</code> |
| [`CcbMonsterDefinitionDeathPayload`](reference/runtime-and-events.md#ccbmonsterdefinitiondeathpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L21095</code> |
| [`CcbMonsterUpgradedHookPayload`](reference/runtime-and-events.md#ccbmonsterupgradedhookpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L12788</code> |
| [`CcbMountedChargeDamagePayload`](reference/runtime-and-events.md#ccbmountedchargedamagepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 9 | <code>L4316</code> |
| [`CcbNativeHookCharacterRecurringSpec`](reference/runtime-and-events.md#ccbnativehookcharacterrecurringspec) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L22041</code> |
| [`CcbNativeHookDefineSpec`](reference/runtime-and-events.md#ccbnativehookdefinespec) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L22030</code> |
| [`CcbNativeHookFrozenEntry`](reference/runtime-and-events.md#ccbnativehookfrozenentry) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 13 | <code>L22054</code> |
| [`CcbNativeHookFrozenSnapshot`](reference/runtime-and-events.md#ccbnativehookfrozensnapshot) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L22069</code> |
| [`CcbNativeHookOptions`](reference/runtime-and-events.md#ccbnativehookoptions) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 1 | <code>L12785</code> |
| [`CcbNativeHookOverrideSpec`](reference/runtime-and-events.md#ccbnativehookoverridespec) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L22037</code> |
| [`CcbNativeHookScheduleOpts`](reference/runtime-and-events.md#ccbnativehookscheduleopts) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L22048</code> |
| [`CcbPlatformAbsoluteMapSquarePayload`](reference/entrypoint-and-core.md#ccbplatformabsolutemapsquarepayload) | [入口与核心类型](reference/entrypoint-and-core.md) | 4 | <code>L1104</code> |
| [`CcbPlatformAvatarFatalHook`](reference/runtime-and-events.md#ccbplatformavatarfatalhook) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L12684</code> |
| [`CcbPlatformBubbleMapSquarePayload`](reference/entrypoint-and-core.md#ccbplatformbubblemapsquarepayload) | [入口与核心类型](reference/entrypoint-and-core.md) | 4 | <code>L1098</code> |
| [`CcbPlatformDialogueEndHook`](reference/dialogue.md#ccbplatformdialogueendhook) | [NPC 对话系统 (ccb.dialogue)](reference/dialogue.md) | 5 | <code>L12677</code> |
| [`CcbPlatformDialogueOptionHook`](reference/dialogue.md#ccbplatformdialogueoptionhook) | [NPC 对话系统 (ccb.dialogue)](reference/dialogue.md) | 6 | <code>L12669</code> |
| [`CcbPlatformDialogueRenderHook`](reference/dialogue.md#ccbplatformdialoguerenderhook) | [NPC 对话系统 (ccb.dialogue)](reference/dialogue.md) | 8 | <code>L13074</code> |
| [`CcbPlatformDialogueStartHook`](reference/dialogue.md#ccbplatformdialoguestarthook) | [NPC 对话系统 (ccb.dialogue)](reference/dialogue.md) | 5 | <code>L12662</code> |
| [`CcbPlatformNpcFatalHook`](reference/runtime-and-events.md#ccbplatformnpcfatalhook) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L12692</code> |
| [`CcbTechniqueConditionPayload`](reference/runtime-and-events.md#ccbtechniqueconditionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 22 | <code>L4366</code> |
| [`CcbTechniqueCooldownPayload`](reference/runtime-and-events.md#ccbtechniquecooldownpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L20018</code> |
| [`CcbTechniqueGrapplePayload`](reference/runtime-and-events.md#ccbtechniquegrapplepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L4350</code> |
| [`CcbTechniquePositionPayload`](reference/runtime-and-events.md#ccbtechniquepositionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 15 | <code>L4327</code> |
| [`CharacterModifierPayload`](reference/runtime-and-events.md#charactermodifierpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3831</code> |
| [`EmissionProfilePayload`](reference/runtime-and-events.md#emissionprofilepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3337</code> |
| [`EndScreenConditionPayload`](reference/runtime-and-events.md#endscreenconditionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 6 | <code>L4087</code> |
| [`MissionPhasePayload`](reference/runtime-and-events.md#missionphasepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L6964</code> |
| [`MonsterAttackPolicyPayload`](reference/runtime-and-events.md#monsterattackpolicypayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L2460</code> |
| [`MonsterAttackResultPayload`](reference/runtime-and-events.md#monsterattackresultpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 5 | <code>L2467</code> |
| [`MutationActivationPayload`](reference/runtime-and-events.md#mutationactivationpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L7431</code> |
| [`PlatformAvatarDeathPayload`](reference/runtime-and-events.md#platformavatardeathpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12759</code> |
| [`PlatformCharacterRecurringPayload`](reference/runtime-and-events.md#platformcharacterrecurringpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12742</code> |
| [`PlatformDamageTypePayload`](reference/runtime-and-events.md#platformdamagetypepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 7 | <code>L6291</code> |
| [`PlatformNativeEventPayload`](reference/runtime-and-events.md#platformnativeeventpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L12753</code> |
| [`PlatformTaskPayload`](reference/state-tasks-presentation.md#platformtaskpayload) | [状态、任务与界面表现](reference/state-tasks-presentation.md) | 17 | <code>L13154</code> |
| [`ShopkeeperWhitelistPayload`](reference/runtime-and-events.md#shopkeeperwhitelistpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 2 | <code>L4956</code> |
| [`SnippetExaminePayload`](reference/runtime-and-events.md#snippetexaminepayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 4 | <code>L4181</code> |
| [`WeatherConditionPayload`](reference/runtime-and-events.md#weatherconditionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 13 | <code>L3976</code> |
| [`WeatherDebugActionPayload`](reference/runtime-and-events.md#weatherdebugactionpayload) | [运行时与事件载荷 (ccb.runtime)](reference/runtime-and-events.md) | 3 | <code>L3995</code> |

<a id="std-modules"></a>

## 纯 Lua 标准库模块 (data/lua/std/*)

| 模块 | 源码路径 | 导出函数 |
| --- | --- | --- |
| <code>std.table</code> | [<code>data/lua/std/table.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/table.lua) | <code>shallow_copy(tbl)</code>, <code>merge_missing(dst, src)</code>, <code>merge_into(dst, src)</code>, <code>extend(dst, list)</code>, <code>contains(list, target)</code>, <code>is_empty(tbl)</code> |
| <code>std.math</code> | [<code>data/lua/std/math.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/math.lua) | <code>apply_op(cur, val, op)</code>, <code>round_half_away(v)</code>, <code>clamp(v, lo, hi)</code>, <code>rl_dist(a, b)</code>, <code>time_since(point_turns, unit_div)</code>, <code>time_until_named(kind, is_since)</code> |
| <code>std.variables</code> | [<code>data/lua/std/variables.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/variables.lua) | <code>safe_id(kind, name)</code>, <code>global_num(key, default_val)</code>, <code>global_str(key, default_val)</code>, <code>get_num(actor, key, default_val)</code>, <code>get_num_opt(actor, key)</code>, <code>get_str(actor, key, default_val)</code>, <code>set_var(scope, actor, key, val)</code>, <code>var_exists(scope, actor, key)</code>, <code>get_tripoint(scope, actor, key)</code>, <code>parse_tripoint_if_string(v)</code>, <code>adjust_tripoint_axis(scope, actor, key, axis, val, op)</code> |
| <code>std.task_migrations</code> | [<code>data/lua/std/task_migrations.lua</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua) | <code>migrate_task(old_owner, old_handler, target, opts)</code>, <code>migrate_world_every(old_owner, old_handler, hook_id, extra_args, target_owner)</code>, <code>retire_task(old_owner, old_handler)</code>, <code>retire_tasks(entries)</code>, <code>install_retired_shadow_reclaimer_tasks()</code>, <code>install_rc5_task_migrations()</code>, <code>install_default_migrations()</code> |
