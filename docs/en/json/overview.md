---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: json.overview
title: JSON contract overview (configuration and legacy static compatibility)
language: en
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/game/init.cpp
- src/domains/systems/json_loader.cpp
- src/domains/systems/generic_factory.h
- src/domains/items/item_factory_slots_gear.cpp
- src/domains/combat/ranged_throwing.cpp
- doc/JSON/ITEM.md
- data/reference/json/ccb_json_object_types.json
- tools/json_api/test_generate_contracts.py
source_symbols:
- DynamicDataLoader
- thrown_recovery_chance
- throw_correction_data
source_queries:
- DynamicDataLoader
- test_effect_on_condition_object_type_retired
source_fingerprint: 792b33d81d6e8461d4f30bacc974bc538601e1cedfd310106247aa1cdd8759e0
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 39b0583246ef6336ae758c184f18c0f0cd5fb01b6e406a70734cb3e6a4a4e09d
prerequisites:
- architecture.project-map
depends_on:
- reference.json-object-types
- validation.testing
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/json/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/json/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/game/init.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/game/init.cpp
- path: src/domains/systems/json_loader.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/json_loader.cpp
- path: src/domains/systems/generic_factory.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/systems/generic_factory.h
- path: src/domains/items/item_factory_slots_gear.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_factory_slots_gear.cpp
- path: src/domains/combat/ranged_throwing.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ranged_throwing.cpp
- path: doc/JSON/ITEM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/doc/JSON/ITEM.md
- path: data/reference/json/ccb_json_object_types.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/reference/json/ccb_json_object_types.json
- path: tools/json_api/test_generate_contracts.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/json_api/test_generate_contracts.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28json.overview%29%3A+&body=Document+ID%3A+json.overview%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# JSON contract overview (configuration and legacy static compatibility)

**CCB's native content definition and gameplay scripting language is [Lua Platform v1](../api/lua/v1/overview.md) (`require("ccb")`, `*.data.lua`, and `main.lua`).** `effect_on_condition` (EOC) has been completely removed and retired from the dynamic object-type registry. New mods, items, monsters, recipes, dialogue, and mission logic should be authored in Lua rather than JSON or EOC. If you are porting JSON + EOC content from CDDA, start with the [CDDA JSON + EOC migration cookbook](../api/lua/v1/cookbook/cdda-eoc-migration.md).

In modern CCB, JSON serves a **secondary infrastructure role** limited to two areas:

1. **Engine configuration and raw geography/styling resources**: non-scripting files such as `data/json/ui`, `data/raw/keybindings.json`, `data/raw/keybindings/`, `data/raw/colors.json`, `data/raw/color_themes/`, `data/raw/imgui_styles/`, `data/raw/north_america_*` geographic profiles, and font configuration metadata.
2. **Legacy static content compatibility**: `DynamicDataLoader` entry points retained for legacy static JSON definitions that have not yet migrated to `*.data.lua` (for example, remaining static `mapgen`, `furniture_and_terrain`, `region_settings`, or `vehicles` records).

CCB's JSON contract is not defined by a single universal schema. Runtime loaders (anchored around `src/domains/game/init.cpp`) and Catch2 tests define behavior; `DynamicDataLoader` registrations define top-level `type` dispatch; generated inventories and unit tests capture the subset that can be proved mechanically.

## Content contracts and save metadata

The [JSON object-type registry](../reference/json-object-types.md) indexes `DynamicDataLoader` content-loading entry points. JSON used in world saves, character saves, settings files, or multiplayer protocol payloads belongs to those persistence or wire formats. Using `.json` does not turn an internal file into a top-level mod `type` or imply support for `copy-from`.

Changes to internal persistence or config metadata still require save/load, migration, and multiplayer checks. Determine public JSON contract impact from actual `DynamicDataLoader` registrations and generated inventories rather than filenames alone.

## Current machine coverage

Per `tools/json_api/generate_contracts.py` audited at commit `3f9787e8f742d65abf6a85a51a6e99ac7bec5f31`:

- The [JSON object-type registry](../reference/json-object-types.md) indexes **192** unique registered `type` entries across **193** registration calls.
- Only **73** registered types still have top-level JSON instances across **97** tracked JSON files (**1,136** top-level objects total); the rest have migrated to `*.data.lua` or currently have zero JSON instances.
- Zero unregistered top-level string types and zero objects missing a string `type` field were found.
- `effect_on_condition` is retired and explicitly asserted absent from `json_object_types` by `tools/json_api/test_generate_contracts.py`.
- All 192 registered types report `schema: none` (`schema_complete_types = 0`); the registry does not claim full field or cross-reference completeness.

