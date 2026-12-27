---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.index
title: Modding Learning Roadmap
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
- data/lua/LUA_FIRST_PLATFORM.md
- data/mods/Lua_First_Example/README.md
- data/mods/Lua_First_Example/main.lua
source_symbols:
- require("ccb")
- ccb.ModDefinition
source_queries: []
source_fingerprint: ce9b0ad8b4de05dc1872fc4e1678abc682ea8a80b95d3d0da951368d83f33fcf
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f0558a9b41a231d066bf0db85d84f42ecdc2966de65f7d58f00877669ab0448f
prerequisites: []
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
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/mods/Lua_First_Example/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/README.md
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.index%29%3A+&body=Document+ID%3A+mods.index%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Modding Learning Roadmap

Welcome to the **Cataclysm: Cleanwater Bomb (CCB) Lua Platform v1** progressive modding track. Organized in a Ren'Py-style progression, these tutorials take you from zero to a working Mod, then introduce declarative content, gameplay logic, native hooks, NPC dialogue, mapgen, and automated testing one layer at a time.

Every chapter pairs directly with the **Mod API Dictionary** ([api/lua/v1/](../api/lua/v1/index.md)), so you learn by building and look up exact signatures when needed.

## Learning Path & Paired Dictionary

| Stage | Chapter | What You Learn | Paired API Dictionary |
| --- | --- | --- | --- |
| 0. Entry | **This page: Learning Roadmap** | Mental model, directory conventions, tutorial vs dictionary split | [API Dictionary Portal](../api/lua/v1/index.md) · [Cheat Sheet](../api/lua/v1/cheatsheet.md) |
| 1. Start | [Build Your First Mod in 10 Minutes](./quickstart.md) | Manifest-free layout, `mod.lua`, `tools/create_lua_mod.py`, minimal item + recipe, `ccb_headless` check | [Entrypoint & Core](../api/lua/v1/reference/entrypoint-and-core.md) · [Lifecycle & Architecture](../api/lua/v1/lifecycle-and-architecture.md) |
| 2. Content | [Declarative Content with `.data.lua`](./content-data-lua.md) | `ordered_data_files`, items/recipes/monsters/spells/mutations/terrain/furniture/vehicles, `copy_from`, i18n | [Content Dictionary](../api/lua/v1/reference/content.md) |
| 3. Logic | [Gameplay Logic with `require("ccb")`](./scripting-and-services.md) | Strong `GameHandle`, `CcbResult` error handling, `ccb.services.*`, `ccb.state`, `ccb.tasks`, non-blocking UI | [Services Dictionary](../api/lua/v1/reference/services.md) · [State / Tasks / Presentation](../api/lua/v1/reference/state-tasks-presentation.md) |
| 4. Events | [Native Hook Engine & Event-Driven Modding](./native-hooks-and-events.md) | `ccb.runtime.on/hook` priorities, `require("ccb_hooks")` composition, conflict diagnostics, `hooks_frozen` | [Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md) · [Runtime & Events](../api/lua/v1/reference/runtime-and-events.md) |
| 5. World | [Declarative NPC Dialogue & Scripted Mapgen](./dialogue-and-mapgen.md) | `ccb.dialogue`, `PlatformDialogueContext`, `ScriptMapgenContext`, `MapgenPatch`, transactional updates | [Dialogue Dictionary](../api/lua/v1/reference/dialogue.md) · [Declarative Dialogue Guide](../api/lua/v1/reference/declarative-dialogue.md) |
| 6. Tooling | [Debugging Console, Hot Reload & Testing](./debugging-and-testing.md) | Hooks / Lua / Lua Errors tabs, hot reload, notify modes, LuaLS autocomplete, `ccb_headless` testing | [Cheat Sheet: CLI & Tooling](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [Validation Quickstart](../validation/quickstart.md) |

## Four Core Mental Models

1. **Single public entry `require("ccb")`**: Every Mod runs in its own Lua 5.4 state and receives its bound Platform v1 table via `local ccb = require("ccb")` (check `ccb.platform_version == 1`). Cross-Mod hook composition uses the pure-Lua SDK `require("ccb_hooks")`.
2. **Manifest-free**: Lua Platform v1 Mods do not need `modinfo.json` or a required `lua/` subdirectory. A minimal Mod only needs a root `main.lua`; add an optional `mod.lua` returning `ccb.ModDefinition { ... }` when you want explicit metadata, dependencies, or ordered `.data.lua` loading.
3. **Load transaction vs runtime services**: Static definitions (`ccb.content.*` and `.data.lua`) stage, validate, and commit inside a load transaction that rolls back cleanly on failure. Runtime behavior registers named handlers via `ccb.runtime.handler`, triggered by events, hooks, item use, dialogue, or persistent tasks.
4. **Strong handles, replayability & non-blocking UI**: Entities are accessed through generation-checked `GameHandle` values (never persist live handles across saves). Prefer `ccb.presentation.*` and `ccb.services.interaction.*` for player choices so headless checks, replays, and multiplayer paths never stall on blocking popups.

## Tutorials vs API Dictionary

- **Modding Tutorials (this track)**: Step-by-step guides introducing only what you need for each milestone, paired with runnable snippets.
- **Mod API Dictionary ([api/lua/v1/](../api/lua/v1/index.md))**: Auto-generated and verified from CCB's `data/lua/types/ccb_platform_v1.d.lua` and `data/lua/types/ccb_hooks.d.lua`, covering every class, field, parameter, and return value.

## Companion Examples

- Minimal CI-verified example: `examples/complete-lua-mod/` (ID `ccb_docs_lua_example`, continuously checked with `--check-mods`).
- Tutorial companion example: `examples/lua-tutorial-mod/` (ID `ccb_docs_tutorial_mod`, demonstrating `mod.lua` + `.data.lua` + `ccb.content.Item`/`Recipe` + `CcbResult` + `ccb.state` + `ccb.tasks` + `ccb.presentation.choose`).
- Full vertical slice inside CCB source: `data/mods/Lua_First_Example/`.

Ready to build? Jump straight to **[Chapter 1: Build Your First Mod in 10 Minutes](./quickstart.md)**.
