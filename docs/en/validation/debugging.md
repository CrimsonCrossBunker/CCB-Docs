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
source_fingerprint: e7ff7621bf71b3272d319032ceb50219bd3b7a644fa13f2c00237f250873107b
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7f416420a494e1fa4ed9091c7a72984cf4c972ee5925f9235f94c2dd8e86b6bc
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: tests/standalone/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/standalone/README.md
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
- path: tools/lua_api/inspect_state.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/inspect_state.py
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28validation.debugging%29%3A+&body=Document+ID%3A+validation.debugging%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Debugging and Fault Isolation: Shrink the Problem First

When a build fails, a test crashes, or the game behaves strangely, classify the failure layer first (dependencies/config, simulation, Lua scripts, save data, or graphics), then use the three techniques below to shrink reproduction to the smallest possible command.

## 1. Three Fast Fault-Isolation Techniques

### A: Reproduce Deterministically Without a Window

Skip clicking through menus by running `ccb_headless` with a fixed seed and turn count (flags defined in `src/session/headless_main.cpp`):

```sh
./out/build/dev-headless/ccb_headless   --seed 424242   --turns 20   --datadir data   --user-dir /tmp/ccb_debug
```

- `--seed`: Fixes the RNG so the world and events match across runs.
- `--turns`: Number of turns to advance. Swap in `--verify-only` or `--check-mods <mod>` for boot and Mod validation only.
- `--user-dir`: Keeps temporary test data away from your real saves.

### B: Inspect Saved Lua State Without Running Lua

Use `inspect_state.py` to examine saved Platform state read-only—it **never executes Lua or modifies the file**:

```sh
python3 tools/lua_api/inspect_state.py /tmp/ccb_debug/save/world/state.json --limit 20
python3 tools/lua_api/inspect_state.py /tmp/ccb_debug/save/world/state.json --mod my_mod --values
```

- `--mod`: Filters output to one Mod's saved record.
- `--values`: Prints stored values (and enforces the 16 MiB file limit check).

### C: Filter One Test Case or Add ASan/UBSan

Run a single Catch2 tag with a fixed seed:

```sh
./out/build/dev-tests/cata_test-tiles "[playable_mvp]" --rng-seed 424242
```

For suspected memory errors in Tier 1 standalone tests, build with AddressSanitizer and UndefinedBehaviorSanitizer (see `tests/standalone/README.md`):

```sh
cmake -S tests/standalone -B out/standalone-asan -G Ninja   -DCMAKE_CXX_FLAGS="-fsanitize=address,undefined -fno-omit-frame-pointer"
cmake --build out/standalone-asan && ctest --test-dir out/standalone-asan --output-on-failure
```

## 2. Where to Look by Symptom

| Symptom | Likely Layer | Check First |
| --- | --- | --- |
| Configure cannot find packages or flags | Wrong preset, missing SDL3, stale cache | `CMakePresets.json` and the first CMake error |
| `sim_link_probe` or boundary check fails | Simulation pulling in UI headers | `python3 tools/agent/check_arch_boundaries.py --check` |
| Lua error popup or log spam | Bad argument, stale `GameHandle`, wrong type | In-game Debug Console **Lua Errors** tab & `config/debug.log` |
| Save/load crash or mismatched state | Schema change or oversized state | `inspect_state.py` & `config/debug.log` |
| Black screen or shader failure | GPU driver mismatch or missing shaders | Retry with `SDL_GPU_DRIVER=vulkan` and check shaders |

## 3. What to Attach When Asking for Help

1. Git commit, OS, and exact preset/compiler;
2. The **first** meaningful error message (not just the final build summary);
3. Minimal reproduction command, test filter, and RNG seed;
4. Whether tiles, sound, localization, or sanitizers were enabled;
5. For Mod bugs: minimal `mod.lua`/Lua snippet plus relevant lines from `config/debug.log`;
6. For crashes: follow [Crash Reports](../operations/crash-reports.md) to remove personal paths first.

## 4. Two Good Habits

- **Change one variable at a time**: disable extra Mods and use a fresh `--user-dir` before editing code.
- **Keep scratch files out of Git**: leave logs, dumps, profiler traces, and temp saves outside the repo, and **never** scan or edit `obj-lua/`.

See also: [Validation Quickstart](quickstart.md), [3-Tier Testing Pyramid](testing.md), and [Lua Debugging and Testing](../mods/debugging-and-testing.md).
