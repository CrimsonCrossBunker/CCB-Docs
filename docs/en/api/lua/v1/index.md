---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.index
title: Mod API Dictionary Overview (Lua Platform v1)
language: en
status: active
doc_type: reference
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
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- CcbHooksSdk
source_queries:
- require("ccb")
source_fingerprint: 00828eb164942a075987e937beda4be95fa7ebf37b8bbc4d14cc6d9af907d5fb
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b5c42cd05bf7dcc8fde3a831922564de675c920a884ed803a51d1d8caad1e151
prerequisites: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.index%29%3A+&body=Document+ID%3A+api.lua.v1.index%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod API Dictionary Overview (Lua Platform v1)

This is the master **Mod API Reference Dictionary** for **Cataclysm: Cleanwater Bomb (CCB)**, organized in a Ren'Py-style dual-track layout. Every signature and type is extracted directly from CCB contracts and LuaLS declarations at commit `190733344837853438b0954ab27d54926f060802`.

<a id="tutorials-vs-dictionary"></a>

## Tutorials vs. Reference Dictionary

| Track | When to Use | Entrypoint |
| --- | --- | --- |
| **Track 1: Progressive Tutorials** | Learning Mod development step by step (first Mod, `.data.lua`, services, hooks, dialogue/mapgen, debugging & testing) | [Modding Learning Roadmap](../../../mods/index.md) |
| **Track 2: Mod API Dictionary (Here)** | Looking up exact signatures, parameter types, return envelopes, hook schemas, or A–Z symbols | [Cheatsheet](cheatsheet.md) · [Hooks & Events Dictionary](hooks-reference.md) · [Complete A–Z Index](reference/class-index.md) |

> **Sole supported entrypoint:** `require("ccb")` (`ccb.platform_version == 1`). Legacy Lua v5, the global `game.*` table, `modinfo.json`, and EOC (`effect_on_condition`) are completely removed.

<a id="contract-summary"></a>

## Contract Coverage Summary (`190733344837853438b0954ab27d54926f060802`)

| Metric | Count | Authoritative Source |
| --- | ---: | --- |
| LuaLS `@class` types | **1,494** | `data/lua/types/ccb_platform_v1.d.lua` / `ccb_platform_api_v1.json` |
| LuaLS public functions & methods | **2,098** | `data/lua/types/ccb_platform_v1.d.lua` / `ccb_platform_api_v1.json` |
| LuaLS `@alias` definitions | **55** | `data/lua/types/ccb_platform_v1.d.lua` |
| Native C++ export roots / registration files | **183 / 411** | `data/lua/reference/ccb_platform_api_v1.json` |
| `ccb_hooks.d.lua` SDK classes / functions | **7 / 10** | `data/lua/types/ccb_hooks.d.lua` |
| `ccb_hooks.lua` parameter schema tokens | **33** | `data/lua/ccb_hooks.lua` |
| Engine script hooks (`script_hook_specs`) | **62** (47 `observe` / 15 `intercept`) | `src/scripting/lua_platform/rt_hooks/hook_specs.cpp` |
| Pure-Lua standard modules (`std.*`) | **4** | `data/lua/std/{table,math,variables,task_migrations}.lua` |

**Delta since `6fcb4dc9`:** Added `ccb.services.space` (orbital propagation, lunar ephemeris, transfer planning, radiation, line of sight), `ccb.services.environment_models` (ionosphere, troposphere, near-Earth orbit), expanded `wounds` / `needs` / `effects` pain & thermal snapshot APIs, `PlatformCanvasContext` keyboard/mouse input (`:key_down`, `:key_pressed`, `:mouse`), and `CcbMonsterUpgradedHookPayload` (`+23` classes, `+26` functions, zero removals).

<a id="task-lookup-matrix"></a>

## Lookup Matrix by Task

