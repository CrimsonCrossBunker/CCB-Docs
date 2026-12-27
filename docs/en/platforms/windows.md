---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.windows
title: Windows development
language: en
status: active
doc_type: explanation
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
- .github/workflows/msvc-full-features.yml
- build-scripts/MSVC.cmake
source_symbols: []
source_queries:
- windows-x64
source_fingerprint: ffbf246786edcda085acda6c36408821cb44a3e885f46ac647452037252ba151
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 1d3cfa1bc4072ac40999852e6e64dacff93bde03bcdf01b28a828708d4f35429
prerequisites:
- platforms.matrix
- build.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/windows/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/windows/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/windows/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/windows/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: .github/workflows/msvc-full-features.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/msvc-full-features.yml
- path: build-scripts/MSVC.cmake
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/build-scripts/MSVC.cmake
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.windows%29%3A+&body=Document+ID%3A+platforms.windows%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Windows Development: Pick Your Toolchain First

Windows has three supported workflows: native **MSVC + `vcpkg`**, **MSYS2 / MinGW**, and **WSL2** for Linux-only checks. Each has a different shell, dependency model, and runtime DLL story, so pick one path before debugging any error.

## 1. Choose Your Path

| Path | Preset | Best For | Key Trade-off |
| --- | --- | --- | --- |
| [MSVC + `vcpkg`](msvc.md) | `windows-tiles-sounds-x64-msvc` | Matching Windows CI | Needs Visual Studio 2022 and static `vcpkg` |
| ClangCL (MSVC variant) | `windows-tiles-sounds-x64-clang-cl` | Clang diagnostics & build profiling | Shares the MSVC/`vcpkg` dependency stack |
| [MSYS2 / UCRT64](msys2.md) | `windows-dev-fast` / `windows-tiles-sounds-x64` | Unix-style shell and Ninja | Uses UCRT64 packages and runtime DLLs |
| [WSL2](wsl.md) | Linux presets (e.g., `dev-headless`) | Fast Linux simulation on Windows | Produces Linux binaries, not Windows packages |

> Legacy terminal presets `windows-x64` and `windows-x64-msvc` target retired `CURSES` builds—do not use them for everyday work. `CMakePresets.json` and `.github/workflows/msvc-full-features.yml` are the source of truth.

## 2. Quick Preset and Test Check

Inside your chosen environment, list presets and configure (see the sub-pages above for dependency setup):

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset windows-tiles-sounds-x64-msvc
```

Run tests from the **same** environment once built:

```sh
# validation: cpp-tests
ctest --preset windows-tiles-sounds-x64-msvc --output-on-failure
```

## 3. Five-Point Checklist

1. Name your shell explicitly (PowerShell, `cmd`, or MSYS2 UCRT64).
2. Configure and build in the same shell—never mix them.
3. Keep paths short (e.g., `C:\dev\CCB`) and quote paths containing spaces.
4. Test the packaged folder, not only the binary sitting next to dev DLLs.
5. Report architecture, compiler, preset, configuration (`Debug`/`RelWithDebInfo`/`Release`), SDL3/sound/localization, and static vs dynamic linking.

## 4. Hygiene and Cross-Platform Limits

Do not commit Visual Studio output, `vcpkg` trees, local CMake user presets, staged DLLs, PDBs, crash dumps, or credentials. Keep PDBs paired with the exact crashing commit when diagnosing bugs.

Windows path encoding, input handling, DLL discovery, and renderer recovery differ from Linux—a passing WSL build never verifies native Windows packaging.
