---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: contributing.core-dev-guide
title: Core Development and Contribution Guide
language: en
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- src/AGENTS.md
- tests/AGENTS.md
- CMakeLists.txt
- CMakePresets.json
- src/CMakeLists.txt
- tests/CMakeLists.txt
- tests/standalone/CMakeLists.txt
- tools/agent/check_arch_boundaries.py
- tools/agent/check_sim_link_wall.py
- tools/agent/check_ui_blocking.py
- tools/agent/check_include_hygiene.py
- tools/agent/function_metrics.py
- tools/agent/check_refactor_completion.py
- tools/agent/check_docs_impact.py
- tools/agent/check_fast_gate.py
source_symbols:
- WorldRuntime
- ChoiceSpec
- CommandDispatcher
- ccb_headless
- ccb_sim
source_queries:
- CMAKE_CXX_STANDARD 17
- SOFT_TARGET_LINES
source_fingerprint: cc3583eeada4e9eb175487b29744bf6f3e0cc32ce79592dc87d940b8841c9ed8
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4491dcf2da026af716de00bf9a70d295ec2254f1a424f5dd9ccb4b62a35a4d11
prerequisites:
- architecture.overview
depends_on:
- contributing.ai-assisted-development
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- cpp-format
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: governance
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/core-dev-guide/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/core-dev-guide/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/contributing/core-dev-guide/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/contributing/core-dev-guide/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: src/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/AGENTS.md
- path: tests/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/AGENTS.md
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
- path: tools/agent/check_include_hygiene.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_include_hygiene.py
- path: tools/agent/function_metrics.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/function_metrics.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_refactor_completion.py
- path: tools/agent/check_docs_impact.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_docs_impact.py
- path: tools/agent/check_fast_gate.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_fast_gate.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.core-dev-guide%29%3A+&body=Document+ID%3A+contributing.core-dev-guide%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Core Development and Contribution Guide

This guide covers the complete engineering workflow for **Cataclysm: Cleanwater Bomb (CCB)** core engine contributors: `CMake + Ninja + CMakePresets.json` builds, the 4-layer architecture wall (`L0–L3`), anti-monolith and Pre-Split rules, the 3-tier test pyramid, fast pre-commit gates, `Docs Impact`, and upstream porting policy.

> For gameplay content and scripts, use **Lua Platform v1** (`require("ccb")`): see [Modding Tutorials](../mods/index.md) and the [Mod API Dictionary](../api/lua/v1/overview.md).

---

## 1. Environment & Build Toolchains

CCB targets **C++17** (`CMAKE_CXX_STANDARD 17`), **SDL3 + SDL3_mixer**, and vendored **Lua 5.4 / `sol2`** (`src/lua/` and `src/sol/`). `SDL2` has been removed, and terminal `CURSES`/`ImTui` frontends are frozen and retired.

- **Primary build authority**: `CMake + Ninja + CMakePresets.json` governs local, headless, and Android builds.
  - Linux: `dev-fast` (graphical client), `dev-headless` (pure sim + `tests/standalone`), `dev-tests` (`cata_test-tiles`), `linux-tiles-sounds-x64` (CI parity).
  - macOS / Windows: `macos-dev-fast`, `windows-dev-fast`, `windows-tiles-sounds-x64` (MSYS2), `windows-tiles-sounds-x64-msvc` / `windows-tiles-sounds-x64-clang-cl` (MSVC + `vcpkg`).
- **Secondary CI build files**: Legacy `Makefile` remains active for existing Linux/macOS/MSYS2 CI jobs (`matrix.yml`); keep `.vcxproj` synced via `python3 tools/agent/sync_msvc_vcxproj.py` for Windows MSVC CI (`msvc-full-features.yml`).
- **Android**: Run `./gradlew test` inside `android/` (see [Android guide](../platforms/android.md)).

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

See [Building CCB](../build/overview.md) and [Validation Quickstart](../validation/quickstart.md) for full details.

---

## 2. 4-Layer Architecture Wall (`L0–L3`)

Dependencies flow strictly downward (`L3 -> L2 -> L1 -> L0`; see [Architecture Overview](../architecture/overview.md) and [Design Principles](../architecture/design-principles.md)):

| Layer | Paths | Core Responsibilities | Hard Bans |
| --- | --- | --- | --- |
| `L0` | `src/core/`, `src/protocol/` | Strong handles, `ChoiceSpec`, `ChoiceAnswer`, `DomainCommand`, `component_schema` | Zero gameplay globals, UI, or threads |
| `L1` | `src/sim/`, `src/domains/*/`, `src/activities/` | `WorldRuntime&`, `ContentDatabase&`, `CommandDispatcher`, `ChoiceSession`, `IScriptHookRegistry`, `component_codec` | Zero `g->`, `get_map()`, `get_avatar()`, blocking UI (`U1=U2=U3=U5=0`), `std::thread`, or UI headers |
| `L2` | `src/scripting/`, `src/session/` | Lua Platform v1 `sol2` bindings, `WorldSession`, replay, MP/Zeus/`dev_bridge` | `domains/` must never `#include "scripting/..."` |
| `L3` | `src/legacy_frontends/` | Quarantined SDL3/ImGui/audio shells (`CURSES`/`ImTui` frozen/retired) | No new domain business logic in `legacy_frontends/` |

