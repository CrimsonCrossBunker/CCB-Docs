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
source_fingerprint: da3b22dff5676de9eb923d29fe6fa489da021ceff82782d751d8f55bdb314a9d
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e4c4eb93ab9fadd4dc8b9d86e32d66ab0d53b61b44c1df4f37464300b174e9f2
prerequisites:
- compatibility.save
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/savegame/savegame.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_json.cpp
- path: src/domains/savegame/savegame_legacy.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_legacy.cpp
- path: src/domains/savegame/character_component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/character_component_codec.h
- path: src/sim/world/component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/component_codec.h
- path: tests/worldfactory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/worldfactory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.save%29%3A+&body=Document+ID%3A+cpp.save%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Save subsystem

## Responsibilities

The save subsystem (`src/domains/savegame/`) persists world state, isomorphic `Character`, `PlayerSessionState`, NPCs, `monster`s, `overmap`, `submap`s, `vehicle`s, `item`s, `player_activity`, factions, missions, map memory, and mod lists using versioned JSON and atomic writes—unified with multiplayer snapshots, blueprints, and Zeus inspection via declarative **`component_schema` / `character_component_codec`**.

## Entry points

- Core save/load & version boundary: `src/domains/savegame/savegame.cpp` (`const int savegame_version = 39;`), `src/domains/savegame/savegame_json.cpp`, `src/domains/savegame/savegame_legacy.cpp`
- Declarative component codecs: `src/protocol/component_schema.h`, `src/sim/world/component_codec.{h,cpp}`, `src/domains/savegame/character_component_codec.{h,cpp}`
- Domain save shards: `savegame_character_*.cpp`, `savegame_item_*.cpp`, `savegame_submap.cpp`, `savegame_basecamp_*.cpp`

## Data ownership

Each runtime owner serializes its own persistent fields, and the world directory owns the save file set. Save code orchestrates I/O without becoming a second runtime owner; derived caches, raw pointers, and UI layouts never persist and rebuild after load.

## Dependencies

Depends on filesystem APIs, JSON archives, declarative `component_schema`, domain `serialize`/`deserialize` hooks, stable IDs, mod order, and migration logic, with zero L3 UI dependencies.

## Lifecycle

New worlds initialize at `savegame_version`; saves write version tags and schema fields (`write_schema_fields_json`) atomically via temporary files; loads inspect `savegame_loading_version`, apply `legacy_alias` / safe defaults, reconnect ownership/IDs, and rebuild caches.

## Invariants

- Every object serializes once from its authoritative owner; raw pointers and derived caches never persist.
- Schema evolutions retain `legacy_alias` or safe defaults, bumping `savegame_version` / `CHARACTER_COMPONENT_SCHEMA_VERSION` only for explicit migrations.
- Failed writes never clobber valid existing save files.

## Extension points

Declare new structured fields using versioned `component_schema<Record>` in `src/domains/savegame/` and `src/sim/world/component_codec.h` so savegames, MP replication, and Zeus share one definition, accompanied by round-trip tests.

## Serialization

This subsystem defines the persistence contract; legacy `avatar` save fields map cleanly onto isomorphic `Character` + `PlayerSessionState` during load.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "component_codec"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[refactor_safety][save_roundtrip]" --rng-seed 20261207
```

## Performance

Large world saves traverse substantial object graphs; maintain streaming writes and avoid quadratic ID reconnection loops.

## CCB differences

CCB moved savegame logic into `src/domains/savegame/`, introduced declarative `component_codec` / `character_component_codec` shared across save/MP/Zeus/blueprints, and retired the `avatar` class boundary.
