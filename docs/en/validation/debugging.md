---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: validation.debugging
title: Debugging and failure isolation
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
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- CONTRIBUTING.md
- tests/standalone/README.md
- src/session/headless_main.cpp
- tools/lua_api/inspect_state.py
- tools/agent/check_arch_boundaries.py
source_symbols:
- execute_headless_simulation
source_queries: []
source_fingerprint: 21fd3cb6c989092329140ff24cf9dc6bfa71be08c8224a681bd4590d0adffe3b
authority: docs-explanation
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a12834366f9abebcbe8dcc42c403bbf17231f907af94714051fd22f9de021742
prerequisites:
- validation.testing
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: testing
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/debugging/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/validation/debugging/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/validation/debugging/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/validation/debugging/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: tests/standalone/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/standalone/README.md
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/headless_main.cpp
- path: tools/lua_api/inspect_state.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/inspect_state.py
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.debugging%29%3A+&body=Document+ID%3A+validation.debugging%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Debugging and failure isolation

Effective debugging starts by locking down a minimal reproduction and identifying which architectural layer owns the failure—never guess from the final error line alone.

## 1. Capture a Minimal Reproduction

Record the following context before editing code:

- CCB commit, `CMakePresets.json` preset, compiler, and build options;
- Minimal world/save copy, enabled mod set, and whether `./ccb_headless --seed <seed> --turns <n>` reproduces the behavior;
- First error in `debug.log`, pending `ChoiceSpec` payload, or `WorldMutationLog` event trace;
- Test filter, RNG seed, and failure rate across runs.

Always reproduce on a clean baseline first before layering mods or resource packs, and test migrations against a copy of any user save.

## 2. Triage by Stage and Layer

| Failure Stage | Primary Tool / Entry Point | Required Evidence |
| --- | --- | --- |
| **CMake Configure** | `cmake --preset <name>`, verify `CATA_ENABLE_LUA_PLATFORM=ON` and toolchain/vcpkg deps | Full configure command and first CMake diagnostic |
| **Architecture & Link Wall** | `python3 tools/agent/check_arch_boundaries.py --check --strict-target`, `check_sim_link_wall.py` | Offending `#include`, line-limit overrun, or `B0` frontend symbol |
| **Compile / ABI Link** | Verify `src/lua/*.c` uses `LANGUAGE C` and `SOL_USE_CXX_LUA` is absent | First failing translation unit and linker error |
| **Mod / Data Load** | `cataclysm-tiles --check-mods`, `./ccb_headless --verify-only`, `tools/lua_api/inspect_state.py` | First failing mod/phase, LuaLS diagnostics, and state inspection |
| **Pure Sim / Turn Loop** | **Tier 1** `tests/standalone/` (with ASan/UBSan) and **Tier 2** `ccb_headless` | `WorldMutationLog` trace, `ChoiceSession` replay, and backtrace |
| **UI & Frontend Render** | `ui_prompt_hook`, `live_sim_session`, `SDL3` backend logs; Android `logcat` | `check_ui_blocking.py` output and frontend stack trace |
| **Save / Component Codec** | `component_codec_test`, `refactor_save_roundtrip_test`, `schema_version` | Save version, missing-field defaults, and round-trip diff |

## 3. Practical Isolation Tools

- **Fast symbol lookup & state inspection**:
  - Use `rg` from log strings, command types, or assertions directly into `src/domains/<domain>/`, `src/sim/`, and `src/scripting/lua_platform/` (never scan `obj-lua/`).
  - Use `python3 tools/lua_api/inspect_state.py <world>/lua_platform_world.json --mod <ID> [--task <N>]` to inspect saved Lua state and scheduled tasks read-only.
- **Fast sanitizers**: Run `-fsanitize=address,undefined -fno-omit-frame-pointer` on `tests/standalone/` targets to catch memory bugs in seconds without relinking the full client.
- **Profiling**: Follow [Performance Profiling](../operations/performance-profiling.md) with reproducible Release workloads; never commit large profiles or compile databases.

## 4. Common Pitfalls

- Cascade errors after the first loader failure are usually noise—fix the first error first.
- Never mask deadlocks or zero-move loops by increasing timeouts or inserting sleep loops.
- Upstream fixes cannot be blind cherry-picked; audit every port against 4-layer isolation, isomorphic `Character`, `ChoiceSpec`, and Lua Platform v1 boundaries.

Turn every isolated root cause into a deterministic regression test in the appropriate tier of the [3-Tier Testing Pyramid](testing.md).