### Non-Blocking Replayable Choices

- All MP and replay-reachable simulation paths (`U4_mp_reachable = 0`) **must** use replayable `ChoiceSpec` / `ChoiceAnswer` via `CommandDispatcher` (`CommandResult::need_choice`).
- Legacy singleplayer complex menus (`ccb::sim::prompts::*`) are a strictly monotonically decreasing transition bridge ratcheted in `ai/refactor/ratchet.json`; never add new call sites.

### File, Function & Anti-Monolith Rules

1. **Frozen `src/` root (`S1 <= 5`)**: Never add gameplay, UI, or Lua files directly under `src/`.
2. **Size caps**: Modular `.cpp <= 800` lines (target `300–600`), `.h <= 600` lines; single functions `<= 120` lines, nesting depth `<= 4`.
3. **Pre-Split Iron Law**: Before adding branches to any `.cpp > 650` lines or any function `> 90` lines, split a cohesive sub-responsibility into a helper or new `<domain>_*.cpp` unit **first**.
4. **Composition over header bloat**: Do not fatten `character.h`, `item.h`, `map.h`, `vehicle.h`, or `npc.h`. `class avatar` is retired (`T1=T2=0`); player session state lives in `PlayerSessionState`.
5. **Formatting**: Format **C++17** code with **AStyle 3.1**:

```sh
# validation: cpp-format
make astyle-check
```

---

## 3. 3-Tier Fast Test Pyramid (`ai/test-matrix.yml`)

Verify at the fastest tier that proves the contract (see [Testing Strategy](../validation/testing.md) and [Save Subsystem](../cpp/save.md)):

1. **Tier 1 — `tests/standalone/` (`< 3s`, zero data load)**: Pure `L0`/`L1` logic, `ChoiceSpec`, `component_codec`, `sim_link_probe`.
2. **Tier 2 — `ccb_headless` & `.lua` tests (`0s` C++ rebuild for `.lua`)**: `--seed` / `--turns` / `--verify-only`, `tests/headless_cli_test.py`, `CATA_TEST_SUITE=lua`.
3. **Tier 3 — `cata_test` / `cata_test-tiles`**: Restricted to core cross-domain integration probes and save round-trips (`<= 600` lines per test file; no brittle ASCII whitespace assertions).

---

## 4. Fast Pre-Commit Gates

Run the standard gates under `tools/agent/` before committing:

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

Additional targeted gates:

- `python3 tools/agent/check_fast_gate.py` — `<3s` changed-file modular rule check.
- `python3 tools/agent/check_sim_link_wall.py --link-probe` — confirms zero frontend symbol leakage from `ccb_sim` (`B0 = 0`).
- `python3 tools/agent/check_docs_impact.py --changed-file <path>` — enforces `ai/docs-impact.yml` path-scoped rules.
- `python3 tools/agent/sync_msvc_vcxproj.py --check` — confirms MSVC `.vcxproj` parity with CMake sources.

> **Forbidden paths**: Never scan, read, index, modify, stage, or commit `obj-lua/` or `tests/obj-lua/`.

---

## 5. `Docs Impact` & Upstream Porting Rules

### `Docs Impact` (`ai/docs-impact.yml`)

Fill all four PR template fields:

- `Documentation impact`
- `Related CCB-Docs PR`
- `Affected documentation IDs`
- `Generated reference impact`

Required mappings reject `None`, `N/A`, or `TBD`. Prose belongs in `CCB-Docs` (see [Documentation Policy](documentation-policy.md))—do **not** add new prose under main-repo `doc/` (only `doc/cataclysm-tiles.6` and `doc/CHANGELOG_GUIDELINES.md` remain active).

### Upstream Ports (`CDDA` / `CBN`)

- **Never merge multi-thousand-line monoliths whole**: split additions into `< 800L` domain files first.
- **Strip incompatible patterns**: remove `g->`, `get_map()`, `avatar`, modal `uilist`/`popup`, and EOC hooks in favor of `WorldRuntime&`, `ChoiceSpec`, and `Lua Platform v1`.
- **Preserve provenance**: keep original authorship (`git` author or `Co-authored-by`) and record source repository, exact commit range, license, and intentional CCB divergences.

### Pre-Submission Checklist

1. Branch atomically from `master`; never hand-edit generated files (see `ai/generated-files.yml`).
2. Name a real human `Responsible human` (see [Responsible human](responsible-human.md)).
3. If adding translatable strings, follow [Localization & Crowdin Guide](localization.md).
4. Report only commands actually run, exit statuses, and skipped scopes.
