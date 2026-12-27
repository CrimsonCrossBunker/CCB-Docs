---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.debugging-and-testing
title: Debugging Console, Hot Reload, LuaLS & Automated Testing
language: en
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- src/legacy_frontends/debug_console.cpp
- src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
- src/legacy_frontends/imgui/debug_console_lua_tab.cpp
- src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
- src/domains/systems/lua_error_log.h
- src/domains/systems/lua_error_log.cpp
- tools/lua_api/mod_sdk.py
- src/session/headless_main.cpp
source_symbols:
- LUA_ERROR_NOTIFY
- tab_hooks_view
- tab_lua_view
- tab_lua_errors_view
- requires_full_data_reload
- --list-hooks
- compare-release
source_queries: []
source_fingerprint: e4632b00ff8fc55c00faf983251f62eb592bb643072770682ab6808159a2e050
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 41b6961a237f39ca3eb43264b97af284d17846f3da967f7d05c49b5b082ead8c
prerequisites:
- mods.dialogue-and-mapgen
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids:
- lua-sdk
- lua-mod-load
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/debugging-and-testing/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/debugging-and-testing/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/debugging-and-testing/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/debugging-and-testing/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/debug_console.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/debug_console.cpp
- path: src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
- path: src/legacy_frontends/imgui/debug_console_lua_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_lua_tab.cpp
- path: src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
- path: src/domains/systems/lua_error_log.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/lua_error_log.h
- path: src/domains/systems/lua_error_log.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/lua_error_log.cpp
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/mod_sdk.py
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.debugging-and-testing%29%3A+&body=Document+ID%3A+mods.debugging-and-testing%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Debugging Console, Hot Reload, LuaLS & Automated Testing

This chapter covers the built-in debugging console, script hot reload, error notification modes, LuaLS autocomplete setup, and headless automated checks for CCB Lua Platform v1 Mods.

