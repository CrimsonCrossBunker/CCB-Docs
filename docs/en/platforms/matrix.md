---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.matrix
title: Platform matrix
language: en
status: active
doc_type: reference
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
- Makefile
- CMakePresets.json
- android/app/build.gradle
- .github/workflows/matrix.yml
- .github/workflows/msvc-full-features.yml
- .github/workflows/release.yml
- .github/actions/setup-sdl3-stack-macos/action.yml
source_symbols: []
source_queries: []
source_fingerprint: 9f4bf9fe55478cbae1d97f8f4997d52d0076e6475bbeea56b7215ca10610e2ba
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ceed13f38b845e6646f1e0ad80957fc221d99eae484f4b03ac6b1454679283e6
prerequisites:
- build.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- android-unit
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/matrix/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/matrix/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/matrix/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/matrix/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: android/app/build.gradle
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/build.gradle
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/matrix.yml
- path: .github/workflows/msvc-full-features.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/msvc-full-features.yml
- path: .github/workflows/release.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/release.yml
- path: .github/actions/setup-sdl3-stack-macos/action.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/actions/setup-sdl3-stack-macos/action.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.matrix%29%3A+&body=Document+ID%3A+platforms.matrix%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Platform Matrix: Pick the Right Preset and Know CI Coverage

Every platform uses its own dependency stack, command environment, linking rules, and packaging steps. Pick your OS below, then follow its dedicated guide. Remember: **a green build on one platform never proves another platform works**.

## 1. Platform Entry Points

| Platform | Preferred Entry | Key Difference | Typical Check |
| --- | --- | --- | --- |
| [Linux](linux.md) | `dev-headless` / `dev-fast` / `linux-tiles-sounds-x64` | Broadest local and CI coverage (`matrix.yml`, Clang 18) | Preset build + Tiers 1–3 |
| macOS | `macos-dev-fast` (universal `.dmg` in `release.yml`) | Apple Clang, universal binary, macOS packaging | Preset build + target arch check |
| [Windows MSYS2](msys2.md) | `windows-dev-fast` / `windows-tiles-sounds-x64` | UCRT64 environment and MinGW static linking | Configure/build inside UCRT64 |
| [Windows MSVC](msvc.md) | `windows-tiles-sounds-x64-msvc` / `clang-cl` | Visual Studio 2022 + `vcpkg` (`msvc-full-features.yml`) | MSVC CI or matching local build |
| [WSL](wsl.md) | Linux presets (`dev-headless` / `dev-fast`) | Runs on Windows, outputs Linux binaries | Validates Linux logic only |
| [Android](android.md) | `android/gradlew` + `android/app/jni/CMakeLists.txt` | Gradle + NDK per ABI; CI builds arm64 only | `./gradlew test` + ABI build |

Always check the current repository presets instead of copying old tutorial names:

```sh
# validation: cmake-configure
cmake --list-presets
```

For Android changes, start with the fast JVM unit tests under `android/`:

```sh
# validation: android-unit
cd android && ./gradlew test
```

## 2. Current CI and Release Package Scope

Based on `.github/workflows/` in the main repository:

- **General matrix (`matrix.yml`)**: Runs **Linux Tiles, Sound, SDL3, Lua (Clang 18, with native tests)** and **Android arm64-v8a (build only)**.
- **Windows CI (`msvc-full-features.yml`)**: Visual Studio 2022 + static `vcpkg` + SDL3.
- **Release pipeline (`release.yml`)**: Produces **6 platform packages**—Windows x64 (tiles and tiles+sounds `.zip`, 2), Linux x64 (tiles and tiles+sounds `.tar.gz`, 2), macOS Universal (`.dmg`, 1), and Android arm64 (`.apk`, 1)—plus a translations archive. Android `.aab` bundles are produced manually by `release-android-bundle.yaml`.
- **Single graphics backend**: All tiles builds use **SDL3 (>= 3.4.0)**. SDL2 is removed and `CURSES` / `ImTui` are frozen and retired.

## 3. What to Report and What This Page Does Not Claim

Always record tiles/headless mode, sound, localization, tests, Lua Platform v1, compiler version, and build type. In manual `matrix.yml` / `msvc-full-features.yml` runs, `package_artifacts=true` uploads test packages without publishing a release, while `run_tests` toggles wider native tests.

This page lists verified repository entry points—it does **not** claim every matrix cell was executed during docs builds. Releases must be verified on the exact release commit.

See [Building CCB](../build/overview.md) for commands and [3-Tier Testing Pyramid](../validation/testing.md) for test strategy.
