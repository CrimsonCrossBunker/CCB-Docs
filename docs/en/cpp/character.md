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
source_fingerprint: c7f05d0bb304870aa4b663aec57fb145f0185d4ebab06c586b1e77c43ca289b1
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a5145c0de9186a2087ac571cc487fefe07b35c3fe1d4033d27483bd9101af637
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character.h
- path: src/domains/character/character.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character.cpp
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: src/domains/character/player_control.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_control.h
- path: src/domains/savegame/character_component_codec.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/savegame/character_component_codec.h
- path: tests/character_modifier_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/character_modifier_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.character%29%3A+&body=Document+ID%3A+cpp.character%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Character Subsystem

## What it does (in 3 sentences)

`Character` is the unified model shared by both players and NPCs: stats, 12 body parts, traits, skills, needs, gear, crafting knowledge, and active activities all live here. The retired player-only `class avatar` is gone, and data that belongs only to a player's active session (such as map memory, points of interest, follower IDs, and the daily calorie diary) lives in `PlayerSessionState`. That lets co-op or control handoffs switch who drives a body without disturbing its identity or equipment.

## Common tasks and source entry points

| What you want to change | First two files to open |
| --- | --- |
| Core fields and methods on actors | `src/domains/character/character.h`, `src/domains/character/character.cpp` |
| Player-session data (map memory, followers, local ID) | `src/domains/character/player_session_state.h`, `src/domains/character/player_control.h` |
| Attire, consumption, and split domain helpers | `src/domains/character/char_*.cpp`, `character_attire*.cpp`, `consumption*.cpp` |
| Adding saved fields & legacy save defaults | `src/domains/savegame/character_component_codec.h`, `src/domains/savegame/savegame_json.cpp` |

- For gameplay extensions, prefer Lua Platform v1 (`ccb.content.*`, `ccb.services.characters`). For a higher-level overview, see the [Character Subsystem Guide](../subsystems/character.md).

## Core rules and pitfalls

- **No player singletons in simulation code**: never call `get_avatar()` or global `g->`; pass `WorldRuntime&` explicitly (or access via `world()`).
- **Keep choices non-blocking**: `TurnScheduler` advances actors in `actor_turns`. When user input is required, suspend with `ChoiceSpec` / `ChoiceSession` and return `CommandResult::need_choice` instead of blocking popups.
- **Keep `character_id` stable**: swapping control must not rewrite identity or gear ownership; invalidate derived stat and encumbrance caches whenever gear or traits change.
- **Do not bloat `character.h`**: place new C++ helpers in focused files under `src/domains/character/` (soft cap: 800 lines).

## Full engineering details (persistence / performance / verification)

- **Ownership**: `Character` owns mutable actor state and persistent `character_id`; `PlayerSessionState` holds `local_player_id`, `player_map_memory`, `points_of_interest`, `follower_ids`, and `calorie_diary`; control mapping belongs to `player_control_registry` / `player_control_modes`; immutable definitions live in `ContentDatabase`.
- **Persistence**: scalar component fields serialize through `character_component_codec.h` (currently `CHARACTER_COMPONENT_SCHEMA_VERSION = 32U`) and `savegame_json.cpp`; transient caches and pointers are never saved.
- **Performance**: per-turn character updates sit on a hot path; avoid full inventory scans or redundant derived-cache rebuilds.
- **Verification**:

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "player_control_modes|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[character]" --rng-seed 20261207
```
