---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: compatibility.mods
title: Mod compatibility
language: en
status: active
doc_type: explanation
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- CONTRIBUTING.md
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- src/domains/systems/mod_manager.cpp
- src/domains/systems/mod_manager_split_lua_io.cpp
- src/domains/game/game_io.cpp
- src/domains/game/worldfactory.h
- src/scripting/lua_platform/lua_platform_loader.cpp
- tests/lua_platform_test.cpp
- tests/worldfactory_test.cpp
source_symbols: []
source_queries: []
source_fingerprint: d7f3dc3b5a955d0efc897e826a79af8b4991a0f3cdad0866d3cff052ba2f9819
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: cb91bb4551318c0de5d9390e212f7680895bc6dd6c8d7910a86eb95d63caee56
prerequisites:
- architecture.overview
depends_on:
- compatibility.save
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- json-load
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: compatibility
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/compatibility/mods/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/compatibility/mods/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/compatibility/mods/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/compatibility/mods/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: src/domains/systems/mod_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_manager.cpp
- path: src/domains/systems/mod_manager_split_lua_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_manager_split_lua_io.cpp
- path: src/domains/game/game_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/game/game_io.cpp
- path: src/domains/game/worldfactory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/game/worldfactory.h
- path: src/scripting/lua_platform/lua_platform_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_loader.cpp
- path: tests/lua_platform_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/lua_platform_test.cpp
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/worldfactory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28compatibility.mods%29%3A+&body=Document+ID%3A+compatibility.mods%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod compatibility

Mod compatibility covers identifiers, dependencies, load order, optional
interactions, save data, and `Lua Platform v1` public scripting contracts. It
is broader than whether a mod's JSON parses once.

## Stable boundaries

- Keep published type and object IDs stable or provide supported migration and
  obsoletion data.
- Declare dependencies explicitly via `dependencies` in `mod.lua`
  (`ccb.ModDefinition`); do not rely on alphabetical file order or another mod
  being present by accident. `modinfo.json` is retired for new mods and retained
  only for legacy or test compatibility.
- Put conditional content for another loaded mod under
  `mod_interactions/<other-mod-id>/`. Interaction content loads after ordinary
  mod content; directory IDs are case-sensitive and nested multi-mod
  combinations are not supported by the current implementation.
- EOC (`effect_on_condition`) has been removed from CCB and Lua v5 APIs are
  retired; all native scripting and dynamic behaviour must use
  `Lua Platform v1` (`mod.lua` / `main.lua` and `require("ccb")`), treating the
  public surface in `ccb_platform_v1.d.lua` and `ccb_platform_api_v1.json` as
  the behaviour and API contract.
- Static JSON is retained only for underlying engine configuration and
  compatibility object definitions; mods must not introduce EOC fields or
  retired Lua v5 manifest fields.

## Validation

Load the mod alone with its declared dependencies, then with each supported
interaction set. Create a world, exercise the changed content, save, reload,
and inspect the first loader error and Lua Platform v1 diagnostics. A complete
example mod should be loaded as a whole in tests or CI rather than being
validated only as isolated JSON files.

Compatibility claims must name the CCB commit, mod versions, dependency set,
and platform. Upstream compatibility does not automatically imply CCB
compatibility because registrations, JSON object definitions, and the
`Lua Platform v1` surface can diverge.
