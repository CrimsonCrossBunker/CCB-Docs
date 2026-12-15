---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: json.inheritance-copy-from
title: JSON inheritance and copy-from boundaries
language: en
status: active
doc_type: explanation
audiences:
- experienced-contributor
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/systems/generic_factory.h
- src/domains/items/item_factory.cpp
- tests/json_load_test.cpp
- data/json/items/magazine/223.data.lua
- data/mods/Generic_Guns/item_blacklists.lua
- data/reference/json/ccb_json_object_types.json
source_symbols:
- handle_inheritance
- item_name_inherited_from_copy_from
- monster_special_attack_cooldown_inheritance
source_queries:
- copy-from
- generic_factory
- copy_from
source_fingerprint: 1d17bd6fd7661380cb63f721f274be13f759e0e0afd448d2827dbc4918f98075
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: fddb9b7e10891dc959de00c3cf6c673a146e5f493b295e1331b7c5a9d7aba747
prerequisites:
- json.overview
depends_on:
- reference.json-object-types
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: contract-inventory-v1
deprecated: false
deprecation_replacement: null
risk_group: json
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/inheritance-copy-from/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/json/inheritance-copy-from/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/inheritance-copy-from/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/json/inheritance-copy-from/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/systems/generic_factory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/generic_factory.h
- path: src/domains/items/item_factory.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_factory.cpp
- path: tests/json_load_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/json_load_test.cpp
- path: data/json/items/magazine/223.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/json/items/magazine/223.data.lua
- path: data/mods/Generic_Guns/item_blacklists.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Generic_Guns/item_blacklists.lua
- path: data/reference/json/ccb_json_object_types.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/reference/json/ccb_json_object_types.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28json.inheritance-copy-from%29%3A+&body=Document+ID%3A+json.inheritance-copy-from%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# JSON inheritance and `copy-from` boundaries

For new mods and newly authored content, use [Lua Platform v1](../api/lua/v1/overview.md) in `*.data.lua` (which provides typed `copy_from` fields on builders such as `ccb.content.Item`, `Monster`, and `Terrain`, alongside normal Lua helper functions). Legacy JSON `copy-from` applies only to static JSON types still handled by C++ compatibility loaders; it is not an implicit universal feature across every JSON type, and merge/validation rules vary by loader.

## The source-backed common skeleton

In legacy static loading paths, `generic_factory` (`src/domains/systems/generic_factory.h`) inspects `copy-from`, resolves a parent object, and delegates merging to a type-specific `handle_inheritance` implementation or assignment copy. An `abstract` entry can act as an inheritance template. Support for `relative`, `proportional`, `extend`, and `delete` depends on each C++ field representation and loader implementation.

That establishes three boundaries:

- Registering a `type` does not prove `copy-from` support.
- Supporting `copy-from` does not prove support for all four incremental operations.
- A loadable example for one `type` does not prove identical merge semantics for another.

The [JSON object-type registry](../reference/json-object-types.md) locates C++ loaders, but does not automatically classify inheritance completeness. When maintaining legacy static JSON, inspect whether the loader uses `generic_factory`, implements `handle_inheritance`, and has Catch2 test coverage.

## Safe change procedure

1. Locate the target `type` and loader in the [JSON object-type registry](../reference/json-object-types.md).
2. Resolve the parent ID or `abstract` template and obey same-type constraints.
3. Read that loader's C++ implementation of `copy-from`, `extend`, `delete`, `relative`, and `proportional`.
4. Keep inheritance chains shallow and avoid undeclared cross-mod load-order dependencies.
5. Verify resolved values after real data loading rather than comparing raw input text alone—and check whether the definition should migrate to `*.data.lua` (where supported `ccb.content.*` builders offer typed `copy_from`).

The `item_name_inherited_from_copy_from` and `monster_special_attack_cooldown_inheritance` cases in `tests/json_load_test.cpp` demonstrate the right testing layer: load real data, then assert against the resolved runtime object.

## Compatibility

Changing a parent definition affects every descendant—whether inherited via legacy JSON `copy-from` or via `.data.lua` `copy_from`. Renaming or removing a parent ID, altering a default, or switching replacement vs. extension semantics can break both mods and saves. Audit descendants, run data-loading and focused Catch2 tests, and document compatibility impact in your PR.

## Compatibility checks when restoring removed items

As demonstrated by [CCB #1036](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/pull/1036) restoring seven STANAG magazines with ranger plates (whose definitions now live in `data/json/items/magazine/223.data.lua`), restoring removed parent items and their descendants requires auditing gun compatibility lists, conversion recipes, item groups, and mod configurations such as Generic Guns' `item_blacklists.lua`, while removing core migrations that overwrite those IDs.

Saves that still store the original IDs immediately recognize the restored items. Once an intermediate build migrates them into plain magazines and saves, the original identity cannot be reconstructed reliably—never batch-convert plain magazines by guessing. Restoring static content updates item, migration, and inventory records only; do not reintroduce retired EOC mechanics.
