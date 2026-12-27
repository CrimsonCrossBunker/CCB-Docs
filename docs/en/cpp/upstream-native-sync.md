---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.upstream-native-sync
title: 'Draft: native behavior synchronization'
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
- src/activity_actor.cpp
- src/activity_actor_definitions.h
- src/event.h
- src/regional_settings.h
- src/weather.cpp
- src/main.cpp
- src/lua_platform_runtime_services.cpp
- src/veh_type.cpp
- src/character_inventory.cpp
- src/recipe_dictionary.cpp
- tests/lua_platform_environment_predicate_test.cpp
- tests/lua_platform_effects_test.cpp
source_symbols: []
source_queries: []
source_fingerprint: a80d78267dc97036358b0302ad889a4043deaf8d31273adcb26ecbb070591d10
authority: api-contract
verified_commit: 2c73fb184dc65321ffd1a10c8359949ac63e1205
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8462610813bca704840dbdf667819e27b7dc35e84fc946b59e4ef58268a0a6ca
prerequisites: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/upstream-native-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/upstream-native-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/upstream-native-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/upstream-native-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/2c73fb184dc65321ffd1a10c8359949ac63e1205
source_urls:
- path: src/activity_actor.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/activity_actor.cpp
- path: src/activity_actor_definitions.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/activity_actor_definitions.h
- path: src/event.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/event.h
- path: src/regional_settings.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/regional_settings.h
- path: src/weather.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/weather.cpp
- path: src/main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/main.cpp
- path: src/lua_platform_runtime_services.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/lua_platform_runtime_services.cpp
- path: src/veh_type.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/veh_type.cpp
- path: src/character_inventory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/character_inventory.cpp
- path: src/recipe_dictionary.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/src/recipe_dictionary.cpp
- path: tests/lua_platform_environment_predicate_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/tests/lua_platform_environment_predicate_test.cpp
- path: tests/lua_platform_effects_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/tests/lua_platform_effects_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.upstream-native-sync%29%3A+&body=Document+ID%3A+cpp.upstream-native-sync%0ALanguage%3A+en%0AVerified+commit%3A+2c73fb184dc65321ffd1a10c8359949ac63e1205%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Draft: native behavior synchronization

> This draft records native behavior changes from CCB #996 (not yet part of the main navigation). It documents the bounded checks completed on that branch; refer to active pages for current paths and rules.

## CCB adaptation

Door operations use saveable activities, including entries from the contextual menu. When multiplayer prediction or server confirmation needs an immediate result, the same checked activity logic runs synchronously and charges time to the actual actor—without replacing their current activity or charging the local player for a remote actor. Opening location and vehicle ownership checks also use that actual actor.

Marloss/Mycus changes retained four established item callbacks and stable IDs (later moved completely onto Lua Platform v1 with EOC retired). Regional NPC multipliers scale CCB's existing frequency option, new events append to the existing enum without renumbering earlier values, and startup decomposition preserved multiplayer, replay, Android, and conditional mod loading.

New weather, ravine-floor terrain, equipment capacity, and effect-condition entries follow that branch's source and generated inventories. Lua Platform v1 remains the sole scripting entry point; no compatibility runtime was added, and native primitive availability is not claimed as complete Lua gameplay migration.

## Acceptance limits

Shared dependency ordering failed before the fix and passed afterward. The math prerequisite passed `2` cases and `20` assertions; morale checks covered reading rather than assignment. Ledger checks separate native primitive availability from complete selector migration.

On combined branch #1000 (Clang 23, Release, C++17, SDL3, tiles, sound, `zh_CN`, and sole Lua Platform v1), matching game and test binaries built successfully. Out of `992` cases in scope, the broad run passed `991` and exposed a sight-cache setup assumption in one visible-NPC fixture. After fixing that fixture, `528` combined Lua and vision cases passed `86,021` assertions, and `6` integration regressions passed `2,567` assertions. Those are bounded runs, not a claim that a single process passed all `992` cases.

The binary passed independent load checks for the core game and all `18` affected non-obsolete mods (`19` identities total), including MoM dimension and Xedra data. Loading alone does not prove every new gameplay path, old-save compatibility, real GPUs, all desktop platforms, or Android devices.

Integration also aligned negative trap radii in Lua and native iteration so both return an empty result. Vehicle fuel inference excludes liquid-fuel magazine wells without blocking auxiliary battery wells that contain integral liquid storage, while existing pressurized-tank reload rules remain intact.

Only `20` explicitly rejected entries were excluded. Of the remaining `248`, `233` were adapted or confirmed equivalent to existing CCB behavior, and `15` (seasoning, ownership, legacy inventory, portrait dialogue, and help UI) stayed open for review rather than rejected.

## Contract check

Run the following command from the CCB repository root to verify the Lua platform contract checks:

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

Responsible human: LYHGLYTX.
