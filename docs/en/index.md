---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: home
title: CCB Developer Documentation
language: en
status: active
doc_type: explanation
audiences:
- new-contributor
- experienced-contributor
- maintainer
- mod-author
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 180
last_human_reviewer: LYHGLYTX
source_paths:
- AGENTS.md
- GOVERNANCE.md
- ai/project-map.yml
- data/lua/LUA_FIRST_PLATFORM.md
source_symbols:
- require("ccb")
source_queries:
- 4-Layer Architecture Wall
- Authority model
- Platform v1
source_fingerprint: 7f1e6b92068944be46c3b750bd0eaf5324012200529a4d8d1431e66d050acc12
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 837b456b5e2faa6a28dab69db62d176f800959f2506b0e28a98f2f358096c43c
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: GOVERNANCE.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/GOVERNANCE.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28home%29%3A+&body=Document+ID%3A+home%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

<section class="ccb-hero" aria-label="Documentation overview" markdown="1">

Cataclysm: Cleanwater Bomb · Official Docs
{ .ccb-hero__eyebrow }

# Cataclysm: Cleanwater Bomb (CCB) Docs { .ccb-hero__title }

Want to play the game, build your own Mod, or look up an API while coding? Pick a path below and jump right in.
{ .ccb-hero__lead }

<div class="ccb-hero__actions" markdown="1">
[Start Making Mods](mods/index.md){ .ccb-btn .ccb-btn--primary }
[Browse API Dictionary](api/lua/v1/index.md){ .ccb-btn .ccb-btn--secondary }
[Getting Started](getting-started/index.md){ .ccb-btn .ccb-btn--secondary }
</div>

</section>

## Pick How You Want to Read

<div class="ccb-track-grid" markdown="1">

<div class="ccb-track-card ccb-track-card--tutorial" markdown="1">
<span class="ccb-track-badge">Learn by doing</span>

### Learn by Doing

Follow commented, runnable examples from downloading the game through all 5 groups and 20 chapters of the Mod Tutorials curriculum.

- [Getting Started: meet the game and docs](getting-started/index.md) · [Install & Troubleshoot](getting-started/install-and-run.md)
- [Mod Tutorials Hub: all 5 groups, 20 chapters & reading tracks](mods/index.md)
- [10-Minute Quickstart](mods/quickstart.md) · [Editing Vanilla & Localization](mods/editing-vanilla-and-i18n.md)
- [Items & Tools](mods/content-data-lua.md) · [Weapons & Guns](mods/weapons-guns-and-ammo.md) · [Armor & Pockets](mods/armor-and-pockets.md) · [Recipes & Building](mods/recipes-and-construction.md)
- [Stats, Skills & Actions](mods/scripting-and-services.md) · [Food, Medicine & Wounds](mods/food-medicine-and-wounds.md) · [Effects, Mutations & Bionics](mods/effects-mutations-and-bionics.md) · [Spells & Martial Arts](mods/spells-and-martial-arts.md)
- [Monsters, Loot & Hordes](mods/monsters-loot-and-hordes.md) · [Local Map & Mapgen](mods/local-map-and-mapgen.md) · [Overmap, Zones & Weather](mods/overmap-zones-and-weather.md) · [Vehicles & Orbital Space](mods/vehicles-and-space.md)
- [NPCs, Factions & Camps](mods/npcs-factions-and-camps.md) · [Dialogue Trees & Missions](mods/dialogue-and-mapgen.md) · [Menus, Canvas UI & Sound](mods/ui-canvas-and-media.md)
- [Hooks, Save State & Co-op](mods/native-hooks-and-events.md) · [Debug, Hot-Reload & Testing](mods/debugging-and-testing.md) · [Translation Guide](contributing/localization.md)

</div>

<div class="ccb-track-card ccb-track-card--reference" markdown="1">
<span class="ccb-track-badge">Quick lookup</span>

### Look Up While Coding

Already know what you want to do and just need the function name, arguments, or return value? Jump straight to it by feature.

- [API Dictionary home: browse by gameplay task](api/lua/v1/index.md)
- [How-To Guides: short copy-and-adapt recipes](api/lua/v1/cookbook/items-and-recipes.md)
- [Quick Cheatsheet](api/lua/v1/cheatsheet.md)
- [Game Events & Hooks](api/lua/v1/hooks-reference.md)
- [Gameplay Services Overview](api/lua/v1/reference/services.md)
- [Content Builders](api/lua/v1/reference/content.md)
- [A–Z Class & Function Index](api/lua/v1/reference/class-index.md)

</div>

</div>

## Jump In by Role

<div class="ccb-role-grid" markdown="1">

<div class="ccb-role-card" markdown="1">
Players & Newcomers
{ .ccb-role-card__tag }

### Players & Newcomers

New to CCB? Learn how to download, launch, install Mods, and troubleshoot crashes or missing files.

[Getting Started](getting-started/index.md) · [Install & Run](getting-started/install-and-run.md)
</div>

<div class="ccb-role-card" markdown="1">
Mod Authors
{ .ccb-role-card__tag }

### Mod Authors

No C++ compiler needed. Follow the 20-chapter Lua curriculum to build custom gear, spells, vehicles, NPC questlines, and Canvas UI panels.

[20-Chapter Tutorials](mods/index.md) · [Quickstart](mods/quickstart.md) · [Debugging & Hot Reload](mods/debugging-and-testing.md)
</div>

<div class="ccb-role-card" markdown="1">
Translators & Contributors
{ .ccb-role-card__tag }

### Translators & Contributors

You can help translate without writing code—or dive into the development guides if you want to work on the game itself.

[Translation Guide](contributing/localization.md) · [Contributing Guide](contributing/core-dev-guide.md)
</div>

</div>

## Contributing & More Resources

<div class="ccb-section-grid" markdown="1">

<div class="ccb-mini-card" markdown="1">

### Code Layout & Game Systems

- [Project Structure Overview](architecture/overview.md)
- [Design Principles & How Extensions Work](architecture/design-principles.md)
- [Subsystem Map](architecture/subsystem-map.md)
- [Characters](subsystems/character.md) · [Items & Pockets](subsystems/items.md)
- [Map & Generation](subsystems/map.md) · [Combat & Damage](subsystems/combat.md)
- [Finite Water](subsystems/water.md) · [Vehicles & Parts](subsystems/vehicles.md)

</div>

<div class="ccb-mini-card" markdown="1">

### Building & Testing

- [Building the Game from Source](build/overview.md)
- [Testing Quickstart](validation/quickstart.md)
- [How Tests Are Organized](validation/testing.md)
- [Debugging Guide](validation/debugging.md)
- [Supported Platforms](platforms/matrix.md)

</div>

<div class="ccb-mini-card" markdown="1">

### Translation, Art & Releases

- [Translation Sync Workflow](resources/translation.md)
- [Tilesets](resources/tiles.md) · [Sound & Soundpacks](resources/sound.md)
- [Fonts](resources/fonts.md) · [Shaders](resources/shaders.md)
- [Packaging](operations/packaging.md) · [Releases](operations/releases.md)
- [Security & License](governance/security-license.md)

</div>

</div>

<div class="ccb-home-note" markdown="1">
**Tip**: press `/` to search in Chinese or English, `Alt+L` to switch languages, and `Alt+I` to report an issue on the current page.
</div>
