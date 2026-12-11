---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.experienced-index
title: Experienced Contributor Quick Index
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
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
- src/session/headless_main.cpp
source_symbols:
- --verify-only
- ccb_sim
source_queries:
- check_arch_boundaries.py
- check_ui_blocking.py
source_fingerprint: 32b6b6982b1585acd254ab9c127ae44a72b31314ef1f097aa7af34b800132644
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1b6ceb35dbacd49304bb82c541683f89ca719978b930db9e447d6e63dcfbedb5
prerequisites:
- home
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/experienced-index/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/experienced-index/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/experienced-index/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/experienced-index/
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
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.experienced-index%29%3A+&body=Document+ID%3A+getting-started.experienced-index%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Experienced Contributor Quick Index

This page is for contributors already familiar with Cataclysm-family codebases who need CCB's architectural divergences and direct validation entry points.

## Five Core Divergences from Upstream

1. **EOC is 100% removed**: `effect_on_condition` is gone from the engine (unregistered in `DynamicDataLoader`, zero JSON EOC records). All dynamic behavior and new content use **Lua Platform v1** (`require("ccb")`, `*.data.lua` + `main.lua`).
2. **4-Layer Unidirectional Engine (`L0–L3`)**: Root `src/` is frozen (`main.cpp`, `item.h`, `version.cpp`); gameplay systems live in `src/domains/<domain>/`, `src/sim/`, and `src/activities/`. Global `g->` access, monolithic `class avatar`, and blocking `uilist`/`popup` calls inside simulation code are banned; `ccb_sim` links cleanly with zero UI.
3. **`CMake + Ninja + CMakePresets.json` is the sole build authority**: Unified builds for `cataclysm-tiles` (SDL3 + ImGui), `ccb_headless` (UI-free pure `ccb_sim` runner), and `tests/standalone/`. Legacy `Makefile` and `CURSES`/`ImTui` are frozen/retired.
4. **3-Tier Test Pyramid**: `tests/standalone/` (`< 3s` fast unit tests) -> `ccb_headless` (`--seed` deterministic replay & Lua tests) -> `cata_test` (core integration probes).
5. **JSON is secondary**: Retained only for engine configuration (UI/fonts/colors/keybindings/raw geography) and legacy static data compatibility. Contracts are defined by native loaders and `data/reference/json/ccb_json_object_types.json`, never upstream prose.

## Route by Task

| Task Area | Authoritative Paths | Narrow Validation Gate |
| --- | --- | --- |
| Lua Platform v1 API / bindings | `data/lua/types/ccb_platform_v1.d.lua`, `src/scripting/lua_platform/` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| Domain simulation & component codecs | `src/domains/<domain>/`, `src/sim/`, `src/protocol/` | `ctest --test-dir out/standalone`, `tools/agent/check_arch_boundaries.py --check` |
| Non-blocking choices & UI budget | `src/protocol/`, `src/session/live_dialogue_session.*`, `ai/ui-blocking-budget.json` | `tools/agent/check_ui_blocking.py --check` |
| Static `.data.lua` & bundled Mods | `data/mods/dda/`, `data/mods/Lua_First_Example/` | `cataclysm-tiles --check-mods <mod>`, `ccb_headless --verify-only` |
| Legacy static JSON compatibility | `data/json/`, `src/domains/game/init.cpp`, `tools/json_api/` | `tools/json_api/generate_contracts.py --check`, `make -j2 json-check` |
| Android packaging & JNI | `android/` | `./gradlew test` (state ABI & variant for builds) |
| CI / build presets / shaders | `CMakePresets.json`, `build-scripts/`, `.github/workflows/` | `cmake --list-presets`, `tools/agent/test_shader_cmake_graph.py` |
| Agent metadata & anti-monolith gates | `ai/project-map.yml`, `ai/test-matrix.yml`, `tools/agent/` | `tools/agent/check_project_metadata.py`, `tools/agent/check_refactor_completion.py` |

Machine-readable routing lives in `ai/project-map.yml`; validation routing is in `ai/test-matrix.yml`; generated outputs are listed in `ai/generated-files.yml` (never hand-edit generated files).

## Upstream Porting Rule (Anti-Monolith)

When porting from upstream, document the source commit/PR, original author, license, CCB conflicts, and intentional divergences, and check save compatibility, stable IDs, Lua Platform v1, co-op sessions, and desktop/Android parity. **Never merge multi-thousand-line monolith drops**: split additions into `< 800`-line domain modules under `src/domains/` first and verify `check_arch_boundaries.py` and `check_ui_blocking.py`.

## Before Submission

- Name a real human GitHub account as `Responsible human`.
- Separate executed commands, platform, results, and skipped checks accurately.
- Complete `Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, and `Generated reference impact`.
- Ensure the diff contains no `obj-lua/`, local build caches, credentials, or machine-specific paths.
