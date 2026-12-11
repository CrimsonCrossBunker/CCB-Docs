---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.creatures
title: Creatures subsystem
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/creatures/creature.h
- src/domains/creatures/creature.cpp
- src/domains/creatures/creature_tracker.cpp
- tests/creature_test.cpp
source_symbols:
- 'class Creature : public creature_hooks'
source_queries: []
source_fingerprint: 3463a889d0b47a2990e519c34f511e70f458f4bf939f83d0187c71fc747ecc27
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c7f9195cad647cb4bfc40f93015921c7d56cea9bf3eb080d8447606b6fadeb5c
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
risk_group: cpp-creatures
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/creatures/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/creatures/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/creatures/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/creatures/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/creatures/creature.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/creature.h
- path: src/domains/creatures/creature.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/creature.cpp
- path: src/domains/creatures/creature_tracker.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/creature_tracker.cpp
- path: tests/creature_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/creature_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.creatures%29%3A+&body=Document+ID%3A+cpp.creatures%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Creatures subsystem

## Responsibilities

`Creature` (`src/domains/creatures/creature.h`) is the shared polymorphic base (`class Creature : public creature_hooks`) for `Character` and `monster`. It models position, move budgets, speed, line-of-sight queries, defense/dodge hooks, damage handling, `effects_map`, and faction attitude checks—decoupled from the old UI `viewer` base class.

## Entry points

- Base class & domain splits: `src/domains/creatures/creature.h`, `src/domains/creatures/creature.cpp`, `src/domains/creatures/creature_body_*.cpp`, `creature_combat_*.cpp`, `creature_effects.cpp`
- Spatial index: `src/domains/creatures/creature_tracker.h`, `src/domains/creatures/creature_tracker.cpp`
- Behavior & reachability primitives: `src/domains/creatures/behavior*.{h,cpp}`, `ai_reachability*.{h,cpp}`

## Data ownership

`Creature` owns base actor state and `effects_map`; subclasses (`Character`, `monster`) own specialized state. `creature_tracker` attached to `WorldRuntime` indexes active creatures by coordinate without owning their gameplay lifetimes.

## Dependencies

Depends on coordinates, sightline math, `field`, `effect`, `damage_instance`, `faction`, `WorldRuntime&`, and virtual subclass hooks, with zero L3 UI dependencies.

## Lifecycle

Concrete actors register in `creature_tracker`, step during `TurnScheduler`'s `actor_turns` phase, update indices on movement, and unregister cleanly on death or unload (retiring Lua identity handles).

## Invariants

- `creature_tracker` spatial entries match live actor positions with no duplicate entries or dangling pointers.
- Removing effects during iteration never invalidates `effects_map` traversal.
- Type/control predicates stay consistent with `player_control_registry`.

## Extension points

Place truly shared actor contracts in `Creature`; emit cross-actor behavior changes via `IScriptHookRegistry` / Lua Platform v1 events rather than adding type-switch chains.

## Serialization

Shared read/write helpers live on `Creature`, while authoritative records persist via `Character` and `monster` paths in `src/domains/savegame/`. `creature_tracker` and vision caches rebuild on load.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_creatures|periodic_effect_engine|behavior_primitives"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[creature]" --rng-seed 20261207
```

## Performance

Vision checks, effect ticks, and `creature_tracker` lookups execute every turn. Avoid redundant map queries inside nested loops or fan-out virtual calls across inactive actors.

## CCB differences

CCB moved `Creature` into `src/domains/creatures/` and severed `viewer` inheritance so pure simulation targets (`ccb_sim`, `tests/standalone/`) compile with zero UI dependencies.
