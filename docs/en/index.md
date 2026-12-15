---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: home
title: CCB Developer Documentation
language: en
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 180
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- GOVERNANCE.md
- ai/project-map.yml
- data/lua/LUA_FIRST_PLATFORM.md
source_symbols:
- require("ccb")
source_queries:
- Sources of truth
- Authority model
- Platform v1
source_fingerprint: f6dc4193cc7378a32cc3d0b71c6a663227057ae5adff2509ccd8e824322b195c
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c73140757b3f1e985d380ecc0bc89d3809a3b3be74bc77fe496f0cbf1f514216
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/GOVERNANCE.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28home%29%3A+&body=Document+ID%3A+home%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# CCB Developer Documentation

Welcome to the official developer guide, API reference, and architecture hub for **Cataclysm: Cleanwater Bomb (CCB)**.

In the current CCB architecture: **Lua Platform v1** (`require("ccb")`, `*.data.lua` + `main.lua`) is the sole native content and scripting language; legacy EOC (`effect_on_condition`), Lua v5, and global `game.*` tables have been completely removed; JSON is retained only for underlying engine configuration (UI, fonts, colors, keybindings, raw geography) and legacy static data compatibility; and the C++ engine is organized around a strict 4-layer (`L0–L3`) unidirectional architecture built via `CMake + Ninja + CMakePresets.json`.

---

## 4-Track Navigation

### 🧭 1. Newcomer 3-Track Router

Choose the shortest path for your contribution:

- **Track A: Lua Mod Author (Zero C++ Required)** — Create pure-Lua Mods using `tools/create_lua_mod.py` or a root `main.lua` + optional `mod.lua`, with VS Code / LuaLS `.d.lua` autocomplete and `--check-mods` / `ccb_headless` verification. Start with [First Contribution (3-Track Onboarding)](getting-started/first-contribution.md) or [Lua Platform v1: zero to running](api/lua/v1/overview.md).
- **Track B: C++ Engine Contributor** — Build `cataclysm-tiles`, `ccb_headless`, and `tests/standalone/` with `CMakePresets.json` + Ninja, following the `L0–L3` layer boundaries and `Responsible human` policy. See [Common contribution tasks](getting-started/common-tasks.md), [Experienced contributor quick index](getting-started/experienced-index.md), and [Core development guide](contributing/core-dev-guide.md).
- **Track C: Assets, Audio, Shaders & Localization** — Work on Tilesets, Soundpacks, fonts, Gettext `.po` catalogs, and SDL3/SDL_GPU shaders. See [Tileset](resources/tiles.md), [Sound & soundpack](resources/sound.md), [Fonts](resources/fonts.md), [SDL3 shaders](resources/shaders.md), and [Translation workflow](resources/translation.md).

---

### 🌙 2. Lua Platform v1 Modding & Cookbooks

- [Lua Platform v1: zero to running](api/lua/v1/overview.md): minimal Mod layout, optional `mod.lua` (`ccb.ModDefinition`), SDK setup, and `--check-mods` / `ccb_headless` checks.
- [Two-Stage Lifecycle & Architecture](api/lua/v1/lifecycle-and-architecture.md): shared ordered `*.data.lua` static VM vs. per-Mod isolated runtime `lua_State`, trusted-code stdlib, generation-checked `GameHandle`, `ccb.state`, and `ccb.tasks`.

#### Practical Cookbooks (6 Guides)

- [Items, Weapons, Armor, Multi-Pocket Containers, Recipes & Construction](api/lua/v1/cookbook/items-and-recipes.md)
- [Active Items, Buffs, Mutations, CBMs, Spells & Tasks](api/lua/v1/cookbook/active-items-buffs-and-tasks.md)
- [Monsters, Special Attacks, Item Groups, Mapgen & Scripted Spawning](api/lua/v1/cookbook/monsters-and-mapgen.md)
- [Typed NPC Dialogue Trees, Factions, Basecamps & Missions](api/lua/v1/cookbook/dialogue-and-missions.md)
- [Event Hooks, Interception, State Persistence & Co-op Ownership Rules](api/lua/v1/cookbook/hooks-state-and-coop.md)
- [CDDA JSON + EOC to CCB Lua Platform v1 Migration Cheat Sheet](api/lua/v1/cookbook/cdda-eoc-migration.md)

---

### 📚 3. Lua Platform v1 7-Volume API Reference

Generated directly from `ccb_platform_api_v1.json` and `ccb_platform_v1.d.lua`:

1. [Entrypoint & Core Types (`require("ccb")`, `ModDefinition`, `GameHandle`)](api/lua/v1/reference/entrypoint-and-core.md)
2. [Content Builders & Static Definitions (`ccb.content`)](api/lua/v1/reference/content.md)
3. [Runtime Handlers, Lifecycle Events & Synchronous Hooks (`ccb.runtime`)](api/lua/v1/reference/runtime-and-events.md)
4. [Domain Services (`ccb.services`)](api/lua/v1/reference/services.md)
5. [Typed NPC Dialogue System (`ccb.dialogue`)](api/lua/v1/reference/dialogue.md)
6. [Persistent State, Tasks & Presentation (`ccb.state` / `ccb.tasks` / `ccb.presentation`)](api/lua/v1/reference/state-tasks-presentation.md)
7. [Complete Class & Function Index](api/lua/v1/reference/class-index.md)

---

### ⚙️ 4. 4-Layer C++ Engine, Subsystems, Build & Governance

- **4-Layer Architecture & Contracts**: [Project architecture](architecture/overview.md), [Project map](architecture/project-map.md), [Design principles & extension contracts](architecture/design-principles.md), [Core engine lifecycle](architecture/core-engine-lifecycle.md), [Subsystem map](architecture/subsystem-map.md), and [Subsystems deep dive](architecture/subsystems-deep-dive.md).
- **Core Subsystems Manual**: [Characters & creatures](subsystems/character.md), [Items & pockets](subsystems/items.md), [Map & mapgen](subsystems/map.md), [Combat & damage](subsystems/combat.md), [Finite water & weather](subsystems/water.md), and [Vehicles & parts](subsystems/vehicles.md).
- **Build, 3-Tier Testing & Underlying JSON**: [Build overview & CMakePresets](build/overview.md), [Validation quickstart](validation/quickstart.md), [Testing strategy](validation/testing.md), [JSON contract overview](json/overview.md) (underlying config & legacy compatibility), and [JSON object types registry](reference/json-object-types.md).
- **Governance & AI Engineering**: [Responsible human](contributing/responsible-human.md), [AI-assisted development & anti-monolith gates](contributing/ai-assisted-development.md), and [Documentation policy](contributing/documentation-policy.md).
