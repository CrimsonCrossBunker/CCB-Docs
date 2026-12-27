---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.sdl3-render-sync
title: 'Draft: SDL3 rendering synchronization'
language: en
status: draft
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
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- src/cata_tiles.cpp
- src/cata_shader.cpp
- src/pixel_minimap.cpp
- src/sdl_font.cpp
- src/sdltiles.cpp
- src/level_cache.h
- src/smooth_lighting.cpp
- data/shaders/lit_sample.glsl
- src/CMakeLists.txt
- tools/agent/test_shader_cmake_graph.py
source_symbols: []
source_queries: []
source_fingerprint: b6c9fb6600de97d5f52c1ceb26a11e7b1600e5bfb16dcc237b1591e91b8b71ed
authority: api-contract
verified_commit: 2c73fb184dc65321ffd1a10c8359949ac63e1205
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1227bd7ca8373ade72dd61a08bddaf81ec409947e45dcd11b94d6ae7e49b26d4
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-contract
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/sdl3-render-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/sdl3-render-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/sdl3-render-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/sdl3-render-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/2c73fb184dc65321ffd1a10c8359949ac63e1205
source_urls:
- path: src/cata_tiles.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/cata_tiles.cpp
- path: src/cata_shader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/cata_shader.cpp
- path: src/pixel_minimap.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/pixel_minimap.cpp
- path: src/sdl_font.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/sdl_font.cpp
- path: src/sdltiles.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/sdltiles.cpp
- path: src/level_cache.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/level_cache.h
- path: src/smooth_lighting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/smooth_lighting.cpp
- path: data/shaders/lit_sample.glsl
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/shaders/lit_sample.glsl
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/CMakeLists.txt
- path: tools/agent/test_shader_cmake_graph.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/tools/agent/test_shader_cmake_graph.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.sdl3-render-sync%29%3A+&body=Document+ID%3A+cpp.sdl3-render-sync%0ALanguage%3A+en%0AVerified+commit%3A+2c73fb184dc65321ffd1a10c8359949ac63e1205%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Draft: SDL3 rendering synchronization

> This draft describes the rendering synchronization built on CCB #987's SDL3 backend (not yet part of the main navigation). Attribution is preserved for the original authors and upstream #88716, #88880, #88720, #88318, #88754, #88873, and #88888.

## Preserved CCB behavior

Simulation remains the map-memory writer while rendering reads it without restoring per-frame memory sweeps. `RenderPrep` keeps sparse row caches, layer sidecars, and one combined dynamic refresh; atlas reloads include Lua sprite generations; Android input wakeups and fit-to-screen boundaries remain intact.

The minimap batches changed chunk pixels and creature beacons while keeping CCB chunk and composed-texture caches. Text rendering uses shared glyph pages, shelf allocation, and quad batches, with a software bitmap fallback. Tint and smooth lighting use SDL3 shaders while preserving device recovery and present-repair boundaries.

Painted or diagonal vehicle sprites currently keep classic geometry so CCB paint display stays intact. Treat this as a compatibility limitation, not full new-lighting coverage across every sprite.

## Acceptance limits

The generator compiled `10` SPIR-V shaders, and syntax checks passed `39` affected source/test translation units. Because the legacy `avatar` class and `level_cache` layouts changed on that branch, linking new files against old engine objects does not prove a matching build.

On combined branch #1000 (Clang 23, Release, C++17, SDL3, tiles, sound, `zh_CN`, and sole Lua Platform v1), matching game and test binaries built successfully. Out of `992` cases in scope, the broad run passed `991` and exposed a sight-cache setup assumption in one visible-NPC fixture. After fixing that fixture, `528` combined Lua and vision cases passed `86,021` assertions, and `6` integration regressions passed `2,567` assertions. Those are bounded runs, not a claim that a single process passed all `992` cases.

The binary passed independent load checks for the core game and all `18` affected non-obsolete mods (`19` identities total), including MoM dimension and Xedra data. Loading alone does not prove every new gameplay path, old-save compatibility, real GPUs, all desktop platforms, or Android devices.

Software rendering paths and simulated GPU recovery tests entered combined regression coverage. DXIL, MSL, real GPUs, mobile devices, and benchmark scenes remained unverified; no frame-rate gain is promised here.

Windows `vcpkg` builds use packaged `glslangValidator` and `shadercross` tools. Shared GLSL changes trigger recompilation, honoring requested `spv`, `dxil`, and `msl` formats while preserving fragment and vertex stages. Four CMake command-graph tests passed (covering tool paths with spaces, SPIR-V prerequisites, format selection, and non-`vcpkg` builds), which does not prove local Windows DXIL/MSL compilation.

## Contract check

Run the following command from the CCB repository root to verify the Lua platform contract checks:

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

Responsible human: LYHGLYTX.
