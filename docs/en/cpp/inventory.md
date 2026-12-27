---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.inventory
title: Inventory subsystem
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
- src/domains/items/inventory.h
- src/domains/items/inventory.cpp
- src/domains/character/character_inventory.cpp
- src/domains/crafting/temp_crafting_inventory.h
- tests/advanced_inventory_test.cpp
source_symbols:
- 'class inventory : public visitable'
source_queries: []
source_fingerprint: 140faab470e5f029fa1230f378e0c729f63ccbbd10beafab8ec20ef2ff2752cc
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9a6269113cd0dc68acddb7c9bc2d38d5ade05732a1cf2633b46fe21176bacb25
prerequisites:
- cpp.items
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
risk_group: cpp-inventory
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/inventory/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/inventory/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/inventory/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/inventory/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/items/inventory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/inventory.h
- path: src/domains/items/inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/inventory.cpp
- path: src/domains/character/character_inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character_inventory.cpp
- path: src/domains/crafting/temp_crafting_inventory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/crafting/temp_crafting_inventory.h
- path: tests/advanced_inventory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/advanced_inventory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.inventory%29%3A+&body=Document+ID%3A+cpp.inventory%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Inventory Subsystem

## What it does (in 3 sentences)

`inventory` is the ledger that organizes item stacks for a character: it merges equivalent items, assigns shortcut letters (`invlet`), keeps dirty-flagged caches for counts and tool qualities, and builds temporary views of nearby crafting supplies. Physical capacity limits for a single bag compartment live in the [Item pocket Subsystem](pockets.md), while drawing menus on screen stays isolated in `src/legacy_frontends/inventory_ui.cpp`.

## Common tasks and source entry points

| What you want to change | First file to open |
| --- | --- |
| Stack storage, restacking, and shortcut letters | `src/domains/items/inventory.h`, `src/domains/items/inventory.cpp` |
| Character inventory integration | `src/domains/character/character_inventory.cpp`, `src/domains/character/char_inv_*.cpp` |
| Temporary crafting supply view | `src/domains/crafting/temp_crafting_inventory.h`, `temp_crafting_inventory.cpp` |
| Display-only filtering (isolated UI layer) | `src/legacy_frontends/inventory_ui.cpp`, `src/legacy_frontends/advanced_inv.cpp` |

- Like `item`, `inventory` implements `visitable` (a unified traversal interface) so searches do not have to care which pocket holds each item.

## Core rules and pitfalls

- **One authoritative owner per item**: `inventory` owns real stacks in `std::list<std::list<item>>` (`invstack`), whereas temporary crafting inventories only track sources or temporary pseudo-tools — never claiming ownership of map or vehicle items.
- **Dirty caches on every mutation**: insertions, removals, and merges must invalidate sorting, count, charge, and quality caches so crafting menus stay accurate.
- **Respect shortcut letter (`invlet`) collisions**: batch inserts must still honor reserved letters and collision rules; items inside one stack must be strictly equivalent.
- **Roll back failed transfers completely**: grouped moves must leave zero duplicated or vanished items (guarded by `inventory_transaction`).

## Full engineering details (persistence / performance / verification)

- **Persistence**: persistent inventories save with their owning `Character`, never as a global singleton; temporary crafting views and query caches rebuild on demand and are never serialized.
- **Extension boundary**: add focused queries only when `visitable` and `item_location` are insufficient; keep UI filtering in `inventory_ui.cpp` and containment rules in `item_pocket`.
- **Performance**: `form_from_map`, restacking, and recursive `visit` dominate crafting and inventory latency; prefer batch insertion paths that preserve invalidation rules.
- **Verification**:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[inventory]" --rng-seed 20261207
```
