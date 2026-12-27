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
source_fingerprint: 033f1b701a1f254431b382bad8fe0b6f13b3844370fa50e9271bdfd285bb55da
authority: build-config
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1d5aa950f523a4ac1bccebe75beda897090ab4c2e044d7d28542caf84c8ee2cb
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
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
- path: android/gradlew
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/android/gradlew
- path: android/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/android/build.gradle
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/.github/workflows/matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28build.overview%29%3A+&body=Document+ID%3A+build.overview%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Building CCB (CMake + Ninja + CMakePresets)

**`CMake + Ninja + CMakePresets.json` is CCB's primary build authority (local, headless, and Android).** Legacy `Makefile` remains active for existing Linux/macOS/MSYS2 CI jobs (`matrix.yml`), and Windows `.vcxproj` files stay synced via `tools/agent/sync_msvc_vcxproj.py` (`msvc-full-features.yml`). Terminal `CURSES` / `ImTui` frontends are frozen/retired. Desktop graphics standardize on **SDL3 >= 3.4.0**, while pure simulation and automated verification target **`ccb_sim`**, **`ccb_headless`**, and **`tests/standalone`**.

## Layered CMake Targets

`src/CMakeLists.txt` and `tests/standalone/CMakeLists.txt` map directly onto the 4-layer architecture so invalid upward dependencies fail at compile/link time:

| CMake Target | Layer Scope | Purpose |
| --- | --- | --- |
| `ccb_core` / `ccb_protocol` | L0 | `src/core/`, `src/protocol/` C++17 interface targets; zero simulation state or UI dependencies |
| `ccb_sim` | L0 + L1 | Static library compiling `core`, `protocol`, `sim`, `domains`, `activities` (zero SDL3/ImGui/curses) |
| `ccb_headless` | L0 + L1 + L2 | Zero-UI headless executable (`src/session/headless_main.cpp` + `scripting` + `session`) linking `ccb_sim` |
| `cataclysm-tiles` | L0–L3 | Desktop SDL3 + ImGui client (with `compile_shaders` generating `.spv`/`.dxil`/`.msl`) |
| `tests/standalone` | Tier 1 | 31 pure L0/L1 CTest targets (including `sim_link_probe_test`) with zero UI or Lua linkage |
| `cata_test-tiles` | Tier 3 | Catch2 integration suite supporting `CATA_TEST_SUITE=all\|lua\|focused` and `CATA_TEST_FILES` |

## Authoritative Presets (`CMakePresets.json`)

| Platform & Scenario | Preset Name | Generator / Notes |
| --- | --- | --- |
| Linux daily graphical dev | `dev-fast` | `Ninja`, `cataclysm-tiles` (`TILES=ON SOUND=ON` + PCH + Fast Linker) |
| Linux daily pure sim & unit tests | `dev-headless` | `Ninja`, `ccb_headless` + `tests/standalone` (zero UI) |
| Linux daily Catch2 tests | `dev-tests` | `Ninja`, `cata_test-tiles` (`TILES=ON TESTS=ON`) |
| Linux (SDL3 + Sound + Tests) | `linux-tiles-sounds-x64` | `Ninja Multi-Config`, `TILES=True SOUND=True CURSES=False TESTS=True` |
| Linux + vcpkg | `linux-tiles-sounds-x64-vcpkg` | Inherits `linux-tiles-sounds-x64` with `$VCPKG_ROOT` toolchain |
| macOS / Windows daily dev | `macos-dev-fast` / `windows-dev-fast` | `Ninja`, `cataclysm-tiles` (`TILES=ON SOUND=ON` + PCH) |
| Windows MSYS2 (SDL3 + Sound) | `windows-tiles-sounds-x64` | `Ninja Multi-Config`, static MinGW64 build |
| Windows MSVC / ClangCL | `windows-tiles-sounds-x64-msvc` / `windows-tiles-sounds-x64-clang-cl` | Visual Studio / ClangCL + `vcpkg` |
| Android | `android/gradlew` + `android/app/jni/CMakeLists.txt` | Android SDK/NDK Gradle build |

> The legacy terminal `linux-x64` / `CURSES` preset is frozen/retired and not recommended for development.

## Standard Build & Verification Commands

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset linux-tiles-sounds-x64
```

Build layered targets and run static gates:

```sh
# validation: cpp-format
python3 tools/agent/check_arch_boundaries.py --check --strict-target

# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone --parallel 2
ctest --test-dir out/standalone --output-on-failure
cmake --build --preset linux-tiles-sounds-x64 --target ccb_headless cataclysm-tiles

# validation: json-load
python3 tools/json_api/generate_contracts.py --check
```

Run Android checks inside `android/`:

```sh
# validation: android-unit
./gradlew test
./gradlew assembleDebug
```

## Key Configuration & Safety Boundaries

- **`CATA_ENABLE_LUA_PLATFORM=ON` is mandatory**: Root `CMakeLists.txt` requires the Lua Platform v1 runtime; `src/lua/*.c` must compile with `LANGUAGE C` while C++ compiles `sol2` via `src/sol/config.hpp` (`SOL_BUILD_CXX_MODE=1`) and must never define `SOL_USE_CXX_LUA`.
- **Always build out-of-tree**: `CMakePresets.json` places artifacts under `out/build/${presetName}`; never pollute the source tree.
- **Never touch `obj-lua/`**: Local cache directories `obj-lua/` and `tests/obj-lua/` must never be scanned, indexed, modified, or added to ignore files.
- **Single source of truth**: Never invent diverging compile flags outside `CMakePresets.json`, and never substitute Linux build results for Windows, MSVC, or Android verification.
- **Runtime graphics switches**: Set `SDL_RENDER_DRIVER` to override the SDL renderer backend driver list, and `SDL_GPU_DRIVER` (for example `vulkan` or `direct3d12`) to override the Graphics settings GPU backend option.

Continue to [Platform Matrix](../platforms/matrix.md), [Validation Quickstart](../validation/quickstart.md), and [3-Tier Testing Pyramid](../validation/testing.md).
