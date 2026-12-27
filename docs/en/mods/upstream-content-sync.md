---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.upstream-content-sync
title: 'Draft: core and bundled Mod content synchronization'
language: en
status: draft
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
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/json/mapgen/netherum/labyrinth_earth.json
- data/json/region_settings/region_settings/regional_map_settings.json
- data/mods/MindOverMatter/dimensions/shoggothed_world/region_settings.json
- data/upstream-changelog-20260921-20260928.txt
source_symbols: []
source_queries: []
source_fingerprint: 529cab08c982dc2364c967e7c0b522069ff08879567eea35c94192ec07069d63
authority: api-contract
verified_commit: 2c73fb184dc65321ffd1a10c8359949ac63e1205
verified_at: '2026-11-14'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f0135e5de710f78493320734284f16ad90950421871700282e5f547cb848f923
prerequisites: []
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-contract
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/upstream-content-sync/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/upstream-content-sync/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/upstream-content-sync/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/upstream-content-sync/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/2c73fb184dc65321ffd1a10c8359949ac63e1205
source_urls:
- path: data/json/mapgen/netherum/labyrinth_earth.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/json/mapgen/netherum/labyrinth_earth.json
- path: data/json/region_settings/region_settings/regional_map_settings.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/json/region_settings/region_settings/regional_map_settings.json
- path: data/mods/MindOverMatter/dimensions/shoggothed_world/region_settings.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/mods/MindOverMatter/dimensions/shoggothed_world/region_settings.json
- path: data/upstream-changelog-20260921-20260928.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/2c73fb184dc65321ffd1a10c8359949ac63e1205/data/upstream-changelog-20260921-20260928.txt
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.upstream-content-sync%29%3A+&body=Document+ID%3A+mods.upstream-content-sync%0ALanguage%3A+en%0AVerified+commit%3A+2c73fb184dc65321ffd1a10c8359949ac63e1205%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# Draft: Core and Bundled Mod Content Synchronization

> This page is a draft record for CCB #997 (not listed in the main navigation). It tracks the data portions of 128 upstream PRs; only explicitly rejected entries are excluded from the historical scope. Because a single PR can touch both native code and data, batch counts must not be added together as unique PR totals.

## Scope and Compatibility Boundaries

- **Included content**: items, recipes, monsters, bundled Mods, forest drops, the Exodii labyrinth, and a new MoM (MindOverMatter) dimension.
- **Merge rule**: apply each source PR's actual object changes while keeping CCB's stable IDs, stacking behavior, skills, materials, and existing callbacks.
- **Native code dependencies (data cannot merge alone)**:
  - MoM ravine-bottom terrain requires the native loading fields from #996;
  - math expressions and conditional Mod loading require #995 and #994, respectively.

In forest-drop sampling (fixed seed `20261014`, `1000` regions per biome), straight sticks rose from `235/235` to `273/886` in outer/dense forests, taking about `40/141` ms per generation step. This samples item groups, probabilities, and loop counts only — it does not prove full map placement, frame rate, or long-term save behavior.

The upstream weekly changelog is kept as separate historical material. Seeing an entry there does not mean it has been synced, tested, or released in CCB.

## Verification Scope

On combined branch #1000 (Clang 23, Release, C++17, SDL3, tiles, sound, `zh_CN`, sole Lua Platform v1), matching game and test binaries built successfully:

- **992 valid test cases**: the broad run passed `991`, while one visible-NPC test exposed a sight-cache setup assumption. After fixing that fixture, `528` combined Lua and vision cases (`86,021` assertions) passed.
- **Integration regressions**: `6` cases (`2,567` assertions) passed. These are separate bounded runs, not a single process passing all 992 cases at once.
- **Independent loading checks**: core and all `18` affected non-obsolete Mods (`19` identities total), including MoM dimension and Xedra data, loaded cleanly. Loading alone does not verify every new gameplay path, older saves, real GPUs, all desktop platforms, or Android devices.

## Lua Platform Verification Command

Run this from the CCB source root to verify the Lua platform tooling checks:

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

Responsible human: LYHGLYTX.
