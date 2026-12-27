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
source_fingerprint: 5ba755bcefc2f8e25e650ad4da340c0a519fdeffe7741c9d347d4f453d24a6ad
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: af96ee01e53f963d8dd1609b741ab625a0a4efdad8b2247fb6964ea132eadb5f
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/character/mutation.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/mutation.h
- path: src/domains/character/mutation.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/mutation.cpp
- path: src/domains/character/mutation_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/mutation_data.cpp
- path: tests/mutation_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/mutation_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.mutations%29%3A+&body=Document+ID%3A+cpp.mutations%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mutations subsystem

## What it does (in 3 sentences)

The Mutations subsystem acts like a character's "talent and evolution tree": it tracks prerequisites, conflicts, cancel/replacement edges, categories, cosmetic variants, and post-threshold upgrades for every trait.
Whenever a character mutates, purifies, toggles an active mutation, or grows new limbs, armor, or enchantments, this subsystem updates the trait set and refreshes all derived stats consistently.
If you only want to add a mutation or active trait behavior in Lua, read the [active items, buffs, and tasks cookbook](../api/lua/v1/cookbook/active-items-buffs-and-tasks.md); read on if you are changing the mutation graph or limb caches in C++.

## Common tasks and source entry points

- **Inspect mutation definitions and loading**: core types and loading live in `src/domains/character/mutation.h`, `mutation.cpp`, `mutation_data.cpp`, and `mutation_type.cpp` (`struct mutation_branch`).
- **Change gaining, evolving, purifying, or toggling a mutation**: CCB split operations into focused files under `src/domains/character/`:
  - Gaining and random mutation: `mutation_mutate.cpp`
  - Evolving toward a category (`mutate_towards`): `mutation_towards.cpp`
  - Removal and purification: `mutation_removal.cpp`
  - Active toggling and resource costs: `mutation_activation.cpp`
  - Variants and limb changes: `mutation_variants.cpp`, `char_mutations_limbs.cpp`, `char_mutations_ops.h`
- **Author or query mutations from Lua**: define traits with `ccb.content.Mutation` (plus `MutationType` and `MutationCategory`), and query or manage them at runtime through `ccb.services.mutations` (`has`, `is_purifiable`, `list`, `set_variant`).

## Key rules and pitfalls

- **Always mutate through standard APIs**: editing a character's raw trait map directly skips cache invalidation for body parts, encumbrance, integrated armor, and enchantments, leaving stale stats behind.
- **Keep graph edges valid**: every `prereqs`, `cancels`, and `conflicts` edge in static definitions must resolve cleanly with no dangling IDs.
- **Guard activation costs against underflow**: check energy, heat, or stamina limits when activating or toggling traits, and route interactive target choices through `ChoiceSpec`.
- **No legacy EOC triggers**: `effect_on_condition` has been removed; scripted mutation behavior runs exclusively through Lua Platform v1.
- **Register migrations when renaming IDs**: record renamed traits in `trait_migration` (`load_trait_migration`) so older saves upgrade cleanly.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and lifecycle

- **Ownership**: static registries own immutable `mutation_branch` and category definitions. Each `Character` owns its acquired traits, variants, activation flags, and derived limb/stat caches.
- **Dependencies**: static IDs, body parts, enchantments, `effect`, vitamins, items, martial arts, spells, `WorldRuntime&`, `ChoiceSession`, and savegame migration tables.
- **Lifecycle**: definitions load and validate graph edges -> runtime code calls `mutate()` / `mutate_towards()` or Lua services to add, evolve, toggle, or remove traits -> state persists with `Character`.

### Persistence and performance

- **Persistence**: acquired traits, variants, and activation state serialize with `Character` under `src/domains/savegame/`. Provide defaults for new persistent fields and keep variant IDs stable across save/load roundtrips and Lua state toggles.
- **Performance**: trait and enchantment aggregation sits on hot attribute refresh paths. Invalidate narrow caches only when the trait set actually changes instead of rescanning definitions every turn.

### Verification

Note that `tests/mutation_test.cpp` uses the plural Catch2 tag **`[mutations]`**.

```sh
# validation: cpp-tests
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[mutations],[lua][platform]" --rng-seed 20261207

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

<details>
<summary>CCB differences from upstream</summary>

CCB split mutation operations into focused `src/domains/character/mutation*.cpp` files, removed EOC hooks, and routed scripted mutation mechanics through Lua Platform v1.

</details>
