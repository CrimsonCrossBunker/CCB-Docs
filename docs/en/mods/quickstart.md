---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.quickstart
title: Build Your First Mod in 10 Minutes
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
- tools/create_lua_mod.py
- data/lua/templates/minimal/main.lua
- data/lua/templates/complete/main.lua
- data/mods/Lua_First_Example/mod.lua
- src/session/headless_main.cpp
source_symbols:
- ccb.ModDefinition
- --verify-only
- --check-mods
source_queries: []
source_fingerprint: 19e31a445ffa1dd93f940109289bfa12c83eadf488744bb5300d8ba9e0a73fac
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 2950a440a08f0de8685474a23666151f6a8198a20ec4ee9645b2260467caf763
prerequisites:
- mods.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids:
- lua-mod-scaffold
- lua-headless-verify
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/quickstart/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/quickstart/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/quickstart/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/quickstart/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/create_lua_mod.py
- path: data/lua/templates/minimal/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/templates/minimal/main.lua
- path: data/lua/templates/complete/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/templates/complete/main.lua
- path: data/mods/Lua_First_Example/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/mod.lua
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.quickstart%29%3A+&body=Document+ID%3A+mods.quickstart%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Build Your First Mod in 10 Minutes

Let's build your first CCB Mod in three tiny steps: print a welcome message, create a custom charm, and save a counter every time the player touches it. Each step is only a few lines — no C++ and **no** `modinfo.json` needed.

## 1. Create a Folder & Print a Welcome Message

Anywhere you like (or straight inside the game's `mods/` folder), create:

```text
my_first_mod/
└── main.lua
```

Paste these 8 lines into `main.lua` to greet players when a new game starts:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_welcome", function(event)
    if event and event.new_game then
        ccb.services.message("My First Mod is live!")
    end
end, 1)

ccb.runtime.on("world_ready", "my_mod_welcome")
```

- `local ccb = require("ccb")` (required): grabs the `ccb` toolbox holding every Lua feature the game exposes.
- `ccb.runtime.handler(id, fn, version)`: gives a callback function a stable name.
  - `id` (string, required): unique inside your Mod, such as `"my_mod_welcome"`.
  - `fn` (function, required): code to run. Checking `event.new_game` ensures the greeting fires only on a brand-new game, not every save reload.
  - `version` (integer, optional; `1` here): tags the callback data version in case you change saved formats later.
- `ccb.services.message(text)`: shows a line in the player's message log.
- `ccb.runtime.on("world_ready", "my_mod_welcome")`: runs `my_mod_welcome` once the world finishes loading.

## 2. Create a Custom Charm Item

Append these 11 lines to `main.lua` to draft and register a lucky clean-water charm:

```lua
local charm = ccb.content.Item {
    id = "my_first_charm",
    name = ccb.content.text("lucky clean-water charm"),
    description = ccb.content.text("Your very first item, built with Lua."),
    symbol = "*",
}
charm:mass_grams(25)
charm:volume_ml(10)
charm:price_cents(500)
charm:material("steel", 1)
ccb.content.add(charm)
```

- `ccb.content.Item { ... }`: starts a draft item definition.
  - `id` (string, **required**): unique internal ID across the whole game (prefix with your Mod name to avoid clashes).
  - `name` (string or `LocalizedText`, optional): display name; defaults to `id` if omitted.
  - `description` (string or `LocalizedText`, optional): item description; **do not** pass `plural_text` here or loading will reject it.
  - `symbol` (string, optional): character shown in ASCII mode; defaults to `"?"`.
- `:mass_grams(25)` / `:volume_ml(10)` / `:price_cents(500)`: weight (g), volume (ml), and price (cents); each defaults to `0`, and `color` defaults to `"white"`.
- `:material("steel", 1)`: assigns steel material (portion 1).
- `ccb.content.add(charm)`: submits the finished item. If any field is invalid, CCB rejects it cleanly with an error instead of adding a broken item.

## 3. Add a Saved Click Counter

To count every time the player touches the charm, add these 8 lines **before** `ccb.content.add(charm)`:

```lua
ccb.runtime.handler("my_mod_use_charm", function(context)
    local uses = ccb.state.character.get("charm_uses", 0) + 1
    ccb.state.character.set("charm_uses", uses)
    context:message("The charm warms up. Wishes made: " .. uses .. ".")
    return 0
end, 1)

