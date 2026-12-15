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
source_fingerprint: 30bed79b9bb9ec047a4bbc65de72cc09da96366261198d1ce715fe191cd00edc
authority: build-config
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7d6e5a8e85f8b6eedc9742f498cb3ba56279b9f97b238a117de78332cbdc1651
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: tests/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/CMakeLists.txt
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_ui_blocking.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_refactor_completion.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_refactor_completion.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.testing%29%3A+&body=Document+ID%3A+validation.testing%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 3-Tier Testing Pyramid and Verification Strategy

CCB relies on a **3-tier fast testing pyramid paired with static architecture gates**. The goal is to catch most regressions in seconds inside isolated, low-memory targets while reserving heavy full-game Catch2 runs for genuine cross-domain integration probes.

---

## 1. The 3-Tier Testing Pyramid

```mermaid
flowchart BT
    T1["Tier 1: tests/standalone/ (< 3s, < 50 MB RAM, 31 pure L0/L1 CTest targets + sim_link_probe)"] --> T2
    T2["Tier 2: ccb_headless deterministic seed replay & Lua Platform v1 contract/SDK checks (0s C++ recompile for Lua)"] --> T3
    T3["Tier 3: cata_test / cata_test-tiles full integration regressions (CATA_TEST_SUITE=lua|focused|all)"]
```

### Tier 1: Pure L0/L1 Standalone Unit Tests (`tests/standalone/`)

- **Scope**: Tests `src/core/`, `src/protocol/`, and `src/sim/` primitives—non-blocking `ChoiceSpec`/`CommandDispatcher`, dual-`WorldRuntime` isolation, declarative `component_codec`, `TurnScheduler`, and the `sim_link_probe_test` link wall.
- **Benefits**: Compiles minimal sources with zero SDL3, ImGui, curses, or Lua linkage. Runs in **`< 3s` under `< 50 MB` RAM** and cleanly supports `-fsanitize=address,undefined`.
- **Full SIM probe**: Pass `-DCCB_STANDALONE_FULL_SIM_PROBE=ON` to build `sim_full_link_probe` verifying all `domains/` + `activities/` link without `legacy_frontends/`.

### Tier 2: `ccb_headless` Deterministic Replay & Lua Platform v1 Contracts

- **Scope**: Verifies real world loading, multi-turn stepping, seed parity, and Mod script runtime behavior without any graphics or terminal UI dependencies.
- **Key entry points**:
  - Deterministic seed replay: `./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb_run` (compare `calendar_turn` and `pos` across runs for bit-identical determinism);
  - Mod discovery & load probe: `./ccb_headless --verify-only` or `cataclysm-tiles --check-mods`;
  - Lua contract & Mod SDK: `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` and `python3 tools/lua_api/mod_sdk.py check <mod_dir>` (**`0s` C++ recompile** for `.lua` edits).

### Tier 3: Catch2 Core Integration Tests (`cata_test` / `cata_test-tiles`)

- **Scope**: Cross-domain integration tests requiring full data loading, save roundtrips, or full UI/game wiring.
- **Keep runs narrow**: Use `-DCATA_TEST_SUITE=lua` (compiles only `tests/lua_platform*.cpp`) or `-DCATA_TEST_SUITE=focused -DCATA_TEST_FILES=<file>.cpp`, passing explicit tags (e.g. `"[playable_mvp]"`, `"[refactor_safety]"`) and `--rng-seed`.

---

## 2. Static Architecture & Anti-Monolith Gates (`tools/agent/`)

Run fast static checks whenever touching `src/` boundaries or public contracts (never scan `obj-lua/`):

| Gate Script | What It Enforces |
| --- | --- |
| `check_arch_boundaries.py --check --strict-target` | 4-layer one-way include DAG, `<= 800L` soft / `<= 1000L` hard limits, frozen root `<= 5` files, zero `g->`/`get_map()`/`avatar` |
| `check_ui_blocking.py --check` | Zero unbudgeted blocking UI in core/domains/activities (`U1=U2=U3=U5=0`) and intact 5 global modal `ui_prompt_hook` sites |
| `check_sim_link_wall.py` | `B0 = 0` unresolved `legacy_frontends`/SDL/ImGui/curses symbols in `ccb_sim` object archives |
| `check_include_hygiene.py` | Header include hygiene and unused include checks |
| `check_refactor_completion.py --wp` | Unified R-Plan ratchet across globals, headers, function metrics, link wall, and Lua coverage |

---

## 3. Command Reference

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'

# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp

# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure

# validation: json-load
python3 tools/json_api/generate_contracts.py --check

# validation: lua-contract
python3 tools/lua_api/check_luals_declarations.py
python3 tools/lua_api/check_platform_native_inventory.py
python3 tools/lua_api/check_platform_contract.py
python3 tools/lua_api/check_platform_coverage.py
python3 tools/lua_api/check_cmake_contract.py
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 4. Writing High-Signal Regression Tests

- **Assert behavioral contracts**: Verify observable world state, return codes, `WorldMutationLog` events, or `ChoiceSpec` payloads—never write brittle UI whitespace/string layout tests.
- **Stay deterministic**: Fix seeds with `SeededRandomSource` or `--rng-seed`, and preserve failing filters, seeds, and `debug.log`.
- **Keep test files focused**: Keep individual test files `<= 600` lines and append related cases to existing domain test files.

Continue to [Validation Quickstart](quickstart.md) and [Debugging and Failure Isolation](debugging.md).
