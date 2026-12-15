---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.mutations
title: Mutations subsystem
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
- src/domains/character/mutation.h
- src/domains/character/mutation.cpp
- src/domains/character/mutation_data.cpp
- tests/mutation_test.cpp
source_symbols:
- struct mutation_branch
source_queries: []
source_fingerprint: 0a8f1a89ee8cc79137eeb17c8f5c875afdae3eba7cfe63c4f26314bfaed08316
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 969f6519745287053ff5f0060366f708c24fc585aa6265d4cf4ae33bc285c360
prerequisites:
- cpp.character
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
risk_group: cpp-mutations
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mutations/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mutations/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/mutations/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/mutations/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/character/mutation.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/mutation.h
- path: src/domains/character/mutation.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/mutation.cpp
- path: src/domains/character/mutation_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/mutation_data.cpp
- path: tests/mutation_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/mutation_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mutations%29%3A+&body=Document+ID%3A+cpp.mutations%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mutations subsystem

## Responsibilities

The mutation subsystem (`src/domains/character/mutation*`) models `mutation_branch` prototypes, prerequisite/cancel/conflict graphs, mutation categories, variants, enchantments, extra attacks, limb changes, active toggling, and trait effects on isomorphic `Character`.

## Entry points

- Core declarations & data loading: `src/domains/character/mutation.h`, `src/domains/character/mutation.cpp`, `src/domains/character/mutation_data.cpp`, `src/domains/character/mutation_type.cpp`
- Modular splits: `src/domains/character/mutation_split_activation.cpp`, `mutation_split_mutate.cpp`, `mutation_split_removal.cpp`, `mutation_split_towards.cpp`, `src/domains/character/char_mutations_limbs.cpp`, `char_mutations_ops.h`

## Data ownership

Static registries own immutable `mutation_branch` and category definitions. `Character` instances own acquired traits, variants, activation flags, and power costs, along with derived limb and modifier caches invalidated through mutation APIs.

## Dependencies

Depends on static IDs, body parts, enchantments, `effect`, vitamins, items, martial arts, spells, `WorldRuntime&`, `ChoiceSession`, and savegame migrations. **EOC (`effect_on_condition`) has been removed** and plays no part in mutation triggers.

## Lifecycle

Definitions load, validate graph edges, and finalize; characters gain, evolve (`mutate_towards`), activate, or lose traits via native logic or `ccb.services.mutations`; state persists with `Character`.

## Invariants

- All prerequisite, cancel, and conflict edges resolve cleanly.
- Trait changes invalidate limb, encumbrance, armor, and enchantment caches; activation costs cannot underflow.
- Variant identities survive save/load roundtrips, and interactive decisions use `ChoiceSpec`.

## Extension points

Author new mutations and active behaviors via **Lua Platform v1** (`ccb.content.Mutation`, `ccb.services.mutations`); place reusable engine mechanics in focused `src/domains/character/mutation_split_*.cpp` files.

## Serialization

Acquired traits, variants, and activation state serialize with `Character` in `src/domains/savegame/`; new persistent fields require legacy defaults and `trait_migration`.

## Validation

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mutation],[lua][platform]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## Performance

Trait modifier aggregation sits on attribute refresh hot paths; invalidate narrow caches only when the trait set actually changes.

## CCB differences

CCB decomposed mutations under `src/domains/character/mutation*.cpp`, eliminated EOC dependencies, and routes scripted mutation lifecycle behavior through `Lua Platform v1`.
