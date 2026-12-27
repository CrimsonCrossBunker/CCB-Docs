---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.msvc
title: MSVC and vcpkg
language: en
status: active
doc_type: how-to
audiences:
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
- build-scripts/MSVC.cmake
- build-scripts/windows-tiles-sounds-x64-msvc.cmake
- .github/workflows/msvc-full-features.yml
- msvc-full-features/Cataclysm.Cpp.props
- msvc-full-features/vcpkg.json
- build-scripts/windist.ps1
source_symbols: []
source_queries:
- windows-tiles-sounds-x64-msvc
source_fingerprint: 88ecf49e4e326de378654c9b11ee1cbe0df0581daca2bc50c9633642400575a7
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4ec7c8ed31ee2332758a1e95e9d0b19f28a400455bbcc0e3152b125bc34f499c
prerequisites:
- platforms.windows
depends_on: []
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
risk_group: platforms-windows
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/msvc/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msvc/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/msvc/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/msvc/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: build-scripts/MSVC.cmake
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/MSVC.cmake
- path: build-scripts/windows-tiles-sounds-x64-msvc.cmake
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/windows-tiles-sounds-x64-msvc.cmake
- path: .github/workflows/msvc-full-features.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/msvc-full-features.yml
- path: msvc-full-features/Cataclysm.Cpp.props
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/msvc-full-features/Cataclysm.Cpp.props
- path: msvc-full-features/vcpkg.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/msvc-full-features/vcpkg.json
- path: build-scripts/windist.ps1
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/windist.ps1
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.msvc%29%3A+&body=Document+ID%3A+platforms.msvc%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# MSVC and `vcpkg` Build Guide

If you work in Visual Studio 2022, use the native **MSVC + static `vcpkg`** path—it stays closest to the default Windows CI workflow (`.github/workflows/msvc-full-features.yml`).

## 1. Configure, Build, and Test

Open **Developer PowerShell for VS 2022**, confirm `VCPKG_ROOT` points to your `vcpkg` folder, then run:

```sh
# validation: cmake-configure
cmake --preset windows-tiles-sounds-x64-msvc
cmake --build --preset windows-tiles-sounds-x64-msvc
```

Prefer ClangCL diagnostics? Swap in `windows-tiles-sounds-x64-clang-cl`. Once built, run tests:

```sh
# validation: cpp-tests
ctest --preset windows-tiles-sounds-x64-msvc --output-on-failure
```

> Defined by `CMakePresets.json`, `build-scripts/MSVC.cmake`, `build-scripts/windows-tiles-sounds-x64-msvc.cmake`, and `msvc-full-features/vcpkg.json`. Legacy `windows-x64-msvc` (`CURSES`) is retired.

## 2. Aligning with Windows CI

`.github/workflows/msvc-full-features.yml` pins the Visual Studio toolset, `vcpkg` commit, `x64-windows-static` triplet, `msbuild` options (`UseSDL3=true`), and packaging steps. Passing locally with a different `vcpkg` revision is helpful but not full CI parity.

Whenever you add or remove C++ source files, sync the `.vcxproj` project files:

```sh
python3 tools/agent/sync_msvc_vcxproj.py
```

## 3. Configurations and Hygiene

- **Keep configurations separate**: Do not mix `Debug`, `RelWithDebInfo`, and `Release` outputs; configure, build, test, and smoke-test the same architecture and config.
- **SDL3 only**: `SDL2` is removed; graphics projects require `UseSDL3=true`.
- **Packaging and PDBs**: Ship required `mpg123` DLLs and copyright notices with Windows packages. Keep PDBs matched to the exact crashing binary and commit.
- **Keep Git clean**: Do not commit `vcpkg` trees, `.vs/`, stray generated solutions, PDBs, or signing keys. Save the first compiler/linker error and `vcpkg` log when troubleshooting.
