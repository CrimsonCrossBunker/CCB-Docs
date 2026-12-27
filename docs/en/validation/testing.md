---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: validation.testing
title: 3-Tier Testing Pyramid and Verification Strategy
language: en
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/test-matrix.yml
- tests/CMakeLists.txt
- tests/standalone/CMakeLists.txt
- src/session/headless_main.cpp
- tools/agent/check_arch_boundaries.py
- tools/agent/check_ui_blocking.py
- tools/agent/check_sim_link_wall.py
- tools/agent/check_refactor_completion.py
source_symbols:
- sim_link_probe_test
- CATA_TEST_SUITE
source_queries:
- 'kind: test_matrix'
source_fingerprint: eb23fd46ec44a906e322f3fc1fda58a40edc347e566455370124eb20e651b6b3
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 82312a0e0feb77b6b853477f0779e8a49b0c2b7b61016367f5684982ecc5aded
prerequisites:
- validation.quickstart
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
- cpp-format
- cpp-tests
- json-load
- lua-contract
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: testing
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/testing/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/validation/testing/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/testing/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/validation/testing/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_refactor_completion.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.testing%29%3A+&body=Document+ID%3A+validation.testing%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 3-Tier Testing Pyramid: Fast Checks Before Slow Links

CCB splits testing into **three concentric tiers** plus fast static checks. Most everyday changes finish validating in a few seconds instead of triggering a full game relink and slow integration suite.

## 1. How the Three Tiers Work Together

```mermaid
flowchart BT
    T1["Tier 1: tests/standalone (< 3s, 37 standalone tests)"] --> T2
    T2["Tier 2: ccb_headless & Lua checks (0s C++ rebuild for Lua)"] --> T3
    T3["Tier 3: cata_test-tiles integration suite (tag-filtered)"]
```

### Tier 1: Pure Logic Standalone Tests (`tests/standalone/`)

- **What it tests**: Core types, command protocols, non-blocking `ChoiceSpec`, dual-world `WorldRuntime` isolation, save codecs, turn scheduler, and the simulation link wall probe (`sim_link_probe`).
- **Why it is fast**: Links zero SDL3, ImGui, curses, or Lua. All 37 CTest entries usually finish in **`< 3s` and `< 50 MB` RAM**, and can enable ASan/UBSan independently.
- **Full link probe**: Pass `-DCCB_STANDALONE_FULL_SIM_PROBE=ON` to build `sim_full_link_probe` and verify all of `domains/` and `activities/` stay free of frontend dependencies.

### Tier 2: Headless Simulation & Lua Checks (`ccb_headless`)

- **What it tests**: Full world startup, multi-turn stepping, deterministic seed replay, Lua Mods, and platform scripts without opening a window.
- **Common commands**:
  - Deterministic stepping: `./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb_run` (confirm identical turn numbers and positions across runs);
  - Quick boot & Mod check: `./ccb_headless --verify-only` or `./ccb_headless --check-mods <mod>`;
  - Static Mod check: `python3 tools/lua_api/mod_sdk.py check <mod_dir>` (**`0s`** C++ rebuild for `.lua` edits).

### Tier 3: Full-Engine Integration Tests (`cata_test` / `cata_test-tiles`)

- **What it tests**: Cross-domain behavior, full static data loading, save/load, and graphics-adjacent integration.
- **Keep it focused**: Use `-DCATA_TEST_SUITE=lua` (Lua tests only) or `-DCATA_TEST_SUITE=focused -DCATA_TEST_FILES=<file>.cpp`, and always pass a Catch2 tag filter (such as `"[playable_mvp]"`) plus `--rng-seed`.

## 2. Static Architecture and Isolation Checks

When editing headers, layer placement, or prompt code under `src/`, run these second-scale checks before compiling (never scan `obj-lua/`):

| Script | What Bug It Prevents |
| --- | --- |
| `check_arch_boundaries.py --check --strict-target` | Blocks upward includes; enforces `800L` soft / `1000L` hard limits; freezes new files in `src/` root; bans simulation `g->` / `get_map()` / `avatar` |
| `check_ui_blocking.py --check` | Stops simulation code from popping blocking dialogs (multiplayer/replay paths must use `ChoiceSpec`); checks registered prompt hooks |
| `check_sim_link_wall.py` | Ensures static library `ccb_sim` has zero unresolved references to SDL, ImGui, curses, or legacy frontends |
| `check_include_hygiene.py` | Catches redundant or misplaced header includes |
| `check_refactor_completion.py --wp` | Ratchets globals, header growth, function length, link wall, and Lua coverage so debt only decreases |

<details>
<summary>For maintainers: internal ratchet metric codes behind these scripts</summary>

- `check_ui_blocking.py` tracks unregistered simulation blocking calls (`U1=U2=U3=U5=0`) and multiplayer-reachable prompts (`U4_mp_reachable=0`).
- `check_sim_link_wall.py` enforces zero frontend symbol leaks in `ccb_sim` (`B0=0`).
- `check_arch_boundaries.py` enforces the `src/` root file cap (`S1 <= 5`) and retired `avatar` singleton removal (`T1=T2=0`).

</details>

## 3. Copy-Paste Commands by Scenario

### A: Project Metadata and Helper Tests

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

### B: Layer Boundaries, Prompt Checks, and Ratchet

```sh
# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
```

### C: Build and Run Tier 1 Standalone Tests

```sh
# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure
```

### D: Verify Static JSON Registry Files

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

### E: Full Lua Platform API Checks

```sh
# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 4. Writing Good Regression Tests

- **Assert behavior, not layout**: Check world state, return values, mutation logs, or `ChoiceSpec` fields instead of fragile UI whitespace.
- **Stay deterministic**: Always supply `SeededRandomSource` or `--rng-seed`.
- **Keep pure logic low**: If a rule does not need the whole game world, put it in Tier 1.

## 5. Extra Checks When Scope Widens

- Changed `CMakePresets.json` or build scripts: run `cmake --list-presets` and verify each affected platform (see [Platform Matrix](../platforms/matrix.md)).
- Changed `android/`: run `./gradlew test` inside `android/`, and `./gradlew assembleDebug` when SDK/NDK are installed.
- Changed UI or rendering: check resize, focus, and localized text on each affected platform.
- Always list skipped checks separately from executed checks.

See [Debugging and Fault Isolation](debugging.md) when a check fails.
