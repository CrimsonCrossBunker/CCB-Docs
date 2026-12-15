---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.character
title: Character subsystem
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
- api-user
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/character/character.h
- src/domains/character/character.cpp
- src/domains/character/player_session_state.h
- src/domains/character/player_control.h
- src/domains/savegame/character_component_codec.h
- tests/character_modifier_test.cpp
source_symbols:
- 'class Character : public Creature, public visitable'
- struct PlayerSessionState
source_queries: []
source_fingerprint: bc581a68ff5252071c5dc93e0fd0ddffbcad3150e682facf1409bd3f1a51b983
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a7253eaac2c3619a804cc89b62dc98a6a10023acae0171871c033f3f3a61e34e
prerequisites:
- architecture.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-character
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/character/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/character/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/character/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/character/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.h
- path: src/domains/character/character.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.cpp
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: src/domains/character/player_control.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_control.h
- path: src/domains/savegame/character_component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/savegame/character_component_codec.h
- path: tests/character_modifier_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/character_modifier_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.character%29%3A+&body=Document+ID%3A+cpp.character%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Character subsystem

## Responsibilities

`Character` (`src/domains/character/character.h`) is CCB's **isomorphic native humanoid actor model** shared by players and NPCs. Built atop `Creature`, it manages attributes, 12 body parts, traits, skills, needs, worn apparel, item access, crafting knowledge, and activities. Legacy `class avatar` has been retired: player-specific session data lives in `PlayerSessionState` (`src/domains/character/player_session_state.h`), and possession/observer state lives in `player_control_registry` / `player_control_modes`.

## Entry points

- Core declarations: `src/domains/character/character.h`, `src/domains/character/character.cpp`
- Session & control state: `src/domains/character/player_session_state.h`, `src/domains/character/player_control.h`, `src/sim/control/player_control_modes.h`
- Focused domain splits: `src/domains/character/char_*.cpp`, `character_attire*.cpp`, `consumption*.cpp` (`<= 800` line soft limit)
- Persistence & component schemas: `src/domains/savegame/character_component_codec.h`, `src/domains/savegame/savegame_json.cpp`

## Data ownership

Each `Character` owns its mutable actor fields and persistent `character_id`, associating explicitly with its owning `WorldRuntime` via `world()` without touching global `map`, `vehicle`, or `g->`. Player-only fields (`local_player_id`, `map_memory`, `points_of_interest`, `follower_ids`, `daily_calories`) belong to `PlayerSessionState`; immutable trait and profession definitions belong to frozen `ContentDatabase`.

## Dependencies

Depends on `Creature`, item/pocket traversal, effects, mutations, `player_activity`, recipes, `WorldRuntime&`, and `ChoiceSession`. Domain files must never include `src/legacy_frontends/` headers or invoke blocking popups.

## Lifecycle

Constructed actors receive defaults in `initialize`, bind control through `player_control_registry`, and step during `TurnScheduler`'s `actor_turns` phase. Interactive choices query `ChoiceSession::query_active` with `ChoiceSpec` and yield `CommandResult::need_choice` when unanswered.

## Invariants

- `character_id` remains stable across reloads and control handoffs.
- Inventory, apparel, and trait mutations invalidate derived attribute and encumbrance caches.
- Never reintroduce `avatar` subclasses, global `get_avatar()`, or blocking `uilist`/`popup` calls.

## Extension points

- Prefer **Lua Platform v1** (`require("ccb")`, `ccb.content.*`, `ccb.services.characters`) for gameplay extensions; **EOC has been removed**.
- Place new C++ logic in focused files under `src/domains/character/` taking explicit `(WorldRuntime&, ...)` rather than fattening `character.h`.

## Serialization

Scalar character components use versioned `component_schema` descriptors in `src/domains/savegame/character_component_codec.h` alongside `savegame_json.cpp`. `PlayerSessionState` persists player-session records while transient caches remain unserialized.

## Validation

Run standalone control tests and focused character integration cases:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "player_control_modes|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[character]" --rng-seed 20261207
```

## Performance

Per-turn processing is a hot path. Avoid repeated full-inventory scans or eager derived cache rebuilds inside tight loops.

## CCB differences

CCB replaced upstream's `class avatar` hierarchy with isomorphic `Character` + `PlayerSessionState` + `player_control_registry` and removed EOC hooks. Any upstream port must first split logic cleanly and route interactive choices through `ChoiceSpec`.
