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
translation_source_fingerprint: 695082213e6b31a7144a8628c4796bdb78614c2730c156638c771036cd0dc7da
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

# Your First Contribution (3-Track Onboarding)

CCB splits newcomer onboarding into three clear tracks. You do not need to read the entire C++ codebase first, and you do not need to compile the C++ engine to write a Lua Mod or translate strings. Pick your track and run only its matching minimal validation.

---

## Track A: Lua Mod Author (Zero C++ Build Required)

**For**: Adding items, recipes, monsters, spells, mutations, missions, NPC dialogue, event logic, or worldgen.

CCB uses **Lua Platform v1** (`require("ccb")`) as its sole native content and scripting language. `modinfo.json`, Lua v5, `game.*`, and `effect_on_condition` (EOC) are gone.

### 1. Scaffold a Mod & Configure Editor Autocomplete

Use the repository scaffolder to create a standard Mod directory with `.luarc.json` and `.ccb-sdk/ccb.lua` (a read-only snapshot of `data/lua/types/ccb_platform_v1.d.lua`):

```sh
python3 tools/create_lua_mod.py /path/to/my_mod --template complete
```

To add the SDK snapshot to an existing Mod folder:

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
```

### 2. Static Diagnostics & Runtime Verification

```sh
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_mod
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
```

Follow the step-by-step path in [Modding Tutorials](../mods/index.md) → [Quickstart](../mods/quickstart.md), and look up exact signatures in the [Mod API Dictionary](../api/lua/v1/overview.md).

---

## Track B: C++ Engine Contributor

**For**: Simulation rules, engine architecture, native Lua bindings, frontend UI, or C++ bug fixes.

### 1. Primary Build System: `CMake + Ninja + CMakePresets.json`

`CMakePresets.json` is the primary local, headless, and Android build authority (legacy `Makefile` remains only for existing `matrix.yml` CI jobs; terminal `CURSES`/`ImTui` are frozen/retired). Recommended daily presets:

| Use case | Preset | Output & notes |
| --- | --- | --- |
| Linux daily graphical dev | `dev-fast` | `cataclysm-tiles` (Ninja + `TILES=ON SOUND=ON` + PCH + Fast Linker) |
| Linux pure sim & unit tests | `dev-headless` | `ccb_headless` + `tests/standalone` (zero UI, fastest loop) |
| Linux Catch2 integration tests | `dev-tests` | `cata_test-tiles` (`TILES=ON TESTS=ON`) |
| Linux full CI parity | `linux-tiles-sounds-x64` | Ninja Multi-Config (`LOCALIZE=True TESTS=True`) |
| macOS / Windows daily dev | `macos-dev-fast` / `windows-dev-fast` | `cataclysm-tiles` (Ninja + PCH) |
| Windows MSVC / ClangCL | `windows-tiles-sounds-x64-msvc` / `windows-tiles-sounds-x64-clang-cl` | Visual Studio 2022 / ClangCL + `vcpkg` |

```sh
# validation: cmake-configure
cmake --list-presets
cmake --preset dev-headless && cmake --build --preset dev-headless
cmake --preset dev-fast && cmake --build --preset dev-fast
```

### 2. 3-Tier Fast Test Pyramid (`ai/test-matrix.yml`)

Verify at the fastest tier that proves the contract (see [Testing Strategy](../validation/testing.md)):

| Tier | Target / Runner | Speed | Scope |
| --- | --- | --- | --- |
| **Tier 1** | `tests/standalone/` (`CTest`) | `< 3s`, zero data load | Pure `L0`/`L1` logic, `ChoiceSpec`, `component_codec`, `sim_link_probe` |
| **Tier 2** | `ccb_headless` + `.lua` tests | `0s` C++ rebuild for `.lua` | Deterministic seeds (`--seed`/`--turns`/`--verify-only`), replays, `CATA_TEST_SUITE=lua` |
| **Tier 3** | `cata_test` / `cata_test-tiles` | Full engine link | Core cross-domain integration & save round-trips (`CATA_TEST_SUITE=focused`) |

```sh
# Tier 1: standalone pure-logic unit tests
cmake -S tests/standalone -B out/standalone -G Ninja
cmake --build out/standalone && ctest --test-dir out/standalone --output-on-failure

# Tier 2: zero-UI headless simulation check
./out/build/dev-headless/ccb_headless --seed 20261207 --turns 10 --verify-only
```

### 3. 4-Layer Architecture Wall & Pre-Commit Gates

Read the root `AGENTS.md` and the nearest nested `AGENTS.md` before editing source files (routed via `ai/project-map.yml`):

- **Unidirectional wall**: `L3` (`src/legacy_frontends/`) -> `L2` (`src/scripting/`, `src/session/`) -> `L1` (`src/sim/`, `src/domains/`, `src/activities/`) -> `L0` (`src/core/`, `src/protocol/`).
- **Hard bans**: Never use `g->`, `get_map()`, `get_avatar()`, blocking `uilist`/`popup`, `std::thread`, or UI headers inside `L0`/`L1`; **never scan, edit, or commit `obj-lua/` or `tests/obj-lua/`**.

```sh
# validation: agent-context
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
python3 tools/agent/check_refactor_completion.py --wp
python3 tools/agent/check_project_metadata.py
```

### 4. PR Contract & Responsible Human

Every PR must name a real human GitHub account as `Responsible human` (AI tools carry zero responsibility) and fill in `Documentation impact`, `Related CCB-Docs PR`, `Affected documentation IDs`, and `Generated reference impact`. See [Responsible human](../contributing/responsible-human.md) and [Core Development Guide](../contributing/core-dev-guide.md).

---

## Track C: Assets & Crowdin Localization

**For**: Tilesets, soundpacks, fonts, SDL3 GPU shaders, and multi-language translation.

- **Localization (zero C++ build)**: CCB uses **Crowdin** and the modular **`CCB-Translations` repo (21 split `.pot` files, 25 locales)**; legacy Transifex is retired. See [Localization & Crowdin Guide](../contributing/localization.md).
- **Tilesets & fallbacks**: [Tilesets](../resources/tiles.md).
- **Sound & music**: [Sound & soundpacks](../resources/sound.md).
- **Fonts & Unicode fallback**: [Fonts](../resources/fonts.md).
- **SDL3 / SDL_GPU shaders**: [SDL3 shaders](../resources/shaders.md) (compiling `data/shaders/*.frag` to `spv,dxil,msl` via `tools/build_shaders.py`).
