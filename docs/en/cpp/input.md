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
source_fingerprint: ac4ae3978ce5847b5f9cab72c507cc60b98a84498ab15dc373407fa0c69753f0
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8dd3f57043bb58a7f9f48c705e29d25ff7868b1b979ab61f614d06cbc476db22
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/legacy_frontends/input/input.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/input/input.h
- path: src/legacy_frontends/input/input.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/input/input.cpp
- path: src/legacy_frontends/input/input_context.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/input/input_context.h
- path: src/legacy_frontends/input/input_context.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/input/input_context.cpp
- path: src/session/input_replay.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/input_replay.h
- path: src/session/command_router.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/command_router.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.input%29%3A+&body=Document+ID%3A+cpp.input%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Input subsystem

## Responsibilities

Input and action routing spans L3 (`src/legacy_frontends/input/`), L2 (`src/session/`), and L0 (`src/protocol/`): `input_manager` loads/saves keybindings and normalizes platform events (keyboard, mouse, gamepad, Android touch); `input_context` translates events into semantic action IDs; L2 `command_router` and `input_replay` convert intents and recordings into typed `WorldCommand` / `ChoiceAnswer` envelopes routed to L1 `CommandDispatcher`.

## Entry points

- L3 input & contexts: `src/legacy_frontends/input/input.{h,cpp}`, `src/legacy_frontends/input/input_context.{h,cpp}`, `action_dispatch.{h,cpp}`, `handle_action.cpp`
- L2 replay & routing: `src/session/input_replay.{h,cpp}`, `src/session/command_router.{h,cpp}`
- L0 protocol contracts: `src/protocol/command.h`, `src/protocol/commands.h`, `src/protocol/play_commands.h`

## Data ownership

`input_manager` owns global binding tables; scoped `input_context` instances own accepted action sets and transient input modes; recording/replay state lives in `input_replay` (`CATA_REPLAY 2` + `PROFILE_SEED`). Simulation code never owns raw hardware key events.

## Dependencies

L3 `input` depends on SDL3/Android backends, keybinding JSON, localized action names, and `live_sim_session`. In reverse, **L1 `src/sim/`, `src/domains/`, and `src/activities/` must never include `input.h` or call `get_input_event()`** (enforced by `check_arch_boundaries.py`).

## Lifecycle

Loads default and user keybindings -> UI opens a scoped `input_context` -> normalizes `input_event` into semantic actions or `ChoiceAnswer` -> dispatches via `dispatch_interactive_command` / `CommandDispatcher::dispatch` -> resets local mode when `input_context` leaves scope.

## Invariants

- Action IDs are stable strings; handled actions are explicitly registered on the active context.
- Interactive replay consumes `ChoiceSession` answers in FIFO order and honors cancellation (`is_cancelled` / ESC) without pre-replay state mutations.
- `CATA_REPLAY 2` runs deterministically in standalone tests without a full game UI build.

## Extension points

Add new semantic actions to the narrowest `input_context` and update default bindings; encapsulate gameplay mutations as typed L0 `WorldCommand` handlers in `CommandDispatcher` rather than mutating simulation state directly inside `handle_action.cpp`.

## Serialization

User keybinding overrides persist via `input_manager::save` in config storage rather than world saves; scoped contexts, queued events, and timeouts are transient.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "input_replay_protocol|command_framework"
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[input]" --rng-seed 20261207
```

## Performance

Input latency is user-visible; avoid per-event full scans of global action tables or blocking poll loops inside redraw callbacks.

## CCB differences

CCB isolated input files in L3 `src/legacy_frontends/input/`, placed `input_replay` and `command_router` in L2 `src/session/`, routed SP/MP/replay actions through `dispatch_interactive_command` and `ChoiceSpec`, and retired legacy `CURSES` input paths.
