---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: operations.crash-reports
title: Crash reports and symbols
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
review_interval_days: 120
last_human_reviewer: Pending human review
source_paths:
- src/domains/systems/crash.h
- src/domains/systems/crash.cpp
- src/domains/systems/debug.cpp
- .github/workflows/msvc-full-features.yml
source_symbols:
- void init_crash_handlers();
source_queries:
- BACKTRACE
source_fingerprint: 656b227f4718ef8a27a4a86af42bdb8974a161ba0e45505c6ae57c673b7f3400
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 75bb2d8de6145bcd1085f77c2f6c94628a8c05632ddb70c2445f80753f060e9a
prerequisites:
- validation.debugging
- platforms.matrix
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: diagnostics
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/crash-reports/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/operations/crash-reports/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/operations/crash-reports/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/operations/crash-reports/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/systems/crash.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/crash.h
- path: src/domains/systems/crash.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/crash.cpp
- path: src/domains/systems/debug.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/debug.cpp
- path: .github/workflows/msvc-full-features.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/.github/workflows/msvc-full-features.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28operations.crash-reports%29%3A+&body=Document+ID%3A+operations.crash-reports%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Crash reports and symbols

When the game crashes, a screenshot of the last frame or a message saying "it crashed" rarely gives developers enough to fix the bug. A useful report names the **exact version you ran** and attaches the relevant `debug.log` and `crash.log`.

## Where to find `debug.log` and `crash.log`

Per `src/domains/systems/path_info.cpp` and `src/domains/systems/crash.cpp`, logs live inside your `config/` folder (**portable builds** store `config/` right next to the game executable):

| Platform | Log paths | Notes |
| --- | --- | --- |
| Windows | `%LOCALAPPDATA%\cataclysm-dda\config\debug.log` and `crash.log` | Crashes also attempt to write a `.core` minidump in the working directory |
| macOS | `~/Library/Application Support/Cataclysm/config/debug.log` and `crash.log` | Uses the standard user application-support folder |
| Linux | `~/.cataclysm-dda/config/debug.log` and `crash.log` | Builds using XDG directories write to `$XDG_CONFIG_HOME/cataclysm-dda/` (default `~/.config/cataclysm-dda/`) |
| Android | `config/debug.log` and `config/crash.log` inside app data | Writes `config/crash.log.prompt` to alert on the next launch; also capture a focused `logcat` covering process start and the fatal block |

## What to redact before uploading

Logs, saves, and dumps can contain personal data. Before posting publicly, replace or strip the following while keeping the error message, call flow, and game IDs intact:

- Your OS username and local absolute paths (replace `C:\Users\<name>\...` or `/home/<name>/...` with `<USER>`).
- Save or world names and personal notes you prefer not to publish.
- Network/proxy addresses, tokens or credentials, and sensitive device identifiers.

> If a maintainer genuinely needs a full private save or raw dump, share it through an agreed restricted channel—do not attach it to a public issue by default.

## Minimum report checklist

- Exact CCB commit SHA or release link, and whether you built it locally.
- OS version, CPU architecture (or Android ABI/API/device), compiler and build type, tiles vs headless (legacy `CURSES` is frozen/retired), SDL3, sound, localization, and backtrace/sanitizer flags.
- Active mods, reproduction steps, expected vs actual behavior.
- The first error plus surrounding `debug.log` lines, along with `crash.log`, stack trace, minidump, or `logcat` if available.
- Whether the crash reproduces in a brand-new world and whether a save is needed.

## Triage and symbol files

`src/domains/systems/crash.h` and `crash.cpp` install crash handlers and stack-trace capture when `BACKTRACE` is enabled; `src/domains/systems/debug.cpp` writes `debug.log`.

- **Symbolizing a stack trace** requires executables, shared libraries, and debug symbols (such as PDBs) built from the **same commit and build configuration**. Keep raw addresses and original logs before post-processing.
- On Android, distinguish Java exceptions, native tombstones, renderer/device loss, asset-copy failures, storage errors, and install/signature issues.
- Reduce mods and data to locate the owning subsystem, and add a deterministic regression test when practical.
- Treat PDBs, symbols, tombstones, core files, and captures as diagnostic artifacts—never commit them to Git—and track checksums, retention, access, and deletion policies.
