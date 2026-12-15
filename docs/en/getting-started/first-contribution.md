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
- linux-tiles-sounds-x64
- ccb_platform_v1.d.lua
source_fingerprint: 5a5bede6d0e2a97b694107fd8a7885817fd76b86f174157950a8762732e139c8
authority: governance
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 15273f5f98f3c0a9d67de6180b8f491813fb806ea8a0fac5d220bd758e6dba29
prerequisites: []
depends_on:
- contributing.responsible-human
redirect_from: []
supersedes:
- getting-started.how-you-can-help
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/AGENTS.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CONTRIBUTING.md
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/CMakeLists.txt
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tools/lua_api/mod_sdk.py
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/ai/test-matrix.yml
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.first-contribution%29%3A+&body=Document+ID%3A+getting-started.first-contribution%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# First Contribution (3-Track Onboarding)

CCB splits newcomer onboarding into three clear tracks. You do not need to learn the entire C++ codebase first, and you do not need to compile the C++ engine to write a Lua Mod. Pick your track and run only its matching minimal validation.

---

## Track A: Lua Mod Author (Zero C++ Build Required)

**For**: Adding items, recipes, monsters, spells, mutations, missions, NPC dialogue, event logic, or worldgen.

CCB uses **Lua Platform v1** (`require("ccb")`) as its sole native content and scripting language. `modinfo.json`, Lua v5, `game.*`, and `effect_on_condition` (EOC) are gone.

### 1. Scaffold a Mod & Configure Editor Autocomplete

A minimal Mod needs only a root `main.lua`. Using the repository scaffolder also creates `.luarc.json` and `.ccb-sdk/ccb.lua` (a read-only snapshot of `data/lua/types/ccb_platform_v1.d.lua`) for VS Code / LuaLS completion:

```sh
python3 tools/create_lua_mod.py /path/to/my_mod --template complete
```

To add the SDK snapshot to an existing Mod folder:

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
```

An optional `mod.lua` returns `ccb.ModDefinition { id = "my_mod", name = ..., version = "0.1.0", dependencies = { "dda" } }`; if omitted, the directory name becomes the Mod ID and `main.lua` is the default entry point.

### 2. Static Diagnostics & Runtime Verification

Run static LuaLS diagnostics (if `lua-language-server` is installed) and verify loading with the real game or headless executable:

```sh
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_mod
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
```

Continue to [Lua Platform v1: zero to running](../api/lua/v1/overview.md) and [Two-Stage Lifecycle & Architecture](../api/lua/v1/lifecycle-and-architecture.md).

---

## Track B: C++ Engine Contributor

**For**: Simulation rules, engine architecture, native Lua bindings, frontend UI, or C++ bug fixes.

### 1. Authoritative Build: CMake + Ninja + CMakePresets.json

`CMakePresets.json` is the sole authoritative build system. Key targets include the graphical binary `cataclysm-tiles`, the pure-simulation headless runner `ccb_headless`, and the fast standalone suite `tests/standalone/`:

```sh
cmake --list-presets
cmake --preset linux-tiles-sounds-x64
cmake --build out/build/linux-tiles-sounds-x64 --target cataclysm-tiles
cmake --build out/build/linux-tiles-sounds-x64 --target ccb_headless
cmake -S tests/standalone -B out/standalone -G Ninja
cmake --build out/standalone && ctest --test-dir out/standalone --output-on-failure
```

### 2. 4-Layer Architecture & Hard Rules

Before editing source files, read the root `AGENTS.md` and the nearest nested `AGENTS.md` (routed via `ai/project-map.yml` and `ai/test-matrix.yml`):

- **4-Layer Unidirectional Wall**: `L0` (`src/core/`, `src/protocol/`) -> `L1` (`src/sim/`, `src/domains/`, `src/activities/`, zero UI, links into `ccb_sim`) -> `L2` (`src/scripting/`, `src/session/`) -> `L3` (`src/legacy_frontends/`).
- **Hard Bans**: Never use `g->` or blocking modals (`uilist`/`popup`) in `L1`; never add new files to root `src/`; **never scan, edit, or commit `obj-lua/`**.
- **Metadata & Architecture Gates**:

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check
python3 tools/agent/check_ui_blocking.py --check
```

### 3. PR Contract & Responsible Human

Every PR must name a real human GitHub account as `Responsible human` (AI tools carry no responsibility) and fill in `Documentation impact`, `Related CCB-Docs PR` (`None` if none), `Affected documentation IDs`, and `Generated reference impact`. See [Responsible human](../contributing/responsible-human.md) and [Core development guide](../contributing/core-dev-guide.md).

---

## Track C: Assets, Audio, Shaders & Localization

**For**: Tilesets, soundpacks, fonts, SDL_GPU shaders, and Gettext translations.

- **Tilesets & Fallbacks**: [Tileset guide](../resources/tiles.md) (`looks_like`, `mod_tileset`, atlas structure).
- **Sound & Music**: [Sound & soundpack guide](../resources/sound.md) (plus Mod-relative paths for `ccb.presentation.play_sound`).
- **Fonts**: [Fonts guide](../resources/fonts.md).
- **SDL3 / SDL_GPU Shaders**: [SDL3 shaders guide](../resources/shaders.md) (compiling `data/shaders/*.frag` to `spv,dxil,msl` via `tools/build_shaders.py`).
- **Localization & Gettext `.po`**: [Translation workflow](../resources/translation.md); mark translatable Lua text with `ccb.content.text(...)` / `ccb.content.plural_text(...)` or `ccb.services.translate(...)` for extraction via `tools/lua_api/extract_translations.py`.
