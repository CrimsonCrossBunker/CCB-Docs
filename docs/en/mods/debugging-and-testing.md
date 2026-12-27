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
translation_source_fingerprint: 693f976d3e976ece3ff0f4522a8beaf027d2dd13cc9674ff2106bb45657edd13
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

# Debug Console, Hot Reload, Autocomplete & Testing Tools

Code not doing what you expected? Don't worry — CCB ships with an in-game Debug Console so you can inspect errors, test snippets live, and reload your scripts without restarting the game.

Lookup dictionary: [Cheat Sheet: CLI & Tooling](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [Validation Quickstart](../validation/quickstart.md).

## 1. Open the In-Game Debug Console

Once open, three tabs do almost all the heavy lifting for Mod authors:

### `Lua` Tab (Test Code & Check Health)

- **Multi-line runner**: pick your Mod and press `Ctrl+Enter` to run code (`Ctrl+Up/Down` scrolls through the last 50 history entries). Quick buttons insert `Turn`, `Avatar`, `GC Info`, and `Print Demo`.
- **Output display**: `print(...)` lines and `return` values show right underneath (up to 16 return values, 1024 bytes per string, and 20 raw table fields; nested tables show type names without running `__pairs` or `__tostring` — these are display caps only, not script quotas).
- **Reload & health panel**: click **`Reload Lua Mod scripts`** at the top; expand **`Runtime Health & Tasks`** to see each Mod's memory usage, registered handlers, hooks, pending tasks, and `Step` / `Full` GC buttons, plus queued `avatar` and `character` turn tasks below.
- **Quick note**: edits run in the console apply immediately and do not undo if a later line errors. Running recursively or during a reload is blocked.

### `Lua Errors` Tab (Read Errors)

- **Always-on deduplicated log**: whether debug mode is on or not, errors fold by `(mod_id, source, handler, error)` with a `Count` and first/last turn.
- **Filter & copy**: filter by Mod, Stage, or keyword; select an entry to read the full traceback; copy via `Copy This Error`, `Copy Report` (Markdown), `Copy JSON`, or wipe with `Clear`.
- **Red badge**: whenever errors exist, the console header and `Lua` tab show a red `Lua Errors: N` button that jumps straight here.

### `Hooks` Tab (Spot Mod Clashes)

- **One-line evaluator**: pick a Mod, type an expression like `1 + 2`, and press Enter; toggle `auto/turn` to refresh every turn.
- **Hook browser**: filter by hook ID or Mod name to inspect `slot`, `owner_mod_id`, `when_owner_mod_id`, `run_owner_mod_id`, **`Sibling Conflicts`**, **`Provider Chain`**, **`Wrappers`**, **`Listeners`**, and **`Params`**.
- **Jump to trace**: click `Filter in Trace` to follow calls to that exact hook.

## 2. How to Read an Error & Pick Notifications

Every entry in `Lua Errors` groups `(mod_id, source, handler, error)`. Check three things in order:

1. **Which Mod, file, and line** (`source` plus the line number in the error text);
2. **Which callback threw it** (`handler`);
3. **What went wrong** (for example, `attempt to index a nil value` usually means a missing nil check or forgotten `is_valid()`).

Pick how loud error alerts should be via the **Notify** dropdown in `Lua Errors` or game option `LUA_ERROR_NOTIFY`:

| Option value | UI label | What happens |
| --- | --- | --- |
| `popup` (default) | Popup alert (deduplicated) | Popup alert (does not spam duplicates) |
| `notice` | Notice + console badge | Log message + red console badge |
| `silent` (also accepts `record_only`) | Record only | Quietly records into `Lua Errors` |

Windowless runs (`ccb_headless`) and automated tests never pause on error popups.

### Troubleshooting Example 1: Plural Text Passed to `description`

If loading fails with this message (from `item_builders.cpp`), `plural_text` was passed to `description`, which only accepts singular text:

```text
item description does not accept plural text
```

Swap it to `ccb.content.text(...)`:

```lua
local charm = ccb.content.Item {
    id = "my_first_charm",
    -- Do not pass plural_text here
    description = ccb.content.text("Your very first item, built with Lua."),
}
```

### Troubleshooting Example 2: Reusing a Stale `GameHandle`

If you cache a character handle in a global variable and reuse it after reloading or switching worlds, CCB returns a `stale_world` error (from `lua_platform_handle.cpp`):

```text
stale_world: GameHandle belongs to a different world generation
```

Always fetch the live handle inside the callback and check `is_valid()` first:

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end
ccb.services.characters.heal_all(avatar, 5)
```

## 3. Hot Reload Without Restarting

After editing `main.lua` or other live scripts, reload right inside the game from either place:

- **Debug menu → Game → Reload Lua Mod scripts** (searchable in debug actions).
- The **`Reload Lua Mod scripts`** button in the **`Lua`** console tab.

Two quick rules:

- If you **only changed live script code** and nothing is mid-call, reload swaps in your new code immediately.
- If you **changed `.data.lua` static items or recipes**, the console reports `requires_full_data_reload` — reload the world or restart the game instead.
- A successful swap means the new code loaded; still glance at the message log and `Lua Errors` afterward.

## 4. Set Up VS Code Autocomplete (LuaLS)

Run `tools/lua_api/mod_sdk.py` so your editor knows every CCB function name and catches typos before you launch the game:

```sh
# validation: lua-sdk
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
```

- `init` creates `.ccb-sdk/ccb.lua` (copied from `data/lua/types/ccb_platform_v1.d.lua`), `.ccb-sdk/version.json` (with SHA-256 digest), and `.luarc.json` (`runtime.version: "Lua 5.4"`, `workspace.library: [".ccb-sdk"]`).
- When upgrading to a newer CCB release, run `compare-release` first to spot any changed function signatures:

```sh
python3 tools/lua_api/mod_sdk.py compare-release /path/to/my_mod \
    --declarations data/lua/types/ccb_platform_v1.d.lua
```

- Using `require("ccb_hooks")`? Add CCB's `data/lua/types/ccb_hooks.d.lua` to your editor's `workspace.library` too.

## 5. Automated Checks with `ccb_headless`

`ccb_headless` tests your Mod without opening a window (flags from `src/session/headless_main.cpp`):

| Option | What it does |
| --- | --- |
| `--verify-only` | Check data and startup without advancing turns |
| `--jsonverify` | Run static data verification |
| `--check-mods [mod...]` | Discover and check the listed Mods |
| `--list-hooks [--json] [mod...]` | List resolved hooks (plain text or JSON) |
| `--seed <u64>` | Fix the random seed for repeatable runs |
| `--turns <n>` | Advance a fixed number of turns |
| `--datadir <dir>` | Path to `data/` |
| `--user-dir <dir>` / `--userdir <dir>` | Path to user folder containing `mods/` |
| `--help` / `-h` | Show help |

Common commands:

```sh
# validation: lua-mod-load
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

```sh
# Repeat a 50-turn test and export resolved hooks as JSON
./ccb_headless --seed 424242 --turns 50 --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --list-hooks --json my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 6. Two Handy Helper Scripts

- **Peek inside saved Mod data offline** (`lua_platform_world.json` or character save files):
  `python3 tools/lua_api/inspect_state.py <save_file>`
- **Export translatable strings** from literal `ccb.content.text` / `plural_text` and `ccb.services.translate` / `translate_plural` calls:
  `python3 tools/lua_api/extract_translations.py <mod_dir>`

---

Congrats — you finished all 7 chapters of the CCB modding tutorials! Keep the **[Mod API Dictionary Portal](../api/lua/v1/index.md)** and **[Cheat Sheet](../api/lua/v1/cheatsheet.md)** bookmarked as you build amazing Mods.