## How an object acquires meaning

1. The JSON parser (`src/domains/systems/json_loader.cpp`) proves only syntax and root container readability.
2. A top-level object's string `type` enters `DynamicDataLoader` dispatch.
3. Its C++ loader or `generic_factory` (`src/domains/systems/generic_factory.h`) enforces mandatory fields, optional fields, defaults, and load errors.
4. Factory finalization and cross-reference checks may still reject the object later.
5. Runtime tests prove concrete gameplay behavior and save compatibility.

An occurrence in legacy data or prose is only lexical evidence; confirm field behavior in the loader and tests named by the registry.

## Reference example: legacy thrown-item fields

While new items belong in `*.data.lua` via `ccb.content.Item`, if you are auditing legacy `itype` loading rules or porting item definitions:

- `thrown_recovery_chance` sets the percentage chance (`0`–`100`, default `100`) that a thrown item survives impact instead of being destroyed and spilling its contents. Ammunition `recovery_chance` and special shatter effects still resolve separately.
- `throw_correction_data` configures corrections while an item is wielded: when selectors are set, a projectile must satisfy either `required_flag` or `allow_ammotype`, plus weight, volume, and length bounds (counted per single charge for charge-counted items). Field details remain documented in [doc/JSON/ITEM.md](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/doc/JSON/ITEM.md#throw-corrections).

## Firearm single-action / double-action hammer contract (`SINGLE_ACTION` / `DA_SA` / `DAO`)

In legacy gun definitions and `*.data.lua` static item definitions (`islot_gun`), revolvers and semi-automatic pistols distinguish hammer and trigger actions using these flags:

- `SINGLE_ACTION`: single-action hammer. Revolvers require manually cocking the hammer before each shot (via `Ctrl+R` or the automatic pre-shot action step). Semi-automatic pistols (SAO) require cocking the hammer or racking the slide for the first shot, after which recoil and chamber feeding (`feed_chamber_from_magazine()`) automatically re-cock the hammer.
- `DA_SA`: double-action / single-action. `gun_all_modes()` automatically exposes `double-action` (`DA_MODE`) and `single-action` (`SA`, `SA_MODE`) firing modes. Pulling the trigger while uncocked in `double-action` mode fires immediately with extra trigger-pull moves and dispersion penalty; switching to `single-action` requires cocking the hammer first. Semi-auto `DA_SA` pistols auto-cock on chamber feed and after each shot, whereas `DA_SA` revolvers drop the hammer after each shot.
- `DAO`: double-action only. Every shot fires double-action with no `single-action` mode and no manual hammer cocking.

Optional `islot_gun` fields and SFX hook:

- `hammer_cock_time` (integer, default `0`): base moves to manually cock the hammer; `0` selects the action default (`60` semi-auto, `75` revolver), reduced by `5%` per combined `gun + skill_used` level (capped at `10`, minimum `10` moves).
- `hammer_cock_noise` (string or localized text, default `"click."`): noise message emitted when manually cocking the hammer.
- `hammer_cock_noise_volume` (integer, default `4`): hearing volume of manually cocking the hammer.
- `hammer_cock_sound` (string, default `"hammer_cock"`): exact soundpack variant name under the `"fire_gun"` event played when manually cocking the hammer.
- `da_dispersion_penalty` (integer, default `0`): extra dispersion penalty for double-action trigger pulls; `0` selects the action default (`55` semi-auto, `90` revolver), reduced by `4%` per average `(gun + skill_used) / 2` level (capped at `10`).

Double-action shots also apply a skill-scaled trigger `action_time` (`10` base moves for semi-autos, `15` for revolvers, reduced by `5%` per combined `gun + skill_used` level up to `10`). Manual hammer cocking adds a skill-scaled recoil penalty (base `450`).

## Related pages

- Authoring new content or gameplay logic: start at [Lua Platform v1 overview](../api/lua/v1/overview.md).
- Porting CDDA JSON + EOC mods: read [CDDA JSON + EOC migration](../api/lua/v1/cookbook/cdda-eoc-migration.md).
- Checking whether a `type` is still registered in C++: consult [JSON object-type registry](../reference/json-object-types.md).
- Maintaining remaining static JSON files: read [JSON inheritance and copy-from](inheritance-copy-from.md) and [JSON validation and evidence levels](validation.md).

If this page conflicts with generated inventories, source registrations, or Catch2 tests, fix the prose rather than changing runtime contracts.
