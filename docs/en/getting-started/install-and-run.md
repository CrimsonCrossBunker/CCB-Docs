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
translation_source_fingerprint: ceba354b08b35cdc1c7553281c5c1483e74c8381de0268c746f946a478dd2cc9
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

No coding or compiling required—follow these steps to download and play CCB, install a Mod, find your way around the folders, and fix common issues.

## 1. Download and Start the Game

1. Open [GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases) and grab the archive or installer for your platform.
2. Extract it into a **new, writable folder** (like `CCB/` on your Desktop or games drive). Avoid read-only locations such as `Program Files`, and **do not extract over an older version** so old and new files do not mix.
3. On desktop, run `cataclysm-tiles` (`cataclysm-tiles.exe` on Windows). On Android, install the matching APK.

> Good to know: desktop builds use the SDL3 graphical window. Older SDL2 and terminal-only modes are no longer shipped.

## 2. Installing and Testing a Mod

1. Find the `mods/` folder inside your user directory (create it if it does not exist yet).
2. Drop the Mod's **entire folder** into `mods/`. A CCB Lua Mod folder usually contains `main.lua` (or `mod.lua`) right at the top—no complicated extra setup needed.
3. Start the game and enable the Mod when creating a new world.

Want to test a Mod without risking your main saves? Pass `--userdir` to point the game at a temporary folder:

```sh
# Launch using a separate test folder so your real saves stay untouched
./cataclysm-tiles --userdir /tmp/ccb-test-user --check-mods my_mod
```

## 3. What Each Folder Is For

| Folder / File | What's inside | Edit directly? |
| --- | --- | --- |
| `data/` | Core game content, built-in Mods (`data/mods/`), fonts, tilesets, shaders, and sounds | Better left alone; updates replace it |
| `config/` | Keybindings, display, and sound settings | Prefer the in-game settings menu |
| `save/` | Your worlds and character saves | Back this up before updating |
| `mods/` (in your user folder) | Third-party Lua Mods you download or write | Yes—add or remove freely |
| `config/debug.log` | Runtime messages and error log | Always check this first when something breaks |

## 4. Common Issues & Troubleshooting

| Problem | Likely cause | What to try |
| --- | --- | --- |
| **Missing DLL on Windows** | Only `cataclysm-tiles.exe` was copied out without the companion runtime DLLs | Re-extract the full official Release zip; if you package builds yourself, see [Packaging](../operations/packaging.md) |
| **Black screen, glitches, or GPU error** | Driver or default renderer mismatch, or missing shader files | Check `config/debug.log`; try setting `SDL_GPU_DRIVER=vulkan` (or `direct3d12` on Windows / override `SDL_RENDER_DRIVER`) and make sure `data/shaders/` is intact |
| **CJK characters show up as boxes** | Your font setup is missing a CJK fallback font | Check that `typeface`, `gui_typeface`, `map_typeface`, and `overmap_typeface` keep the Unifont fallback; see [Fonts](../resources/fonts.md) |
| **No sound** | Missing soundpack, audio device issue, or a build without sound support | Check volume and soundpack settings, then search `config/debug.log` for audio warnings (sound errors won't stop the game from running) |
| **Mod won't load or shows Lua errors** | An older CDDA/CBN-style Mod (`modinfo.json` / `game.*` / EOC) or a typo inside `main.lua` | CCB Mods use `main.lua` + `require("ccb")`; run `mod_sdk.py check`, then `--check-mods` to see the first error. See [Mod Debugging & Testing](../mods/debugging-and-testing.md) |
| **Crashes or corrupted saves** | A broken Mod, damaged files, or an engine bug | Back up `save/` and keep the original `config/debug.log` along with the game version; see [Crash Reports & Symbols](../operations/crash-reports.md) |

## 5. Optional: Command-Line Checks & Building From Source (Engine Developers)

If you **just want to play**, you can stop right here—no developer tools needed.

If you write Mods or work on the engine, `ccb_headless` lets you run quick checks without opening a game window:

```sh
# Check that game data and Lua Mods load cleanly with no window
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-test-user

# Run 10 turns from a fixed seed to reproduce a bug
./ccb_headless --seed 20261207 --turns 10 --verify-only
```

Want to compile the game from source (for example, to edit the C++ engine)? Continue to [First Contribution](first-contribution.md).
