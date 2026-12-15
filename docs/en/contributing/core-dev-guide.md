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
source_symbols:
- WorldRuntime
- ChoiceSpec
- CommandDispatcher
- ccb_headless
- ccb_sim
source_queries:
- CMAKE_CXX_STANDARD 17
- SOFT_TARGET_LINES
source_fingerprint: 9c9e60678643d9e21477dee863bd8154e409a51e2b09d119893eb11aa8080d7c
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c655c3bb4dd346e09fd128b488c04ac74a33a3af3dd72609cb1378791fe527b5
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: src/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/AGENTS.md
- path: tests/AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/AGENTS.md
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakeLists.txt
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
- path: tools/agent/check_include_hygiene.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_include_hygiene.py
- path: tools/agent/function_metrics.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/function_metrics.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_refactor_completion.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28contributing.core-dev-guide%29%3A+&body=Document+ID%3A+contributing.core-dev-guide%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Core Development and Contribution Guide

This guide covers the end-to-end engineering workflow for **Cataclysm: Cleanwater Bomb (CCB)** core engine contributors: the authoritative `CMake + Ninja + CMakePresets.json` build pipeline, four-layer architecture wall, anti-monolith rules, three-tier test pyramid, `tools/agent/` gates, and pull-request submission.

> For gameplay content or script extensions, start with **Lua Platform v1** (`require("ccb")`): see [Lua Platform v1 overview](../api/lua/v1/overview.md) and [AI-assisted development](ai-assisted-development.md).

---

## 1. Environment Setup

The modern CCB engine targets **C++17** (`CMAKE_CXX_STANDARD 17`), **SDL3 + SDL3_mixer**, and vendored **Lua 5.4 / `sol2`** (`src/lua/` and `src/sol/`). Legacy `SDL2` has been removed, and `CURSES`/`ImTui` are frozen and retired.

- **Linux (Ubuntu / Debian / Arch)**: Install `cmake` (>= 3.20), `ninja-build`, a C++17 GCC or Clang toolchain, Python 3, `gettext`, `zlib`, `astyle` (CI pins **Artistic Style Version 3.1**), and SDL3 development packages (`SDL3`, `SDL3_image`, `SDL3_ttf`, `SDL3_mixer`—or use the `linux-tiles-sounds-x64-vcpkg` preset with `vcpkg`).
- **Windows (MSYS2 MinGW64 / MSVC + Visual Studio 2022)**: Select `windows-tiles-sounds-x64` (Ninja Multi-Config), `windows-tiles-sounds-x64-msvc`, or `windows-tiles-sounds-x64-clang-cl` from `CMakePresets.json` alongside the `msvc-full-features/` `vcpkg` manifest.
- **Android (Gradle & NDK)**: Run `./gradlew test` and `./gradlew assembleDebug` inside `android/` (see [Android build guide](../platforms/android.md)).

---

## 2. Sole Build Authority: `CMake + Ninja + CMakePresets.json`

`CMakePresets.json` and `CMakeLists.txt` are the sole authoritative build configuration; legacy `Makefile` and `.vcxproj` paths are deprecated and must not introduce diverging flags. See [Building CCB](../build/overview.md) and [Build validation](../validation/quickstart.md).

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset linux-tiles-sounds-x64
```

Build the primary engine targets:

```sh
# 1. Graphical SDL3 client and zero-UI pure simulation headless runner
cmake --build --preset linux-tiles-sounds-x64 --target cataclysm-tiles ccb_headless --parallel

