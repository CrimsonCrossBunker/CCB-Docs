---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.debugging-and-testing
title: Debug, Hot-Reload & Testing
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
translation_source_fingerprint: 196c375f7fcf2428b27cb355554220371b78c83ea3d4dc6908c40e72e67ac882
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

# Debug, Hot-Reload & Testing

Nothing slows modding down like restarting the entire game over a typo, or guessing what went wrong inside a player's save file. CCB ships a complete authoring and verification workflow from your editor all the way to automated CI:

1. **In your editor**: `tools/lua_api/mod_sdk.py` wires LuaLS autocomplete and static type checking directly into VS Code so typos surface as you type.
2. **Inside a live game**: the Debug Console runs snippets inside your Mod's VM, deduplicates tracebacks, inspects cross-Mod hook ownership, and hot-reloads scripts in place.
3. **Offline and headless**: `inspect_state.py` audits saved Mod state without launching the game, `ccb_headless` runs deterministic multi-turn checks without a window, and standalone `.lua` unit tests verify pure gameplay logic in milliseconds.

Reference links: [Cheat Sheet: CLI & Tooling](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [Service Return Values & Pitfalls](../api/lua/v1/reference/services-contracts.md) · [Validation Quickstart](../validation/quickstart.md) · [3-Tier Testing Pyramid](../validation/testing.md).

---

## Editor Autocomplete Setup

Every CCB Lua function, option table, and return type is declared in `data/lua/types/ccb_platform_v1.d.lua`. Install the **Lua** extension (`sumneko.lua` / `lua-language-server`) in VS Code, then run `tools/lua_api/mod_sdk.py` to attach full autocomplete to your Mod folder:

```sh
# validation: lua-sdk
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
```

Running `init` writes three editor-only files inside your Mod folder (the game itself binds its built-in C++ `ccb` module directly and **never** loads `.ccb-sdk/`):

- `.ccb-sdk/ccb.lua`: a snapshot of `ccb_platform_v1.d.lua` so LuaLS resolves `local ccb = require("ccb")` automatically.
- `.ccb-sdk/version.json`: records `schema_version = 1`, `platform_version = 1`, `lua_version = "5.4"`, and the SHA-256 checksum of the pinned declarations.
- `.luarc.json`: configures `"runtime.version": "Lua 5.4"`, `"workspace.library": [".ccb-sdk"]`, and `"workspace.ignoreDir": [".ccb-sdk"]`. If `.ccb-sdk` or `.luarc.json` already exists, `init` exits cleanly without overwriting your existing editor setup.

If your Mod also calls `require("ccb_hooks")`, add CCB's `data/lua/types` directory to `workspace.library` in `.luarc.json` so `ccb_hooks.d.lua` autocompletes too:

```json
{
  "runtime.version": "Lua 5.4",
  "workspace.library": [
    ".ccb-sdk",
    "/path/to/Cataclysm-Cleanwater-Bomb/data/lua/types"
  ]
}
```

### SDK Init and Upgrades

`tools/lua_api/mod_sdk.py` provides four subcommands for setup, static diagnostics, and release upgrades:

| Subcommand & arguments | Behavior & exit code |
| --- | --- |
| `init <mod_dir> [--declarations <path>]` | Scaffolds `.ccb-sdk/` and `.luarc.json` into an existing Mod directory (defaults to the repo's `ccb_platform_v1.d.lua`). |
| `check <mod_dir> [--language-server <bin>]` | Runs `lua-language-server --checklevel=Warning` offline without starting CCB; exits `0` on zero diagnostics or `1` after printing `file:line:col` warnings and errors. |
| `compare-release <mod_dir> --declarations <path>` | Diffs your Mod's pinned `.ccb-sdk` against a newer game release's `.d.lua` and prints JSON lists of `added`, `removed`, and `changed` symbols. |
| `compare <old_mod_dir> <new_mod_dir>` | Diffs `.ccb-sdk` declaration snapshots between two Mod directories. |

Before upgrading your Mod for a new CCB release, check signature changes in one command:

```sh
python3 tools/lua_api/mod_sdk.py compare-release /path/to/my_mod \
    --declarations data/lua/types/ccb_platform_v1.d.lua
```

---

## In-Game Debug Console

Open the in-game Debug Console to find three tabs built specifically for Lua Mod development: **`Lua`**, **`Lua Errors`**, and **`Hooks`**.

### Live Runner and Health

In the **`Lua`** tab, pick any active Mod from the dropdown to run live code inside that Mod's isolated Lua state:

- **Multi-line live runner**: write a multi-line snippet and press **`Ctrl+Enter`** to execute. Browse your last **50** persisted snippets with `Ctrl+Up` / `Ctrl+Down` (or bare Up/Down on single-line inputs) and the `History` combo, or insert starter templates via `Turn`, `Avatar`, `GC Info`, and `Print Demo`.
- **Output display caps**: `print(...)` lines and `return` results render directly below the editor. To keep UI rendering snappy, output formatting caps display at **16** return values, **1024 bytes** per string, and **20** raw entries per table, while nested tables display type tags without invoking `__pairs` or `__tostring` (these are UI formatting caps only, not runtime limits).
- **Immediate side effects**: mutations executed in the console commit right away and do not roll back if a later line throws an error; re-entrant execution or running mid-reload is blocked.
- **Runtime Health & Tasks**: expand **`Runtime Health & Tasks`** to inspect each active Mod's **Lua memory footprint**, registered `Handlers`, `Hooks`, and pending persistent `Tasks`, trigger per-Mod `Step` / `Full` GC or `GC Full (All Mods)`, and inspect queued `avatar` and `character` turn tasks (`Due Turn`, `Mod`, `Handler`, `Data Keys`).

### Error Log and Alerts

Whether debug mode is toggled on or off, every load-time and runtime Lua failure records into the **`Lua Errors`** tab:

- **Signature deduplication**: CCB folds repeated failures by `(mod_id, source, handler, error)` across up to **256** unique entries, tracking `first_turn -> last_turn` and occurrence `Count` so per-turn bugs never flood the log.
- **Filtering & one-click reports**: filter by Mod, `Stage` (`source`), or free-text search across messages and tracebacks; copy via **`Copy This Error`**, **`Copy Report`** (formatted Markdown), or **`Copy JSON`**, or reset with **`Clear`**. Any active error lights up a red **`Lua Errors: N`** badge in the console header.

Control how loudly errors surface during gameplay with the **Notify** dropdown (backed by game option **`LUA_ERROR_NOTIFY`**):

| `LUA_ERROR_NOTIFY` value | Dropdown label | Gameplay behavior |
| --- | --- | --- |
| `popup` (default) | `Popup alert (deduplicated)` | Shows an alert popup the first time a unique signature occurs; suppresses repeat popups for duplicates. |
| `notice` | `Notice + console badge` | Skips popups; posts a message-log notice on counts `1`, `10`, `100`, and every `500` thereafter, plus the red console badge. |
| `silent` (also `record_only`) | `Record only` | Records quietly into `Lua Errors` without interrupting gameplay. |

> Windowless `ccb_headless` runs and automated test suites never block on error popups.

### Hook Browser and Trace

Open the **`Hooks`** tab to inspect cross-Mod hook resolution and watch live expressions:

- **One-line watch evaluator**: pick a Mod, evaluate an expression on Enter, and check `auto/turn` to recompute automatically after every game turn.
- **Cross-Mod hook browser**: search by hook ID or Mod ID to inspect `slot`, `Kind` (`action` / `query` / `event`), defining `owner_mod_id`, and resolved `when_owner_mod_id` and `run_owner_mod_id`.
- **Conflict & wrapper inspection**: when two unrelated sibling Mods both `override` the same hook, **`Sibling Conflicts`** highlights `mod_a vs mod_b -> winner_mod_id` above the full **`Provider Chain`**, **`Wrappers`**, **`Listeners`**, and parameter schema. Click **`Filter in Trace`** to jump straight to that hook's execution trace.

### Common Error Walkthroughs

Read each `Lua Errors` entry in four steps: **`Mod` → `Stage` → `Handler` → error message & line number**. Here are two classic engine diagnostics and their fixes:

**Walkthrough 1 — Passing plural text to an item `description`**

If Mod loading reports:

```text
item description does not accept plural text
```

Item `name` supports `ccb.content.plural_text(...)`, whereas `description` requires singular text. Switch `description` to `ccb.content.text(...)`:

```lua
local ccb = require("ccb")

-- Item name accepts plural_text, whereas description requires singular ccb.content.text(...)
ccb.content.define_item {
    id = "my_first_charm",
    name = ccb.content.plural_text("lucky charm", "lucky charms"),
    description = ccb.content.text("A tiny charm carved by Lua."),
}
```

**Walkthrough 2 — Caching a stale `GameHandle` across reloads or saves**

Storing a live `avatar` handle in a module-level variable and reusing it after a save load, world switch, or script hot-reload produces `stale_world` or `stale_runtime`:

```text
stale_world: GameHandle belongs to a different world generation
```

`GameHandle` values bind strictly to the runtime and world generation that issued them. Always fetch handles fresh inside each callback and guard with `:is_valid()`:

```lua
local ccb = require("ccb")

local function heal_player_safely()
    -- Fetch the avatar handle fresh inside each callback instead of caching across reloads
    local avatar = ccb.services.handles.avatar()
    if not avatar or not avatar:is_valid() then
        return
    end
    -- Restore 5 HP across every body part once handle validity is confirmed
    ccb.services.characters.heal_all(avatar, 5)
end
```

---

## Lua Hot-Reload Rules

When tuning handler logic, dialogue callbacks, or hook wrappers, reload scripts live without closing the world from either spot:

- **Debug Menu → Game → `Reload Lua Mod scripts`** (searchable in debug actions).
- The **`Reload Lua Mod scripts`** button at the top of the **`Lua`** console tab.

Behind the scenes, CCB performs an atomic four-step hot swap:

1. **Idle stack check**: verifies no reload is already running and no Mod has an active Lua stack frame (reloads cannot trigger recursively from inside a running Lua callback).
2. **Candidate preparation & static fingerprint check**: loads fresh candidate VMs for all active Mods and compares their static content fingerprint against the running world. If static definitions changed, CCB discards the candidate VMs and leaves the live session untouched.
3. **Runtime state migration**: fires `shutdown` on old runtimes, retires old-generation `GameHandle`s, map/overmap/horde tokens, open dialogue sessions, and trade quotes, and **transfers in-memory `ccb.state.world`, `ccb.state.character`, pending `ccb.tasks`, task ID counters, and RNG state** into the new runtimes.
4. **Hook re-freeze & `world_ready`**: re-runs `hooks_frozen` to rebuild `ccb_hooks` chains and dispatches `world_ready` with **`{ new_game = false, reloaded = true }`**.

### When Full Reload Applies

Use this table to know whether a change hot-reloads immediately or requires reloading the save / restarting CCB:

| What you edited | Works via Hot-Reload? | Why & what to do |
| --- | --- | --- |
| `ccb.runtime.handler`, `on`, and `hook` callback bodies | **Yes — instant** | Pure runtime behavior swap; click `Reload Lua Mod scripts` and test immediately. |
| `ccb_hooks` `run`, `when`, `wrap`, and `on` functions | **Yes — instant** | Reload re-executes `main.lua` and re-runs `hooks_frozen` to rebuild hook chains. |
| `ccb.dialogue.register_topic` / `extend_topic` dynamic callbacks | **Yes — instant** | Active dialogue sessions close cleanly; talking to the NPC again runs the new code. |
| Helper `.lua` modules loaded via `require("...")` | **Yes — instant** | Fresh Lua VMs reload all required `.lua` modules from disk. |
| `*.data.lua` files, or `ccb.content.*` items/recipes/monsters/spells/`add_update_mapgen` | **No — full reload** | Static content fingerprint changed (`requires_full_data_reload: Lua-first static content changed`); **reload the world or restart CCB**. |
| `mod.lua` metadata, active Mod list, or dependency order | **No — full reload** | Mod topology is fixed when loading the world; reload the save or start a new session. |

> **Hot-reload guard tip**: if your `world_ready` handler prints a one-time greeting or spawns starter items, add `if event and event.reloaded then return end` so hot-reloading scripts does not re-run startup side effects.

---

## Offline Save Inspection

Need to check what keys your Mod wrote into `ccb.state` or why a scheduled task has not fired yet, without launching the game? Run `tools/lua_api/inspect_state.py` against `lua_platform_world.json` or a character state snapshot file inside any save directory.

The inspector validates the JSON schema strictly in read-only mode (up to 16 MiB, executing zero Lua and never modifying the save):

```sh
# Summarize saved state keys, types, and task counts across all Mods
python3 tools/lua_api/inspect_state.py /path/to/save/lua_platform_world.json

# Print actual stored values for one Mod and inspect persisted task #3
python3 tools/lua_api/inspect_state.py /path/to/save/lua_platform_world.json \
    --mod my_first_mod --values --task 3
```

CLI flags and validation checks in `inspect_state.py`:

- `--mod <mod_id>`: filters the report to a single Mod (exits with code `2` if that Mod has no record in the snapshot).
- `--task <task_id>`: inspects one persisted task ID (**requires `--mod`**, since task IDs are scoped per Mod).
- `--limit <1..200>`: caps displayed entries per list (defaults to `20`).
- `--values`: includes actual stored scalar values and task payload values (omitted by default so key names and types can be audited cleanly).
- **Corruption detection**: flags duplicate JSON keys, non-finite floats, task IDs exceeding `last_task_id`, or out-of-range participant `stable_id`s with exact field paths and exit code `2`.

When preparing localization files for your Mod, run the companion translation extractor:

```sh
python3 tools/lua_api/extract_translations.py /path/to/my_mod
```

It scans literal `ccb.content.text`, `ccb.content.plural_text`, `ccb.services.translate`, and `ccb.services.translate_plural` calls across your Mod directory and exports translatable entries.

---

## Headless CLI Verification

`ccb_headless` runs load checks, static data validation, hook conflict audits, and deterministic turn simulations without opening a graphics window — ideal for pre-release checks and CI pipelines.

Standard Mod load check:

```sh
# validation: lua-mod-load
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

Verify startup without advancing turns, run a repeatable 50-turn simulation with a fixed seed, or dump resolved cross-Mod hooks as JSON:

```sh
# Verify world initialization and startup without advancing simulation turns
./ccb_headless --verify-only --seed 20261227 --datadir data --user-dir /tmp/ccb-mod-check/

# Advance 50 deterministic turns and export resolved hook metadata as JSON
./ccb_headless --seed 424242 --turns 50 --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --list-hooks --json my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

Complete `ccb_headless` option reference (verified against `src/session/headless_main.cpp`):

| CLI option | What it does |
| --- | --- |
| `--check-mods [mod...]` | Discovers and loads the named Mod IDs, verifying `mod.lua`, `*.data.lua`, and `main.lua` bootstrap cleanly. |
| `--verify-only` | Completes startup and world initialization checks, then exits without advancing turns. |
| `--jsonverify` | Runs full static JSON and content-definition verification. |
| `--list-hooks [--json] [mod...]` | Resolves `ccb_hooks` through `hooks_frozen` and prints ownership chains, wrappers, and sibling conflicts (pass `--json` for machine-readable JSON). |
| `--seed <u64>` | Pins the 64-bit unsigned RNG seed for repeatable worldgen and turn simulation. |
| `--turns <n>` | Advances `<n>` deterministic simulation turns and prints `seed`, `turns`, `calendar_turn`, and final avatar `pos`. |
| `--datadir <dir>` | Path to CCB's core `data/` directory. |
| `--user-dir <dir>` (or `--userdir <dir>`) | Isolated user directory containing `mods/` and scratch saves (use `/tmp/...` to keep personal saves clean). |
| `--help` / `-h` | Prints usage help and exits `0`. |

---

## Automated Lua Mod Tests

As a Mod grows — custom filter degradation math, loot tables, state machines, or `ccb.presentation.canvas` mini-games — booting the full engine on every formula tweak adds unnecessary wait time.

Follow the pattern used by CCB's own `tests/mini_doom_test.lua`: **keep pure math, state transitions, and drawing logic in plain `.lua` modules** (passing lightweight mock tables where needed), and test them directly with `lua5.4` in under 50 milliseconds.

Suppose your Mod has a pure calculation module `my_mod/logic/filter_wear.lua`:

```lua
local M = {}

-- Pure math module with no global ccb dependency; hardness defaults to 1 when omitted
function M.remaining_durability(current, liters, hardness)
    assert(current >= 0 and liters >= 0, "inputs must be non-negative")
    local cost = liters * math.max(1, hardness or 1)
    -- Clamp remaining filter durability so it never drops below zero
    return math.max(0, current - cost)
end

return M
```

Write a standalone `my_mod_test.lua` script with `assert(...)` checks covering normal inputs and edge cases:

```lua
-- Prepend the Mod folder to package.path so lua5.4 can load pure modules offline
package.path = "/path/to/my_mod/?.lua;" .. package.path
local wear = require("logic.filter_wear")

-- Verify normal wear, zero-floor clamping, and nil hardness fallback
assert(wear.remaining_durability(100, 12, 2) == 76, "standard wear mismatch")
assert(wear.remaining_durability(10, 20, 3) == 0, "durability must clamp at zero")
assert(wear.remaining_durability(50, 5, nil) == 45, "default hardness should be 1")

print("MY_MOD_UNIT_TESTS_PASSED")
```

Chain pure Lua unit tests, LuaLS static type checks, and `ccb_headless` engine verification into a fast three-step pre-release check:

```sh
lua5.4 /path/to/my_mod_test.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
./ccb_headless --check-mods my_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

- `lua5.4` verifies pure formulas, state transitions, and UI primitive budgets in milliseconds;
- `mod_sdk.py check` confirms every `ccb.*` call matches current Platform type signatures;
- `ccb_headless` proves your static data, frozen hooks, and live runtime callbacks load and run cleanly inside the real C++ engine.

---

Congratulations — you have completed the CCB Modding Tutorial series! Keep the **[Mod API Portal](../api/lua/v1/index.md)**, **[Cheat Sheet](../api/lua/v1/cheatsheet.md)**, and **[Hooks & Events Dictionary](../api/lua/v1/hooks-reference.md)** handy as you build your own Mods.
