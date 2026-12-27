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
source_fingerprint: 3ec11406eeed16ae01e334a9288552fe618fbf135075094aec7442f449209bc1
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ac220e29a1b2df02410ed3956a08aa4a19b72dc965a4e5948757c924405e489f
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/creatures/creature.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/creature.h
- path: src/domains/creatures/creature.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/creature.cpp
- path: src/domains/creatures/creature_tracker.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/creature_tracker.cpp
- path: tests/creature_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/creature_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.creatures%29%3A+&body=Document+ID%3A+cpp.creatures%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Creature Subsystem

## What it does (in 3 sentences)

`Creature` is the shared base class of both `Character` and `monster`: anything standing on the map that moves, takes hits, and carries status effects gets its 3D position, action points (`moves`), speed, vision/lighting checks, armor/dodge hooks, effect map (`effects_map`), and faction attitude here. CCB decoupled rendering/viewer inheritance from `Creature`, so simulation libraries and standalone tests compile with zero UI dependencies.

```text
Creature (shared: position / moves / speed / vision / effects)
├── Character (humanoids: 12 body parts / stats / gear / skills)
└── monster   (creatures: mtype blueprint / aggro / special attacks)
```

## Common tasks and source entry points

| What you want to change | First file to open |
| --- | --- |
| Base class and split body/combat/effect files | `src/domains/creatures/creature.{h,cpp}`, `creature_body_*.cpp`, `creature_combat_*.cpp`, `creature_effects.cpp` |
| Spatial lookup index for active creatures | `src/domains/creatures/creature_tracker.{h,cpp}` |
| Behavior primitives and AI reachability | `src/domains/creatures/behavior*.{h,cpp}`, `ai_reachability*.{h,cpp}` |
| Regression tests | `tests/creature_test.cpp` |

## Core rules and pitfalls

- **Keep `creature_tracker` in sync**: the tracker indexes active creatures by coordinate without owning their lifetime. Always update on move and unregister on death/unload to prevent stale pointers.
- **Handle mid-iteration effect removal safely**: iterating `effects_map` must tolerate effects expiring mid-loop without invalidating iterators.
- **Keep subclass specifics out of `Creature`**: add only truly shared simulation logic here; use `IScriptHookRegistry` / Lua events for cross-creature scripting rather than growing type-branch chains.
- **Keep identity helpers truthful**: compatibility checks such as `is_avatar()`, `is_npc()`, and `is_monster()` must match actual control state.

## Full engineering details (persistence / performance / verification)

- **Ownership**: `Creature` owns common state and `effects_map`; subclasses own specialized fields; `WorldRuntime`'s `creature_tracker` is strictly a spatial index.
- **Persistence**: `Creature` provides shared serialization helpers while `Character` and `monster` own their save records under `src/domains/savegame/`. Spatial and vision caches rebuild on load.
- **Performance**: vision checks, effect ticks, and neighbor lookups run on hot per-turn paths; avoid repeated map lookups inside nested loops.
- **Verification**:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_creatures|periodic_effect_engine|behavior_primitives"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[creature]" --rng-seed 20261207
```
