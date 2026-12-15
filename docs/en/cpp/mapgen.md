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
source_fingerprint: c8eaf18042e91d53392d9f76dcd2eb9b5696182da82ec7be39a1cc682308e6e7
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 559434b2a8f413e0d5006c81d3590f23f720bd5667ceb342f381e59631f928e1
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/worldgen/mapgen.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/mapgen.h
- path: src/domains/worldgen/mapgen.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/worldgen/mapgen.cpp
- path: src/domains/systems/mapgendata.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/mapgendata.h
- path: src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_mapgen_dispatch.h
- path: tests/mapgen_function_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/mapgen_function_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mapgen%29%3A+&body=Document+ID%3A+cpp.mapgen%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Map generation subsystem

## Responsibilities

`mapgen` (`src/domains/worldgen/mapgen.h`) converts `overmap` terrain and regional context into `submap` grid contents via `mapgendata` (`src/domains/systems/mapgendata.h`), dispatching built-in C++ generators, passive static/Lua `define_mapgen` blueprints, palettes, nested chunks, rotations, and post-processors. Scripted mapgen callbacks invert through L1 `IScriptHookRegistry::invoke_mapgen_hook` into L2 `lua_platform_mapgen_dispatch`.

## Entry points

- Core engine & generators: `src/domains/worldgen/mapgen.h`, `src/domains/worldgen/mapgen.cpp`, `src/domains/worldgen/mapgen_functions.cpp`, `src/domains/worldgen/mapgen_palette.cpp`
- Generation context: `src/domains/systems/mapgendata.h`
- Lua Platform v1 dispatch: `src/scripting/lua_platform/lua_platform_mapgen_dispatch.{h,cpp}`

## Data ownership

Static registries own `mapgen_function` and palette definitions; a single invocation constructs a scoped `mapgendata` context writing into a target `map`, after which the target `submap` owns all generated terrain, furniture, items, fields, and vehicles.

## Dependencies

Depends on overmap terrain/specials, `regional_settings`, map data registries, `SeededRandomSource`/RNG, coordinate transforms, palette resolution, and `IScriptHookRegistry`.

## Lifecycle

Static definitions and `ccb.content.define_mapgen` load and finalize at startup; exploration triggers generator selection and placement; post-processors apply regional rules; resulting `submap`s persist via standard map saves.

## Invariants

- All `mapgen` IDs, palettes, and nested chunks resolve acyclically.
- Joins, rotations, and writes stay strictly within target grid bounds.
- Fixed seeds reproduce deterministic outputs; scripted hooks run cleanly through the callback inversion port.

## Extension points

- Author buildings, palettes, and post-processors in **Lua Platform v1** (`ccb.content.define_mapgen`, `define_mapgen_palette`, `PostProcessGenerator`).
- Add built-in C++ generators under `src/domains/worldgen/` only when data layouts cannot express the algorithm, paired with seeded tests.

## Serialization

Static `mapgen` definitions do not enter savegames; deferred `mapgen_arguments` serialize when needed, and realized `submap`s persist normally.

## Validation

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mapgen]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## Performance

Exploration mapgen executes synchronously on sector entry; avoid repeated registry scans or unbounded rejection loops.

## CCB differences

CCB moved worldgen into `src/domains/worldgen/`, isolated Lua mapgen hooks behind `IScriptHookRegistry::invoke_mapgen_hook`, and supports typed `define_mapgen` authoring in Lua Platform v1.
