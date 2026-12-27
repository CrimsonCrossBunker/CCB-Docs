---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.overview
title: CCB Project Architecture and 4-Layer Boundary
language: en
status: active
doc_type: explanation
audiences:
- new-contributor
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
- src/CMakeLists.txt
- src/core/arch_layer.h
- src/sim/world/world_runtime.h
- tools/agent/check_arch_boundaries.py
source_symbols:
- class WorldRuntime
- LAYER_RANKS
source_queries:
- 'kind: project_map'
source_fingerprint: 6ce0bedc0d74c10d3ebce2b65dbd7652fcc2a39acc15aed705071d85c0e2f057
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c094b3e80d5301a270de8f8c626f436526cf639a3ff8a3ab292c4de688d8ab29
prerequisites:
- home
depends_on:
- architecture.project-map
- architecture.design-principles
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- agent-context
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: architecture
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: AGENTS.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/AGENTS.md
- path: ai/project-map.yml
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/ai/project-map.yml
- path: src/CMakeLists.txt
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/CMakeLists.txt
- path: src/core/arch_layer.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/core/arch_layer.h
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/world_runtime.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.overview%29%3A+&body=Document+ID%3A+architecture.overview%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# CCB Project Architecture and 4-Layer Boundary

If you are opening Cataclysm: Cleanwater Bomb (CCB) for the first time, do not try to memorize dozens of class names. Picture the engine as a tidy four-story building: basic utilities sit at the bottom, pure gameplay rules live above them, scripting and session adapters sit on the third floor, and visuals/audio live at the top.

This layout exists for one simple reason: **changing game rules should not pull in graphics libraries, making a mod should not require C++, and running tests should not need to open a game window.**

## 1. The Four Floors (Top Depends on Bottom)

One rule governs everything: **upper layers may call lower layers, never the reverse.**

```mermaid
flowchart TD
    L3["L3 Visual & Audio Shell (src/legacy_frontends/)"] --> L2
    L3 --> L1
    L2["L2 Lua Scripting & Sessions (src/scripting/, src/session/)"] --> L1
    L1["L1 Pure Gameplay Rules (src/sim/, src/domains/, src/activities/)"] --> L0
    L0["L0 Core Utilities & Messages (src/core/, src/protocol/)"]
```

| Layer | Everyday Analogy | Directories | Main Job |
| --- | --- | --- | --- |
| **L0** | Toolbox & standard forms | `src/core/`, `src/protocol/` | Status codes, forward declarations, strong IDs, and command/choice message structs |
| **L1** | Pure rules brain | `src/sim/`, `src/domains/`, `src/activities/` | Movement, combat, items, maps, weather, and multi-turn activities; builds standalone into `ccb_headless` with zero UI |
| **L2** | Script translator & session host | `src/scripting/`, `src/session/` | Connects Lua Platform v1 to rules, manages local/co-op sessions, replay, and debug bridges |
| **L3** | Visual & audio shell | `src/legacy_frontends/` | SDL3 rendering, ImGui, audio, and input; terminal `CURSES`/`ImTui` shells are frozen/retired |

- **Root `src/` is frozen**: Keep only tracked entry and build files (`main.cpp`, `item.h`, `version.cpp`, `version.cmake`, `resource.rc`, `lang_stats.inc`, `prefix.h.in`; `version.h`/`prefix.h` are build-generated). Do not add new gameplay modules directly under `src/`.
- **Automated walls**: `tools/agent/check_arch_boundaries.py` blocks reverse includes, and `tools/agent/check_sim_link_wall.py` verifies `ccb_sim` carries zero unresolved UI or audio library symbols.

## 2. Where Should I Make My Change?

| What you want to do | Go here first |
| --- | --- |
| Add items, missions, dialogue, or events in Lua | No C++ needed—start with [Lua Platform v1 Overview](../api/lua/v1/overview.md) |
| Change character, item, map, combat, or vehicle rules | **L1**: `src/domains/<domain>/` |
| Change turn stepping, world instances, or command dispatch | **L1**: `src/sim/world/` |
| Expose a new engine capability or callback to Lua | **L2**: `src/scripting/lua_platform/` (and update type declarations) |
| Change multiplayer sync, replay, or headless CLI flags | **L2**: `src/session/` |
| Change windows, menus, shaders, or sound playback | **L3**: `src/legacy_frontends/` |

## 3. Four Ground Rules to Remember

See [Design Principles and Core Extension Contracts](design-principles.md) for side-by-side bad-vs-good code comparisons. In plain terms:

1. **Keep simulation clean**: L0/L1 never include graphics, popup dialogs, or threading locks, so headless tests always stay fast and deterministic.
2. **No global world state**: Each running world owns its own `WorldRuntime`, while static definitions live in a shared read-only `ContentDatabase`.
3. **Players and NPCs share one body type**: Legacy `class avatar` is gone. Everyone is a `Character`, and player-only extras (map memory, diary) live in `PlayerSessionState`. When a rule needs player input, it yields a non-blocking `ChoiceSpec` instead of popping up a window.
4. **Rules never link Lua directly**: L1 exposes empty callback sockets (`IScriptHookRegistry` / `IDomainScriptPort`) that L2 plugs Lua into. Saves, multiplayer sync, and blueprints share versioned codecs (`component_codec`).

## 4. Scripting vs Static Data Boundaries

- **Lua Platform v1 for new gameplay**: All mods and executable content use `require("ccb")`. Legacy EOC (`effect_on_condition`) has been removed completely.
- **JSON for passive engine config**: Reserved for UI themes, fonts, keybindings, geography settings, and test fixtures.

## 5. Run the Fast Boundary Checks

After editing headers or layout files, run these two commands to catch layer violations early:

```sh
# validation: agent-context
python3 tools/agent/check_project_metadata.py
python3 tools/agent/check_arch_boundaries.py --check --strict-target
```

- `check_project_metadata.py`: verifies repository routing and governance metadata stay consistent.
- `check_arch_boundaries.py`: checks for reverse includes and oversized source files.

<details>
<summary>Underlying identifiers for engine maintainers</summary>

- `src/core/arch_layer.h` defines the L0 status struct `ccb::core::status` and `status_code`; layer precedence `LAYER_RANKS` lives in `tools/agent/check_arch_boundaries.py`.
- Modular `.cpp` files target `<= 800` lines (`1000` hard cap) and headers target `<= 600` lines; the `ccb_sim` link wall keeps simulation free of frontend symbols.
- Follow the 3-tier verification pyramid in [Testing Strategy](../validation/testing.md).

</details>
