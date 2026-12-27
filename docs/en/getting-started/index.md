---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.overview
title: Getting Started & Dual-Track Docs Guide
language: en
status: active
doc_type: tutorial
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
- README.md
- AGENTS.md
- CONTRIBUTING.md
- CMakePresets.json
source_symbols:
- cataclysm-tiles
- ccb_headless
source_queries:
- dev-fast
- dev-headless
source_fingerprint: 7768c1123bfdcbe39b2c22297783cd1b465d0879b7af98b11d5a21eb64d633cb
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9ed98984bc7c43db4a1311b1a74ef3d9a29fac135ae501fb8f13ecfe5a8bde76
prerequisites: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/getting-started/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/getting-started/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/README.md
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: CONTRIBUTING.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CONTRIBUTING.md
- path: CMakePresets.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/CMakePresets.json
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28getting-started.overview%29%3A+&body=Document+ID%3A+getting-started.overview%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Getting Started & Dual-Track Docs Guide

Welcome to the developer and creator documentation for **Cataclysm: Cleanwater Bomb (CCB)**.

CCB is an independently maintained *Cataclysm* fork built around modern engineering and creator workflows: a **4-layer unidirectional architecture (`L0–L3`)**, **`CMake + Ninja + CMakePresets.json`** builds, **SDL3 as the sole graphics and audio backend**, **`Lua Platform v1` (`require("ccb")`)** as the sole content and scripting platform, and an automated **Crowdin + `CCB-Translations`** localization pipeline. EOC (`effect_on_condition`), Lua v5/`game.*`, `SDL2`, and terminal `CURSES`/`ImTui` frontends are retired or removed.

## How This Site Works (Ren'Py-Style Dual Track)

Inspired by Ren'Py's documentation layout, this site separates step-by-step learning from exact API lookup:

| Track | When to use it | Sections |
| --- | --- | --- |
| **Track 1: Progressive Tutorials** | Starting out, building your first Mod, learning PR workflows, or translating | [Getting Started](index.md) · [Modding Tutorials](../mods/index.md) · [Contributing & Localization](../contributing/responsible-human.md) |
| **Track 2: Reference Dictionary** | Looking up exact signatures, hooks, lifecycles, engine layers, or build flags | [Mod API Dictionary](../api/lua/v1/overview.md) · [Architecture & Subsystems](../architecture/overview.md) · [Build & Validation](../build/overview.md) · [Operations & Resources](../resources/tiles.md) |

> **Tip**: If you are new to CCB modding, walk through [Modding Tutorials](../mods/index.md) first to ship a working Mod, then switch to the [Mod API Dictionary](../api/lua/v1/overview.md) whenever you need exact field or method contracts.

## Quick Entry by Role

| Your goal | Start here | C++ build needed? |
| --- | --- | --- |
| **Player / Tester**: install, launch, check mods, report crashes | [Install, Run & Troubleshooting](install-and-run.md) | No |
| **Mod Author**: add items, recipes, monsters, events, or dialogue in Lua | [Modding Tutorials](../mods/index.md) → [Quickstart](../mods/quickstart.md) | No |
| **Translator**: translate game strings on Crowdin | [Localization & Crowdin Guide](../contributing/localization.md) | No |
| **Engine Contributor**: modify C++ simulation, Lua bindings, or UI | [First Contribution (3-Track Onboarding)](first-contribution.md) → [Core Dev Guide](../contributing/core-dev-guide.md) | Yes |
| **Experienced CDDA/CBN Contributor**: see exact CCB divergences | [Experienced Contributor Quick Index](experienced-index.md) | Depends on task |

## External Links

- **Main repository**: [CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)
- **Releases**: [GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases)
- **Crowdin project**: [cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **Translation sync repo**: [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)
- **Official website (players)**: [crimsoncrossbunker.github.io](https://crimsoncrossbunker.github.io/)

> CCB-Docs explains and indexes the engine—it **never overrides repository contracts**. When prose disagrees with `Cataclysm-Cleanwater-Bomb` source, tests, schemas, or `data/lua/types/ccb_platform_v1.d.lua`, the source wins; update the docs per [Documentation Policy](../contributing/documentation-policy.md).
