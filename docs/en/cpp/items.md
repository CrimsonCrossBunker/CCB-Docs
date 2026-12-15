---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.items
title: Items subsystem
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
- src/item.h
- src/domains/items/item.cpp
- src/domains/items/item_contents.cpp
- src/domains/savegame/savegame_item_io.cpp
- tests/item_test.cpp
source_symbols:
- 'class item : public visitable'
source_queries: []
source_fingerprint: 5cddc19ad11ac0423cce515973304c17c7c56b063b86ed6d632edab1f9a903a1
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 712cbd2750e00d32eef0e55fbbf10b111eb929de2b54ee4476337f4dbe6d0003
prerequisites:
- architecture.overview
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
risk_group: cpp-items
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/items/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/items/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/items/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/items/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/item.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/item.h
- path: src/domains/items/item.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item.cpp
- path: src/domains/items/item_contents.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_contents.cpp
- path: src/domains/savegame/savegame_item_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/savegame_item_io.cpp
- path: tests/item_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/item_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.items%29%3A+&body=Document+ID%3A+cpp.items%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Items subsystem

## Responsibilities

`item` (`src/item.h`) models a runtime item instance: prototype identity, stack count/charges, damage, flags, item variables, active state, crafting progress, persistent `item_uid`, and nested `item_contents`. Immutable `itype` definitions live in `Item_factory` (exposed via read-only `ContentDatabase::items`) and are never copied per instance.

## Entry points

- Core header & modular splits: `src/item.h` (tracked at frozen root), `src/domains/items/item.cpp`, `src/domains/items/item_contents.cpp`, `src/domains/items/item_core_*.cpp`, `src/domains/items/item_gun_tool_ammo.cpp`
- Factory & wakeups: `src/domains/items/item_factory.cpp`, `src/domains/items/item_wakeup.cpp`
- Persistence: `src/domains/savegame/savegame_item_io.cpp`, `src/domains/savegame/savegame_json.cpp`

## Data ownership

An `item` owns its instance fields and `item_contents`; containers own child items through `item_pocket`; `item_location` is a tracked reference rather than ownership; `Item_factory` owns immutable `itype` definitions.

## Dependencies

Depends on type registries, `item_pocket`, metric units, flags, use actors, recipes, effects, and explicit `WorldRuntime&` or owning holders (`Character`, `map`, `vehicle`), with zero frontend UI or `g->` dependencies.

## Lifecycle

Items are instantiated via `Item_factory` or deserialization, then activated, transformed, split, stacked, moved between holders, and eventually consumed or destroyed. In-place type transforms must invoke `retire_item_handle_identity` so stale Lua `game_handle` references fail safely.

## Invariants

- Prototype pointer and `itype_id` match; nested items obey `item_pocket` constraints.
- Stacking equivalence covers every state-relevant field; charge-counted items preserve count rules.
- Transfers never leave dangling `item_location` objects or duplicate `item_uid` values.

## Extension points

- Author new items and active uses via **Lua Platform v1** (`ccb.content.Item`, `on_use`, `ccb.services.items`) or passive static JSON prototypes.
- Add native C++ helpers inside focused modules in `src/domains/items/`, routing any user decisions through `ChoiceSpec` / `ChoiceSession`.

## Serialization

`item::serialize` / `deserialize` and `item_contents` live in `src/domains/savegame/savegame_item_io.cpp` and `savegame_json.cpp`. Provide safe defaults for legacy saves; never serialize derived caches or `safe_reference` state.

## Validation

Run Tier 1 item standalone tests and focused `cata_test-tiles`:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_items|item_finalize_pipeline|inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[item]" --rng-seed 20261207
```

## Performance

Item naming and recursive pocket volume/weight queries scale across large inventories. Avoid redundant factory lookups or unguarded recursive scans inside hot predicates.

## CCB differences

CCB modularized item implementations under `src/domains/items/`, decoupled prompts via `ChoiceSpec`, and enforces Lua generation invalidation (`item_identity_generation_`) on in-place transforms.
