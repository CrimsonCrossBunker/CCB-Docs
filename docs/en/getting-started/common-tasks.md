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
source_fingerprint: f34e5dec0121562c74e45d5b390c89b3fbfd17d4a4f54c1d15a37faa9794d458
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5659901117749860f171409f653635e1e2229e3a1caebb77f9d5190f5546485d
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.common-tasks%29%3A+&body=Document+ID%3A+getting-started.common-tasks%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Common Development & Mod Tasks

Read the root `AGENTS.md` and the nearest nested `AGENTS.md` for the subsystem you are touching. Route by track below and verify exact paths and symbols at your checkout commit.

| Track | Goal | Inspect first | First validation |
| --- | --- | --- | --- |
| A | Author or update Lua Mod content & logic | `data/lua/types/ccb_platform_v1.d.lua`, [Modding Tutorials](../mods/index.md) | `mod_sdk.py check`, `--check-mods`, `ccb_headless --verify-only` |
| A | Update core `.data.lua` static data | `data/json/*.data.lua`, `data/mods/dda/mod.lua` | `--check-mods`, `ccb_headless --verify-only` |
| A | Change Lua Platform v1 C++ bindings/declarations | `src/scripting/lua_platform/`, `data/lua/types/ccb_platform_v1.d.lua` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| B | Fix or extend domain simulation logic | `src/domains/<domain>/`, `src/sim/`, `tests/standalone/` | `ctest --test-dir out/standalone`, `check_arch_boundaries.py --check` |
| B | Update SDL3/ImGui legacy frontend shell | `src/legacy_frontends/`, [UI platform matrix](../platforms/ui.md) | `cmake --build --preset dev-fast --target cataclysm-tiles` |
| B | Diagnose a build failure | `CMakePresets.json`, exact preset, first failing target | Rerun the narrowest `cmake --build` / `ctest` target |
| B | Port an upstream feature (CDDA/CBN) | Source commit/PR, 4-layer divergence, `<800L` file limits | Split into domain modules first, then run `check_arch_boundaries.py` & targeted tests |
| C | Tiles, fonts, sound & SDL3 shaders | `data/shaders/`, `data/font/`, [Tilesets](../resources/tiles.md) | `tools/build_shaders.py`, runtime check on `cataclysm-tiles` |
| C | String extraction & localization | [Localization & Crowdin Guide](../contributing/localization.md), `lang/update_pot.sh` | `tools/lua_api/extract_translations.py`, `lang/validate_pot.py` |
| Docs | Update CCB-Docs pages | `docs-catalog.yml` and declared `source_paths` | `generate_catalog.py --check`, `build_site.py --strict` |

> **Important**: EOC (`effect_on_condition`), Lua v5/`game.*`, `SDL2`, and Transifex are retired or removed. Do not add definitions, configs, or tests following legacy guides.

## Before Opening a Pull Request

- Check the final diff for unrelated edits, hand-edited generated files, machine paths, credentials, and any `obj-lua/` or `tests/obj-lua/` references.
- Name a real human GitHub account as `Responsible human` and provide a valid `Summary`.
- Separate **Passed**, **Failed**, and **Not run**, including platform, CMake preset, and exact commands.
- Complete `Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, and `Generated reference impact`.
- When adding translatable C++/Lua strings, follow [PR translations & CI rules](../contributing/localization.md) (do not hand-edit generated `lang/po/*.po`).
- Explicitly note save compatibility, stable IDs, Mods, Lua Platform v1 public APIs, or desktop/Android differences.

Continue to the [experienced contributor quick index](experienced-index.md), [project map](../architecture/project-map.md), and [validation quickstart](../validation/quickstart.md).
