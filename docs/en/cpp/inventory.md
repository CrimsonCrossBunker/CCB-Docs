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
source_fingerprint: 2378c805995b807953bb8bd3dd141e23609eb4f28e9b06f615c0ff13d1894564
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 341a71a792805ba9ca1efa3003d0b1fbb30703d8656ba2c49ab3693ed508f32e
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/items/inventory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/inventory.h
- path: src/domains/items/inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/inventory.cpp
- path: src/domains/character/character_inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character_inventory.cpp
- path: src/domains/crafting/temp_crafting_inventory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/temp_crafting_inventory.h
- path: tests/advanced_inventory_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/advanced_inventory_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.inventory%29%3A+&body=Document+ID%3A+cpp.inventory%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Inventory subsystem

## Responsibilities

`inventory` (`src/domains/items/inventory.h`) organizes item stacks for characters and temporary crafting views, managing insertion, removal, restacking, invlet assignment, pseudo-tools, search, and dirty-tracked query caches. It stays strictly decoupled from `item_pocket` containment rules and L3 presentation menus (`src/legacy_frontends/inventory_ui.cpp`).

## Entry points

- Core implementation: `src/domains/items/inventory.h`, `src/domains/items/inventory.cpp`
- Character integration: `src/domains/character/character_inventory.cpp`, `src/domains/character/char_inv_*.cpp`
- Temporary crafting view: `src/domains/crafting/temp_crafting_inventory.h`, `src/domains/crafting/temp_crafting_inventory.cpp`
- Quarantined L3 UI: `src/legacy_frontends/inventory_ui.cpp`, `src/legacy_frontends/advanced_inv.cpp`

## Data ownership

`inventory` owns its `std::list<item>` stacks. `Character` owns persistent inventory; temporary crafting inventories hold non-owning views or pseudo-tools and are never authoritative owners of map or vehicle items.

## Dependencies

Depends on `item` stacking, `visitable` traversal, `clzones`, crafting requirements, character invlets, and `item_location`.

## Lifecycle

Items are added, restacked, queried, consumed, or removed. Every mutator marks sorted and summary caches dirty; temporary crafting inventories are rebuilt from reachable sources per operation.

## Invariants

- Every item instance has a single authoritative owner; items sharing a stack are strictly stackable.
- Mutators invalidate amount, charge, quality, and sorted caches consistently.
- Failed item transfers roll back cleanly without duplicating or dropping items (`inventory_transaction_test`).

## Extension points

Add focused queries only when `visitable` / `item_location` cannot express them. Keep display filters in L3 `inventory_ui.cpp` and pocket constraints in `item_pocket`.

## Serialization

`inventory` serializes as part of its owning `Character`; pseudo-items and query caches are never persisted and rebuild on load.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[inventory]" --rng-seed 20261207
```

## Performance

`form_from_map`, restacking, and recursive visits dominate inventory and crafting latency. Preserve bulk-add ordering and invlet guarantees when optimizing.

## CCB differences

CCB relocated `inventory` to `src/domains/items/`, character inventory wiring to `src/domains/character/`, and menu rendering to L3 `src/legacy_frontends/`, backed by transaction rollback tests.
