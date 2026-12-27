---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.mapgen
title: Map generation subsystem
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
- src/domains/worldgen/mapgen.h
- src/domains/worldgen/mapgen.cpp
- src/domains/systems/mapgendata.h
- src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
- tests/mapgen_function_test.cpp
source_symbols:
- class mapgen_function
- class mapgendata
source_queries: []
source_fingerprint: 908d0eae882053f12c99c96b2e9c52656958848f2de199eaa9d0bf68f37741e8
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ba1fbe45348308f847ec4cab9bcc480982dc67b29fb874776cec8abbc09ca132
prerequisites:
- cpp.map
- cpp.overmap
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-mapgen
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/worldgen/mapgen.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/mapgen.h
- path: src/domains/worldgen/mapgen.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/mapgen.cpp
- path: src/domains/systems/mapgendata.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/mapgendata.h
- path: src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
- path: tests/mapgen_function_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/mapgen_function_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mapgen%29%3A+&body=Document+ID%3A+cpp.mapgen%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mapgen Subsystem

## What it does (in 3 sentences)

`mapgen` turns an overmap placeholder (such as a convenience store or cabin) into real `submap` tiles filled with walls, floors, furniture, loot, and monsters. Through `mapgendata`, it dispatches built-in C++ generators, blueprints, palettes, and nested mapgen, and it can hand primary generation or post-processing safely to Lua (`ccb.content.define_mapgen`, `ScriptMapgenContext`). For new buildings and variants, prefer Lua blueprints instead of writing a new C++ generator.

## Common tasks and source entry points

| What you want to change | First file to open |
| --- | --- |
| Generator base (`mapgen_function`) & dispatch flow | `src/domains/worldgen/mapgen.{h,cpp}`, `mapgen_functions.cpp` |
| Palette symbol-to-tile mapping | `src/domains/worldgen/mapgen_palette.cpp` |
| Per-call generation context | `src/domains/systems/mapgendata.h` |
| Thin C++ -> Lua generation/postprocess bridge | `src/scripting/lua_platform/lua_platform_mapgen_dispatch.{h,cpp}` |
| Regression tests | `tests/mapgen_function_test.cpp` |

### How C++ and Lua mapgen connect

1. During generation, `mapgen.cpp` calls `dispatch_mapgen_generate(dat)` via the domain script port. When a Lua primary generator owns that terrain ID, `lua_platform_mapgen_dispatch.cpp` runs it with `ScriptMapgenContext` instead of the fallback generator.
2. After static or built-in generation finishes, `mapgen.cpp` calls `dispatch_mapgen_postprocess(dat)` so Mods can patch props, loot, or local layouts onto vanilla structures.

## Core rules and pitfalls

- **Stay in bounds and avoid cyclic nesting**: every mapgen ID, palette, and nested reference must resolve cleanly without cycles, and rotated/joined writes must stay inside the target region.
- **Same seed, same output**: avoid uncontrolled random sources so replay and co-op stay deterministic.
- **Never include Lua headers in `worldgen/`**: all script calls go through `domain_script_port` / `IScriptHookRegistry` -> `lua_platform_mapgen_dispatch`.
- **Catch bad definitions early**: Lua `define_mapgen` registers and validates during `ordered_data_session`; runtime callback errors are caught by the error reporter so broken scripts do not silently leave corrupt state.

## Full engineering details (persistence / performance / verification)

- **Ownership & persistence**: static registries own `mapgen_function` and palettes; each run creates a local `mapgendata` writing into the target `map`, after which the `submap` owns generated tiles, items, fields, and vehicles. Static definitions are never saved, while deferred `mapgen_arguments` can persist.
- **Boundaries**: add a C++ generator under `src/domains/worldgen/` only when blueprints and Lua post-processing cannot express the algorithm, and ship a fixed-seed test.
- **Performance**: generating new areas can block the current frame; avoid full-registry scans or unbounded rejection loops.
- **Verification**:

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mapgen]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```
