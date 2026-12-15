---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: validation.quickstart
title: Validation quickstart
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
- CMakePresets.json
- tests/standalone/CMakeLists.txt
- src/session/headless_main.cpp
- android/gradlew
source_symbols:
- sim_link_probe_test
- ccb_headless
source_queries:
- 'kind: test_matrix'
source_fingerprint: d5b6a7c5cca01a573b3fb9f8345083ab6616ea049108f0ccfb55f25609151ab1
authority: build-config
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3fd79983aadb84aac83efc4b971b1cb74109cf652470f8f1439b265013779720
prerequisites:
- architecture.project-map
depends_on:
- validation.testing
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
risk_group: build
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/quickstart/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/validation/quickstart/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/quickstart/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/validation/quickstart/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
- path: android/gradlew
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/android/gradlew
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.quickstart%29%3A+&body=Document+ID%3A+validation.quickstart%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Validation quickstart

Build validation and test behavior in CCB are governed by `CMakeLists.txt`, `CMakePresets.json`, `ai/test-matrix.yml`, `tools/agent/`, `tools/lua_api/`, and CI workflows. This page provides the fastest **narrow-to-wide** routing entry point.

## Build validation and smallest sufficient check

| Changed Area | First Check (Tier / Gate) | Typical Cost & Notes |
| --- | --- | --- |
| Architecture layers / headers / metadata | `check_arch_boundaries.py`, `check_ui_blocking.py`, `check_project_metadata.py` | `< 3s`; checks L0–L3 DAG, zero blocking UI, file line budgets, and metadata |
| L0/L1 pure simulation & protocol | **Tier 1**: `tests/standalone/` (`ctest --test-dir out/standalone`) | `< 3s`, `< 50 MB` RAM; links zero SDL3 or Lua |
| Lua Mods / headless replay | **Tier 2**: `./ccb_headless --seed 424242 --turns 20` and `mod_sdk.py check` | **`0s` C++ recompile** for Lua behavior changes |
| Lua Platform v1 public contract | `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'` | `< 5s`; verifies LuaLS declarations, native inventory, CMake ABI, and coverage |
| Underlying JSON configs / static compat | `python3 tools/json_api/generate_contracts.py --check` | Verifies JSON object-type registry and schema parity |
| Full engine integration behavior | **Tier 3**: `cata_test-tiles "<focused filter>"` | Restricted to cross-domain integration probes; always record `--rng-seed` |
| CMake Presets / Android | `cmake --preset linux-tiles-sounds-x64` / `cd android && ./gradlew test` | Run when build presets or Android packaging/JNI change |

## Standard Validation Commands

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'

# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check

# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure

# validation: json-load
python3 tools/json_api/generate_contracts.py --check

# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## Recording Validation Results

Every PR must record truthfully:

1. Exact commands and CMake preset executed;
2. Test target (`tests/standalone`, `ccb_headless`, or focused `cata_test-tiles` filter) and RNG seed;
3. Observed outcomes (Passed / Failed);
4. Unrun checks and reasons (never claim Linux results cover Windows/MSVC/Android);
5. Named `Responsible human`.

See [3-Tier Testing Pyramid and Verification Strategy](testing.md) for full policies and [Debugging and Failure Isolation](debugging.md) for triage.
