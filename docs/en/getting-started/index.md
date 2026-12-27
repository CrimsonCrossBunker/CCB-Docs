---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: getting-started.overview
title: Welcome & Getting Started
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
translation_source_fingerprint: 9ba7588c534d8ef8b85a47f9e3d39fb6c9282665c4875493f5b1ddb4762f552e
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

# Welcome to Cataclysm: Cleanwater Bomb Docs

**Cataclysm: Cleanwater Bomb (CCB)** is an open-world post-apocalyptic survival game maintained independently from *Cataclysm*, focused on smoother visuals, easier Lua modding, and streamlined localization.

Whether you want to **start playing**, **build your first Mod**, **help translate**, or **contribute C++**, pick the card that fits you below.

## Pick a Starting Card

| What you want to do | Start here | Need C++ or a compiler? |
| --- | --- | --- |
| **Player: download, launch, install Mods, fix errors** | [Install, Run & Troubleshooting](install-and-run.md) | No |
| **Mod author: create items, monsters, and stories in Lua** | [Modding Tutorials](../mods/index.md) → [Quickstart](../mods/quickstart.md) | No |
| **Translator: help localize on Crowdin** | [Localization & Crowdin Guide](../contributing/localization.md) | No |
| **Developer: compile C++ or open a PR** | [First Contribution](first-contribution.md) | Yes, basic dev tools |

## Two Halves of This Site

| Section | When to open it | What lives inside |
| --- | --- | --- |
| **Tutorials (step by step)** | Learning CCB from scratch, building your first Mod, or translating | [Getting Started](index.md) · [Modding Tutorials](../mods/index.md) · [Localization Guide](../contributing/localization.md) |
| **Dictionary (quick lookup)** | You know what you want to build and need a function, parameter, or hook | [Mod API Dictionary](../api/lua/v1/index.md) · [Cheat Sheet](../api/lua/v1/cheatsheet.md) · [Engine Hooks](../api/lua/v1/hooks-reference.md) |

> **Tip**: Follow [Modding Tutorials](../mods/index.md) once to get a tiny example running; when you forget a parameter name later, jump to [Mod API Dictionary](../api/lua/v1/index.md).

## Handy Links

- **Download the game**: [GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases)
- **Player homepage**: [crimsoncrossbunker.github.io](https://crimsoncrossbunker.github.io/)
- **Main game repo**: [CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)
- **Online translation (Crowdin)**: [cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **Translation sync repo**: [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)

> Already familiar with CDDA/CBN and want the short list of differences? Jump to [Experienced Contributor Index](experienced-index.md). If prose ever disagrees with game code, the [main repository](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb) wins—please follow our [Documentation Policy](../contributing/documentation-policy.md) to file or fix it.
