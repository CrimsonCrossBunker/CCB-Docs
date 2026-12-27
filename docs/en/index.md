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
translation_source_fingerprint: 37ada2aec32efb44be5c87b41c1f2419d718e0354aba1c805797a56da0a7cec3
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

<section class="ccb-hero" aria-label="Documentation portal overview" markdown="1">

Cataclysm: Cleanwater Bomb · Lua Platform v1
{ .ccb-hero__eyebrow }

# CCB Developer Documentation Hub { .ccb-hero__title }

A dual-track documentation portal for Mod authors, engine contributors, and localization collaborators. **Lua Platform v1** (`require("ccb")`, `mod.lua` + `*.data.lua` + `main.lua`) is the sole supported scripting and content-extension API; the C++ engine follows a strict `L0–L3` four-layer architecture built with `CMake + Ninja + CMakePresets.json`.
{ .ccb-hero__lead }

<div class="ccb-hero__actions" markdown="1">
[Start Modding Tutorials](mods/index.md){ .ccb-btn .ccb-btn--primary }
[Browse API Dictionary](api/lua/v1/index.md){ .ccb-btn .ccb-btn--secondary }
[Getting Started](getting-started/index.md){ .ccb-btn .ccb-btn--secondary }
</div>

</section>

## Choose Your Track

<div class="ccb-track-grid" markdown="1">

<div class="ccb-track-card ccb-track-card--tutorial" markdown="1">
<span class="ccb-track-badge">Track 1 · Step-by-Step Tutorials</span>

### Progressive Guides & Hands-On Tutorials

Follow a guided path from setup, your first Lua Mod, declarative content, and runtime scripting to native hooks, dialogue trees, testing, and community contributions.

- [Getting Started: Overview, Build & 3-Tier Testing](getting-started/index.md)
- [Install, Run & Troubleshooting](getting-started/install-and-run.md)
- [Modding Learning Roadmap](mods/index.md)
- [Build Your First Mod in 10 Minutes](mods/quickstart.md)
- [Declarative Content with `.data.lua` & i18n](mods/content-data-lua.md)
- [Scripting, Persistence & Non-Blocking UI](mods/scripting-and-services.md)
- [Native Hooks & Event-Driven Modding](mods/native-hooks-and-events.md)
- [Contributing & `Responsible human` Policy](contributing/responsible-human.md)
- [Crowdin & `CCB-Translations` Localization Guide](contributing/localization.md)

</div>

<div class="ccb-track-card ccb-track-card--reference" markdown="1">
<span class="ccb-track-badge">Track 2 · Reference Dictionary</span>

### Complete Signatures, Hooks & Engine Reference

Generated directly from CCB contracts (`ccb_platform_api_v1.json`, `ccb_platform_v1.d.lua`, `ccb_hooks.d.lua`) for fast lookup while writing Mods or engine code.

- [Mod API Dictionary Portal](api/lua/v1/index.md)
- [Quick Reference & Common Signatures Cheatsheet](api/lua/v1/cheatsheet.md)
- [Native Hooks & Events Dictionary](api/lua/v1/hooks-reference.md)
- [Domain Services Reference (`ccb.services`)](api/lua/v1/reference/services.md)
- [Content Builders Reference (`ccb.content`)](api/lua/v1/reference/content.md)
- [Complete Class, Alias & Function Index](api/lua/v1/reference/class-index.md)
- [4-Layer C++ Project Map](architecture/project-map.md)

</div>

</div>

## Quick Entry by Role

<div class="ccb-role-grid" markdown="1">

<div class="ccb-role-card" markdown="1">
Player / Newcomer
{ .ccb-role-card__tag }

### I'm a Player / Newcomer

Learn how CCB is organized, how to run and troubleshoot builds, and where to make your first contribution.

[Getting Started](getting-started/index.md) · [Install & Run](getting-started/install-and-run.md)
</div>

<div class="ccb-role-card" markdown="1">
Lua Mod Author
{ .ccb-role-card__tag }

### I Want to Build a Mod

No C++ compile required: author Mods with `mod.lua`, `*.data.lua`, and `main.lua`, with LuaLS autocomplete and headless tests.

[Quickstart](mods/quickstart.md) · [Debugging & Testing](mods/debugging-and-testing.md)
</div>

<div class="ccb-role-card" markdown="1">
API Reader
{ .ccb-role-card__tag }

### I Want to Look Up an API

Jump straight to `require("ccb")` signatures, `GameHandle`, `CcbResult`, hook payloads, and type definitions.

[Cheatsheet](api/lua/v1/cheatsheet.md) · [Hooks Dictionary](api/lua/v1/hooks-reference.md)
</div>

<div class="ccb-role-card" markdown="1">
Engine / Localization
{ .ccb-role-card__tag }

### I Want to Contribute / Translate

Follow the `L0–L3` architecture wall, fast pre-commit gates, and Crowdin / `CCB-Translations` localization workflow.

[Core Dev Guide](contributing/core-dev-guide.md) · [Localization Guide](contributing/localization.md)
</div>

</div>

## Engine, Build & Ecosystem

<div class="ccb-section-grid" markdown="1">

<div class="ccb-mini-card" markdown="1">

### Architecture & Subsystems

- [CCB Project Architecture](architecture/overview.md)
- [Design Principles & Extension Contracts](architecture/design-principles.md)
- [Subsystem Map](architecture/subsystem-map.md)
- [Characters](subsystems/character.md) · [Items & Pockets](subsystems/items.md)
- [Map & Mapgen](subsystems/map.md) · [Combat & Damage](subsystems/combat.md)
- [Finite Water](subsystems/water.md) · [Vehicles & Parts](subsystems/vehicles.md)

</div>

<div class="ccb-mini-card" markdown="1">

### Build & Validation

- [CMakePresets Build Overview](build/overview.md)
- [Validation Quickstart](validation/quickstart.md)
- [3-Tier Testing Strategy](validation/testing.md)
- [Debugging Guide](validation/debugging.md)
- [Platform Support Matrix](platforms/matrix.md)

</div>

<div class="ccb-mini-card" markdown="1">

### Operations & Resources

- [Crowdin & Localization](resources/translation.md)
- [Tilesets](resources/tiles.md) · [Sound & Soundpacks](resources/sound.md)
- [Fonts](resources/fonts.md) · [SDL3 Shaders](resources/shaders.md)
- [Packaging](operations/packaging.md) · [Releases](operations/releases.md)
- [Security & License](governance/security-license.md)

</div>

</div>

<div class="ccb-home-note" markdown="1">
**Keyboard shortcuts**: press `/` to focus search (bilingual indexing), `Alt+L` to switch to the matching language page, and `Alt+I` to report an issue on the current page.
</div>