| Goal | Progressive Tutorial (Track 1) | API Dictionary (Track 2) |
| --- | --- | --- |
| Set up a Mod, `mod.lua`, and core types | [10-Minute Quickstart](../../../mods/quickstart.md) | [Entrypoint & Core Types](reference/entrypoint-and-core.md) · [Cheatsheet](cheatsheet.md#entrypoint-and-mod-lua) |
| Define items, recipes, monsters, spells, vehicles | [Declarative Content (.data.lua)](../../../mods/content-data-lua.md) | [Content Definitions & Builders](reference/content.md) · [Cheatsheet](cheatsheet.md#content-builders-and-data-lua) |
| Query/mutate characters, inventory, effects, pain, wounds | [Scripting & Domain Services](../../../mods/scripting-and-services.md) | [Domain Services](reference/services.md) · [Return Contracts](reference/services-contracts.md) |
| Persist Mod state & schedule turn timers | [Scripting & Domain Services](../../../mods/scripting-and-services.md) | [State, Tasks & Presentation](reference/state-tasks-presentation.md) · [Cheatsheet](cheatsheet.md#state-and-tasks) |
| Non-blocking choices, text input, canvas & input polling | [Scripting & Domain Services](../../../mods/scripting-and-services.md) | [State, Tasks & Presentation](reference/state-tasks-presentation.md#platformcanvascontext) |
| Orbital mechanics, space radiation & atmosphere models | [Scripting & Domain Services](../../../mods/scripting-and-services.md) | [Domain Services (`space` / `environment_models`)](reference/services.md#ccbspaceapi) |
| Listen to events, cross-Mod `override` / `wrap` & engine hooks | [Native Hooks & Events](../../../mods/native-hooks-and-events.md) | [Native Hooks & Events Dictionary](hooks-reference.md) · [Runtime & Event Payloads](reference/runtime-and-events.md) |
| Declarative or dynamic NPC dialogue & mission rewards | [Dialogue & Mapgen](../../../mods/dialogue-and-mapgen.md) | [NPC Dialogue System](reference/dialogue.md) · [Declarative Dialogue & Widgets](reference/declarative-dialogue.md) |
| Procedural mapgen & `MapgenPatch` | [Dialogue & Mapgen](../../../mods/dialogue-and-mapgen.md) | [Content Definitions (`ScriptMapgenContext`)](reference/content.md#scriptmapgencontext) |
| Debug console, hot reload, LuaLS setup & headless tests | [Debugging & Testing](../../../mods/debugging-and-testing.md) | [Cheatsheet (CLI)](cheatsheet.md#cli-and-tooling) · [Lifecycle & Architecture](lifecycle-and-architecture.md) |
| Look up any class, function, or `@alias` A–Z | [Modding Learning Roadmap](../../../mods/index.md) | [Complete Class, Function & A–Z Index](reference/class-index.md) |

<a id="dictionary-volumes"></a>

## Generated API Dictionary Volumes

1. **[Entrypoint & Core Types](reference/entrypoint-and-core.md)** — `CcbPlatformV1`, `ModDefinition`, `CcbResult`, `GameHandle`, coord/time/unit value types, and all 183 native export roots (18 classes / 1 function).
2. **[Content Definitions & Builders (`ccb.content`)](reference/content.md)** — 159 constructors, 70 `define_*`, 121 `edit_*`, 10 `upsert_*`, `ScriptMapgenContext`, and `MapgenPatch` (340 classes / 1,010 functions).
3. **[Runtime & Event Payloads (`ccb.runtime`)](reference/runtime-and-events.md)** — `CcbPlatformRuntime`, all `CcbNativeHook*`, `*HookPayload`, and policy context types (70 classes / 19 functions).
4. **[Domain Services (`ccb.services`)](reference/services.md)** — 68 categorized sub-services and 22 top-level snapshot/text helpers, including `space`, `environment_models`, `wounds`, and `needs` (505 classes / 951 functions).
5. **[NPC Dialogue System (`ccb.dialogue`)](reference/dialogue.md)** — `register_topic`, `extend_topic`, `PlatformDialogueContext`, `StaticDialoguePredicates`, and `StaticDialogueActions` (41 classes / 85 functions).
6. **[State, Tasks & Presentation](reference/state-tasks-presentation.md)** — `ccb.state`, `ccb.tasks`, `ccb.presentation`, and `PlatformCanvasContext` (17 classes / 32 functions).
7. **[Complete Class, Function & A–Z Index](reference/class-index.md)** — Categorized static helper index, `ccb_hooks.d.lua` SDK index, 55 `@alias` entries, A–Z jumpable tables for all 1,494 classes and 2,098 functions, plus full field listings for all 503 remaining helper types.

<a id="hooks-and-events"></a>

## Quick Reference & Hooks Dictionary

- **[Mod API Cheatsheet (`cheatsheet.md`)](cheatsheet.md)** — One-page Ren'Py-style summary of common signatures and patterns.
- **[Native Hooks & Events Dictionary (`hooks-reference.md`)](hooks-reference.md)** — Auto-generated from `ccb_hooks.d.lua`, `ccb_hooks.lua`, `hook_registry.cpp`, `hook_specs.cpp`, and `data/lua/std/*.lua`.

<a id="companion-guides"></a>

## Platform Deep Dives & Cookbooks

- **Foundations:** [Lua Platform v1 Overview](overview.md) · [Two-Stage Lifecycle & Architecture](lifecycle-and-architecture.md)
- **Deep Specifications:** [Native Hook Engine Deep Dive](reference/native-hooks.md) · [Declarative Dialogue & Widgets](reference/declarative-dialogue.md) · [Service Contracts & Return Envelopes](reference/services-contracts.md)
- **Topic Cookbooks:** [Items & Recipes](cookbook/items-and-recipes.md) · [Active Items, Buffs & Tasks](cookbook/active-items-buffs-and-tasks.md) · [Monsters & Mapgen](cookbook/monsters-and-mapgen.md) · [Dialogue & Missions](cookbook/dialogue-and-missions.md) · [Hooks, State & Co-op](cookbook/hooks-state-and-coop.md) · [CDDA JSON + EOC Migration](cookbook/cdda-eoc-migration.md) · [Native Hooks Migration](cookbook/native-hooks-migration.md)
