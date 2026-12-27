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
translation_source_fingerprint: 7f57ccbd011e9e00cbbe9404b0b82ae139f29d69c629cc5a553f2844f5d98fd0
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

# Core Engine Development Guide

Ready to edit C++ inside **Cataclysm: Cleanwater Bomb (CCB)**? This guide covers four essentials in plain English: **how to build, where code belongs, why the size and popup guardrails exist, and what to run before committing**.

> Adding items, monsters, spells, or stories? Use **Lua Platform v1** (`require("ccb")`) instead of C++—start at [Modding Tutorials](../mods/index.md).

---

## 1. Build Setup in One Minute

CCB uses **C++17**, **SDL3 + SDL3_mixer**, and bundled **Lua 5.4 / `sol2`**. SDL2 is gone and terminal-only `CURSES` / `ImTui` are frozen/retired.

- **Primary build**: `CMake + Ninja + CMakePresets.json`.
  - Linux: `dev-fast` (GUI), `dev-headless` (no-UI sim + standalone tests), `dev-tests` (integration tests), `linux-tiles-sounds-x64` (CI parity).
  - macOS / Windows: `macos-dev-fast`, `windows-dev-fast`, `windows-tiles-sounds-x64`, `windows-tiles-sounds-x64-msvc` / `clang-cl`.
- **Legacy CI files**: `Makefile` stays for existing CI matrix jobs (`matrix.yml`). Run `python3 tools/agent/sync_msvc_vcxproj.py` whenever CMake source lists change.
- **Android**: run `./gradlew test` inside `android/` (see [Android Guide](../platforms/android.md)).

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

---

## 2. Four Architecture Layers (and Why They Exist)

Dependencies flow **strictly downward** (`L3 → L2 → L1 → L0`). Lower layers stay clean so headless servers and fast unit tests compile and run without linking graphics libraries.

| Layer | Paths | What belongs here | What breaks if violated |
| --- | --- | --- | --- |
| `L0` | `src/core/`, `src/protocol/` | Strong handles, `ChoiceSpec`, `DomainCommand`, schemas | Pulling in globals or UI breaks standalone tests |
| `L1` | `src/sim/`, `src/domains/*/`, `src/activities/` | Deterministic rules (`WorldRuntime&`, `ContentDatabase&`, hook interfaces) | `g->`, `get_map()`, `get_avatar()`, blocking `uilist`/`popup`, or `std::thread` fail headless builds and gates |
| `L2` | `src/scripting/`, `src/session/` | Lua bindings, `WorldSession`, replay, co-op bridge | Domains must not `#include "scripting/..."` or rules get tied to Lua |
| `L3` | `src/legacy_frontends/` | Quarantined SDL3/ImGui/audio shells | Putting gameplay here locks it inside legacy UI |

### Why simulation cannot open modal popups

Multiplayer- and replay-reachable paths **must** return replayable `ChoiceSpec` / `ChoiceAnswer` through `CommandDispatcher` (`need_choice`). Calling blocking `uilist`/`popup` stalls headless runs and breaks replays. The legacy singleplayer bridge (`ccb::sim::prompts::*`) is ratchet-locked and may only shrink.

---

## 3. Keep Files Small: Split Before Extending

| Rule | Why | What to do instead |
| --- | --- | --- |
| **No new files in `src/` root** | Prevents returning to a cluttered root folder | Place new code in `src/domains/<domain>/`, `src/sim/`, or `src/activities/` |
| **`.cpp <= 800L`, `.h <= 600L`, function `<= 120L`, nesting `<= 4`** | Giant files are hard to review and constantly conflict | Split cohesive helpers out **before** extending a `.cpp > 650L` or function `> 90L` |
| **Favor composition over header bloat** | Editing `character.h`, `item.h`, or `map.h` rebuilds everything | Add focused helpers; `class avatar` is gone—use `PlayerSessionState` |

Format C++17 code with **AStyle 3.1**:

```sh
# validation: cpp-format
make astyle-check
```

---

## 4. Three-Tier Test Pyramid

Start fast and widen only when needed:

1. **Tier 1 — `tests/standalone/`** (`< 3s`, no game data): pure protocol types, codecs, and sim link boundary.
2. **Tier 2 — `ccb_headless` & `.lua` tests** (`0s` C++ rebuild for Lua): seeded runs, replay (`tests/headless_cli_test.py`), and `CATA_TEST_SUITE=lua`.
3. **Tier 3 — `cata_test` / `cata_test-tiles`**: core cross-domain integration and save round-trips (`<= 600L` per file; avoid brittle whitespace assertions).

---

## 5. Fast Pre-Commit Gates

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

Targeted extras when relevant:

- `python3 tools/agent/check_fast_gate.py` — `< 3s` check scoped to your edited files.
- `python3 tools/agent/check_sim_link_wall.py --link-probe` — confirms `ccb_sim` leaks zero UI symbols.
- `python3 tools/agent/check_docs_impact.py --changed-file <path>` — checks `ai/docs-impact.yml` requirements.
- `python3 tools/agent/sync_msvc_vcxproj.py --check` — checks Windows MSVC project sync.

> **Forbidden paths**: never scan, read, edit, or commit `obj-lua/` or `tests/obj-lua/`.

<details>
<summary>CI log decoder: what the gate metric codes mean</summary>

- `U1=U2=U3=U5=0`: zero blocking popups in sim, domain, and activity code.
- `U4_mp_reachable = 0`: zero blocking UI on multiplayer/replay-reachable paths.
- `S1 <= 5`: `src/` root stays frozen against new files.
- `T1=T2=0`: zero remaining `class avatar` singleton references.
- `B0 = 0`: zero unresolved frontend/UI symbols leaking into `ccb_sim`.
- `SOFT_TARGET_LINES`: recommended pre-split threshold for files/functions.

</details>

---

## 6. Documentation Impact & Upstream Ports (CDDA / CBN)

- **Docs Impact fields**: fill `Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, and `Generated reference impact`. Required paths in `ai/docs-impact.yml` cannot use `None`/`N/A`/`TBD`. Put new prose in `CCB-Docs`, never in `doc/` (only `doc/cataclysm-tiles.6` and `doc/CHANGELOG_GUIDELINES.md` remain active).
- **Upstream ports**: never merge multi-thousand-line monoliths whole. Split into `< 800L` domain modules first, strip `g->`, `get_map()`, `avatar`, blocking popups, and EOC hooks, preserve attribution, and record source commit range, license, and intentional divergences.
- **Final check**: no hand-edited generated files (`ai/generated-files.yml`), real `Responsible human`, follow [Localization rules](localization.md) for new strings, and report only commands actually run with exit codes.
