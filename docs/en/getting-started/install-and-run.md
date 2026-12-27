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
translation_source_fingerprint: cf26bc1acecec9d9a261e0ac5ad196997390e2c1be0e441c8331b336c860ee6e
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

You do not need to program or compile anything to play CCB—just download, extract, and launch. This page also covers installing Mods, understanding the game folder, and fixing common problems.

## 1. Download and Start Playing

1. Open [GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases) and grab the archive or installer for your platform.
2. Extract it into a **new, writable folder** (for example `CCB/` on your desktop or game drive). Avoid read-only folders like `Program Files`, and **do not extract over an older version**—mixing old and new files causes weird errors.
3. Double-click `cataclysm-tiles` (`cataclysm-tiles.exe` on Windows), or install the matching Android APK on mobile.

> Note: Desktop CCB uses an SDL3 graphical window. Older SDL2 and terminal-only modes are no longer offered.

## 2. Installing and Using Mods

1. Find the `mods/` folder in your user directory (create it if it is missing).
2. Drop the Mod's **entire folder** inside `mods/`. Modern Lua Mods only need `main.lua` (or `mod.lua`) inside the folder—no complex manifest file required.
3. Launch the game and enable the Mod when creating a new world.

To test a Mod without touching your real saves, point `--userdir` at a temporary folder:

```sh
# Launch with an isolated user folder so normal saves stay untouched
./cataclysm-tiles --userdir /tmp/ccb-test-user --check-mods my_mod
```

## 3. What's Inside the Game Folder?

| Folder / File | What it holds | Edit manually? |
| --- | --- | --- |
| `data/` | Core game data, built-in Mods (`data/mods/`), fonts, tilesets, shaders, sounds | No—updates overwrite it |
| `config/` | Keybindings, video, and audio settings | Use the in-game options menu |
| `save/` | Your worlds and characters | Back up before updating |
| `mods/` (user dir) | Third-party or custom Lua Mods | Yes, add or remove freely |
| `config/debug.log` | Runtime and error log | Check this first when troubleshooting |

## 4. Common Problems & Fixes

| Problem | Usual cause | Fix |
| --- | --- | --- |
| **Windows complains about missing DLLs** | `cataclysm-tiles.exe` was copied without its DLLs | Re-extract the full official Release zip; for custom builds see [Packaging](../operations/packaging.md) |
| **Black screen, glitches, or GPU error** | Incompatible graphics driver/backend or missing shaders | Read `config/debug.log`; try setting `SDL_GPU_DRIVER=vulkan` (or `direct3d12` on Windows, or `SDL_RENDER_DRIVER`), and verify `data/shaders/` is intact |
| **Missing glyphs or broken CJK spacing** | Active font lacks fallback coverage | Keep Unifont fallback configured for `typeface`, `gui_typeface`, `map_typeface`, and `overmap_typeface`; see [Fonts](../resources/fonts.md) |
| **No sound** | Missing soundpack, audio device issue, or sound disabled in build | Check volume/soundpack settings and search `config/debug.log` for audio messages (silent mode still plays normally) |
| **Mod fails to load or throws Lua errors** | Legacy Mod (`modinfo.json` / `game.*` / EOC) or syntax error in `main.lua` | CCB Mods use `main.lua` + `require("ccb")`; run `mod_sdk.py check`, then `--check-mods` to inspect the first error. See [Mod Debugging & Testing](../mods/debugging-and-testing.md) |
| **Crash or broken save** | Buggy Mod, damaged file, or engine bug | Back up `save/`, keep the original `config/debug.log`, and attach logs + version; see [Crash Reports](../operations/crash-reports.md) |

## 5. Optional: Check Mods Without Opening a Window

If you **just want to play**, stop here—you're all set.

Mod authors and developers can run `ccb_headless` to check data and scripts quickly with no UI window:

```sh
# Validate game data and Lua Mods without opening a window
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-test-user

# Run 10 deterministic turns with a fixed seed to reproduce a bug
./ccb_headless --seed 20261207 --turns 10 --verify-only
```

To compile CCB from source (for C++ engine changes), continue to [First Contribution](first-contribution.md).
