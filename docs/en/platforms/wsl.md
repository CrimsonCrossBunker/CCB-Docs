---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.wsl
title: WSL development
language: en
status: active
doc_type: how-to
audiences:
- new-contributor
- experienced-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- Makefile
- CMakePresets.json
source_symbols: []
source_queries:
- linux-x64
source_fingerprint: 9a8abffbdef9f25d50bbef9af6ff6d82e4db81bb331dfdd5f13b4ec4c5c4faf7
authority: build-config
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d3d8a9a666004ccaad0cd25b3fff36587f75e700fc01597b04e315103e4cfca9
prerequisites:
- platforms.linux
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
risk_group: platforms-wsl
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/wsl/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/wsl/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/wsl/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/wsl/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: Makefile
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/Makefile
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.wsl%29%3A+&body=Document+ID%3A+platforms.wsl%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# WSL2 Build Guide: Run Linux Workflows on Windows

WSL2 lets you run a Linux toolchain inside Windows, which is great for fast headless builds and tests. Keep one limit in mind: **WSL produces Linux binaries**, so it cannot verify native Windows MSVC/MSYS2 packaging, DLL loading, or console input.

## 1. Put the Repo on the Linux Filesystem

**Clone into WSL's native Linux filesystem (e.g., `~/dev/CCB`), not `/mnt/c/...`.**

Mounted Windows drives are much slower for compiling and can trigger case-sensitivity, executable-bit, and CRLF line-ending issues. Always note whether your checkout lives on the Linux filesystem or a mounted drive.

## 2. Configure, Build, and Test

Use **Linux presets** inside WSL (never `windows-*` presets):

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

Run the fast Tier 1 logic suite directly:

```sh
# validation: cpp-tests
cmake -S tests/standalone -B out/standalone -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build out/standalone && ctest --test-dir out/standalone --output-on-failure
```

## 3. Graphics, Limits, and Common Failures

- **Graphics and audio (WSLg)**: Passing `ccb_headless` does not validate rendering or audio. Report Windows version, WSL version, WSLg display/audio setup, GPU driver path, and SDL3 version when testing tiles.
- **What to report**: Windows/WSL version, distro, filesystem location, compiler, preset, and that tests ran only under WSL.
- **Common failures**: Slow metadata from `/mnt/c`, Windows tools shadowing Linux tools on `PATH`, CRLF shell scripts, missing GUI/audio sockets, and WSL memory caps. Reproduce on native Linux CI before blaming CCB code.
