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
source_fingerprint: 3252ed11899a73fecefd4e215995391df3010ff1ed9950e6dabdd676286cb105
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ddf93a917a0f644b86864fefff3998cf0d32dc4c75c1f68bda786b85076ae284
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: tests/standalone/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/CMakeLists.txt
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
- path: android/gradlew
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/gradlew
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.quickstart%29%3A+&body=Document+ID%3A+validation.quickstart%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Validation Quickstart: Run the Smallest Useful Check

You do not need to rebuild the whole game after every small edit. Follow the rule **"fast checks first, narrow to wide"** and pick the block that matches what you changed. Authoritative definitions live in `CMakePresets.json`, `ai/test-matrix.yml`, `tools/agent/`, and `tools/lua_api/`.

## 1. Pick the Right Check

| What You Changed | Run This First | Typical Cost & Purpose |
| --- | --- | --- |
| Project metadata or helper scripts | `check_project_metadata.py` + `tools/agent` tests | Seconds; catches routing and metadata mismatches |
| Headers, layers, or prompt calls | `check_arch_boundaries.py`, `check_ui_blocking.py` | `< 3s`; blocks simulation code from pulling in UI |
| Core rules & protocols (L0/L1) | Tier 1: `tests/standalone/` | `< 3s`, `< 50 MB` RAM; no SDL3 or Lua needed |
| Lua Mods or headless simulation | `ccb_headless --seed 424242 --turns 20` & `mod_sdk.py check` | **`0s`** C++ rebuild for `.lua` edits |
| Lua Platform v1 public API | `tools/lua_api` unit tests | `< 5s`; checks `.d.lua`, inventory, and CMake rules |
| Static JSON registry metadata | `tools/json_api/generate_contracts.py --check` | Checks generated registries against schemas |
| Cross-domain full-engine behavior | Tier 3: `cata_test-tiles "<filter>"` | Run scoped tags only with `--rng-seed` |

## 2. Copy Commands by Change Type

### Project Metadata or Helper Scripts

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

### C++ Layer Boundaries or Prompt Calls

Make sure simulation layers never include UI headers or add unregistered blocking popups:

```sh
# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
python3 tools/agent/check_ui_blocking.py --check
```

### Core Logic and Protocols (Fastest C++ Layer)

Compiles only the minimal sources and runs 37 standalone checks without SDL3 or full game linking:

```sh
# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure
```

### Static JSON Registry Files

Confirm generated JSON metadata matches its schema:

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

### Lua Platform API or `.d.lua` Declarations

Check type declarations, native export inventory, and CMake build rules:

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 3. Recording Results in Your PR

Write down these 5 facts honestly—if a platform was not tested, say so instead of assuming Linux covers Windows or Android:

1. Exact commands and CMake preset you ran;
2. Test target, filter, and RNG seed (`--seed` / `--rng-seed`);
3. Actual exit status (Passed / Failed);
4. Skipped checks and the reason;
5. Named `Responsible human`.

See the [3-Tier Testing Pyramid](testing.md) for the full strategy and [Debugging and Fault Isolation](debugging.md) when something fails.
