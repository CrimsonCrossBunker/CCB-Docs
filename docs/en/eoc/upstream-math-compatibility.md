---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: eoc.upstream-math-compatibility
title: Hunger and morale math compatibility (retired)
language: en
status: archived
doc_type: archive
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- data/reference/json/ccb_json_object_types.json
- src/domains/game/init.cpp
- src/domains/dialogue/dialogue_helpers.cpp
source_symbols:
- DynamicDataLoader::initialize
- run_eoc_vector
source_queries: []
source_fingerprint: f2cd2c5a42963e1af3fe4973b344441b2a50d75cd6e59139b00dc8f12d0dd7fb
authority: historical
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: false
include_in_ai_index: false
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 56a774fed3a0752864f4ebfc9c39e46d0bcac3651395d30c09cb33d74edebf7e
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; archived after EOC removal at the verified commit.
example_validation_ids: []
api_version: contract-inventory-v1
deprecated: true
deprecation_replacement: api.lua.v1.overview
risk_group: eoc
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/eoc/upstream-math-compatibility/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/eoc/upstream-math-compatibility/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/eoc/upstream-math-compatibility/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/eoc/upstream-math-compatibility/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/reference/json/ccb_json_object_types.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/reference/json/ccb_json_object_types.json
- path: src/domains/game/init.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/game/init.cpp
- path: src/domains/dialogue/dialogue_helpers.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/dialogue/dialogue_helpers.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28eoc.upstream-math-compatibility%29%3A+&body=Document+ID%3A+eoc.upstream-math-compatibility%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
search:
  exclude: true
---

# EOC math compatibility notes have been retired

This URL is preserved only to prevent 404 errors on historical links. EOC (`effect_on_condition`) and its math compatibility layer have been completely removed from the CCB engine (0 EOC records in `data/`, unregistered from `DynamicDataLoader`, and `run_eoc_vector()` emptied), and cannot be used for current CCB content or Mod authoring.

Use [Lua Platform v1](../api/lua/v1/overview.md) (`require("ccb")`) for all numeric evaluation and state logic; for underlying engine configuration and legacy static JSON compatibility types, see the [JSON object-type registry](../reference/json-object-types.md).
