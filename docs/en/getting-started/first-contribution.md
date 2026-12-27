---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.first-contribution
title: Your First Contribution (3-Track Onboarding)
language: en
status: active
doc_type: tutorial
audiences:
- new-contributor
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- CONTRIBUTING.md
- CMakePresets.json
- src/CMakeLists.txt
- tools/create_lua_mod.py
- tools/lua_api/mod_sdk.py
- ai/test-matrix.yml
source_symbols:
- Responsible human
- cataclysm-tiles
- ccb_headless
source_queries:
- dev-fast
- dev-headless
- ccb_platform_v1.d.lua
source_fingerprint: 4e1259b7690ee6846a12809e85f6cfe4481f708ef217affded1a941f2458e2ed
authority: governance
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8ab12cb4e183b996cfbdcc35aeecaceed0189d0227f22c1faabbab2ca18f09fc
prerequisites: []
depends_on:
- contributing.responsible-human
redirect_from: []
supersedes:
- getting-started.how-you-can-help
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cmake-configure
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: governance
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/first-contribution/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/first-contribution/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/first-contribution/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/first-contribution/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/mod_sdk.py
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.first-contribution%29%3A+&body=Document+ID%3A+getting-started.first-contribution%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# First Contribution (Pick Your Track)

You do **not** need to read the entire C++ codebase before contributing to CCB. Pick the track that matches your goal and run its 2–3 starter commands.

---

## Track A: Lua Modding (No C++ Build Needed)

Want to add items, recipes, monsters, spells, dialogue, or mapgen? Use **Lua Platform v1** (`require("ccb")`). Legacy EOC, `game.*`, and Lua v5 are retired.

1. **Scaffold a new Mod** (automatically sets up editor autocomplete `.luarc.json` and `.ccb-sdk/`):

```sh
python3 tools/create_lua_mod.py /path/to/my_mod --template complete
```

2. **Or initialize autocomplete inside an existing Mod folder**:

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
```

3. **Run static diagnostics, then test-load in the game**:

```sh
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_mod
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
```

Continue with [Modding Tutorials](../mods/index.md) → [Quickstart](../mods/quickstart.md), and look up parameters in [Mod API Dictionary](../api/lua/v1/index.md).

---

## Track B: C++ Engine Development

Fixing a bug, changing simulation rules, adding a Lua binding, or tweaking the UI?

### Step 1: Build with a CMake preset

CCB uses **CMake + Ninja** and `CMakePresets.json` (terminal-only `CURSES`/`ImTui` frontends are frozen/retired). Pick the preset that fits your task:

| Goal | Preset | Output |
| --- | --- | --- |
| Linux daily graphical dev | `dev-fast` | `cataclysm-tiles` (SDL3 graphics & sound) |
| Logic or Lua changes (fastest build) | `dev-headless` | `ccb_headless` + standalone tests (no GUI deps) |
| Full C++ integration tests | `dev-tests` | `cata_test-tiles` |
| macOS / Windows daily dev | `macos-dev-fast` / `windows-dev-fast` | `cataclysm-tiles` |
| Full Linux CI parity | `linux-tiles-sounds-x64` | Full build with sound, localization, and tests |

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

### Step 2: Test from fastest to slowest

You do not need to wait on the full test binary every edit—start at Tier 1:

| Tier | Tool | Speed | What it checks |
| --- | --- | --- | --- |
| **Tier 1** | `tests/standalone/` | `< 3s`, no game data | Pure protocol types, codecs, and sim boundary |
| **Tier 2** | `ccb_headless` + `.lua` tests | `0s` C++ rebuild for Lua | Seeded runs, replay checks, and Lua tests |
| **Tier 3** | `cata_test` / `cata_test-tiles` | Full engine link | Cross-domain integration and save/load round-trips |

```sh
# Tier 1: standalone pure-logic unit tests
cmake -S tests/standalone -B out/standalone -G Ninja
cmake --build out/standalone && ctest --test-dir out/standalone --output-on-failure

# Tier 2: headless 10-turn smoke check
./out/build/dev-headless/ccb_headless --seed 20261207 --turns 10 --verify-only
```

### Step 3: Follow two guardrails and run fast checks

- **Dependencies flow strictly downward, and simulation never pops up UI**: `src/legacy_frontends/` may call into scripting and simulation, never the other way around. Inside `src/sim/`, `src/domains/`, and `src/activities/`, avoid `g->`, `get_map()`, `get_avatar()`, blocking `uilist`/`popup`, and `std::thread`.
- **Stay out of forbidden paths**: never scan, edit, or commit `obj-lua/` or `tests/obj-lua/`.

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

### Step 4: Name a real `Responsible human` on your PR

Every PR must name a real human GitHub handle as `Responsible human` (AI tools bear zero responsibility) and fill out the documentation impact fields. See [Responsible Human](../contributing/responsible-human.md) and [Core Dev Guide](../contributing/core-dev-guide.md).

---

## Track C: Translations & Assets (No Code Needed)

- **Translate game text**: use Crowdin in your browser (`CCB-Translations` splits templates into 21 small files across 25 locales; Transifex is retired). See [Localization & Crowdin Guide](../contributing/localization.md).
- **Tilesets, audio, fonts, and shaders**: [Tilesets](../resources/tiles.md) · [Soundpacks](../resources/sound.md) · [Fonts](../resources/fonts.md) · [SDL3 Shaders](../resources/shaders.md).