charm:on_use("my_mod_use_charm", "Touch the charm")
```

- `ccb.state.character.get(key, default)`: reads a saved value attached to this character; returns `0` the first time.
- `ccb.state.character.set(key, value)`: saves the updated count so it survives closing and reloading the game.
- `context:message(text)`: sends feedback to the character activating the item.
- `return 0`: tells the game this activation uses `0` extra charges.
- `charm:on_use(handler_id, label, description?, options?)`: attaches the callback and menu label. Call it before `ccb.content.add(charm)` while the draft is still open.

## 4. Add a Crafting Recipe to Try It In-Game

Paste these 12 lines at the bottom of `main.lua` so players can craft the charm from 1 `scrap`:

```lua
local recipe = ccb.content.Recipe {
    id = "my_first_charm",
    result = "my_first_charm",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 500,
    autolearn = true,
}
recipe:component("scrap", 1)
ccb.content.add(recipe)
```

- `id` (string, **required**): unique recipe ID.
- `result` (string, optional): output item ID (omit only for scripted recipes with no primary item).
- `category` / `subcategory`: crafting tab; default to `"CC_OTHER"` and `"CSC_OTHER_OTHER"`.
- `difficulty` (integer, optional, default `0`) and `duration_moves` (integer, optional, default `100`): crafting difficulty and move cost.
- `autolearn` (boolean, optional, default `true`): known right away without reading a book.
- `recipe:component(id, count, requirement?, recoverable?)`: requires 1 `scrap` (`requirement` defaults to `false`, `recoverable` defaults to `true`).

Drop `my_first_mod` into the game's `mods/` folder, enable it on a new world, craft your charm, and test it!

## 5. Growing Bigger: Folders & Optional `mod.lua`

Once your Mod grows beyond one file, split it however you like (folder names are up to you):

```text
my_first_mod/
├── mod.lua             -- Optional: Mod name, version, dependencies
├── main.lua            -- Entry point: events, handlers, wiring files together
├── content/            -- Optional: static items, food, monsters, etc.
│   └── items.data.lua
└── runtime/            -- Optional: item effects, tasks, dialogue logic
    └── behaviour.lua
```

Add an optional `mod.lua` at the root for a nicer Mod-list title, version, and dependency order:

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("My First Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
}
```

- `id` (optional): fixed Mod ID; defaults to the folder name (1–256 bytes, no `#`).
- `name` / `description` (optional): display name (defaults to `id`) and description (up to 4096 bytes), plain string or `ccb.content.text(...)`.
- `version` (optional): author-defined version string (1–128 bytes).
- `dependencies` (optional): up to 256 Mod IDs that must load first.
- `ordered_data_files` (optional, default `false`): set to `true` to auto-load `*.data.lua` files in order (covered in the [next chapter](./content-data-lua.md)).
- `entry` (optional, default `"main.lua"`): custom entry script path.

> **Quick Lua 5.4 tip**: The first time `require` loads a file, it returns two values. If `mod.lua` forwards a definition from another file, wrap it in parentheses: `return (require("metadata"))` so only the first value escapes. `require("ccb")` always returns one table.

## Optional: Scaffold Generator & Command-Line Checks

If you have the CCB source checkout or command-line binary handy, these helpers save time:

### Generate a Starter with Editor Autocomplete

From the CCB source root, run `tools/create_lua_mod.py` to generate folders plus VS Code / LuaLS autocomplete files (`.ccb-sdk/` and `.luarc.json`):

```sh
# validation: lua-mod-scaffold
python3 tools/create_lua_mod.py /tmp/ccb-mod-check/mods/my_first_mod --template complete
```

- `--template minimal`: creates just a minimal `main.lua`.
- `--template complete`: creates layered `content/` and `runtime/` examples.
- `--no-editor`: skips `.ccb-sdk/` and `.luarc.json`.
- `--declarations <path>`: points at a specific release's `ccb_platform_v1.d.lua`.

### Quick Check Without Opening a Window (`ccb_headless`)

`ccb_headless` checks discovery and loading in seconds without opening a game window:

```sh
# validation: lua-headless-verify
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

Exit code `0` means base data and `my_first_mod` loaded cleanly. To simulate 20 turns with a fixed seed:

```sh
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

> Note: `--check-mods` checks discovery and static loading only; it does not start a world or trigger `world_ready`. Test your greeting and charm activation inside a real world or the Debug Console.

## Companion Examples & Next Chapter

- Tiny example: `examples/complete-lua-mod/`
- Tutorial companion example: `examples/lua-tutorial-mod/`
- Dictionary lookup: [Entrypoint & Core](../api/lua/v1/reference/entrypoint-and-core.md) · [Cheat Sheet](../api/lua/v1/cheatsheet.md#entrypoint-and-mod-lua)

Next up, let's add items, food, weapons, monsters, and spells one small block at a time: **[Chapter 2: Bulk Content with `.data.lua`](./content-data-lua.md)**.
