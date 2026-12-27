---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: platforms.ui
title: UI platform matrix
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
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- src/legacy_frontends/menus/ui_manager.h
- src/legacy_frontends/input/input_context.cpp
- src/legacy_frontends/sdl/sdltiles.h
- android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidUiMode.java
- src/legacy_frontends/sdltiles.cpp
- data/lua/LUA_FIRST_PLATFORM.md
source_symbols:
- class ui_adaptor
- android_ui_mode::is_new_ui_build()
source_queries: []
source_fingerprint: 5715d814da90f8e8e0d5af2a27a42679cad3ce0ab0d260f9bea7e22a457c01ed
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ddbc2524aeaeb1be461b63456e158a5f83a49d997beab2557fde3ed3dcdfce12
prerequisites:
- cpp.ui
- cpp.input
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- cpp-tests
- android-unit
- lua-contract
api_version: null
deprecated: false
deprecation_replacement: null
risk_group: platforms-ui
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/ui/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/ui/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/platforms/ui/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/platforms/ui/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/menus/ui_manager.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/menus/ui_manager.h
- path: src/legacy_frontends/input/input_context.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/input/input_context.cpp
- path: src/legacy_frontends/sdl/sdltiles.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdl/sdltiles.h
- path: android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidUiMode.java
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/android/app/src/main/java/com/crimsoncrossbunker/cataclysmcb/AndroidUiMode.java
- path: src/legacy_frontends/sdltiles.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/sdltiles.cpp
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28platforms.ui%29%3A+&body=Document+ID%3A+platforms.ui%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Multi-Platform UI: How Desktop, Android, and Lua Share One Model

CCB keeps game rules separate from drawing: **simulation emits semantic actions and view data, and each platform frontend renders them.** Every UI change must state which paths were actually tested.

## 1. Active UI Paths

| Path | Responsibility | Evidence to Collect |
| --- | --- | --- |
| SDL3 tiles | Desktop rendering, shaders, and recovery | GPU backend (`SDL_GPU_DRIVER`), shaders, recovery |
| Desktop native UI | `ui_adaptor` & `input_context` hosted on SDL3 | Resize/redraw and input actions |
| Lua UI / ImGui | Lua Platform v1 panels & native ImGui | API contract, actions, native fallback |
| Android | Java touch HUD, text input, SDL3 native core | Device/API, UI mode, orientation, touch mapping |
| Terminal (frozen/retired) | Legacy `CURSES` / `ImTui`, historical only | Not an active build target |

## 2. Five Rules Every UI Path Shares

1. Keep semantic action IDs stable even when labels change.
2. Convert between cell and pixel coordinates only at explicit boundaries.
3. Rebuild layout before redrawing after any resize.
4. Invalidate GPU resources whenever the renderer is recreated.
5. Never assume fixed byte or glyph widths—localized strings and fallback fonts must remain usable in narrow viewports.

## 3. Run the Matching Check

Desktop UI test:

```sh
# validation: cpp-tests
ctest --test-dir out/build/dev-tests --output-on-failure -R "ui_profile"
```

Android HUD unit tests:

```sh
# validation: android-unit
cd android && ./gradlew test
```

Lua UI contract checks:

```sh
# validation: lua-contract
python3 -m unittest discover -s tools/lua_api -p 'test_*.py'
```

## 4. Accessibility and Failure Evidence

- **Accessibility**: Keep focus visible, action names clear, status readable without relying on color alone, strong contrast, and full keyboard usability.
- **Coverage**: Test keyboard navigation, confirm/cancel, resize, narrow viewports, and translated text. For renderer or coordinate changes, note software/OpenGL/GPU backend, integer scale, and viewport (linking an SDK does not prove device input or audio worked).
- **Evidence**: Record route, mode, resolution/scale, locale, input device, screenshot or clip, and the first relevant lines of `debug.log`. Treat captures as temporary evidence—do not commit personal keybindings or device layouts without review.
