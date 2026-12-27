---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.install-and-run
title: Install, Run & Troubleshooting
language: en
status: active
doc_type: how-to
audiences:
- new-contributor
- mod-author
- experienced-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- CMakeLists.txt
- CMakePresets.json
- src/session/headless_main.cpp
source_symbols:
- cataclysm-tiles
- ccb_headless
- --verify-only
source_queries:
- SDL3
- dev-fast
source_fingerprint: 8bb659ce875400a33f228981451ab539e712ecbb77e9d3d7df18f27222230fa9
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5db89f394f01c71e164ee8220ba14757e17d37a35e25f9739ba9e46aed207918
prerequisites:
- getting-started.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/install-and-run/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/install-and-run/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/install-and-run/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/install-and-run/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakeLists.txt
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.install-and-run%29%3A+&body=Document+ID%3A+getting-started.install-and-run%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Install, Run & Troubleshooting

This guide covers grabbing a **CCB** release, understanding the runtime directory layout, using the core CLI flags (including the headless runner `ccb_headless`), and diagnosing common startup, rendering, audio, and Mod-loading issues.

## 1. Download and Launch a Release

1. Download the archive or installer for your platform from [GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases).
2. Extract it into a **writable standalone directory** (avoid read-only locations like `Program Files`, and do not mix files over an older installation).
3. Desktop builds launch via the **SDL3**-based `cataclysm-tiles` binary; Android ships an ABI-matched APK.

> **Backend note**: `SDL2` has been removed—desktop graphics and audio standardize on **SDL3**. Terminal `CURSES` and `ImTui` frontends are frozen and retired.

## 2. Directory Layout

Whether you run a release bundle or a local build, the key directories are:

| Directory | Purpose | Edit directly? |
| --- | --- | --- |
| `data/` | Core definitions, bundled Mods (`data/mods/`), fonts, shaders (`data/shaders/`), tilesets, and sound fixtures | Read-only reference; avoid overwriting release files |
| `config/` | Keybindings, graphics, and audio options | Prefer in-game settings; back up before experiments |
| `save/` | Worlds and character saves | Back up before testing major upgrades |
| `mods/` (under userdir) | Installed or in-development third-party Lua Mods | Yes |
| `config/debug.log` | Runtime diagnostics and error log | Always inspect first when troubleshooting |

When testing Mods, pass `--userdir` to keep experiments isolated from your real saves.

## 3. Useful CLI Flags

### Graphical client: `cataclysm-tiles`

```sh
# Launch against an isolated user directory and validate a Mod load
./cataclysm-tiles --userdir /tmp/ccb-test-user --check-mods my_mod
```

### Headless simulation runner: `ccb_headless`

`ccb_headless` links only the pure `ccb_sim` library and `L2` scripting/session layers (zero SDL3 or ImGui dependencies), making it ideal for CI, Mod checks, and deterministic replays:

```sh
# Verify data and Lua Mod loading without opening a window
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-test-user

# Advance a fixed number of turns from a deterministic seed
./ccb_headless --seed 20261207 --turns 10 --verify-only
```

## 4. Common Issues & Troubleshooting

| Symptom | Likely cause | What to check |
| --- | --- | --- |
| Black screen, GPU init failure, or visual corruption | Incompatible GPU backend/driver or missing shader artifacts | Try `SDL_GPU_DRIVER=vulkan` (or `direct3d12` / override `SDL_RENDER_DRIVER`), verify `data/shaders/` artifacts, and inspect `config/debug.log` |
| CJK glyphs render as boxes or misaligned | Missing CJK fallback in font config | Ensure `typeface`, `gui_typeface`, `map_typeface`, and `overmap_typeface` preserve Unifont fallback; see [Fonts](../resources/fonts.md) |
| No audio or audio init warning | Missing soundpack, audio device failure, or build without `SOUND` | Check soundpack settings and SDL3 audio lines in `config/debug.log` (audio failure never blocks simulation) |
| Mod fails to load or throws Lua errors | Legacy `modinfo.json` / `game.*` / EOC syntax, or type/runtime errors in `main.lua` | Migrate to `Lua Platform v1` (`require("ccb")`), run `mod_sdk.py check`, then check `--check-mods`; see [Mod Debugging & Testing](../mods/debugging-and-testing.md) |
| Missing DLL on Windows | Executable copied out of build dir without runtime DLLs | Use the packaged Release archive, or follow [Packaging](../operations/packaging.md) |
| Crash or abort | Mismatched local build, broken Mod, or engine bug | Keep the raw `config/debug.log` plus commit-matched symbols and follow [Crash Reports & Symbols](../operations/crash-reports.md) |

Ready to build from source or contribute? Continue to [First Contribution (3-Track Onboarding)](first-contribution.md).
