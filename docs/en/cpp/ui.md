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
source_fingerprint: 42df713e65e8f1d50c1069908a2f01c86f343964a5d6bba3fd87876bdeac96b4
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f4df8feece32591d7955645ab816fa46d835fc86c387a4ee3480aef8f3b3ff45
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/menus/ui_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/menus/ui_manager.h
- path: src/legacy_frontends/menus/ui_manager.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/menus/ui_manager.cpp
- path: src/legacy_frontends/menus/ui_helpers.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/menus/ui_helpers.cpp
- path: src/legacy_frontends/ui_prompt_hook.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/ui_prompt_hook.h
- path: src/sim/session/sim_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/sim/session/sim_session.h
- path: src/session/live_sim_session.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/live_sim_session.h
- path: tests/ui_profile_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/ui_profile_test.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28cpp.ui%29%3A+&body=Document+ID%3A+cpp.ui%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Native UI subsystem

## What it does (in 3 sentences)

In CCB, game rules and pixels live on opposite sides of a hard wall: simulation (L1) only emits a request such as "let the player pick from these three choices" (`ChoiceSpec`), while the native UI shell (L3, `src/legacy_frontends/`) draws windows, menus, graphics, and sound with **SDL3 (>= 3.4.0) and ImGui**.
L1 `sim_session` / `IViewportPresentationPort` and L2 `live_sim_session` / `ui_prompt_hook` bridge the two sides, allowing the same rules to run inside desktop windows, headless tests, and deterministic replays.
The terminal `CURSES` and `ImTui` frontends are frozen and retired and are no longer supported build targets.

## Common tasks and source entry points

- **Change screen redraw regions or base dialogs**: `src/legacy_frontends/menus/ui_manager.{h,cpp}` (`ui_adaptor` manages redraw callbacks and stack ordering), `ui_helpers.cpp`, `uilist.{h,cpp}`, and `popup.{h,cpp}`.
- **Inspect non-blocking prompts and headless hooks**: `src/legacy_frontends/menus/choice_spec_ui.cpp` (renders `ChoiceSpec` prompts) and `src/legacy_frontends/ui_prompt_hook.{h,cpp}` (lets headless, test, or automation hosts answer prompts).
- **Build new HUDs, 3D viewports, or Zeus tools**: do not add gameplay logic to the legacy frontend. Bind directly to L0 `src/protocol/ui_model.h`, L1 `src/sim/session/sim_session.h` (plus `viewport_presentation_port.h`), and L2 `src/session/live_sim_session.h` (plus `live_dialogue_session.h`).
- **Send messages or dialogs from Lua mods**: use Lua Platform v1 `ccb.services.message`, `ccb.presentation`, and `ccb.dialogue`.

## Key rules and pitfalls

- **Simulation code must never include UI headers**: `src/core/`, `src/protocol/`, `src/sim/`, and `src/session/` cannot include legacy frontend headers, and domains/activities cannot call blocking popups.
- **Keep the 5 global modal dispatch hooks intact**: `tools/agent/check_ui_blocking.py` requires `ccb::core::` `ui_prompt_hook` dispatch inside these 5 files so headless runs never hang on an unexpected dialog:
  - `src/legacy_frontends/output_modals.cpp`
  - `src/legacy_frontends/menus/popup.cpp`
  - `src/legacy_frontends/menus/uilist.cpp`
  - `src/legacy_frontends/menus/string_input_popup.cpp`
  - `src/legacy_frontends/menus/input_popup.cpp`
- **Never mutate the `ui_adaptor` stack inside `on_redraw`**: declared geometry must cover every draw call, and adding/removing adaptors during redraw breaks traversal.
- **Route shockwave and screen shake through presentation ports**: `src/legacy_frontends/sdl/shockwave.{h,cpp}` and `screen_shake.{h,cpp}` stay in L3 and receive triggers via `IViewportPresentationPort`.

## Engineering details (persistence / performance / verification)

### Ownership, dependencies, and lifecycle

- **Ownership**: stack-allocated `ui_adaptor` owns its callbacks and stack slot via RAII; renderer backends own textures and GPU buffers; `sim_session` owns read-only `ui_panel_state` snapshots while L3 emits `ChoiceAnswer` / `WorldCommand`.
- **Lifecycle**: `ui_adaptor` pushes onto the stack -> `IViewportPresentationPort` / `WorldMutationLog` invalidates dirty regions -> frame loop calls `on_redraw` -> pending `ChoiceSpec` prompts resolve through `choice_spec_ui` or `ui_prompt_hook` -> destructor pops the adaptor.
- **Rendering shells**: SDL3, ImGui, and 3D code live in `src/legacy_frontends/sdl/`, `src/legacy_frontends/imgui/`, and `src/legacy_frontends/render3d/`.

### Persistence and performance

- **Persistence**: `ui_adaptor`, window handles, and GPU textures are transient. Only explicit user preferences (`src/legacy_frontends/uistate_serialization.cpp`) are saved.
- **Performance**: avoid rebuilding large view models inside `on_redraw`; lean on sparse row caches, atlas batching, and the SDL3 GPU shader pipeline.

### Verification

```sh
# validation: cpp-tests
ctest --test-dir out/standalone --output-on-failure -R "ui_prompt_hook|sim_prompts|sim_session"
python3 tools/agent/check_ui_blocking.py --check
./out/build/linux-tiles-sounds-x64/RelWithDebInfo/cata_test-tiles "[ui]" --rng-seed 20261207
```

<details>
<summary>CCB differences from upstream</summary>

CCB quarantined legacy UI under L3 `src/legacy_frontends/`, froze and retired `CURSES` and `ImTui`, standardized on SDL3 >= 3.4.0, and added `ui_prompt_hook`, `live_dialogue_session`, and non-blocking `ChoiceSpec` routing.

</details>
