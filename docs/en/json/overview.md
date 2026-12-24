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
translation_source_fingerprint: d8c9737a65ae9ac290b75a69ad81f32a05af00c3dc3348961c509af395753b57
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

## Reference example: firearm chamber, en-bloc clip, and bolt hold-open fields

In `src/domains/items/item_factory_slots_misc.cpp` (`islot_gun`, mirrored in `ccb.content.Item.gun`):

- `open_bolt` (`bool`, default `false`): marks open-bolt firearms that fire directly from the magazine with no `+1` chamber round.
- `chamber_capacity` (`int`, `-1` auto / `0` disabled / `1` enabled, default `-1`): auto-derivation enables `+1` chamber on closed-bolt magazine-fed guns while excluding `skill_launcher`, `energy_drain > 0_kJ`, `ammo_to_fire != 1`, battery weapons, `NO_RELOAD`, `RELOAD_AND_SHOOT`, and `VEHICLE` guns.
- `reload_fills_chamber` (`bool`, default `false`): when `true`, a single reload fills both an integral magazine and chamber (e.g., rimmed 4+1 Mosin-Nagant). When `false`, reloading fills the magazine first and a subsequent reload tops off the chamber (+1).
- `clip_eject` (`"on_empty" | "on_last_shot"`, default `"on_empty"`): controls when an empty `MAG_EJECT` / `MAG_DESTROY` magazine or en-bloc clip ejects. `"on_empty"` ejects as soon as the final round is stripped into the chamber (bolt-action en-bloc clips); `"on_last_shot"` holds the empty clip seated until the final chambered round is fired, ejecting it together with the spent casing (e.g., M1 Garand).
- `bolt_hold_open` (`bool`, default `false`, PR #1495): on closed-bolt non-manual-bolt firearms, firing the final round locks the bolt/slide open (`firearm_bolt_locked_open`). Inserting a loaded magazine automatically drops the bolt to chamber the first round; inserting an empty magazine keeps it locked open. Manual bolt release / cycle uses action `release_bolt` (default `Ctrl+R`).
- `bolt_cycle_time` (`int`, default `0`), `bolt_cycle_noise` (`translation`, default `"chk-clack."`), `bolt_cycle_noise_volume` (`int`, default `8`), `bolt_cycle_sound` (`string`, default `"bolt_cycle"`), and `bolt_release_sound` (`string`, default `"bolt_release"`, pending PR #1495): configure manual bolt-action cycling/chambering and bolt hold-open release timing and audio (played as exact `"fire_gun"` soundpack variants without falling back to a gunshot). When `bolt_cycle_sound` is left at its default `"bolt_cycle"`, dispatch selects `"bolt_cycle"` (`BOLT_ACTION`), `"pump_cycle"` (`PUMP_ACTION`), `"lever_cycle"` (`LEVER_ACTION`), or `"charge_handle"` (semi/full-auto closed-bolt firearms).
- `open_bolt_auto` (`bool`, default `false`, pending PR #1495): dual-bolt mode firing from a closed bolt in semi-auto (`+1` chamber supported) and an open bolt in burst/full-auto (e.g. FG 42-2).
- `clip_eject_noise` (`translation`, default empty), `clip_eject_noise_volume` (`int`, default `0`), and `clip_eject_sound` (`string`, default empty, pending PR #1495): configure noise text, hearing volume, and `"fire_gun"` soundpack variant played when a `MAG_EJECT` en-bloc clip ejects (e.g. `"ping!"` / `12` / `"clip_eject_ping"` on M1 Garand).

## Related pages

- Authoring new content or gameplay logic: start at [Lua Platform v1 overview](../api/lua/v1/overview.md).
- Porting CDDA JSON + EOC mods: read [CDDA JSON + EOC migration](../api/lua/v1/cookbook/cdda-eoc-migration.md).
- Checking whether a `type` is still registered in C++: consult [JSON object-type registry](../reference/json-object-types.md).
- Maintaining remaining static JSON files: read [JSON inheritance and copy-from](inheritance-copy-from.md) and [JSON validation and evidence levels](validation.md).

If this page conflicts with generated inventories, source registrations, or Catch2 tests, fix the prose rather than changing runtime contracts.
