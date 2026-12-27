---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.project-map
title: Project map and authority boundaries
language: en
status: active
doc_type: explanation
audiences:
- experienced-contributor
- maintainer
- mod-author
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- ai/project-map.yml
- ai/test-matrix.yml
- ai/generated-files.yml
- CMakePresets.json
source_symbols: []
source_queries:
- 'kind: project_map'
- 'kind: test_matrix'
source_fingerprint: 9af7f6cb1b7ed6017fcdf63c5fec7ad9f076118b4455b0c5e89bfefa8e943ee1
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: bdf567583c0f7176a9b73de5d9baf47c3f4ef7567866b54a252806f6044ec2d2
prerequisites:
- home
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: project-context
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/project-map/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/project-map/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/project-map/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: ai/generated-files.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/generated-files.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.project-map%29%3A+&body=Document+ID%3A+architecture.project-map%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Project Map and Authority Boundaries

Think of this page as the repository floor directory. It answers three practical questions: **where your change belongs, which folders are off-limits, and which check to run afterward.**

For the shortest offline summary, read root `AGENTS.md`. Machine-readable routing and test definitions live in `ai/project-map.yml` and `ai/test-matrix.yml`.

## 1. Find the Right Folder by Task

| What you are working on | Where to look | Keep in mind |
| --- | --- | --- |
| Gameplay (characters, items, combat, maps, vehicles, crafting) | `src/domains/<domain>/` (19 domains) | Pass explicit `WorldRuntime&` or context; avoid globals and popups |
| Multi-turn activities (crafting, repair, item transfers) | `src/activities/` | Route prompts through `ChoiceSession` instead of modal dialogs |
| World runtime, turn loop, or command dispatch | `src/sim/` | Must stay free of UI headers and compile into standalone tests |
| Shared status codes or cross-layer message formats | `src/core/`, `src/protocol/` | Keep the bottom layer dependency-free |
| New Lua engine APIs or script loader fixes | `src/scripting/lua_platform/` | Keep `data/lua/types/ccb_platform_v1.d.lua` in sync |
| Multiplayer sync, replay, debug bridge, or headless entry | `src/session/` | Connects pure rules to frontends and external tools |
| Windows, menus, shaders, input, or audio | `src/legacy_frontends/` | Terminal text UIs are frozen/retired |
| Mods or Lua type declarations | `data/lua/`, `data/mods/`, `tools/lua_api/` | All new gameplay uses `require("ccb")`, never EOC |
| Engine configs or passive static JSON | `data/core/`, `data/json/` | Fonts, colors, keybindings, and static compatibility data |
| Fast unit or integration tests | `tests/standalone/`, `tests/` | Run `< 3s` standalone tests first, then widen as needed |
| Build presets and Android project | `CMakeLists.txt`, `CMakePresets.json`, `android/` | CMake + Ninja is the primary local workflow |
| Boundary checks and repo metadata | `tools/agent/`, `ai/` | Never bypass checks or hand-edit generated files |

## 2. Two Hard Do-Not-Cross Zones

1. **Do not add new files under root `src/`**: Keep only entry and shared build files (`main.cpp`, `item.h`, `version.cpp`, `resource.rc`, `lang_stats.inc`, `prefix.h.in`, `version.cmake`). Place new code inside `src/domains/` or its matching layer folder.
2. **Never scan, read, modify, or commit `obj-lua/` or `tests/obj-lua/`**: Those paths are strictly forbidden for all searches, indexing, and commits.

## 3. Trace an Unknown Bug in 4 Steps

1. Start from an observable symptom, Lua symbol, command type, or test name.
2. Run a narrow `rg` search inside `src/domains/<domain>/`, `src/sim/`, or `src/scripting/lua_platform/`—skip `obj-lua/`.
3. Check `ai/generated-files.yml` before editing so you update source contracts instead of generated outputs.
4. Validate from narrowest to widest (standalone test -> headless/Lua contract -> integration test), then run the metadata checks below.

## 4. Which File Wins When Docs Disagree?

This page is a map, not the runtime spec:

- **Runtime behavior**: `src/` and `tests/`.
- **Build & packaging**: `CMakeLists.txt`, `src/CMakeLists.txt`, `CMakePresets.json`, and `.github/workflows/` (legacy `Makefile` and `.vcxproj` stay active for existing CI matrix jobs; see [Build Overview](../build/overview.md)).
- **Lua & message contracts**: `data/lua/types/ccb_platform_v1.d.lua`, `data/lua/reference/ccb_platform_api_v1.json`, and `src/protocol/`.

## 5. Check Metadata and Gate Scripts

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 -m unittest discover -s tools/agent -p 'test_*.py'
```

- The first command checks that routing tables, test matrices, and documentation metadata match.
- The second runs unit tests for the boundary-check scripts themselves.

<details>
<summary>All 19 `src/domains/` subdirectories</summary>

`camp/`, `character/`, `combat/`, `computer/`, `crafting/`, `creatures/`, `dialogue/`, `game/`, `iexamine/`, `items/`, `iuse/`, `map/`, `missions/`, `movement/`, `npc/`, `savegame/`, `systems/`, `vehicles/`, `worldgen/`.

</details>
