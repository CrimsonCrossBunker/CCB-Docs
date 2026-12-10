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
source_symbols:
- 'class monster : public Creature'
source_queries: []
source_fingerprint: b0ac0947c851f8f1d2216609ab6ea5c8b7e1450f66c780781bd0ba9cd0f3d644
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: da19608dde6030d59414527bfb0ca633f569629fc74394e6a6f0402ea7d34552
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/creatures/monster.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/monster.h
- path: src/domains/creatures/monster.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/monster.cpp
- path: src/domains/creatures/monstergenerator.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/monstergenerator.cpp
- path: tests/monster_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/monster_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.monsters%29%3A+&body=Document+ID%3A+cpp.monsters%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Monsters subsystem

## Responsibilities

`monster` (`src/domains/creatures/monster.h`) subclasses `Creature`, combining immutable `mtype` definitions with runtime HP, movement planning, aggression/morale, special attacks, carried items, destinations, and death drops.

## Entry points

- Core class & domain splits: `src/domains/creatures/monster.h`, `src/domains/creatures/monster.cpp`, `src/domains/creatures/mon_combat.cpp`, `mon_effects.cpp`, `mon_turns_death.cpp`, `monmove.cpp`, `mondeath.cpp`, `mondefense.cpp`
- Prototypes & groups: `src/domains/creatures/monstergenerator.h`, `src/domains/creatures/monstergenerator.cpp`, `src/domains/creatures/mongroup.h`, `src/domains/creatures/mongroup.cpp`
- Indexing & persistence: `src/domains/creatures/creature_tracker.cpp`, `src/domains/savegame/savegame_creature_monster.cpp`

## Data ownership

Each instance owns mutable monster state and references immutable `mtype` definitions in `MonsterGenerator` (`ContentDatabase::monsters`). `creature_tracker` only indexes loaded instances; `overmap` stores unloaded `mongroup` population data separately.

## Dependencies

Depends on `Creature`, `MonsterGenerator`, factions, pathfinding, `map` / `field`, special attack handlers, `item`, overmap populations, `WorldRuntime&`, and savegame codecs, with zero L3 frontend coupling.

## Lifecycle

Spawned or loaded into `WorldRuntime`, indexed by `creature_tracker`, stepped during `actor_turns`, and either unloaded back to overmap population or destroyed via `mondeath` (invalidating active Lua `game_handle`s).

## Invariants

- `mtype_id` resolves cleanly; pathfinding uses explicit map references rather than global `get_map()`.
- `creature_tracker` positions stay synchronized; loading/unloading never duplicates monsters or items.
- Lua special attacks and AI policy callbacks enter through `IScriptHookRegistry` / `IDomainScriptPort` without blocking.

## Extension points

Author new monsters and custom attack/AI hooks via **Lua Platform v1** (`ccb.content.Monster` and runtime handlers); place native special attacks in focused modules under `src/domains/creatures/` with deterministic tests.

## Serialization

`monster::serialize` / `deserialize` and unloaded overmap groups persist in `src/domains/savegame/` and `src/domains/worldgen/`. New persistent fields must support both active and unloaded defaults.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_creatures|ai_planner|ai_reachability_fault"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[monster]" --rng-seed 20261207
```

## Performance

Pathfinding and sightlines dominate monster turn budgets. Guard expensive scans with `ai_reachability` and `compute_budget`.

## CCB differences

CCB modularized monster logic under `src/domains/creatures/`, routed scripted special attacks through `IScriptHookRegistry`, and runs deterministic monster turns in `ccb_headless`.

## Weather exposure, winter dormancy & mount rules

- **Thermal & weather response**: Living `WARM` animals never enter zombie freezing; `COLDPROOF` exempts creatures from weather freezing and torpor. Flesh zombies cool with a 2-hour base time constant (`4x` slower sheltered): `< 0°C` reduces speed/sight by 25%, `<= -8°C` prevents move/attack/dodge/sound-tracking, `<= -15°C` makes flesh brittle (bash `1.20x`/`1.50x`, cut `0.65x`/`0.50x`, other edged `0.80x`/`0.65x`; smashing via **B** with heavy bludgeon or ice axe/pickaxe). `COLD_BLOODED` ectotherms cool with a 30-minute base constant (`< 15°C` half speed / `-25%` sight; `< 2°C` reversible torpor until `> 8°C`). `HIBERNATES` mammals (black bears, bats, chipmunks, groundhogs) seek shelter within 12 tiles in autumn/winter `< 5°C` and wake at `>= 10°C`, injury, or loud sound. Rain and strong outdoor wind also degrade monster hearing and scent thresholds outdoors.
- **Mount capacity & Wild Charge**: `mountable_weight_ratio` (default `0.2`) checks combined load of animal gear, container cargo, legacy cargo, and mounted rider weight; overloaded mounts move slower and cannot charge. Wild Charge is available while trotting on an animal mount with 2 clear run-up tiles.
- **Grab sequences**: Special attacks support `grab_sequence: true` on paired grabbing and follow-up non-grabbing attacks so a successful hold chains into a follow-up starting on the next turn.
