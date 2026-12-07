---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.common-tasks
title: Common Development & Mod Tasks
language: en
status: active
doc_type: reference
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
- AGENTS.md
- ai/project-map.yml
- ai/test-matrix.yml
- CMakePresets.json
- src/CMakeLists.txt
- tools/agent/check_arch_boundaries.py
- tools/agent/check_ui_blocking.py
source_symbols:
- cataclysm-tiles
- ccb_headless
- check_arch_boundaries
source_queries:
- src/domains/
- CMakePresets.json
source_fingerprint: a9462625d449dad881f579d9b6818988679f26052aee81a9167b2687020ec21c
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f010bc077827f76be87f3e720196894de858c020ef928a58c873ddc83ec3f445
prerequisites:
- getting-started.first-contribution
depends_on:
- architecture.project-map
- validation.quickstart
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/common-tasks/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/common-tasks/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/common-tasks/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/common-tasks/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.common-tasks%29%3A+&body=Document+ID%3A+getting-started.common-tasks%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Common Contribution Tasks

Read the root `AGENTS.md` and the nearest nested `AGENTS.md` for the subsystem you are changing. Use this table to route by track, then confirm exact paths and symbols at the commit you are editing.

| Track | Goal | Inspect first | First validation |
| --- | --- | --- | --- |
| A | Author/update Lua Mod content & logic | `data/lua/types/ccb_platform_v1.d.lua`, `data/mods/Lua_First_Example/` | `mod_sdk.py check`, `--check-mods`, `ccb_headless` |
| A | Update core `.data.lua` static data | `data/json/*.data.lua`, `data/mods/dda/mod.lua` | `--check-mods`, `ccb_headless --verify-only` |
| A | Change Lua Platform v1 bindings/declarations | `src/scripting/lua_platform/`, `data/lua/types/ccb_platform_v1.d.lua` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| B | Fix or extend domain simulation logic | `src/domains/<domain>/`, `src/sim/`, `tests/standalone/` | `ctest` on `tests/standalone/`, `check_arch_boundaries.py`, `check_ui_blocking.py` |
| B | Update legacy frontend UI or rendering | `src/legacy_frontends/`, [UI platform matrix](../platforms/ui.md) | `cmake --build ... --target cataclysm-tiles` |
| B | Diagnose a build failure | `CMakePresets.json`, exact preset, first failing target | Rerun the narrowest `cmake --build` / `ctest` target |
| B | Port an upstream feature | Source commit/PR, CCB 4-layer divergence, domain file limits | Split into `<800L` domain files first, then run targeted tests |
| C | Update underlying/legacy static JSON | `data/json/`, [JSON object types registry](../reference/json-object-types.md) | `tools/json_api/generate_contracts.py --check`, `json-check` |
| C | Tiles, audio, shaders & localization | `data/shaders/`, `lang/`, [Tileset](../resources/tiles.md) | `tools/build_shaders.py`, `extract_translations.py` |
| Docs | Update CCB-Docs pages | `docs-catalog.yml` and declared `source_paths` | `generate_catalog.py --check`, `build_site.py --strict` |

> **Note**: EOC (`effect_on_condition`), Lua v5, and `game.*` have been completely removed from the engine. Do not add new EOC or Lua v5 definitions or tests.

## Before Opening a Pull Request

- Check the final diff for unrelated edits, hand-edited generated files, machine paths, credentials, and any `obj-lua/` references.
- Name a real human account as `Responsible human` and provide a clear Summary.
- Separate **Passed**, **Failed**, and **Not run**, including platform, CMake preset, and exact commands.
- Complete `Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, and `Generated reference impact`.
- Explicitly call out implications for save compatibility, stable IDs, Mods, Lua Platform v1 public APIs, or desktop/Android parity.

Continue to the [experienced contributor quick index](experienced-index.md), [project map](../architecture/project-map.md), and [validation quickstart](../validation/quickstart.md).
