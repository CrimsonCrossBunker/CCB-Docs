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
source_fingerprint: e5d92cfca9ebe0e3dd031e64b0269308d260c9634e7415718c9a96ec0f3df8dd
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d617f8e440aca480a5166781ef7ae0a1e35dbbe7bfb0a9378b1db887f4d7152b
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/item.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/item.h
- path: src/domains/items/item.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item.cpp
- path: src/domains/items/item_contents.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_contents.cpp
- path: src/domains/savegame/savegame_item_io.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_item_io.cpp
- path: tests/item_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/item_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.items%29%3A+&body=Document+ID%3A+cpp.items%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Item Subsystem

## What it does (in 3 sentences)

Items in CCB split cleanly into three concepts: `itype` is the immutable blueprint, `item` is one concrete instance in the world or a backpack (holding durability, charges, flags, nested contents, and a unique `item_uid`), and `item_location` is a tracking reference that points to an item without owning it. `Item_factory` (read-only `ContentDatabase::items`) owns one shared copy of each `itype`, never duplicating it per instance. For new items or custom behavior, start with Lua's `ccb.content.Item` and `on_use`.

## Common tasks and source entry points

| What you want to change | First file to open |
| --- | --- |
| Instance class declaration (kept in frozen root) | `src/item.h` |
| Core item logic, nested contents, and split shards | `src/domains/items/item.cpp`, `item_contents.cpp`, `item_core_*.cpp`, `item_gun_tool_ammo.cpp` |
| Blueprint creation and load-time wakeup | `src/domains/items/item_factory.cpp`, `src/domains/items/item_wakeup.cpp` |
| Non-owning item locator | `src/domains/items/item_location.h` |
| Save/load serialization | `src/domains/savegame/savegame_item_io.cpp`, `src/domains/savegame/savegame_json.cpp` |

- `item` inherits `visitable` (a uniform recursive traversal interface for inspecting items nested inside pockets). For a gameplay-oriented view, see the [Items Subsystem Guide](../subsystems/items.md).

## Core rules and pitfalls

- **Retire Lua handles on in-place transforms**: whenever an item morphs into another type in place (such as opening a can), call `retire_item_handle_identity` so stale Lua `game_handle` references fail safely.
- **Avoid dangling locators or duplicate IDs**: each child item is owned by exactly one `item_pocket`; moves across containers must keep `item_location` and `item_uid` consistent.
- **Keep stacking checks complete**: stack equivalence must compare every field affecting appearance or state, and charge-based items must obey count constraints.
- **Avoid deep scans in frequently called predicates**: name formatting and nested weight/volume checks amplify quickly in large inventories; only cache where invalidation boundaries are explicit.

## Full engineering details (persistence / performance / verification)

- **Dependencies & boundaries**: depends on type registries, `item_pocket`, units, flags, `use_actor`, recipes, effects, and explicit `WorldRuntime&` / owner containers (`Character`, `map`, `vehicle`). No blocking UI or global `g->`; use `ChoiceSpec` / `ChoiceSession` for interactive prompts.
- **Persistence**: `item::serialize` / `deserialize` and `item_contents` live in `savegame_item_io.cpp` and `savegame_json.cpp`. New saved fields need legacy defaults; derived caches and `safe_reference` (runtime-only anti-dangling wrapper) are not serialized.
- **Performance**: watch recursive queries and string building when formatting large inventories.
- **Verification**:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_items|item_finalize_pipeline|inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[item]" --rng-seed 20261207
```
