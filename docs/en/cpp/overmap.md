---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.overmap
title: Overmap subsystem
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
- src/domains/worldgen/overmap.h
- src/domains/worldgen/overmap.cpp
- src/domains/systems/overmapbuffer.cpp
- tests/overmap_test.cpp
source_symbols:
- class overmap
source_queries: []
source_fingerprint: 3c0c2f34cf70a508e1d57760072be0f2800496ee58deb0c224b20c22c9fc9167
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: db60b5252cd4f10ccacd84ac62a854461930613b56873ee6e9367a99f5e1ee8e
prerequisites:
- architecture.overview
depends_on:
- cpp.map
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-overmap
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/overmap/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/overmap/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/overmap/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/worldgen/overmap.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/overmap.h
- path: src/domains/worldgen/overmap.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/worldgen/overmap.cpp
- path: src/domains/systems/overmapbuffer.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/overmapbuffer.cpp
- path: tests/overmap_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/overmap_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.overmap%29%3A+&body=Document+ID%3A+cpp.overmap%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Overmap Subsystem

## What it does (in 3 sentences)

An `overmap` is a large-scale map sheet covering **`180 × 180` overmap terrain tiles (OMTs)** (`OMAPX = OMAPY = 180`, spanning 10 underground levels through 10 above ground). It stores cities, roads, special location layouts, player notes, and deferred monster groups (`mongroup`) that are not loaded into the active window yet. Multiple sheets are coordinated by **`overmapbuffer`**, now attached directly to `WorldRuntime` instead of a process-wide global singleton.

## Common tasks and source entry points

| What you want to change | First file to open |
| --- | --- |
| Single `180 × 180` sheet and split helpers | `src/domains/worldgen/overmap.{h,cpp}`, `overmap_*.cpp` |
| Multi-sheet cache (via `WorldRuntime::overmaps()`) | `src/domains/systems/overmapbuffer.{h,cpp}` |
| Road reservations and special placement | `src/domains/worldgen/overmap_field_access.cpp`, `overmap_specials_place.cpp` |
| World save/load | `src/domains/savegame/savegame.cpp` |

- For Mod extensions, prefer Lua's `ccb.content.define_fixed_overmap_special`, `define_mutable_overmap_special`, and `ccb.services.overmap`.

## Core rules and pitfalls

- **Keep OMT coordinate mapping exact**: `tripoint_abs_omt` must map cleanly to its owning sheet and local cell so roads and rivers stitch seamlessly across boundaries.
- **Avoid accidental cold generation on reads**: querying ungenerated areas can trigger generation and disk I/O; use `ter_existing()` for read-only checks and bound search radii.
- **Deduplicate unique specials**: locations marked unique must preserve global placement state.
- **Never duplicate entities between deferred and active views**: transitioning a monster or NPC between `overmap` records and `creature_tracker` must neither duplicate nor drop it.
- **Atlas road reservations**: `overmap::is_atlas_road_reserved()` protects ground-level (`z == 0`) reserved highway tiles from field-access placement, while special placement checks compatibility via `overmap_specials_place.cpp`.

## Full engineering details (persistence / performance / verification)

- **Ownership**: `overmap` owns macro terrain, specials, and deferred groups; `overmapbuffer` (stored on `WorldRuntimeServices::overmaps`) manages caching and eviction per world without UI dependencies.
- **Persistence**: terrain layers, groups, camp/NPC references, and notes save with the world in `src/domains/savegame/savegame.cpp`; derived summaries and adjacency caches rebuild on load.
- **Performance**: wide-radius scans or long rays across unexplored territory can stall on generation and disk I/O; always bound radius and per-turn budgets.
- **Verification**:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[overmap]" --rng-seed 20261207
```
