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
source_fingerprint: 229219f0ad1880522a601385b42cfb5676edf4e05d47fa59b07a1908557d7b7d
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 429a313eb019409f9461a26528c9f51fea3d0d9b044faf346084c75127896d26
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/activities/player_activity.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/player_activity.h
- path: src/activities/activity_actor.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/activity_actor.h
- path: src/activities/activity_actor.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/activity_actor.cpp
- path: src/activities/activity_host_context.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/activities/activity_host_context.h
- path: src/sim/world/choice_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/world/choice_session.h
- path: tests/activity_tracker_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/activity_tracker_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.activities%29%3A+&body=Document+ID%3A+cpp.activities%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Activities subsystem

## Responsibilities

Activities (`src/activities/`) model multi-move and multi-turn actions. `player_activity` owns scheduling progress, targets, resume payloads, and a polymorphic `activity_actor`; sharded actor implementations own `start`, `do_turn`, pause/resume, `finish`, `cancel`, and serialization. **All interactive prompts inside activities route through non-blocking `ChoiceSpec` / `ChoiceSession`**.

## Entry points

- Core kernel & tracker: `src/activities/player_activity.{h,cpp}`, `src/activities/activity_actor.{h,cpp}`, `src/activities/activity_tracker.{h,cpp}`, `src/activities/activity_host_context.h`
- Actor definitions & shards: `src/activities/actor_defs_*.h`, `src/activities/p1_*.cpp`, `src/activities/p2_*.cpp`, `src/activities/repair_*.cpp`, `chopping_activity.*`, `travel_activity.*`
- Non-blocking prompt queue: `src/sim/world/choice_session.h` (`WorldRuntime::activity_choices()`)

## Data ownership

Isomorphic `Character` owns current and backlogged `player_activity` entries via `activity_tracker`. `player_activity` owns its cloneable `activity_actor` and stable `item_location` / target coordinates, without owning the target items or map tiles.

## Dependencies

Depends on `Character`, `activity_host_context`, `WorldRuntime&`, `ChoiceSession`, `item_location`, coordinates, `activity_type`, `WorldRuntime::DistractionSettings`, and savegame serialization. **Blocking `uilist`/`popup` calls are forbidden in `src/activities/`**.

## Lifecycle

Constructed and assigned to `Character`; `start` initializes once; `TurnScheduler` drives `do_turn`; distractions or unanswered choices pause cleanly or emit `ChoiceSpec` via `ChoiceSession::consume_active`; completion or cancellation runs `finish`/`cancel` and advances `activity_tracker`.

## Invariants

- `activity_actor::get_type()` matches its enclosing `player_activity` ID, and `clone()` preserves concrete state.
- Targets and `item_location` handles validate before every step; zero-move finish/replay paths avoid infinite loops.
- Pause, resume, and cancel keep item/resource accounting consistent (`p1_craft` rollback, `p1_reload` resume).

## Extension points

Implement new long-running tasks as focused `activity_actor` subclasses in `src/activities/` (`<= 800` lines), interacting strictly via `activity_host_context` and `ChoiceSession`, and register their deserializer.

## Serialization

`player_activity` and registered `activity_actor` classes serialize in `src/activities/activity_actor_split_deserialize.cpp` and `src/domains/savegame/`. Transient prompt queues never replace persisted actor fields.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "sim_prompts|world_runtime"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[activity]" --rng-seed 20261207
```

## Performance

Active activities evaluate turn steps and distraction checks every tick; leverage `WorldRuntime`-owned interrupt timestamps instead of full surrounding scans per micro-step.

## CCB differences

CCB isolated activities into L1 `src/activities/`, moved `activity_interrupt_poll_time_` onto `WorldRuntime`, added pause/resume and craft rollback across sharded actors, and enforces `ChoiceSpec` compliance (`U1=U2=U3=U5=0`).
