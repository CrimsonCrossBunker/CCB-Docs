---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: build.overview
title: Building CCB (CMake + Ninja + CMakePresets)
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
- CMakeLists.txt
- CMakePresets.json
- src/CMakeLists.txt
- tests/CMakeLists.txt
- tests/standalone/CMakeLists.txt
- android/gradlew
- android/build.gradle
- .github/workflows/matrix.yml
source_symbols:
- ccb_sim
- ccb_headless
- linux-tiles-sounds-x64
source_queries:
- CATA_ENABLE_LUA_PLATFORM
source_fingerprint: 01edb0fc291c7c970d8344efb5f521184ac047a2c9e9a18534ffc18ff4f48506
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a3b3dd1432ea291457cebe987e247a5811a9764863aebc9d58a31cd4a020bf88
prerequisites:
- architecture.project-map
depends_on:
- platforms.matrix
- validation.quickstart
redirect_from: []
supersedes:
- build-overview
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- cpp-format
- cpp-tests
- json-load
- android-unit
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: build
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/build/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/build/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/build/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/build/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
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
- path: android/gradlew
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/gradlew
- path: android/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/build.gradle
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28build.overview%29%3A+&body=Document+ID%3A+build.overview%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Building CCB: Pick a Preset and Compile

CCB uses **`CMake + Ninja + CMakePresets.json`** as its primary build system across desktop, headless, and Android. The legacy `Makefile` remains only for existing Linux/macOS/MSYS2 CI jobs (`matrix.yml`), and Windows `.vcxproj` files stay synced through `tools/agent/sync_msvc_vcxproj.py` (`msvc-full-features.yml`). The old terminal frontends (`CURSES` / `ImTui`) are frozen and retired; desktop graphics builds require **SDL3 (>= 3.4.0)**.

## 1. Two Commands to Build

Run these from the repository root based on your platform and goal:

### Linux (Everyday Development)

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
```

- **`dev-headless`**: Builds the windowless `ccb_headless` binary and pure logic unit tests with zero graphics or audio dependencies—fastest option.
- **`dev-fast`**: Builds `cataclysm-tiles` with SDL3 graphics and sound (precompiled headers and fast linker enabled).
- **`dev-tests`**: Builds the full Catch2 integration test runner `cata_test-tiles`.

### macOS and Windows

- **macOS**: Use `macos-dev-fast`.
- **Windows**: Choose `windows-dev-fast` (everyday desktop build), `windows-tiles-sounds-x64` (MSYS2 full build), `windows-tiles-sounds-x64-msvc` (Visual Studio + `vcpkg`), or `windows-tiles-sounds-x64-clang-cl` (ClangCL + `vcpkg`). See the [Platform Matrix](../platforms/matrix.md) for trade-offs.

### Android

Run the Gradle wrapper inside `android/` (SDK/NDK setup is covered in [Android Development](../platforms/android.md)):

```sh
# validation: android-unit
cd android && ./gradlew test
./gradlew assembleDebug
```

## 2. Preset Cheat Sheet (`CMakePresets.json`)

| Goal | Preset | Output & Notes |
| --- | --- | --- |
| Linux desktop play/dev | `dev-fast` | `cataclysm-tiles` (tiles + sound, `RelWithDebInfo`) |
| Linux simulation & unit tests | `dev-headless` | `ccb_headless` + `tests/standalone` (no UI deps) |
| Linux integration tests | `dev-tests` | `cata_test-tiles` (tiles + localization + tests) |
| Linux CI-equivalent full build | `linux-tiles-sounds-x64` | Multi-config Ninja (tiles + sound + l10n + tests) |
| Linux + `vcpkg` | `linux-tiles-sounds-x64-vcpkg` | Inherits full preset, uses `$VCPKG_ROOT` |
| macOS / Windows desktop dev | `macos-dev-fast` / `windows-dev-fast` | `cataclysm-tiles` (tiles + sound + PCH) |
| Windows MSYS2 full build | `windows-tiles-sounds-x64` | Static MinGW64 runtime (multi-config Ninja) |
| Windows MSVC / ClangCL | `windows-tiles-sounds-x64-msvc` / `windows-tiles-sounds-x64-clang-cl` | Visual Studio / ClangCL + static `vcpkg` |

> The legacy terminal presets `linux-x64`, `windows-x64`, and `windows-x64-msvc` target retired `CURSES` builds—do not use them for new work.

## 3. What Each Build Target Owns

`src/CMakeLists.txt` and `tests/standalone/CMakeLists.txt` mirror the four-layer architecture so forbidden upward dependencies fail at build time:

| CMake Target | Layer | Plain Description |
| --- | --- | --- |
| `ccb_core` / `ccb_protocol` | L0 | Core types and command protocols (header-only, zero UI/world globals) |
| `ccb_sim` | L0 + L1 | Pure simulation static library (zero SDL3, ImGui, or curses) |
| `ccb_lua_platform` | L2 | Lua Platform v1 scripting runtime library |
| `ccb_headless` | L0–L2 | Windowless CLI runner for seed checks and Mod verification |
| `cataclysm-tiles` | L0–L3 | Desktop SDL3 + ImGui client (includes shader compilation) |
| `tests/standalone` | Tier 1 | 37 standalone pure-logic CTest entries (incl. `sim_link_probe`) |
| `cata_test-tiles` | Tier 3 | Catch2 full-engine integration suite with tag/file filtering |

## 4. Common Checks and Test Builds

Run the fast boundary checker after touching headers or layer boundaries:

```sh
# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target
```

Build and run the fastest isolated tests, plus `ccb_headless` and `cataclysm-tiles`:

```sh
# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure
cmake --build --preset linux-tiles-sounds-x64 --target ccb_headless cataclysm-tiles
```

Verify JSON contract registries and schemas whenever static configuration metadata changes:

```sh
# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

## 5. Rules You Should Not Break

- **Lua Platform is mandatory**: Root `CMakeLists.txt` requires `CATA_ENABLE_LUA_PLATFORM=ON`. Files under `src/lua/*.c` must compile as C, and C++ calls them through C linkage via `src/sol/config.hpp` (`SOL_BUILD_CXX_MODE=1`). Never define `SOL_USE_CXX_LUA`.
- **SDL3 only**: SDL2 was removed. Passing `-DUSE_SDL3=OFF` with `TILES=ON` fails loudly in CMake.
- **Always build out-of-tree**: Presets write to `out/build/<presetName>`. Do not commit build directories, `compile_commands.json`, or local binaries.
- **Never touch `obj-lua/`**: Do not scan, index, modify, or add ignore rules for `obj-lua/` or `tests/obj-lua/`.
- **Override the GPU backend at launch**: If the renderer crashes or glitches, set `SDL_GPU_DRIVER` (e.g., `vulkan` or `direct3d12`) before starting the game; it overrides the graphics menu setting.

Next: [Platform Matrix](../platforms/matrix.md), [Validation Quickstart](../validation/quickstart.md), and [3-Tier Testing Pyramid](../validation/testing.md).
