---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.linux
title: Linux development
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
last_human_reviewer: Pending human review
source_paths:
- Makefile
- CMakePresets.json
- .github/workflows/matrix.yml
- CMakeLists.txt
- .github/actions/setup-sdl3-stack/action.yml
source_symbols: []
source_queries:
- linux-x64
source_fingerprint: c8f86dc64abaf894f32e2bae5b52d35c03ad1a805fa01e4f487e8b0322e4e9dd
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 520a8489587f3f5c53abc96acef4ce1fb422cbbbeae2c19822fac27901b2b397
prerequisites:
- platforms.matrix
- build.overview
depends_on:
- validation.testing
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms-linux
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/linux/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/linux/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/linux/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/linux/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: .github/workflows/matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/matrix.yml
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: .github/actions/setup-sdl3-stack/action.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/actions/setup-sdl3-stack/action.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.linux%29%3A+&body=Document+ID%3A+platforms.linux%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Linux Build and Test Guide

**CMake + Ninja** is the recommended way to build CCB on Linux. Legacy terminal frontends (`CURSES` / `ImTui`) are frozen and retired; use the SDL3 tiles or headless presets below.

## 1. Pick the Right Preset in One Minute

- **Edit code and play the game**: `dev-fast` (builds `cataclysm-tiles` with SDL3 graphics and sound).
- **Work on simulation or Lua quickly**: `dev-headless` (builds windowless `ccb_headless` and `tests/standalone` with no graphics deps—fastest).
- **Run C++ integration tests**: `dev-tests` (builds `cata_test-tiles`).
- **Match the full CI setup**: `linux-tiles-sounds-x64` (or `linux-tiles-sounds-x64-vcpkg` when using `vcpkg`).

## 2. Three Steps to Configure, Build, and Test

From the repository root, list presets and build headless and tiles targets:

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

If you need the legacy Make compatibility lane for a focused test run:

```sh
# validation: cpp-tests
make -j2 tests
./tests/cata_test "<your test filter>"
```

> **Build outputs**: `out/build/`, `compile_commands.json`, profiler captures, and symbol tables are local build outputs—**never** commit them to Git.

## 3. Common Pitfalls and What to Report

- **Graphics requirements**: Tiles builds require SDL3 (>= 3.4.0) and compiled shaders. Passing `TILES=1 SDL3=0` or `TILES=ON USE_SDL3=OFF` fails loudly. Headless and translation-only builds do not check SDL3.
- **Cross-platform limits**: A passing Linux build does not verify Windows, macOS, or Android.
- **When reporting results, include**: Linux distro and architecture, compiler version, preset or flags, tiles vs headless, SDL3/sound/localization/sanitizer status, and exact test filter (authoritative rules live in `CMakePresets.json`, `CMakeLists.txt`, `Makefile`, and `.github/workflows/matrix.yml`).
