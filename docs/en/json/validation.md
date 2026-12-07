---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: json.validation
title: JSON validation and evidence levels
language: en
status: active
doc_type: how-to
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
- tools/json_api/generate_contracts.py
- tools/json_api/test_generate_contracts.py
- tools/agent/generate_lua_first_replacement_ledger.py
- tools/agent/check_lua_first_replacement_ledger.py
- Makefile
- src/domains/combat/sling.cpp
- src/domains/combat/ballistics.cpp
- src/domains/combat/ranged_gun_fire.cpp
- src/domains/combat/ranged_throwing.cpp
- tests/staff_sling_test.cpp
- tests/shotgun_tubes_test.cpp
- data/json/items/gun/shot.data.lua
source_symbols:
- json_object_types
- ksg_aux_shotgun
- SLING_LAUNCHER
source_queries:
- json-check
- STOP_ON_CONTACT
- test_effect_on_condition_object_type_retired
source_fingerprint: 128e8b5384ca11d0142580b371606512393010bf9b107dedd601fc32a7d9e291
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a52d17d9b931e00cff2e9a154940c93e20453a657cc7e56a78b363df7d7229b8
prerequisites:
- json.overview
depends_on:
- reference.json-object-types
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- json-contract
- json-load
api_version: contract-inventory-v1
deprecated: false
deprecation_replacement: null
risk_group: json
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/validation/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/json/validation/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/json/validation/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/json/validation/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: tools/json_api/generate_contracts.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/json_api/generate_contracts.py
- path: tools/json_api/test_generate_contracts.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/json_api/test_generate_contracts.py
- path: tools/agent/generate_lua_first_replacement_ledger.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/generate_lua_first_replacement_ledger.py
- path: tools/agent/check_lua_first_replacement_ledger.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_lua_first_replacement_ledger.py
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/Makefile
- path: src/domains/combat/sling.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/sling.cpp
- path: src/domains/combat/ballistics.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ballistics.cpp
- path: src/domains/combat/ranged_gun_fire.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ranged_gun_fire.cpp
- path: src/domains/combat/ranged_throwing.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ranged_throwing.cpp
- path: tests/staff_sling_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/staff_sling_test.cpp
- path: tests/shotgun_tubes_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/shotgun_tubes_test.cpp
- path: data/json/items/gun/shot.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/json/items/gun/shot.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28json.validation%29%3A+&body=Document+ID%3A+json.validation%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# JSON validation and evidence levels

For new mods, items, monsters, and gameplay behavior, author and validate in [Lua Platform v1](../api/lua/v1/overview.md) using `--check-mods` / `ccb_headless` rather than legacy JSON or removed EOC definitions. This page covers validation order and evidence levels for remaining engine configuration JSON and legacy static JSON compatibility files.

Different checks prove different facts. Do not report “parses cleanly” as “fully loads,” and do not treat lexical occurrence counts as proof that a field is mandatory.

## Recommended validation order

1. Format modified legacy JSON files with the repository formatter to confirm canonical style.
2. Run contract-inventory checks and unit tests to verify `DynamicDataLoader` registrations, source pointers, and retired-type boundaries (including the assertion that `effect_on_condition` remains absent from `json_object_types`).
3. Run `json-check` (`chkjson`), which validates object/array syntax and top-level string `type` keys under `data/json`; it does not execute full C++ semantic loading for every type.
4. Build and run focused Catch2 tests (test startup loads core `*.data.lua` and legacy JSON data, then exercises targeted regression cases).
5. When maintaining legacy mods that still carry static JSON overrides, load them in a real CCB executable or `ccb_headless` world and record version, dependencies, and logs.

Run these from the CCB source root:

```sh
# validation: json-contract
python3 tools/json_api/generate_contracts.py --check
python3 -m unittest discover -s tools/json_api -p 'test_*.py'
# validation: json-load
make -j2 json-check
```

## Evidence levels

| Marker | What it proves | What it does not prove |
| --- | --- | --- |
| `mandatory` / `optional` | Explicit field-read evidence in a C++ loader | Every conditional branch or cross-field rule |
| `partial` | A subset of contract fields has machine classification | Omitted fields are safe or optional |
| `unclassified` | No publishable source field classification yet | That the field does not exist in C++ |
| `lexical_only` | Matching text exists in legacy data or prose | Minimal valid example, requiredness, or equivalent semantics |
| `schema: none` | No validator-backed universal schema is recorded | That the C++ loader skips validation |

`tools/json_api/generate_contracts.py` scans only version-controlled files from `git ls-files`, recording registrations, source fingerprints, and observed static JSON instance counts. Updating numeric values or data files changes fingerprints or instance counts without adding a new `type` or changing field contracts.

After editing tracked JSON data or loader source, regenerate inventories on the same revision and re-run `--check` plus its unit suite. If the Lua-first replacement ledger references those inventories, refresh it via its generator as well—never edit generated inventories or generated reference tables by hand:

```sh
python3 tools/json_api/generate_contracts.py
python3 tools/agent/generate_lua_first_replacement_ledger.py
python3 tools/json_api/generate_contracts.py --check
python3 tools/agent/check_lua_first_replacement_ledger.py
```

PRs that refresh inventories must still follow `ai/docs-impact.yml`. Keep the companion `CCB-Docs` PR in draft until the source PR merges, then verify against the final source commit. Passing generated checks alone does not establish gameplay acceptance.

## Regression example: sling-ready ammunition

Direct staff-sling launching uses the `SLING_LAUNCHER` flag. Compatible ammunition requires `SLING_AMMO` and a `transform` use action with a clear target. The six existing sling-ready grenades and Molotov cocktails retain their item IDs and manual activation rules. Wield the sling and fire to consume one carried round (prompting when multiple ammo types exist); cancelling targeting does not pull ammo, ignite a fuse, or spend moves.

After confirmation, the item's `transform` action handles ignition requirements, damaged-item activation failures, and fuses; only the wielded requirement is waived for launching. Already-active rounds, ammo on the ground or held by others, and rounds inside magazines or sealed pockets cannot be launched directly. Cost is 200 preparation moves plus throwing and retrieval costs (Molotovs retain extra ignition moves).

`STOP_ON_CONTACT` applies only to direct sling launches, dropping the projectile at the first above-water creature or impassable obstacle along its trajectory without allowing a dodged round through to the rear rank. Ordinary hand throwing does not apply `STOP_ON_CONTACT`. Sources live in `src/domains/combat/sling.cpp`, `src/domains/combat/ballistics.cpp`, `src/domains/combat/ranged_gun_fire.cpp`, and `src/domains/combat/ranged_throwing.cpp`; Catch2 regressions live in `tests/staff_sling_test.cpp`.

## Regression example: twin tubes and firing modes

The KSG manages two independent 7-shell tubes through the main gun and `ksg_aux_shotgun` (now defined in `data/json/items/gun/shot.data.lua`). Changing `clip_size` alone does not alter effective capacity; check ammunition bounds in pocket data as well, and preserve 14 legacy combined shells as 7 + 7 without duplicating the second tube.

Exercise DP-12 double mode through `fire_gun`: fire two shells normally and one shell when only one remains, preserving sequential per-shot recoil rather than applying simultaneous `VOLLEY`. Catch2 `[shotgun_tubes]` tests in `tests/shotgun_tubes_test.cpp` cover these invariants; passing native tests does not replace Android interaction or full release testing.
