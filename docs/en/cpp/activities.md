---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.activities
title: Activities subsystem
language: en
status: active
doc_type: reference
audiences:
- experienced-contributor
- maintainer
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 120
last_human_reviewer: LYHGLYTX
source_paths:
- src/activities/player_activity.h
- src/activities/activity_actor.h
- src/activities/activity_actor.cpp
- src/activities/activity_host_context.h
- src/sim/world/choice_session.h
- tests/activity_tracker_test.cpp
source_symbols:
- class activity_actor
- class ChoiceSession
source_queries: []
source_fingerprint: abb27eeae3407ded61ffc27a43e0b0d7e89a34d94fad492821aedc2900dd61ce
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 061d6fa4a799cd7df4d7f7d893f94b89ce2945b363a1e326d61d47c00a5b2df6
prerequisites:
- cpp.character
depends_on: []
redirect_from: []
supersedes:
- cpp-activities
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-activities
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/activities/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/activities/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/activities/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/activities/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/activities/player_activity.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/player_activity.h
- path: src/activities/activity_actor.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/activity_actor.h
- path: src/activities/activity_actor.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/activity_actor.cpp
- path: src/activities/activity_host_context.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/activities/activity_host_context.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/world/choice_session.h
- path: tests/activity_tracker_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/activity_tracker_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.activities%29%3A+&body=Document+ID%3A+cpp.activities%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Activities subsystem

## What it does (in 3 sentences)

Reading, crafting, chopping trees, hauling loot, and repairing cars cannot finish in a single instant—the Activities subsystem acts as their "progress bar and pause button."
It breaks every long task into four clear steps: **start working -> deduct progress each turn -> pause and ask the player when interrupted or needing input -> resume or cancel**.
Crucially, "asking the player" never blocks the simulation thread inside a modal popup; prompts queue through non-blocking `ChoiceSpec` / `ChoiceSession` so singleplayer UI, multiplayer, and headless replay share one path.

## Common tasks and source entry points

- **Inspect the activity skeleton and queue**: `src/activities/player_activity.{h,cpp}` (tracks remaining moves, targets, and the polymorphic `activity_actor`), `activity_actor.{h,cpp}` (`start`, `do_turn`, `finish`, `canceled`), `activity_tracker.{h,cpp}` (current and queued activities on a character), and `activity_host_context.h`.
- **Edit a specific long action**: concrete actors live in focused files under `src/activities/`, such as `p1_craft.cpp` (crafting), `p1_reload.cpp` (reloading), `repair_activity*.cpp`, `chopping_activity.*`, and `travel_activity.*`, with structs grouped in `actor_defs_*.h`.
- **Wire up "pause and ask the player"**: the non-blocking queue lives in `src/sim/world/choice_session.h`, accessed via `WorldRuntime::activity_choices()` and `ChoiceSession::consume_active`.

## Key rules and pitfalls

- **Never call blocking dialogs in `src/activities/`**: this is L1 simulation code. Calling `uilist` or `popup` directly breaks multiplayer and replay; emit a `ChoiceSpec` and wait for the next `ChoiceAnswer`.
- **Re-validate targets on every step**: the player might have dropped or moved an item while paused. Validate `item_location` and coordinates before touching them in `do_turn`.
- **Prevent zero-move infinite loops**: zero-move dispatches must be bounded (for example, `zero_move_dispatches` in `actor_defs_zone_multi.h`) so an activity cannot spin forever inside one turn.
- **Keep type IDs, `clone()`, and resource ledgers consistent**: `activity_actor::get_type()` must match the enclosing `player_activity` ID, `clone()` must copy full state, and pause/cancel must keep inventory accounting intact (`p1_craft` rolls back `old_step`, `p1_reload` keeps resume state).
- **Pending prompts are not save fields**: unanswered items in `ChoiceSession` are transient and never replace persisted `activity_actor` fields.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and adding new activities

- **Ownership**: isomorphic `Character` owns current and queued `player_activity` entries through `activity_tracker`. `player_activity` owns its cloneable `activity_actor` and target references (`item_location` / coordinates), not the underlying items or map tiles.
- **Dependencies**: `Character`, `activity_host_context`, `WorldRuntime&`, `ChoiceSession`, `item_location`, coordinates, `activity_type`, and `WorldRuntime::DistractionSettings`.
- **Adding a new long action**: subclass `activity_actor` in a focused file under `src/activities/` (`<= 800` lines), talk only through `activity_host_context` and `ChoiceSession`, and register its deserializer.

### Persistence and performance

- **Persistence**: `player_activity` and registered `activity_actor` classes serialize in `src/activities/activity_actor_deserialize.cpp` and `src/domains/savegame/`.
- **Performance**: distraction checks run every tick of an active task; reuse `WorldRuntime`-owned interrupt poll timestamps instead of scanning all nearby monsters and fields per micro-step.

### Verification

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_prompts|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[activity]" --rng-seed 20261207
```

<details>
<summary>CCB differences from upstream</summary>

CCB isolated activities into L1 `src/activities/`, moved `activity_interrupt_poll_time_` onto `WorldRuntime`, added pause/resume and crafting rollback guards, and routed all activity prompts through non-blocking `ChoiceSpec` (`U1=U2=U3=U5=0`).

</details>