Paired dictionary: [Cheat Sheet: CLI & Tooling](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [Validation Quickstart](../validation/quickstart.md).

## 1. In-Game Debug Console (Three Core Lua Tabs)

Three tabs in the Debug Console are dedicated to Lua Mod development:

### `Hooks` Tab

- **Live Eval bar**: pick a target Mod `lua_State`, evaluate any expression (e.g. `1 + 2`), and optionally toggle `auto/turn` to re-evaluate each game turn.
- **Hook browser**: filter by hook ID or Mod name and inspect `slot`, `owner_mod_id`, `when_owner_mod_id`, `run_owner_mod_id`, **`Sibling Conflicts`**, **`Provider Chain`**, **`Wrappers`**, **`Listeners`**, and **`Params`**.
- **Trace integration**: click `Filter in Trace` to jump to Trace filtered to the selected hook.

### `Lua` Tab

- **Multi-line runner**: select a loaded Mod state and press `Ctrl+Enter` to run (`Ctrl+Up/Down` walks up to 50 history entries). Quick snippets (`Turn`, `Avatar`, `GC Info`, `Print Demo`) are included.
- **Display limits**: shows `print(...)` output and up to 16 return values, 1024 bytes per string, and 20 raw table fields (nested tables show type labels only; `__pairs` and `__tostring` are not invoked). These are display bounds, not script quotas.
- **Reload & health panel**: includes a **`Reload Lua Mod scripts`** button plus the collapsible **`Runtime Health & Tasks`** table (memory, handlers, hooks, pending persistent tasks, per-Mod or global `Step` / `Full` GC) and queued `avatar` / `character` turn tasks.
- **Side effects**: console edits apply immediately and do not roll back on error. Recursive execution and execution during reload are rejected.

### `Lua Errors` Tab

- **Always-on deduplicated log**: folds errors by `(mod_id, source, handler, error)` regardless of debug mode, tracking `Count` plus first/last turn.
- **Filter & export**: filter by Mod, Stage, or substring; inspect full tracebacks; export with `Copy This Error`, `Copy Report` (Markdown), `Copy JSON`, or `Clear`.
- **Badge button**: whenever errors exist, the console header and `Lua` tab show a red `Lua Errors: N` jump button.

## 2. Hot Reload

Trigger script reload from either entry point:

- **Debug menu → Game → Reload Lua Mod scripts** (searchable in debug actions).
- The **`Reload Lua Mod scripts`** button in the **`Lua`** console tab.

Hot-reload rules:

- Reload succeeds only when the **static content fingerprint (including `.data.lua` definitions) is unchanged** and no active Mod has an executing Lua call stack.
- If static definitions changed, reload fails with `requires_full_data_reload` — perform a full data/world reload or restart the game.
- A successful swap replaces registrations only; always inspect the message log and `Lua Errors` tab afterward.

## 3. Error Notification Modes (`LUA_ERROR_NOTIFY`)

Switch modes from the **Notify** combo inside `Lua Errors` or via option `LUA_ERROR_NOTIFY`:

| Option value | UI label | Behavior |
| --- | --- | --- |
| `popup` (default) | Popup alert (deduplicated) | Deduplicated popup alert |
| `notice` | Notice + console badge | Message notice + console badge |
| `silent` (also accepts `record_only`) | Record only | Log silently to `Lua Errors` |

Headless runs and automated tests never block on error popups.

## 4. LuaLS IDE Autocomplete & Static Checks

Use `tools/lua_api/mod_sdk.py` to initialize editor metadata and run static diagnostics:

```sh
# validation: lua-sdk
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
```

- `init` writes `.ccb-sdk/ccb.lua` (copied from `data/lua/types/ccb_platform_v1.d.lua`), `.ccb-sdk/version.json` (with SHA-256 digest), and `.luarc.json` (`runtime.version: "Lua 5.4"`, `workspace.library: [".ccb-sdk"]`).
- When upgrading CCB declarations, run `compare-release` to inspect added, removed, or changed signatures:

```sh
python3 tools/lua_api/mod_sdk.py compare-release /path/to/my_mod \
    --declarations data/lua/types/ccb_platform_v1.d.lua
```

- If your Mod uses `require("ccb_hooks")`, add CCB's `data/lua/types/ccb_hooks.d.lua` to your editor's `workspace.library` for hook autocomplete.

## 5. Headless Automated Testing (`ccb_headless`)

Supported `ccb_headless` options (verified against `src/session/headless_main.cpp`):

| Option | Purpose |
| --- | --- |
| `--verify-only` | Verify data and startup without advancing turns |
| `--jsonverify` | Run static data verification |
| `--check-mods [mod...]` | Discover and validate selected Mods |
| `--list-hooks [--json] [mod...]` | Print resolved Native Hooks (plain or JSON) |
| `--seed <u64>` | Seed deterministic simulation turns |
| `--turns <n>` | Advance a fixed number of turns |
| `--datadir <dir>` | Path to `data/` directory |
| `--user-dir <dir>` / `--userdir <dir>` | Path to user directory containing `mods/` |
| `--help` / `-h` | Show usage |

Common CI and local check commands:

```sh
# validation: lua-mod-load
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

```sh
# Deterministic turn run plus hook resolution export
./ccb_headless --seed 424242 --turns 50 --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --list-hooks --json my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 6. Offline Save & Translation Utilities

- **Inspect persistent saves offline** (`lua_platform_world.json` or character sidecars):
  `python3 tools/lua_api/inspect_state.py <save_file>`
- **Extract translation strings** from literal `ccb.content.text` / `plural_text` and `ccb.services.translate` / `translate_plural` calls:
  `python3 tools/lua_api/extract_translations.py <mod_dir>`

---

You have finished all 7 chapters of the CCB Lua Platform v1 progressive track! Keep the **[Mod API Dictionary Portal](../api/lua/v1/index.md)** and **[Cheat Sheet](../api/lua/v1/cheatsheet.md)** bookmarked as you build.
