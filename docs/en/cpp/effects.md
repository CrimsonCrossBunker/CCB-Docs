---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.effects
title: Effects subsystem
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
- src/domains/character/effect.h
- src/domains/character/effect.cpp
- src/domains/character/effect_source.cpp
- tests/effect_test.cpp
source_symbols:
- class effect_type
source_queries: []
source_fingerprint: d28c75aa510b963ca041583bd2d8939d424592aaf6e75cec7d9c87fb5765f84d
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e1bf8e02e93d641c6946706971e6710c80159cdb917b780bbb4aad9560e8b2c3
prerequisites:
- cpp.creatures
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
risk_group: cpp-effects
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/effects/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/effects/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/effects/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/effects/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/character/effect.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/effect.h
- path: src/domains/character/effect.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/effect.cpp
- path: src/domains/character/effect_source.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/effect_source.cpp
- path: tests/effect_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/effect_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.effects%29%3A+&body=Document+ID%3A+cpp.effects%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Effects subsystem

## What it does (in 3 sentences)

Think of Effects as "timed status cards" pinned to a creature: whether it is bleeding, poison, painkillers, or a custom buff, each card records which body part it affects, its intensity stack, how long it lasts, and what caused it (`effect_source`).
Every turn the engine steps through those cards to decay timers, fire periodic behavior, check immunities, and remove expired entries.
If you only want to add a buff or timed trigger from Lua, start with the [active items, buffs, and tasks cookbook](../api/lua/v1/cookbook/active-items-buffs-and-tasks.md); read here when changing intensity rules, immunities, or source attribution in C++.

## Common tasks and source entry points

- **Inspect effect definitions and stat modifiers**: core logic lives in `src/domains/character/effect.h`, `effect.cpp`, `effect_modifiers.cpp`, and `effect_query.cpp` (`effect_type` prototypes and `effect` instances).
- **Trace effect sources or per-turn updates**: attribution lives in `src/domains/character/effect_source.{h,cpp}`; per-turn stepping lives in `src/domains/character/char_effects.cpp` and `src/domains/creatures/creature_effects.cpp`; built-in hardcoded effects are split across `src/domains/systems/player_hardcoded_effects.cpp`, `player_hardcoded_effects_environmental.cpp`, and `player_hardcoded_effects_systemic.cpp`.
- **Use effects from Lua**: define prototypes with `ccb.content.EffectType`, modify runtime state with `ccb.services.effects` (`add`, `get`, `has`, `update`, `adjust_intensity`, `remove`), and schedule periodic logic with `ccb.tasks` and `ccb.runtime.on` on `"game:character_gains_effect"`.

## Key rules and pitfalls

- **Preserve zero-duration and signed-intensity semantics**: native rules intentionally support zero-duration and signed intensities. Do not clamp intensity to a minimum of `1` in intermediate helpers or you will break native and Lua parity.
- **Respect type caps**: stacking and duration extensions must obey `maximum_intensity` and `maximum_duration` on `effect_type`.
- **Erase safely while iterating**: removing expired or immune effects from `effects_map` mid-loop must never invalidate active iterators.
- **Register renamed IDs in `effect_migration`**: keep the migration graph in `src/domains/character/effect.h` acyclic so older saves upgrade cleanly via `find_migration`.
- **No legacy EOC triggers**: scripted reactions use `"game:character_gains_effect"` and `ccb.tasks` instead of EOC.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and lifecycle

- **Ownership**: immutable `effect_type` definitions live in static registries. Each `Creature` (`Character` or `monster`) owns its `effects_map`, where each `effect` references its prototype and owns duration, intensity, body-part key, and `effect_source`.
- **Dependencies**: static IDs, body parts, damage/stat modifiers, the event bus, `WorldMutationLog`, immunity checks, and per-turn stepping.
- **Lifecycle**: types load and finalize -> runtime code or `ccb.services.effects.add` attaches/refreshes instances (emitting `character_gains_effect`) -> `Creature::process_effects` ticks each turn -> expiration, immunity, or explicit removal cleans them up.

### Persistence and performance

- **Persistence**: `effect` instances and `effect_source` serialize with their owning creature under `src/domains/savegame/`. Give new fields safe defaults and add `effect_migration` entries for renamed IDs.
- **Performance**: every active creature steps its effects each turn, so cost must scale with active instances rather than repeating registry lookups or rebuilding map state.

### Verification

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "periodic_effect_engine"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[effect]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

<details>
<summary>CCB differences from upstream</summary>

CCB removed EOC effect coupling, split effect code into focused modules under `src/domains/character/`, `src/domains/creatures/`, and `src/domains/systems/`, and preserved exact signed-intensity, zero-duration, and per-part snapshot semantics in Lua Platform v1.

</details>
