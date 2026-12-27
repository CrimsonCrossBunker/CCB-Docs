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
source_fingerprint: 8b7f5a62ec7fd51e2771e017bd164975e1de97f74dd39b7a883b10d00289e71a
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 068c50a2c8ecd72c1fa95e0cb7a2f0be5d5cac2483899d1c2f01b46b309c35df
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/character/effect.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/effect.h
- path: src/domains/character/effect.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/effect.cpp
- path: src/domains/character/effect_source.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/effect_source.cpp
- path: tests/effect_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/effect_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.effects%29%3A+&body=Document+ID%3A+cpp.effects%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Effects subsystem

## Responsibilities

The effect subsystem (`src/domains/character/effect*`) defines timed condition prototypes (`effect_type`) and per-`Creature` active instances: duration, signed intensity, body-part scope, `effect_source` provenance, stat modifiers, immunities, periodic updates, messaging, and `effect_migration`.

## Entry points

- Core & splits: `src/domains/character/effect.h`, `src/domains/character/effect.cpp`, `src/domains/character/effect_split_modifiers.cpp`, `effect_split_query.cpp`
- Source & periodic handling: `src/domains/character/effect_source.{h,cpp}`, `src/domains/character/char_effects.cpp`, `src/domains/creatures/creature_effects.cpp`, `src/domains/systems/player_hardcoded_effects*.cpp`

## Data ownership

Immutable `effect_type` definitions live in static registries. Each `Creature` (`Character` or `monster`) owns its `effects_map`; each `effect` instance references its prototype and owns duration, intensity, body-part key, and `effect_source`.

## Dependencies

Depends on static IDs, body parts, damage/stat modifiers, `event_bus`, `WorldMutationLog`, immunity checks, and per-turn processing. **EOC has been removed**; scripted reactions use the Lua Platform v1 event `"game:character_gains_effect"` and `ccb.tasks`.

## Lifecycle

Types load and finalize; instances are added/refreshed natively or via `ccb.services.effects.add`, ticked per turn in `Creature::process_effects`, and cleaned up cleanly on expiration, immunity, or explicit removal (preserving zero-duration and signed-intensity native semantics).

## Invariants

- Type IDs and body-part IDs resolve cleanly; intensity and duration respect type bounds (`maximum_intensity`, `maximum_duration`).
- Removing an effect mid-iteration never invalidates `effects_map` traversal.
- `effect_migration` graphs remain acyclic and upgrade old saves reliably.

## Extension points

Author new effect types and periodic behaviors in **Lua Platform v1** (`ccb.content.EffectType`, `ccb.services.effects`, `ccb.tasks`, `ccb.runtime.on`); keep native effect rules in focused files under `src/domains/character/` or `src/domains/systems/`.

## Serialization

`effect` instances and `effect_source` serialize with their owning `Creature` / `Character` in `src/domains/savegame/`. Provide legacy defaults for new fields and `effect_migration` entries for renamed IDs.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "periodic_effect_engine"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[effect]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## Performance

Every active `Creature` processes effects each turn; keep work proportional to active instances and avoid repeated registry lookups or map-wide rebuilds.

## CCB differences

CCB removed EOC effect triggers, modularized effect logic across `src/domains/character/` and `src/domains/creatures/`, and exposed exact signed-intensity/zero-duration and per-part snapshot semantics in Lua Platform v1.
