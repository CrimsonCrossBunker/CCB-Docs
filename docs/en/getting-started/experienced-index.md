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
source_fingerprint: f26b1a212c3c64ed23512dac2bdf89b98613154f34dfd177af7bc7dcb6534688
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3c0c05ee43c16d1c8611a84a46db1db4bef445cab2b9dde0e4c23ba94e6036d2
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
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.experienced-index%29%3A+&body=Document+ID%3A+getting-started.experienced-index%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Experienced Contributor Quick Index

This page is for contributors already familiar with *Cataclysm*-family codebases who need CCB's exact architectural, scripting, build, test, and localization divergences.

## Six Core Divergences from Upstream

1. **EOC and Lua v5 are completely removed**: `effect_on_condition` and legacy `game.*` globals are gone. All dynamic behavior and new content use **Lua Platform v1** (`require("ccb")`, `*.data.lua` + `main.lua`).
2. **4-Layer Unidirectional Engine (`L0–L3`)**: Root `src/` is frozen; gameplay systems live in `src/domains/<domain>/`, `src/sim/`, and `src/activities/`. Global `g->` access, monolithic `class avatar`, and blocking `uilist`/`popup` calls inside simulation code are banned.
3. **`CMake + Ninja + CMakePresets.json` is the primary build authority**: Unified builds for `cataclysm-tiles` (SDL3 + ImGui), `ccb_headless` (pure UI-free sim), and `tests/standalone/`. Legacy `Makefile` stays only for existing `matrix.yml` CI jobs; `.vcxproj` stays synced via `tools/agent/sync_msvc_vcxproj.py`; `SDL2` is removed and `CURSES`/`ImTui` are frozen/retired.
4. **3-Tier Test Pyramid**: `tests/standalone/` (`< 3s` fast unit tests) → `ccb_headless` (`--seed` deterministic replay & Lua tests) → `cata_test` / `cata_test-tiles` (core cross-domain integration probes only).
5. **Crowdin + `CCB-Translations` 21-file split pipeline**: Legacy Transifex is retired. Translations sync automatically between [Crowdin](https://crowdin.com/project/cataclysm-cleanwater-bomb) and `CrimsonCrossBunker/CCB-Translations`; main-repo builds need zero secrets.
6. **JSON is limited to engine config & fixtures**: Only UI/font/color/keybinding/geography configs and `TEST_DATA` fixtures remain JSON-authored; new gameplay data uses Lua Platform v1.

## Route by Task

| Task Area | Authoritative Paths | Narrow Validation Gate |
| --- | --- | --- |
| Lua Platform v1 API / bindings | `data/lua/types/ccb_platform_v1.d.lua`, `src/scripting/lua_platform/` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| Domain simulation & component codecs | `src/domains/<domain>/`, `src/sim/`, `src/protocol/` | `ctest --test-dir out/standalone`, `tools/agent/check_arch_boundaries.py --check` |
| Non-blocking choices & UI budget | `src/protocol/`, `src/session/live_dialogue_session.*`, `ai/ui-blocking-budget.json` | `tools/agent/check_ui_blocking.py --check` |
| Static `.data.lua` & bundled Mods | `data/mods/dda/`, `data/mods/Lua_First_Example/` | `cataclysm-tiles --check-mods <mod>`, `ccb_headless --verify-only` |
| Localization extraction & splitting | `lang/update_pot.sh`, `lang/validate_pot.py`, `lang/split_pot.py` | `python3 lang/validate_pot.py`, `tools/lua_api/extract_translations.py` |
| Android packaging & JNI | `android/` | `./gradlew test` (state ABI & variant for builds) |
| CI / build presets / shaders | `CMakePresets.json`, `build-scripts/`, `.github/workflows/` | `cmake --list-presets`, `tools/agent/test_shader_cmake_graph.py` |
| Agent metadata & anti-monolith gates | `ai/project-map.yml`, `ai/test-matrix.yml`, `tools/agent/` | `tools/agent/check_project_metadata.py`, `tools/agent/check_refactor_completion.py --wp` |

Machine-readable routing lives in `ai/project-map.yml`; validation routing is in `ai/test-matrix.yml`; generated outputs are listed in `ai/generated-files.yml` (never hand-edit generated files).

## Upstream Porting Rule (Anti-Monolith)

When porting from upstream (CDDA/CBN), document source commit/PR, original authors, license, CCB conflicts, and intentional divergences, and check save compatibility, stable IDs, Lua Platform v1, multiplayer sessions, and desktop/Android parity. **Never merge multi-thousand-line monolith drops**: split additions into `< 800`-line `src/domains/` modules first, strip `g->`/`avatar`/`uilist`/EOC, and verify `check_arch_boundaries.py` and `check_ui_blocking.py`.

## Before Submission

- Name a real human GitHub account as `Responsible human`.
- Separate executed commands, platform, results, and skipped checks accurately.
- Complete `Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, and `Generated reference impact`.
- Ensure the diff contains no `obj-lua/`, local build caches, credentials, or machine-specific paths.