# 2. Pure L0/L1 simulation static library + headless runner (TILES=OFF, CURSES=OFF, HEADLESS=OFF)
cmake -B out/build/pure-sim -G Ninja -DTILES=OFF -DCURSES=OFF -DHEADLESS=OFF -DTESTS=OFF
cmake --build out/build/pure-sim --target ccb_sim ccb_headless --parallel
```

---

## 3. Four-Layer Architecture Wall and Anti-Monolith Rules

`src/` enforces a strict unidirectional dependency hierarchy (`L3 -> L2 -> L1 -> L0`; see [Architecture overview](../architecture/overview.md) and [Design principles](../architecture/design-principles.md)):

| Layer | Directories | Core Responsibilities | Prohibited Dependencies |
| --- | --- | --- | --- |
| `L0` | `src/core/`, `src/protocol/` | Strong handles (`entity_ref`, `actor_handle`), `ChoiceSpec`, `ChoiceAnswer`, `DomainCommand`, `component_schema` | Zero gameplay globals, UI, or threads |
| `L1` | `src/sim/`, `src/domains/*/`, `src/activities/` | `WorldRuntime&`, `ContentDatabase&`, `CommandDispatcher`, `ChoiceSession`, `IScriptHookRegistry`, `component_codec` | Zero `g->`, `get_map()`, `get_avatar()`, zero blocking UI (`U1=U2=U3=U5=0`), zero `std::thread` |
| `L2` | `src/scripting/`, `src/session/` | Lua Platform v1 `sol2` bindings, `WorldSession`, input replay, MP/Zeus/`dev_bridge` | `domains/` must never `#include "scripting/..."` |
| `L3` | `src/legacy_frontends/` | Quarantined legacy SDL3/ImGui/audio shells (`CURSES`/`ImTui` retired) | No new domain business logic in `legacy_frontends/` |

### Hard Anti-Monolith Engineering Rules

1. **Frozen `src/` root (`S1 <= 5`)**: Keep only tracked root entry/shared files (`main.cpp`, `version.cpp`, `item.h`, `prefix.h.in`, `resource.rc`, `lang_stats.inc`, `version.cmake`; `version.h` and `prefix.h` are build-generated). Never add gameplay, UI, or Lua files directly under `src/`.
2. **File and function caps**: Modular `.cpp <= 800` lines (target `300–600`), `.h <= 600` lines; single functions `<= 120` lines with nesting depth `<= 4` via early returns and helper extraction.
3. **Pre-Split Iron Law**: Before adding branches to any `.cpp > 650` lines or any function `> 90` lines, you **must** split a cohesive sub-responsibility into a helper or new `<domain>_*.cpp` file first.
4. **Composition over header bloat**: Do not fatten `character.h`, `item.h`, `map.h`, `vehicle.h`, or `npc.h` (`H1` and `T3_item_methods`).
   - `class avatar` is retired (`T1=T2=0`): keep `Character` isomorphic, place player/session state in `PlayerSessionState` (`src/domains/character/player_session_state.h`), and route ownership through `player_control_registry`.
   - Use versioned declarative `component_schema` / `component_codec` (`src/sim/world/component_codec.h`) uniformly across savegames, MP replication, Zeus, and blueprints.
   - Keep zero mutable `static` or `thread_local` globals across `L0–L2`; all simulation state belongs to `WorldRuntime`.
5. **Non-blocking choices and formatting**: `L0`/`L1` emit `ChoiceSpec` via `ChoiceSession`, and `CommandDispatcher` yields `CommandResult::need_choice` until a `ChoiceAnswer` arrives. Format **C++17** edits with **AStyle 3.1**:

```sh
# validation: cpp-format
make astyle-check
```

---

## 4. 3-Tier Fast Testing Pyramid and Debugging

Always verify changes at the fastest tier that proves the contract (see [Testing strategy](../validation/testing.md) and [Debugging](../validation/debugging.md)):

1. **Tier 1 — `tests/standalone/` (`< 3s`, zero game-data load)**:
   Pure `L0`/`L1` protocol, codec, `CommandDispatcher`, `ChoiceSession`, and `sim_link_probe` targets. Place all new pure simulation and boundary tests here first:
   ```sh
   cmake -S tests/standalone -B out/standalone
   cmake --build out/standalone --parallel
   ctest --test-dir out/standalone --output-on-failure
   ```
2. **Tier 2 — `ccb_headless` & `.lua` tests (`0s` C++ rebuild for Lua edits)**:
   Exercise deterministic seed simulation via `ccb_headless`, CLI replay suites (`tests/headless_cli_test.py`), and Lua Platform v1 tests (`-DCATA_TEST_SUITE=lua`; see [Save compatibility](../compatibility/save.md)):
   ```sh
   ./out/build/pure-sim/src/ccb_headless --seed 20261207 --turns 10 --verify-only
   python3 tests/headless_cli_test.py --binary <headless_bin> --basepath .
   ```
3. **Tier 3 — `cata_test` / `cata_test-tiles` (Catch2 integration probes)**:
   Restricted to core cross-domain integration and save/load round-trips. Iterate with `-DCATA_TEST_SUITE=focused -DCATA_TEST_FILES=<file>.cpp`, append focused `TEST_CASE`s to existing domain `*_test.cpp` files (`<= 600` lines per file), pin `--rng-seed`, and never write brittle ASCII whitespace or text-layout assertions.

---

## 5. Decision Tree and Upstream Port Rules

- **New gameplay content or scripting**: Use **Lua Platform v1** (`require("ccb")`, `*.data.lua` + `main.lua`). Never use retired `effect_on_condition` (EOC) or `game.*`.
- **New or modified C++ mechanics**: Route via `ai/project-map.yml` and [Project map](../architecture/project-map.md), obeying the 4-layer wall, Pre-Split Iron Law, and composition rules.
- **Porting upstream features (CDDA / CBN)**: See [Upstream sync](../maintenance/upstream-sync.md). **Multi-thousand-line monolith merges are forbidden**: split into `< 800L` domain files first, strip `g->`/`avatar`/modal `uilist`/EOC assumptions into `WorldRuntime&`, `ChoiceSpec`, and Lua Platform v1, and preserve upstream attribution and commit ranges.

---

## 6. `tools/agent/` Pre-Commit Gates and PR Submission

Run the matching static and boundary gates before opening or updating a pull request (see [AI-assisted development](ai-assisted-development.md)):

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_include_hygiene.py --manifest-only
python3 tools/agent/check_sim_link_wall.py --link-probe
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

### Pull Request Checklist

1. Branch from `master` with atomic commits; never scan, read, or commit `obj-lua/` or `tests/obj-lua/`.
2. Name a real **Responsible human** (`@github-handle`; see [Responsible human](responsible-human.md)).
3. Complete `Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, and `Generated reference impact` per `ai/docs-impact.yml` (`tools/agent/check_docs_impact.py`). Prose updates follow the [one-way sync model](documentation-policy.md) in `CCB-Docs` rather than adding new Markdown under `doc/`.
4. Report only commands, toolchains, and scopes actually executed.
