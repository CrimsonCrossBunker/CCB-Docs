---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.mod-loading
title: Mod-loading subsystem
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/systems/mod_manager.h
- src/domains/systems/mod_manager.cpp
- src/domains/systems/mod_id_compat.h
- src/legacy_frontends/worldfactory.cpp
- src/scripting/lua_platform/lua_platform_loader.h
- tests/worldfactory_test.cpp
source_symbols:
- class mod_manager
- class ordered_data_session
source_queries: []
source_fingerprint: 3a9e10f2b411dcaba416d08339b29b132983564548386946e3409c452c59bc43
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: bd90ffb606f8c500310ff8f4a9e4fc72798eacc3cdc645e334dea3201ec9d1cf
prerequisites:
- compatibility.mods
depends_on:
- cpp.save
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
- lua-contract
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: mod-loading
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mod-loading/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mod-loading/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mod-loading/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mod-loading/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/systems/mod_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_manager.h
- path: src/domains/systems/mod_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_manager.cpp
- path: src/domains/systems/mod_id_compat.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mod_id_compat.h
- path: src/legacy_frontends/worldfactory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/worldfactory.cpp
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_loader.h
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/worldfactory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mod-loading%29%3A+&body=Document+ID%3A+cpp.mod-loading%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod-loading subsystem

## Responsibilities

`mod_manager` (`src/domains/systems/mod_manager.h`) discovers core and external mods (`modinfo.json` and optional `mod.lua` returning `ccb.ModDefinition`), builds the dependency graph, normalizes canonical core ID `ccb` alongside legacy alias `dda`, applies mod migration/obsoletion rules, and feeds ordered source sets to static loaders and **Lua Platform v1**.

## Entry points

- Manager & ID compatibility: `src/domains/systems/mod_manager.{h,cpp}`, `src/domains/systems/mod_id_compat.h`
- Trusted-code notice & world wiring: `src/legacy_frontends/worldfactory.cpp`, `src/domains/game/game_io.cpp`
- Lua Platform v1 loader: `src/scripting/lua_platform/lua_platform_loader.{h,cpp}` (`ordered_data_session`, `read_mod_definition`, `prepare_mods`)

## Data ownership

`mod_manager` owns discovered `MOD_INFORMATION` records, dependency trees, and migration tables; `WORLD` owns the ordered active mod list (`mods.json`); `ContentDatabase` and per-mod `lua_State` instances own loaded definitions and script state.

## Dependencies

Depends on filesystem paths, `modinfo.json`/`mod.lua`, topological dependency sorting, localization, trusted-code risk notification callbacks, and `lua_platform_loader`. **EOC has been removed**; all scripted mods load strictly via `Lua Platform v1` (`require("ccb")`).

## Lifecycle

Construct `mod_manager` with execution-risk notice callback -> scan `data/mods/` and user mod directories (`read_mod_definition`) -> validate acyclic dependencies and topological order -> run ordered static `*.data.lua` (`ordered_data_session`) and passive JSON -> prepare and commit isolated per-mod `lua_State` runtimes (rolling back on error).

## Invariants

- Canonical core ID is `ccb`; legacy `dda` dependencies and saved world entries normalize and deduplicate cleanly without loading a second core.
- Mod IDs are unique, self-dependencies are forbidden, and dependencies always precede dependents.
- The trusted-code risk notice executes before evaluating `mod.lua`.

## Extension points

Express mod metadata, dependencies, conflicts, and migrations in `mod.lua` (`ccb.ModDefinition`) or `modinfo.json`; new loader phases must preserve deterministic order, provenance, and `--check-mods` / `ccb_headless --verify-only` checks.

## Serialization

`mods.json` stores the world's ordered mod ID list (canonicalizing `ccb` on save); discovered metadata and dependency graphs rebuild at startup.

## Validation

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mod_manager]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check

# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## Performance

Startup and `--check-mods` throughput depend on mod loading; `ordered_data_session` shares one Lua VM across static files and leverages bytecode/static FlexBuffer caches (`flush_bytecode_cache`, `flush_static_fb_cache`).

## CCB differences

CCB standardized the core ID as `ccb` (with `dda` alias support), adopted two-stage `Lua Platform v1` loading with atomic candidate rollback, and retired all EOC mod loading paths.
