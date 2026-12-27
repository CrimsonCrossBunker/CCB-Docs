---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.input
title: Input subsystem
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
- src/legacy_frontends/input/input.h
- src/legacy_frontends/input/input.cpp
- src/legacy_frontends/input/input_context.h
- src/legacy_frontends/input/input_context.cpp
- src/session/input_replay.h
- src/session/command_router.h
source_symbols:
- class input_manager
- class input_context
source_queries: []
source_fingerprint: dd6ac07d635c20910ce698004d15d166657ef2da0199fb38d3cec10dbb4579bc
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3b0b9545a2f14337a14023b821ac29cf2a0828a9b1a56db167ba63a74ac527ff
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
risk_group: cpp-input
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/input/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/input/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/input/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/input/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/input/input.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input.h
- path: src/legacy_frontends/input/input.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input.cpp
- path: src/legacy_frontends/input/input_context.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input_context.h
- path: src/legacy_frontends/input/input_context.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input_context.cpp
- path: src/session/input_replay.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/input_replay.h
- path: src/session/command_router.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/command_router.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.input%29%3A+&body=Document+ID%3A+cpp.input%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Input subsystem

## What it does (in 3 sentences)

The Input subsystem translates every player action into a command the simulation understands: **key press or touch -> `input_context` maps it to a semantic action -> converted into a replayable `WorldCommand` or `ChoiceAnswer` -> executed by `CommandDispatcher`**.
Because of that pipeline, simulation code never needs to know whether input came from a keyboard, gamepad, Android touchscreen, or headless replay file—the same recording reproduces the same outcome everywhere.
Mod authors normally do not need this page; come here when adding hotkeys, adjusting input contexts, or debugging replay mismatches.

## Common tasks and source entry points

- **Change keybindings or active screen actions**: L3 `src/legacy_frontends/input/input.{h,cpp}` (`input_manager` loads/saves global bindings and normalizes platform events) and `input_context.{h,cpp}` (maps raw events to semantic action IDs).
- **Trace how an action reaches the simulation**: `src/legacy_frontends/input/action_dispatch.{h,cpp}`, `handle_action.cpp`, `action_world.cpp`, and `action_menus.cpp` (forwards interactive actions via `dispatch_interactive_command`).
- **Inspect recording, replay, or command definitions**: L2 `src/session/input_replay.{h,cpp}` (`CATA_REPLAY 2` with `PROFILE_SEED`) and `src/session/command_router.{h,cpp}`; L0 commands live in `src/protocol/command.h`, `commands.h`, and `play_commands.h`.

## Key rules and pitfalls

- **L1 simulation must never read hardware input**: `src/sim/`, `src/domains/`, and `src/activities/` cannot include `input.h` or call `get_input_event()`; `tools/agent/check_arch_boundaries.py` enforces this rule.
- **Wrap new gameplay changes as commands**: register new semantic actions on the narrowest `input_context` and send gameplay mutations through an L0 `WorldCommand` in `CommandDispatcher` instead of mutating world state directly inside `handle_action.cpp`.
- **Keep action IDs stable**: action IDs are stable semantic strings, and every handled action must be registered on its active context.
- **Honor FIFO consumption and cancellation**: replaying or re-entering `ChoiceSession` consumes answers strictly in FIFO order and honors cancellation (`is_cancelled` / `ESC`) so stale state never leaks or mischarges move costs.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and lifecycle

- **Ownership**: `input_manager` owns global bindings; scoped `input_context` owns the active screen's accepted action set and temporary input mode; L2 `input_replay` owns recording/replay state.
- **Lifecycle**: load default and user bindings at startup -> open a scoped `input_context` -> normalize platform events into `input_event` and resolve actions or `ChoiceAnswer` -> dispatch via `dispatch_interactive_command` / `CommandDispatcher::dispatch` -> reset local mode when leaving scope.
- **Dependencies**: L3 input depends on SDL3/Android event backends, keybinding JSON, localized labels, and `live_sim_session`.

### Persistence and performance

- **Persistence**: user keybinding overrides save via `input_manager::save` in the config directory, never inside world saves. Scoped contexts, queued events, and timeouts are transient.
- **Performance**: input latency is user-visible; avoid full scans of global action tables per key press and never block inside redraw callbacks to poll input.

### Verification

The `CATA_REPLAY 2` protocol runs standalone without a graphical UI.

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "input_replay_protocol|command_framework"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[input]" --rng-seed 20261207
```

<details>
<summary>CCB differences from upstream</summary>

CCB isolated input files in L3 `src/legacy_frontends/input/`, placed `input_replay` and `command_router` in L2 `src/session/`, and unified singleplayer, multiplayer, and replay input through `dispatch_interactive_command` and `ChoiceSpec`.

</details>
