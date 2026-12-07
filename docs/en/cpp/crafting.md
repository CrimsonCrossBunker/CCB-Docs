---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.crafting
title: Crafting subsystem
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
- src/domains/crafting/crafting.h
- src/domains/crafting/crafting.cpp
- src/domains/crafting/craft_command.h
- src/domains/crafting/craft_reservation.h
- src/activities/p1_craft.cpp
- tests/crafting_test.cpp
source_symbols:
- class craft_command
source_queries: []
source_fingerprint: 5426d49e76ae61a66d4fe358e6fd3b7a162f30d0944ed3799743bf352a75a3cd
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ed2eeb5ef232810914546ef28b0d857eea4fc00c913eec21c96e2947f378c96d
prerequisites:
- cpp.character
- cpp.inventory
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- json-load
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-crafting
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/crafting/crafting.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/crafting.h
- path: src/domains/crafting/crafting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/crafting.cpp
- path: src/domains/crafting/craft_command.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/craft_command.h
- path: src/domains/crafting/craft_reservation.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/crafting/craft_reservation.h
- path: src/activities/p1_craft.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/p1_craft.cpp
- path: tests/crafting_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/crafting_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.crafting%29%3A+&body=Document+ID%3A+cpp.crafting%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Crafting subsystem

## Responsibilities

Crafting (`src/domains/crafting/`) resolves recipe knowledge, component/tool requirements, accessible inventory assembly, batching/duration math, tool/material reservations (`craft_reservation`), crafting/uncrafting progression, and `craft_command` execution plans. GUI rendering is quarantined in L3 `src/legacy_frontends/crafting_gui.cpp`.

## Entry points

- Core & commands: `src/domains/crafting/crafting.h`, `src/domains/crafting/crafting.cpp`, `src/domains/crafting/craft_command.h`, `src/domains/crafting/craft_command.cpp`
- Reservations & temp inventory: `src/domains/crafting/craft_reservation.h`, `src/domains/crafting/craft_reservation_search.cpp`, `src/domains/crafting/temp_crafting_inventory.cpp`, `src/domains/crafting/craft_inventory.cpp`
- Character & activity stepping: `src/domains/character/char_crafting_ops.h`, `src/activities/p1_craft.cpp`
- L3 UI: `src/legacy_frontends/crafting_gui.cpp`

## Data ownership

`recipe_dictionary` (`ContentDatabase::recipes`) owns immutable recipes and requirement tables. `Character` and nearby containers own source items while `temp_crafting_inventory` provides a transient query view; in-progress craft items and `p1_craft` own selected components and explicit `old_step`/`old_step_progress` rollback state.

## Dependencies

Depends on recipes, requirement alternatives, `item_location`/`item_pocket`, skills, proficiencies, tool qualities, `clzones`, `player_activity`, `WorldRuntime&`, and `ChoiceSession`, with zero blocking popups inside L1 crafting logic.

## Lifecycle

Recipes load and finalize; `Character` builds a temporary crafting inventory, checks requirements and reservations, resolves component choices via `craft_command` / `ChoiceSpec`, starts a `player_activity`, and advances via `p1_craft` with safe pause/resume and rollback on failure.

## Invariants

- Independent tools stored inside worn pockets reserve individually without hiding sibling tools.
- Consumed items maintain valid `item_location`; batching and progress never double-consume components.
- Failure paths roll back `old_step` and `old_step_progress` cleanly; temporary inventory views never serialize.

## Extension points

Author recipes and crafting speed/result hooks via **Lua Platform v1** (`ccb.content.Recipe`, runtime hooks) or passive static definitions; place native extensions in focused `src/domains/crafting/` modules using `ChoiceSpec` for prompts.

## Serialization

`craft_command` selections and in-progress craft items persist in savegames; `temp_crafting_inventory` and GUI filters rebuild dynamically.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "inventory_transaction"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[crafting]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## Performance

Recipe filtering queries large inventories repeatedly; reuse scoped requirement snapshots and reservation indices rather than rescanning per part.

## CCB differences

CCB modularized crafting across `src/domains/crafting/` and `src/activities/p1_craft.cpp`, adding independent pocket-tool reservation, explicit craft rollback, Lua Platform v1 hooks, and non-blocking `ChoiceSpec` prompt routing.
