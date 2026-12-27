---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.crafting-reservations-sync
title: 'Draft: crafting reservations and temporary inventory'
language: en
status: draft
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
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- src/crafting.cpp
- src/craft_reservation_search.cpp
- src/temp_crafting_inventory.cpp
- src/lua_platform_crafting.cpp
- src/lua_platform_items.cpp
- src/veh_interact.cpp
- src/version.cmake
- src/activity_actor.cpp
source_symbols:
- Character::crafting_inventory
- veh_interact::installation_requirement_availability
source_queries:
- independent_contents
- zero_move_dispatches
- CMAKE_MATCH_1
source_fingerprint: 0f5bdceaed57529203585c4a3974879562d58bc880b71ec16d6ce7d8dd5792b3
authority: api-contract
verified_commit: 5c786d383ebca5206607233fe1423dc9ae1c1a64
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a12c36e7b93f015ac980e6c3f17d536314066b5d2427977a2bc4aa0520921496
prerequisites:
- cpp.lua-bridge
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-contract
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting-reservations-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting-reservations-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/crafting-reservations-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/crafting-reservations-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/5c786d383ebca5206607233fe1423dc9ae1c1a64
source_urls:
- path: src/crafting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/crafting.cpp
- path: src/craft_reservation_search.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/craft_reservation_search.cpp
- path: src/temp_crafting_inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/temp_crafting_inventory.cpp
- path: src/lua_platform_crafting.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/lua_platform_crafting.cpp
- path: src/lua_platform_items.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/lua_platform_items.cpp
- path: src/veh_interact.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/veh_interact.cpp
- path: src/version.cmake
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/version.cmake
- path: src/activity_actor.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/5c786d383ebca5206607233fe1423dc9ae1c1a64/src/activity_actor.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.crafting-reservations-sync%29%3A+&body=Document+ID%3A+cpp.crafting-reservations-sync%0ALanguage%3A+en%0AVerified+commit%3A+5c786d383ebca5206607233fe1423dc9ae1c1a64%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Draft: crafting reservations and temporary inventory synchronization

> This draft records the crafting synchronization merged in CCB #998 (not yet part of the main navigation). For current architecture and file paths, see the [Crafting subsystem](crafting.md); combined-branch compilation, mod loading, and platform CI acceptance were still pending when this note was written.

## Reservation granularity

Unattended crafting steps reserve concrete item identities, materials, and related power sources so other automation skips reserved objects. Pauses keep their reason, preventing repeated checks from spamming duplicate warnings.

CCB's worn storage differs from upstream legacy inventory: independent items stored inside pockets act as separate tool units, while magazines and mods attached to a tool stay part of that tool's unit. Reserving one tool does not hide other independent tools in the same backpack; moving a container holding reserved items remains protected as a whole.

## Temporary inventory and Lua

Temporary crafting inventory holds references to existing items plus necessary pseudo-tools or copies—it is not persistent player inventory. Referenced items must stay valid during queries, and snapshots may never change ownership or bypass reservations.

Lua continues to use existing Platform v1 crafting, item, and task services. This adaptation updated camp and Lua inventory query types while keeping escrow, refunds, identity checks, and duplicate-settlement guards intact, without adding a second Lua API.

## Vehicle installation and zone sorting

The vehicle installation menu takes a single snapshot of available component types to rule out impossible parts before running full quantity, tool quality, and actor checks, preventing thousands of redundant inventory scans per part.

Zone sorting retains CCB's direct delivery flow and batch handling costs. When a cart refuses further loading, sorting can fall back to character carrying; zero-move dispatches are bounded per turn and reset before handing off routes.

## Acceptance limits and contract check

The `288` test cases in this set had passing evidence at the time: one domain run passed `287`, and the corrected final fixture passed `26` assertions separately; a second focused run passed `8` cases and `89` assertions. Coverage spanned reservations, temporary inventory, finite water, installation queries, zone sorting, and Lua escrow recovery. Do not extrapolate those bounded results as full acceptance of the combined build, every platform, or all old saves.

CMake owns the version header. When the version value is unchanged, its timestamp stays untouched to avoid redundant rebuilds; a real-generator regression failed before the fix and passed afterward.

Run the following command from the CCB repository root to verify the Lua platform contract checks:

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## Sources and attribution

[CDDA #88559](https://github.com/CleverRaven/Cataclysm-DDA/pull/88559): dobbry-vechur; [CDDA #88647](https://github.com/CleverRaven/Cataclysm-DDA/pull/88647): dobbry-vechur; [CDDA #88606](https://github.com/CleverRaven/Cataclysm-DDA/pull/88606): Curtis Merrill; [CDDA #88656](https://github.com/CleverRaven/Cataclysm-DDA/pull/88656): dobbry-vechur; [CDDA #88767](https://github.com/CleverRaven/Cataclysm-DDA/pull/88767): dobbry-vechur. Responsible human: LYHGLYTX.
