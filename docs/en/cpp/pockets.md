---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.pockets
title: Item pockets subsystem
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
- src/domains/items/item_pocket.h
- src/domains/items/item_pocket.cpp
- src/domains/savegame/savegame_json.cpp
- tests/item_pocket_test.cpp
source_symbols:
- class item_pocket
source_queries: []
source_fingerprint: 2b5e9922b3abe75206541db5f4b05dad591419d90568f88a48eff355afa15144
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: cdda0f4310565abaddb678a2be29d53cb01652fa482bad19fa519f3f384ebcdd
prerequisites:
- cpp.items
depends_on:
- cpp.inventory
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-pockets
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/pockets/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/pockets/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/pockets/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/pockets/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/items/item_pocket.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_pocket.h
- path: src/domains/items/item_pocket.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_pocket.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_json.cpp
- path: tests/item_pocket_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/item_pocket_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.pockets%29%3A+&body=Document+ID%3A+cpp.pockets%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Item pockets subsystem

## Responsibilities

`item_pocket` (`src/domains/items/item_pocket.h`) enforces per-compartment storage rules on containers: pocket type, volume, weight, item length, watertight/airtight containment, ammo/flag filters, whitelists/blacklists, and nested ownership.

## Entry points

- Core implementation: `src/domains/items/item_pocket.h`, `src/domains/items/item_pocket.cpp`, `src/domains/items/item_contents.h`, `src/domains/items/item_contents.cpp`
- Persistence: `src/domains/savegame/savegame_item_io.cpp`, `src/domains/savegame/savegame_json.cpp`
- Tests: `tests/item_pocket_test.cpp`

## Data ownership

An outer `item` owns its pockets via `item_contents`; each `item_pocket` owns its directly contained child items and propagates cache invalidation upward.

## Dependencies

Depends on `item`, metric units, `pocket_type`, flags, ammo/tool definitions, and savegame serialization, with zero frontend UI coupling.

## Lifecycle

Pocket definitions load from static `itype` prototypes, instantiate with each `item`, validate insertions/removals while updating caches, and reconstruct containment invariants on load.

## Invariants

- Contained items obey volume, mass, length, and liquid containment constraints.
- Containment graphs must remain acyclic; cross-holder moves detach from the previous owner cleanly.
- Independent stored tools inside worn containers preserve distinct identity boundaries for crafting reservations.

## Extension points

- Define new pockets via **Lua Platform v1** (`ItemDefinition:container_pocket`, `magazine_pocket`, `file_storage_pocket`) or passive static JSON prototypes.
- Keep native rules in `src/domains/items/item_pocket.cpp` and `item_contents.cpp` with zero UI prompts inside containment checks.

## Serialization

Contained items and custom pocket settings serialize with their owning item in `src/domains/savegame/`; derived aggregate mass and volume caches are recomputed on load.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_items|inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[pocket]" --rng-seed 20261207
```

## Performance

Nested volume/mass recalculation scales with container depth; propagate dirty state incrementally along ancestor pockets instead of rescanning the full tree.

## CCB differences

CCB enforces explicit tests for independent tool reservation, liquid containment, and Lua Platform v1 pocket builders; compare against `tests/item_pocket_test.cpp` before porting upstream changes.
