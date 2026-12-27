---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.common-tasks
title: Common Development & Mod Tasks
language: en
status: active
doc_type: reference
audiences:
- new-contributor
- experienced-contributor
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
- CMakePresets.json
- src/CMakeLists.txt
- tools/agent/check_arch_boundaries.py
- tools/agent/check_ui_blocking.py
source_symbols:
- cataclysm-tiles
- ccb_headless
- check_arch_boundaries
source_queries:
- src/domains/
- CMakePresets.json
source_fingerprint: f34e5dec0121562c74e45d5b390c89b3fbfd17d4a4f54c1d15a37faa9794d458
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4a0c7c0d4abc9577cf7597509d86bc5fa63e763c63807a00c125cc66e4198145
prerequisites:
- getting-started.first-contribution
depends_on:
- architecture.project-map
- validation.quickstart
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/common-tasks/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/common-tasks/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/common-tasks/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/common-tasks/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: ai/test-matrix.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/test-matrix.yml
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.common-tasks%29%3A+&body=Document+ID%3A+getting-started.common-tasks%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Common Tasks Cheat Sheet

No need to memorize the repo layout. Pick the card below to see where to edit, which doc to open, and the first command to run.

> Before editing a subsystem, read the nearest `AGENTS.md` along that path so you don't miss local rules.

## 1. Add items, events, or Lua API bindings

- **Write a Lua Mod**: check `data/lua/types/ccb_platform_v1.d.lua` and [Modding Tutorials](../mods/index.md).
  - First check: `mod_sdk.py check` → `cataclysm-tiles --check-mods <mod>` → `ccb_headless --verify-only`.
- **Edit core `*.data.lua` static data**: look in `data/json/*.data.lua` and `data/mods/dda/mod.lua`.
  - First check: `--check-mods` and `ccb_headless --verify-only`.
- **Add a new C++ binding for Lua**: edit `src/scripting/lua_platform/` and update `data/lua/types/ccb_platform_v1.d.lua`.
  - First check: `python3 -m unittest discover -s tools/lua_api -p 'test_*.py'`.

## 2. Change character, map, or UI code

- **Gameplay rules / simulation**: lives in `src/domains/<domain>/` and `src/sim/`. Start with `ctest --test-dir out/standalone` and `check_arch_boundaries.py --check`.
- **Desktop window shell (SDL3 / ImGui)**: lives in `src/legacy_frontends/` (see [UI Platform Matrix](../platforms/ui.md)). Rebuild with `cmake --build --preset dev-fast --target cataclysm-tiles`.
- **Port a feature from CDDA / CBN**: split multi-thousand-line files into `< 800`-line domain modules first, strip `g->` / `avatar` / blocking popups / EOC, then run boundary checks and tests.

## 3. Fix build errors or add tests

- **Build failed**: check `CMakePresets.json` to make sure you used the right preset, then re-run just the failing target instead of rebuilding everything.
- **Test a logic change**: put pure logic in `tests/standalone/` (`< 3s`), and test gameplay flows with `ccb_headless` seeded runs or `.lua` tests. See [Testing Strategy](../validation/testing.md).

## 4. Update translations, assets, or docs

- **Tilesets, fonts, sounds, or shaders**: see `data/shaders/`, `data/font/`, and [Tilesets](../resources/tiles.md). Rebuild shaders with `tools/build_shaders.py`.
- **Translate game text**: follow [Localization & Crowdin Guide](../contributing/localization.md). When changing extractors, run `tools/lua_api/extract_translations.py` and `lang/validate_pot.py`.
- **Edit this docs site**: update `docs-catalog.yml` and both languages, then run `scripts/generate_catalog.py --check` and `scripts/build_site.py --strict`.

> **Retired paths**: EOC (`effect_on_condition`), Lua v5 / `game.*`, SDL2, and Transifex are gone—do not add new configs or tests for them.

## 30-Second Pre-PR Checklist

1. Clean diff: no unrelated edits, no hand-edited generated files, no credentials, and nothing under `obj-lua/`.
2. Real human GitHub handle in `Responsible human`, plus a one-line summary.
3. Testing split honestly into **Passed / Failed / Not run** with the exact commands and presets.
4. `Documentation impact` fields filled in; if you added translatable strings, follow [PR translation rules](../contributing/localization.md) (do not hand-edit `lang/po/*.po`).

Next: [Experienced Contributor Index](experienced-index.md) · [Project Map](../architecture/project-map.md) · [Validation Quickstart](../validation/quickstart.md).
