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
translation_source_fingerprint: bc91f6527f097e42b530554a0d3521bd63ac63f95926c3a139bcb14246fb5981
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

# Coming from CDDA / CBN? 6 Things That Are Different Here

Already know *Cataclysm*? Skip the beginner guides—these six differences are all you need to orient yourself in CCB.

## 1. EOC and Lua v5 are gone—use Lua Platform v1

JSON `effect_on_condition` and legacy `game.*` globals have been removed. New gameplay content and dynamic behavior go through **`require("ccb")`** (`*.data.lua` for static data, `main.lua` for logic).

## 2. No `g->` or `avatar` singleton; new files live in `src/domains/`

- `src/` root is frozen against new gameplay, UI, or Lua files. Put new code in `src/domains/<domain>/`, `src/sim/`, or `src/activities/`.
- Simulation functions take explicit `WorldRuntime&` and `const ContentDatabase&` instead of reaching for `g->` or `get_map()`.
- `class avatar` has been removed; player control/session state lives in `PlayerSessionState`.
- Simulation code cannot pop up blocking `uilist`/`popup` menus. Multiplayer- and replay-reachable paths return replayable `ChoiceSpec` values.

## 3. `CMake + Ninja + CMakePresets.json` is the main build

Presets build `cataclysm-tiles` (SDL3 + ImGui), `ccb_headless` (no-UI sim), and `tests/standalone/`. Legacy `Makefile` only serves existing CI matrix jobs; `.vcxproj` stays synced via `tools/agent/sync_msvc_vcxproj.py`. SDL2 is removed and `CURSES`/`ImTui` are frozen/retired.

## 4. Three-tier test pyramid

`tests/standalone/` (`< 3s` pure logic) → `ccb_headless` (seeded replay and `.lua` tests) → `cata_test` / `cata_test-tiles` (core cross-domain integration and save/load round-trips).

## 5. Localization uses Crowdin + `CCB-Translations` (21 split files)

Transifex is retired. Translations live on [Crowdin](https://crowdin.com/project/cataclysm-cleanwater-bomb) and sync through `CCB-Translations` as 21 small `.pot` templates across 25 locales; main-repo builds need zero secrets.

## 6. JSON is for config and test fixtures only

UI layouts, fonts, colors, keybindings, region configs, and `TEST_DATA` fixtures still use JSON. New gameplay data and triggers belong in Lua Platform v1.

---

## Direct Lookup by Area

| Area | Source / config paths | First check |
| --- | --- | --- |
| Lua API & C++ bindings | `data/lua/types/ccb_platform_v1.d.lua`, `src/scripting/lua_platform/` | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` |
| Domain logic & codecs | `src/domains/<domain>/`, `src/sim/`, `src/protocol/` | `ctest --test-dir out/standalone`, `check_arch_boundaries.py --check` |
| Non-blocking choices | `src/protocol/`, `src/session/live_dialogue_session.*` | `check_ui_blocking.py --check` |
| Static `.data.lua` & built-in Mods | `data/mods/dda/`, `data/mods/Lua_First_Example/` | `cataclysm-tiles --check-mods <mod>`, `ccb_headless --verify-only` |
| Translation scripts | `lang/{update_pot.sh,validate_pot.py,split_pot.py}` | `python3 lang/validate_pot.py`, `extract_translations.py` |
| Android build | `android/` | `./gradlew test` (note ABI and variant) |
| CI presets & shaders | `CMakePresets.json`, `build-scripts/`, `.github/workflows/` | `cmake --list-presets`, `test_shader_cmake_graph.py` |

## Porting from CDDA / CBN: split first

Do not merge multi-thousand-line upstream files whole. Split them into **`< 800`-line** domain modules inside `src/domains/`, strip `g->` / `avatar` / `uilist` / EOC, keep original attribution and commit ranges, then run `check_arch_boundaries.py` and `check_ui_blocking.py`.

> Before opening a PR: name a real `Responsible human`, list only commands you actually ran (plus skipped scopes), fill the documentation impact fields, and confirm `obj-lua/` is untouched.
