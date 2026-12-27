---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.save
title: Save subsystem
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/savegame/savegame.cpp
- src/domains/savegame/savegame_json.cpp
- src/domains/savegame/savegame_legacy.cpp
- src/domains/savegame/character_component_codec.h
- src/sim/world/component_codec.h
- tests/worldfactory_test.cpp
source_symbols:
- const int savegame_version = 39;
- CHARACTER_COMPONENT_SCHEMA_VERSION
source_queries: []
source_fingerprint: 01f2d6d03a9021d1b729e06f1ca554fb54858498fe5d2311743d12c724eb530d
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4e9fa615ab493f15541c107d1eab20bc7d76cc7ffe2948c1f67d381c3b30890c
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: save-compatibility
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/save/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/save/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/save/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/save/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/savegame/savegame.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_json.cpp
- path: src/domains/savegame/savegame_legacy.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_legacy.cpp
- path: src/domains/savegame/character_component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/character_component_codec.h
- path: src/sim/world/component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/component_codec.h
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/worldfactory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.save%29%3A+&body=Document+ID%3A+cpp.save%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Save subsystem

## What it does (in 3 sentences)

The Save subsystem (`src/domains/savegame/`) acts like a "versioned packing warehouse": it writes worlds, characters, monsters, vehicles, items, active tasks, factions, missions, and mod order as versioned JSON, swapping temporary files atomically so a crash mid-save does not corrupt an existing world.
Character component fields are described declaratively with `component_schema` / `character_component_codec`, allowing savegames, multiplayer snapshots, blueprints, and Zeus inspection to share one field definition instead of four separate serializers.
If you only need to save Lua mod data, use `ccb.state` (see [Lua lifecycle and architecture](../api/lua/v1/lifecycle-and-architecture.md)); come here when adding persistent C++ world or character fields.

## Common tasks and source entry points

| Version constant | Current value (CCB `1907333`) | Location |
| --- | --- | --- |
| `savegame_version` | `39` | `src/domains/savegame/savegame.cpp:64` |
| `CHARACTER_COMPONENT_SCHEMA_VERSION` | `32U` | `src/domains/savegame/character_component_codec.h:17` |

- **Add a persistent character field**: declare the field, any `legacy_alias`, and a safe default using `component_schema<Record>` (`src/protocol/component_schema.h`) in `src/domains/savegame/character_component_codec.{h,cpp}` and `src/sim/world/component_codec.{h,cpp}`, then add a round-trip test.
- **Edit world or domain save/load code**: core orchestration and version tags live in `src/domains/savegame/savegame.cpp`, `savegame_json.cpp`, and `savegame_legacy.cpp`; domain shards include `savegame_character_store.cpp`, `savegame_character_load.cpp`, and `savegame_submap.cpp`.
- **Check older-save compatibility**: loaders read `savegame_loading_version`, resolve renamed fields via `legacy_alias`, and fill safe defaults for newly added fields.

## Key rules and pitfalls

- **Each object serializes once from its owner**: never persist raw pointers, derived caches (such as aggregated stat caches), or UI window layouts—rebuild them after load.
- **Protect old saves before bumping versions**: keep `legacy_alias` when renaming fields and supply defaults for new fields; bump `savegame_version` or `CHARACTER_COMPONENT_SCHEMA_VERSION` only when an explicit migration is required.
- **Never clobber valid saves on write failure**: write to a temporary file first and replace the target atomically only after serialization succeeds.
- **Legacy player class mapping**: historical `avatar` save records map automatically onto isomorphic `Character` + `PlayerSessionState` during load.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and lifecycle

- **Ownership**: each runtime owner serializes its own persistent data while the world directory owns the files on disk. Save code orchestrates I/O without becoming a second runtime owner.
- **Dependencies**: filesystem APIs, JSON archives, `component_schema`, domain `serialize`/`deserialize` hooks, stable IDs, mod order, and migration helpers—zero L3 UI dependencies.
- **Lifecycle**: new worlds initialize at `savegame_version` -> saves emit `savegame_loading_version` and `write_schema_fields_json` output atomically -> loads check historical versions and `legacy_alias`, reconnect references, and rebuild derived caches.

### Performance

Large worlds serialize huge object graphs. Keep writes streaming and avoid quadratic ID-reconnection loops during load.

### Verification

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "component_codec"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[refactor_safety][save_roundtrip]" --rng-seed 20261207
```

<details>
<summary>CCB differences from upstream</summary>

CCB consolidated savegame code under `src/domains/savegame/`, introduced declarative `component_codec` / `character_component_codec` shared across saves, multiplayer, blueprints, and Zeus, and retired the standalone `avatar` class boundary.

</details>
