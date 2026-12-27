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
translation_source_fingerprint: 0fb0d87a2a31e31749e541bade30501ca6112779983f0736a7aa359349af9262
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

# Welcome to the Cataclysm: Cleanwater Bomb Docs

**Cataclysm: Cleanwater Bomb (CCB)** is an open-world post-apocalyptic survival game, independently maintained as a *Cataclysm* fork with smoother graphics, Lua modding, and friendlier localization.

Whether you want to **jump in and play**, **build your first Mod**, or **help translate the game**, pick the shortest path below.

## Pick a Path and Start

| What you want to do | Start here | Need C++ or compiling? |
| --- | --- | --- |
| **Download, play, install Mods, or fix crashes** | [Install, Run & Troubleshooting](install-and-run.md) | No |
| **Make items, monsters, stories, and events in Lua** | [Modding Tutorials](../mods/index.md) → [Quickstart](../mods/quickstart.md) | No |
| **Look up a function name or parameter while modding** | [Mod API Dictionary](../api/lua/v1/index.md) · [Cheatsheet](../api/lua/v1/cheatsheet.md) | No |
| **Help translate the game on Crowdin (no coding)** | [Localization & Crowdin Guide](../contributing/localization.md) | No |

## How This Site Is Organized

This site splits everything into two parts so you can pick what matches your moment:

| Part | Best when... | What's inside |
| --- | --- | --- |
| **Tutorials (step by step)** | You are new to CCB, want to build a working Mod from scratch, or want to help translate | [Getting Started](index.md) · [Modding Tutorials](../mods/index.md) · [Localization Guide](../contributing/localization.md) |
| **Dictionary (quick lookup)** | You already know what you want to do and just need the exact function name, options, or event | [Mod API Dictionary](../api/lua/v1/index.md) · [Cheatsheet](../api/lua/v1/cheatsheet.md) · [Event Hooks](../api/lua/v1/hooks-reference.md) |

> **Tip**: If this is your first Mod, follow [Modding Tutorials](../mods/index.md) to get a small working example running first. Whenever you forget a function name later, hop over to the [Mod API Dictionary](../api/lua/v1/index.md) to look it up.

## Helpful Links

- **Download the game**: [GitHub Releases](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/releases)
- **Player website**: [crimsoncrossbunker.github.io](https://crimsoncrossbunker.github.io/)
- **Main game repo**: [CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb)
- **Translate online (Crowdin)**: [cataclysm-cleanwater-bomb](https://crowdin.com/project/cataclysm-cleanwater-bomb)
- **Translation sync repo**: [CrimsonCrossBunker/CCB-Translations](https://github.com/CrimsonCrossBunker/CCB-Translations)

## Want to Help Modify the Source Code?

If you plan to compile the game locally, edit the C++ engine, or already know CDDA/CBN and want to see what CCB changed, head to these developer guides:

- **First code PR / local build**: [First Contribution](first-contribution.md) → [Core Dev Guide](../contributing/core-dev-guide.md)
- **Coming from CDDA/CBN?**: [Experienced Contributor Quick Index](experienced-index.md)
- **Deep dives into internals & packaging**: [Architecture Overview](../architecture/overview.md) · [Build Guide](../build/overview.md) · [Tiles & Assets](../resources/tiles.md) · [Responsible Human Policy](../contributing/responsible-human.md)

> If a doc page ever disagrees with the actual game code, the [main game repository](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb) wins. Feel free to open an issue or send a fix following [Documentation Policy](../contributing/documentation-policy.md).
