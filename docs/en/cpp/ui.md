---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: cpp.ui
title: Native UI subsystem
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
- src/legacy_frontends/menus/ui_manager.h
- src/legacy_frontends/menus/ui_manager.cpp
- src/legacy_frontends/menus/ui_helpers.cpp
- src/legacy_frontends/ui_prompt_hook.h
- src/sim/session/sim_session.h
- src/session/live_sim_session.h
- tests/ui_profile_test.cpp
source_symbols:
- class ui_adaptor
- class sim_session
- class live_sim_session
source_queries: []
source_fingerprint: 2a4b6b6c1685a1610c7e38c11a711feb7ab44bee381d3cb625e167ea923eb924
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4ae8ec67aa3f2acf4d39908ebe7869e6674bb1dce0aa9d72d6bd0bf96f880a06
prerequisites:
- architecture.overview
depends_on:
- cpp.input
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: cpp-ui
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/ui/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/ui/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/cpp/ui/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/cpp/ui/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/legacy_frontends/menus/ui_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/menus/ui_manager.h
- path: src/legacy_frontends/menus/ui_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/menus/ui_manager.cpp
- path: src/legacy_frontends/menus/ui_helpers.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/menus/ui_helpers.cpp
- path: src/legacy_frontends/ui_prompt_hook.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/legacy_frontends/ui_prompt_hook.h
- path: src/sim/session/sim_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/sim/session/sim_session.h
- path: src/session/live_sim_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/session/live_sim_session.h
- path: tests/ui_profile_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/tests/ui_profile_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.ui%29%3A+&body=Document+ID%3A+cpp.ui%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Native UI subsystem

## Responsibilities

The native UI subsystem is quarantined in **L3 (`src/legacy_frontends/`)**, coordinating the screen region stack (`ui_adaptor`), SDL3 + ImGui rendering, audio, menus, and prompt dialogs. All simulation interactions cross the boundary via L0 `ChoiceSpec`, L1 `sim_session` / `IViewportPresentationPort`, and L2 `live_sim_session` / `ui_prompt_hook`, keeping L1 simulation strictly free of UI headers. Terminal `CURSES` and `ImTui` frontends are frozen/retired.

## Entry points

- L3 window & menu primitives: `src/legacy_frontends/menus/ui_manager.{h,cpp}`, `src/legacy_frontends/menus/ui_helpers.cpp`, `uilist.{h,cpp}`, `popup.{h,cpp}`
- Headless & ChoiceSpec prompt bridge: `src/legacy_frontends/ui_prompt_hook.{h,cpp}`, `src/legacy_frontends/menus/choice_spec_ui.cpp`
- SDL3 & 3D render shells: `src/legacy_frontends/sdl/`, `src/legacy_frontends/imgui/`, `src/legacy_frontends/render3d/`
- Decoupled L0/L1/L2 contracts: `src/protocol/ui_model.h`, `src/sim/session/sim_session.h`, `src/sim/session/viewport_presentation_port.h`, `src/session/live_sim_session.h`, `src/session/live_dialogue_session.h`

## Data ownership

Stack-allocated `ui_adaptor` instances own their resize/redraw callbacks and stack membership via RAII; renderer backends own textures and buffers; user preferences live in `uistate`; simulation-side `ui_panel_state` snapshots belong to `sim_session` while L3 reads snapshots and emits `ChoiceAnswer` / `WorldCommand`.

## Dependencies

L3 depends on SDL3, ImGui, `input_context`, localization, and L0/L1/L2 session APIs. In reverse, **`src/core/`, `src/protocol/`, `src/sim/`, and `src/session/` must never include `LEGACY_FRONTEND_HEADERS`**, and L1 domains/activities never invoke modal popups.

## Lifecycle

`ui_adaptor` pushes onto the screen stack -> `IViewportPresentationPort` / `WorldMutationLog` invalidates dirty regions -> frame loop invokes `on_redraw` -> pending `ChoiceSpec` requests render via `choice_spec_ui` or resolve via `ui_prompt_hook` in headless/replay/MCP runs -> RAII teardown pops the adaptor.

## Invariants

- Declared geometry bounds every draw call; `on_redraw` never mutates the adaptor stack.
- All 5 global modal entry points (`output_modals.cpp`, `popup.cpp`, `uilist.cpp`, `string_input_popup.cpp`, `input_popup.cpp`) must retain `ccb::core::` `ui_prompt_hook` dispatch (verified by `check_ui_blocking.py`).
- `shockwave` and `screen_shake` live in L3 `src/legacy_frontends/sdl/` driven through `IViewportPresentationPort`.

## Extension points

- New HUDs, 3D viewports, or Zeus ImGui tooling **must bind to `sim_session`, `live_sim_session`, and `src/protocol/`** instead of expanding quarantined `legacy_frontends/` files.
- Lua mods emit messages and dialogs through Platform v1 `ccb.services.message`, `ccb.presentation`, and `ccb.dialogue`.

## Serialization

Adaptors, windows, and textures are transient; only explicit preferences (`uistate_serialization.cpp`) persist.

## Validation

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "ui_prompt_hook|sim_prompts|sim_session"
python3 tools/agent/check_ui_blocking.py --check
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[ui]" --rng-seed 20261207
```

## Performance

Avoid rebuilding heavy view models inside `on_redraw`; use sparse draw caches, atlas batching, and the SDL3 GPU shader pipeline.

## CCB differences

CCB quarantined legacy UI under L3 `src/legacy_frontends/`, froze/retired `CURSES` and `ImTui`, added `ui_prompt_hook` + `live_dialogue_session` + non-blocking `ChoiceSpec` routing, and standardized on SDL3 >= 3.4.0.
