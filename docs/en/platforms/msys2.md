---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.msys2
title: MSYS2 and MinGW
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
- CMakePresets.json
- Makefile
- msvc-full-features/vcpkg.json
- tools/build_shaders.py
source_symbols: []
source_queries:
- windows-x64
source_fingerprint: aacb65f09e54e3b2e2d23fbd8f3ad0f5f95a661f3305e24dc4fed1d26e7daf36
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 06c4bb8111f3d5614c9f91dc4e220d6b1872bd0589246e73f2a14a682cf37197
prerequisites:
- platforms.windows
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; MSYS notes adapted from CDDA PR 88588 (Matthew Richmond) and PR 88664 (mqrause).
example_validation_ids:
- cmake-configure
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms-windows
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/msys2/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msys2/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/msys2/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msys2/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
- path: msvc-full-features/vcpkg.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/msvc-full-features/vcpkg.json
- path: tools/build_shaders.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/build_shaders.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.msys2%29%3A+&body=Document+ID%3A+platforms.msys2%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# MSYS2 and MinGW Build Guide

If you prefer a Unix-like terminal on Windows, use **MSYS2 UCRT64** with Ninja. One rule prevents almost every mystery bug: **keep your terminal, compiler, packages, and DLLs strictly inside UCRT64**—never mix MSYS, MINGW64, and UCRT64 artifacts.

## 1. Open UCRT64 and Check Your Tools

1. Launch **MSYS2 UCRT64** from the Start menu (confirm the prompt says `UCRT64`).
2. Install packages using the `mingw-w64-ucrt-x86_64-` prefix. SDL3 graphics builds also need `mingw-w64-ucrt-x86_64-glslang` to compile shaders.
3. Verify the tools are found on `PATH`:

```sh
command -v gcc g++ ninja glslangValidator
```

> `CMakePresets.json` and live configure errors define the real rules; see [Building CCB](../build/overview.md) for the full preset list.

## 2. Configure, Build, and Test

Use `windows-tiles-sounds-x64` for the full tiles + sound preset (or `windows-dev-fast` for everyday dev; legacy `windows-x64` / `CURSES` is retired):

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset windows-tiles-sounds-x64
cmake --build --preset windows-tiles-sounds-x64
```

Run the generated tests in the same terminal:

```sh
# validation: cpp-tests
ctest --test-dir out/build/windows-tiles-sounds-x64 -C RelWithDebInfo --output-on-failure
```

## 3. Packaging Checks and Common Failures

- **Test in a clean shell**: Launch the packaged folder outside the MSYS2 `PATH` to confirm renderers, fonts, sound, localization, and compiled SDL3 shaders load properly.
- **Record in PRs**: Shell (`UCRT64`), compiler version, preset name, and build configuration (e.g., `RelWithDebInfo`).
- **Typical failures**: Wrong-subsystem package, MSYS `gcc` shadowing MinGW on `PATH`, stale CMake cache, missing runtime DLLs, or mixed slash/drive paths. Save the first error and never drop loose DLLs into the source tree.
