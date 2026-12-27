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
- src/domains/systems/mod_manager_lua_io.cpp
source_symbols:
- class mod_manager
- class ordered_data_session
source_queries: []
source_fingerprint: 62ed416cd008da95ae87c9fc699ef7fb74fb62afc77b1d0bc1b0c97beec886bc
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 2b30d0698807c09ed0945e778c03409bab3453979faf2b09b9e05b27fc013ff5
prerequisites: []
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/systems/mod_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mod_manager.h
- path: src/domains/systems/mod_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mod_manager.cpp
- path: src/domains/systems/mod_id_compat.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mod_id_compat.h
- path: src/legacy_frontends/worldfactory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/worldfactory.cpp
- path: src/scripting/lua_platform/lua_platform_loader.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_loader.h
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/worldfactory_test.cpp
- path: src/domains/systems/mod_manager_lua_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mod_manager_lua_io.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mod-loading%29%3A+&body=Document+ID%3A+cpp.mod-loading%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod Loading Subsystem

## What it does (in 3 sentences)

`mod_manager` is CCB's Mod discovery and load-order coordinator: at startup it scans `data/mods/` and user Mod directories, resolves dependencies, and feeds ordered source lists to the static and runtime loaders. For new external Lua Mods, simply placing `main.lua` or `mod.lua` inside a subfolder is enough to be discovered automatically — **no `modinfo.json` is required**. Use this page when a Mod does not show up or fails dependency validation.

## Common tasks and source entry points

| Task / symptom | First file to inspect |
| --- | --- |
| Scan depth, skipped folders, and discovery triggers | `src/domains/systems/mod_manager.cpp` (`collect_mod_dirs`) |
| `mod.lua` validation, entry resolution, and data-only Mods | `src/domains/systems/mod_manager_lua_io.cpp` (`resolve_lua_mod_entry`, `load_lua_platform_mod`) |
| Canonical core ID `ccb` vs. legacy alias `dda` | `src/domains/systems/mod_id_compat.h` |
| Startup execution-risk notice & world binding | `src/legacy_frontends/worldfactory.cpp` |
| Two-stage loading and `ordered_data_session` | `src/scripting/lua_platform/lua_platform_loader.{h,cpp}` |

### Actual discovery rules (verified against source)

1. **New Lua Mods do NOT need `modinfo.json`**: `collect_mod_dirs()` walks subdirectories at depth **`1..6`** and automatically collects any folder containing **`main.lua` or `mod.lua`**. It skips 13 non-Mod directory names (`.git`, `.hg`, `.svn`, `gfx`, `sound`, `sounds`, `fonts`, `lang`, `locale`, `locales`, `node_modules`, `__pycache__`, `obj-lua`).
2. **Data-only Lua Mods can even omit `main.lua`**: per `resolve_lua_mod_entry()` in `mod_manager_lua_io.cpp`, if `mod.lua` enables `ordered_data_files = true` (or declares `world_options` / `interaction_world_options`) without setting `entry` and no `main.lua` exists, loading succeeds with no runtime entry script.
3. **Role of `modinfo.json`**: kept strictly for built-in packs and legacy compatibility paths. Author new Mod metadata with `mod.lua` returning `ccb.ModDefinition`.

## Core rules and pitfalls

- **Show the risk notice first**: `lua_execution_notice()` must run before executing any arbitrary `mod.lua` code (shown once per loading flow).
- **Keep `entry` inside the Mod root**: `entry` must be a non-empty relative path (≤ 4096 bytes, no NUL byte) whose canonical path stays inside the Mod root directory.
- **Canonical core ID is `ccb`**: legacy `dda` references are normalized to `ccb` and deduplicated by `mod_id_compat.h`; `mods.json` writes `ccb`.
- **Unique IDs and acyclic dependencies**: IDs must be `1..256` bytes with no self-dependencies; a Mod root containing more than one legacy `MOD_INFO` is rejected with a diagnostic entry.
- **Two-stage load with rollback**: static `*.data.lua` runs in a shared `ordered_data_session` alongside passive JSON; then each enabled Mod receives its own `lua_State`, and any failure discards the entire candidate batch atomically. EOC loading is fully removed.

## Full engineering details (persistence / performance / verification)

- **Persistence**: `mods.json` in each world directory stores the ordered canonical Mod ID list; discovery state and dependency graphs are rebuilt at startup.
- **Ownership**: `mod_manager` owns `MOD_INFORMATION` metadata and dependency topology; `ContentDatabase` and per-Mod `lua_State` instances own loaded definitions and script state.
- **Performance**: large modpacks affect startup and `--check-mods`; `ordered_data_session` shares one VM and persists bytecode (`flush_bytecode_cache`) and static FlexBuffer packs (`flush_static_fb_cache`) to speed up subsequent launches.
- **Verification**:

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mod_manager]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check

# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```
