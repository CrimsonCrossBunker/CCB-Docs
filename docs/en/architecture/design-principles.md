---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: architecture.design-principles
title: Design Principles and Core Extension Contracts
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
- src/protocol/command.h
- src/sim/world/world_runtime.h
- src/sim/world/content_database.h
- src/sim/world/choice_session.h
- src/sim/world/component_codec.h
- src/sim/scripting/script_hook_registry.h
- src/domains/character/player_session_state.h
- tools/agent/check_arch_boundaries.py
- tools/agent/check_sim_link_wall.py
- tools/agent/check_ui_blocking.py
source_symbols:
- class WorldRuntime
- struct ContentDatabase
- struct ChoiceSpec
- class ChoiceSession
- class IScriptHookRegistry
- struct PlayerSessionState
source_queries: []
source_fingerprint: fcc6218b9627bae41871ad546fdf3fc8ff8793d4e8cf10d94868d16ef517ef5b
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 219319b3a2260cae5f97e160ab6f6a2c4a07b742f1538db094cfe640bec0399a
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: design
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/design-principles/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/architecture/design-principles/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/architecture/design-principles/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/protocol/command.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/protocol/command.h
- path: src/sim/world/world_runtime.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/world_runtime.h
- path: src/sim/world/content_database.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/content_database.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/choice_session.h
- path: src/sim/world/component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/component_codec.h
- path: src/sim/scripting/script_hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/scripting/script_hook_registry.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: tools/agent/check_arch_boundaries.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_arch_boundaries.py
- path: tools/agent/check_sim_link_wall.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_sim_link_wall.py
- path: tools/agent/check_ui_blocking.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/agent/check_ui_blocking.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28architecture.design-principles%29%3A+&body=Document+ID%3A+architecture.design-principles%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Design Principles and Core Extension Contracts

Rules are easier to grasp when you see the bug they prevent. Below are **four side-by-side bad-vs-good comparisons** showing why CCB enforces its current architecture.

## Principle 1: Pass the World Explicitly—Never Grab Globals

Older code reached silently for global `g->` or `get_map()`. Running two worlds side by side for tests or multiplayer immediately caused them to stomp on each other's state.

```cpp
// Bad: depends on an implicit global world, impossible to isolate
void apply_rain( const tripoint_abs_ms &p ) {
    map &here = get_map();
    here.set_field( p, fd_water, 1 );
}

// Good: pass the owning world explicitly
void apply_rain( WorldRuntime &rt, map &here, const tripoint_abs_ms &p ) {
    rt.mutation_log().record_tile_change( p );
    here.set_field( p, fd_water, 1 );
}
```

- **`WorldRuntime &rt`** (`src/sim/world/world_runtime.h`): Owns one world's mutable state—clock, random seed, scheduler, command dispatcher, choice session, and mutation log. Two instances stay completely isolated.
- **`ContentDatabase`** (`src/sim/world/content_database.h`): Holds read-only prototypes (items, recipes, monsters). After loading, `freeze(generation)` locks it so every world can share it safely.

## Principle 2: Ask with a Choice Ticket—Never Block the Simulation

Calling a popup dialog directly inside simulation logic freezes headless tests and breaks replay and multiplayer.

```cpp
// Bad: blocks the simulation thread waiting for a dialog button
if( !query_yn( "Disassemble this item?" ) ) {
    return;
}

// Good: return a choice request without mutating state
ChoiceSpec spec = ChoiceSpec::confirm( "disassemble_ok", "Disassemble?" );
if( auto ans = ChoiceSession::consume_active( rt, spec ); !ans ) {
    return CommandResult::need_choice( spec );
}
```

- **`ChoiceSpec`** (`src/protocol/command.h`): Encodes six prompt shapes as plain data (`confirm`, `select_one`, `select_many`, `target_coord`, `integer_input`, `text_input`).
- **`ChoiceSession::consume_active` / `query_active`** (`src/sim/world/choice_session.h`): Continues immediately when an answer is present; otherwise returns `CommandResult::need_choice(spec)` so a frontend or replay queue supplies `ChoiceAnswer` and re-dispatches cleanly.
- **Automated check**: Run `python3 tools/agent/check_ui_blocking.py --check`.

## Principle 3: Use Composition & Callback Sockets Instead of Bloated Headers

Piling player-only fields into `avatar` and calling Lua directly from simulation code created huge headers and dragged scripting libraries into every unit test.

```cpp
// Bad: rules layer pulls in UI and Lua headers directly
#include "cata_imgui.h"
#include "sol/sol.hpp"
void on_hit( Character &target );

// Good: rules emit through an abstract socket mounted later by L2
void on_hit( WorldRuntime &rt, Character &target ) {
    rt.hooks().dispatch( "on_creature_melee_attacked", target );
}
```

- **Shared body, separate session state**: Players and NPCs share `Character` (`src/domains/character/character.h`). Player-only extras (`map_memory`, points of interest, follower IDs, `local_player_id`) live in `PlayerSessionState` (`src/domains/character/player_session_state.h`), while `player_control_registry` and `player_control_modes` handle possession and observer camera modes.
- **Callback inversion**: L1 defines abstract sockets `IScriptHookRegistry` (`src/sim/scripting/script_hook_registry.h`) and `IDomainScriptPort` (`src/sim/scripting/domain_script_port.h`), plus the no-op `NullScriptHookRegistry`. L2 mounts `LuaScriptHookAdapter` at runtime.
- **Keep core headers lean**: Add new logic as domain functions taking `WorldRuntime&` rather than bloating `character.h`, `item.h`, or `map.h`.

## Principle 4: One Declarative Schema for Saves, Sync, and Inspection

Maintaining separate hand-written serializers for saves, blueprints, and multiplayer invites silent drift bugs whenever a field is added.

```cpp
// Illustrative: one schema declares version, field names, and legacy aliases
// Saves, multiplayer snapshots, and inspectors all read/write from it
```

- **Locations**: L0 defines `ccb::protocol::component_schema<Record>`, L1 implements `src/sim/world/component_codec.h`, and savegames apply it in `src/domains/savegame/character_component_codec.h`.
- **Why it helps**: `schema_version_t`, `field_descriptor`, `legacy_alias`, and safe defaults keep old saves loading cleanly when fields evolve.

## 5. Four Quick Checks Before Writing Code

1. **State the observable problem**: What breaks for players or developers, and how will you verify the fix?
2. **Use Lua Platform v1 for new gameplay**: Express actions, missions, and hooks via `require("ccb")`; never reintroduce removed EOC logic.
3. **Split before growing**: If a `.cpp` file is already over 650 lines, extract one cohesive helper file before adding new branches.
4. **Keep ownership explicit**: When porting from upstream, document shared behavior vs intentional CCB differences and name a real `Responsible human` on every PR.

<details>
<summary>Automated gate commands</summary>

- `python3 tools/agent/check_arch_boundaries.py --check --strict-target`: enforces one-way includes and file line limits.
- `python3 tools/agent/check_sim_link_wall.py`: verifies `ccb_sim` carries zero unresolved frontend/audio library symbols.
- `python3 tools/agent/check_ui_blocking.py --check`: blocks modal UI calls inside simulation and domain code.

</details>
