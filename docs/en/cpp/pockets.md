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
- src/domains/items/pocket_type.h
source_symbols:
- class item_pocket
source_queries: []
source_fingerprint: 2ef5e13dff4b502c33f1b29b15a74dbeef47a9e063b580f359935d584a8a706e
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 326e53f96488a271b8a1adc6a6ac69a3aedfda525b623e4d348be2bc6fbea864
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/items/item_pocket.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_pocket.h
- path: src/domains/items/item_pocket.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_pocket.cpp
- path: src/domains/savegame/savegame_json.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_json.cpp
- path: tests/item_pocket_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/item_pocket_test.cpp
- path: src/domains/items/pocket_type.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/pocket_type.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.pockets%29%3A+&body=Document+ID%3A+cpp.pockets%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Item Pocket Subsystem

## What it does (in 3 sentences)

`item_pocket` represents a single compartment inside an item: a backpack can have a main pouch and side pockets, a rifle has a magazine well and mod slots, and an electronic device has file storage. Each pocket enforces its own rules (volume, weight, length, watertight/airtight sealing, allow/deny lists) and directly owns the items inside it. Mod authors configure pockets in Lua with `container_pocket`, `magazine_pocket`, or `file_storage_pocket` without touching C++.

## Common tasks and source entry points

Compare the three most common pocket kinds (full enum in `src/domains/items/pocket_type.h`):

- **General containers (`pocket_type::CONTAINER`)**: backpacks or bottles checking volume, weight, length, and liquid sealing.
- **Magazines & wells (`pocket_type::MAGAZINE` / `MAGAZINE_WELL`)**: accept only matching ammo types and counts or compatible magazines.
- **Electronic storage (`pocket_type::E_FILE_STORAGE`)**: stores digital files measured in kilobytes instead of physical liters.

(Other kinds include `MOD`, `CORPSE`, `CABLE`, `MIGRATION`, and legacy `SOFTWARE` / `EBOOK`.)

| What you want to change | First file to open |
| --- | --- |
| Pocket enum and capacity/seal checks | `src/domains/items/pocket_type.h`, `src/domains/items/item_pocket.{h,cpp}` |
| Multi-pocket container wrapper | `src/domains/items/item_contents.{h,cpp}` |
| Save/load for contents and settings | `src/domains/savegame/savegame_item_io.cpp`, `src/domains/savegame/savegame_json.cpp` |
| Nesting and boundary tests | `tests/item_pocket_test.cpp` |

## Core rules and pitfalls

- **Enforce volume, weight, and length limits**: non-exception pockets reject nested contents that exceed bounds; watertight/airtight rules apply to liquids.
- **No circular containment**: an item may never be placed inside itself directly or indirectly; remove from the old owner before inserting into a new pocket.
- **No blocking UI inside checks**: fit/capacity checks belong purely to simulation; handle prompts at the caller layer.
- **Preserve identity for nested tools**: tools stored inside worn containers stay distinct during crafting reservations and transfers.

## Full engineering details (persistence / performance / verification)

- **Ownership & caches**: the outer `item` owns pockets via `item_contents`; each `item_pocket` owns direct children and propagates dirty flags upward so parent volume/weight caches invalidate cleanly.
- **Persistence**: contents and pocket settings (such as auto-pickup filters and sealed state) serialize with the host item under `src/domains/savegame/`; derived totals are never saved.
- **Performance**: deeply nested containers amplify queries in a tree shape; rely on incremental dirty flags rather than full-tree recomputation.
- **Verification**:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_items|inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[pocket]" --rng-seed 20261207
```
