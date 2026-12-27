---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.monsters
title: Monsters subsystem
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
- src/domains/creatures/monster.h
- src/domains/creatures/monster.cpp
- src/domains/creatures/monstergenerator.cpp
- tests/monster_test.cpp
- src/domains/creatures/monster_weather_dormancy.h
- src/domains/creatures/monster_weather_dormancy.cpp
- src/domains/creatures/mtype.h
- src/domains/savegame/savegame_creature_monster.cpp
source_symbols:
- 'class monster : public Creature'
source_queries: []
source_fingerprint: 5f4a38fb53fae743c31343370cf781e0674de9413ed166209c7ea37fa8d65440
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 640ff710e2853344b29581e6eaf423cd8d7798c4aea849c617fae9cc9155ddc6
prerequisites:
- cpp.creatures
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
risk_group: cpp-monsters
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/monsters/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/monsters/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/monsters/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/monsters/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/creatures/monster.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster.h
- path: src/domains/creatures/monster.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster.cpp
- path: src/domains/creatures/monstergenerator.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monstergenerator.cpp
- path: tests/monster_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/monster_test.cpp
- path: src/domains/creatures/monster_weather_dormancy.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster_weather_dormancy.h
- path: src/domains/creatures/monster_weather_dormancy.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster_weather_dormancy.cpp
- path: src/domains/creatures/mtype.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/mtype.h
- path: src/domains/savegame/savegame_creature_monster.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/savegame_creature_monster.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.monsters%29%3A+&body=Document+ID%3A+cpp.monsters%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Monster Subsystem

## What it does (in 3 sentences)

`monster` inherits from `Creature` and represents a live monster on the map, combining a read-only **`mtype` blueprint (owned by `MonsterGenerator` / `ContentDatabase::monsters`)** with runtime health, aggro, morale, pathing goals, carried items, and special attacks. Monsters outside the active area stay stored as lightweight deferred groups (`mongroup`) on the `overmap` so large worlds stay fast without losing spawns. For new monsters, start with Lua's `ccb.content.Monster` and hooks rather than editing C++.

## Common tasks and source entry points

| What you want to change | First file to open |
| --- | --- |
| Entity logic, combat, movement, death, and defense | `src/domains/creatures/monster.{h,cpp}`, `mon_combat.cpp`, `mon_effects.cpp`, `mon_turns_death.cpp`, `monmove.cpp`, `mondeath.cpp`, `mondefense.cpp` |
| Blueprint (`mtype`) and spawn groups | `src/domains/creatures/mtype.h`, `monstergenerator.{h,cpp}`, `mongroup.{h,cpp}` |
| Weather freezing, hibernation, mounts & grab attacks | `src/domains/creatures/monster_weather_dormancy.{h,cpp}`, `mattack_actors_grab.cpp`, `mon_capabilities.cpp` |
| Spatial index and save/load | `src/domains/creatures/creature_tracker.cpp`, `src/domains/savegame/savegame_creature_monster.cpp` |

## Core rules and pitfalls

- **Separate blueprint from instance**: shared parameters such as `mountable_weight_ratio` (default `0.2f`) live on `mtype`; per-monster temperature, wounds, and targets live on `monster`.
- **Use explicit map coordinates**: pass `map` and coordinates explicitly during pathing and movement — never call global `get_map()`.
- **No duplication across load/unload**: active monsters are indexed by `creature_tracker`, while deferred populations stay on `overmapbuffer`; unloading or dying (`mondeath`) must retire Lua `game_handle` references.
- **Keep script callbacks non-blocking**: special attack and AI Lua callbacks enter through `IScriptHookRegistry` / `IDomainScriptPort`.
- **Weather exposure and dormancy thresholds (verified in `monster_weather_dormancy.cpp` and `savegame_creature_monster.cpp`)**:
  - Zombies chill across weather history (up to **48 hours** on spawn): `< 0°C` slows/narrows vision, `<= -8°C` freezes actions, and `<= -15°C` enters deep freeze.
  - `weather_exposure_version` (currently written as `2`) backfills older saves; `try_upgrade` inherits weather exposure and fires the read-only `on_monster_upgraded` observer hook.
  - `COLD_BLOODED` ectotherms slow below `15°C` and go torpid below `2°C` (recovering above `8°C`); `HIBERNATES` mammals search for shelter within **12 tiles** of loaded map.
- **Mounts and grab sequences**:
  - `mountable_weight_ratio` (default `0.2`) caps total saddle, cargo, and rider load; overloaded mounts slow down and cannot charge.
  - Special attacks using `grab_sequence: true` must start with the `grabbed` effect and can chain into follow-up attacks on the next turn.

## Full engineering details (persistence / performance / verification)

- **Persistence**: `monster::serialize` / `deserialize` live in `src/domains/savegame/savegame_creature_monster.cpp`; deferred groups persist inside `overmap`. Always supply safe defaults for new fields.
- **Performance**: pathing and vision dominate monster turns; respect `ai_reachability` and `compute_budget` limits instead of running unbounded searches.
- **Verification**:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_creatures|ai_planner|ai_reachability_fault"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[monster]" --rng-seed 20261207
```
