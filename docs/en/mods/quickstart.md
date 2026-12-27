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
translation_source_fingerprint: f7d31e3f5bebae6d6daca6d2bbfefeb87ca2e4ba31063404b29284dec7e2b24f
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

Let's build something right away! One new folder and one tiny 25-line file give you your very first CCB Mod: a friendly welcome message when a new game starts, and a lucky clean-water charm that counts every time you activate it.

> **Good news**: You do **not** need a `modinfo.json` file. If a folder has a `main.lua`, CCB recognizes it as a Mod.

## 1. Create a Folder and `main.lua`

Anywhere you like (or right inside the game's `mods/` folder), create:

```text
my_first_mod/
└── main.lua
```

Paste this into `main.lua`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_welcome", function(event)
    if event and event.new_game then
        ccb.services.message("My First Mod is live!")
    end
end, 1)

ccb.runtime.handler("my_mod_use_charm", function(context)
    local uses = ccb.state.character.get("charm_uses", 0) + 1
    ccb.state.character.set("charm_uses", uses)
    context:message("The charm warms up. Wishes made: " .. uses .. ".")
    return 0
end, 1)

ccb.runtime.on("world_ready", "my_mod_welcome")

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
charm:on_use("my_mod_use_charm", "Touch the charm")
ccb.content.add(charm)
```

That's already a complete, working Mod!

### What Every Line Does

- `local ccb = require("ccb")`: Grabs the `ccb` toolbox containing every Lua feature the game offers.
- `ccb.runtime.handler("my_mod_welcome", function(event) ... end, 1)`: Gives a chunk of code the name `"my_mod_welcome"` (the `1` is a version tag for saved data later on).
  - `if event and event.new_game then`: Runs only when starting a brand-new game, so loading saves does not spam your log.
  - `ccb.services.message(...)`: Prints a welcome message in the game's message log.
- `ccb.runtime.handler("my_mod_use_charm", function(context) ... end, 1)`: Defines what happens when a player activates the charm.
  - `ccb.state.character.get("charm_uses", 0) + 1`: Reads how many times this character used the charm (defaulting to `0`), and adds `1`. This number is saved inside the character's save file!
  - `ccb.state.character.set("charm_uses", uses)`: Saves the updated counter.
  - `context:message(...)`: Tells the player using the charm what their new count is.
  - `return 0`: Tells the game this use consumes `0` extra charges.
- `ccb.runtime.on("world_ready", "my_mod_welcome")`: Tells the game, "Once the world finishes loading (`world_ready`), run `my_mod_welcome`."
- `local charm = ccb.content.Item { ... }`: Drafts a brand-new item:
  - `id`: Unique internal name across the whole game (adding your Mod's prefix prevents clashes).
  - `name` / `description`: Display name and text. Wrapping them in `ccb.content.text(...)` lets translators localize your Mod later.
  - `symbol = "*"`: The character shown in ASCII mode.
- `charm:mass_grams(25)` / `volume_ml(10)` / `price_cents(500)` / `material("steel", 1)`: Sets weight (25 g), volume (10 ml), price (500 cents), and material (steel).
- `charm:on_use("my_mod_use_charm", "Touch the charm")`: Hooks up your activation function and names the menu option.
- `ccb.content.add(charm)`: Hands the finished item to the game. If any field has a mistake, the game rejects it cleanly with an error instead of adding a half-broken item.

## 2. Add a Crafting Recipe to Try It In-Game

Paste these 10 lines at the bottom of `main.lua` so players can craft the charm from 1 `scrap` right away:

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

- `result = "my_first_charm"`: Crafting produces the charm you just created.
- `autolearn = true`: Known from turn one, no book needed.
- `recipe:component("scrap", 1)`: Costs 1 piece of `scrap`.

Drop `my_first_mod` into the game's `mods/` folder, enable it when creating a new world, craft your charm, and activate it!

## 3. Growing Bigger: Folders & Optional `mod.lua`

Once your Mod grows beyond one file, feel free to organize it however you like (folder names are up to you):

```text
my_first_mod/
├── mod.lua             -- Optional: Mod name, version, dependencies
├── main.lua            -- Entry point: events, handlers, tying files together
├── content/            -- Optional: static items, food, monsters, etc.
│   └── items.data.lua
└── runtime/            -- Optional: item effects, tasks, dialogue logic
    └── behaviour.lua
```

To show a nice title, version, and dependency list in the Mod selector, add a `mod.lua` at the root:

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("My First Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
}
```

Common fields (full list in [Entrypoint & Core](../api/lua/v1/reference/entrypoint-and-core.md)):

- `id`: Fixed Mod ID (defaults to the folder name).
- `name` / `description`: Plain string or `ccb.content.text(...)`.
- `dependencies`: List of up to 256 Mod IDs that must load before yours.
- `ordered_data_files`: Set to `true` to load `*.data.lua` files automatically in order (used in the [next chapter](./content-data-lua.md)).
- `entry`: Custom entry script path; defaults to `main.lua`.

> **Quick Lua 5.4 tip**: The first time `require` loads a file, it returns two values. If `mod.lua` forwards a definition returned by another file, wrap it in parentheses: `return (require("metadata"))` so only the first value escapes. `require("ccb")` always returns a single table, so no parentheses needed.

## Optional: Scaffold Generator & Command-Line Checks

Creating folders by hand is the easiest way to start. If you have the CCB source checkout or command-line build handy, these two helpers save time:

### Generate a Ready-Made Starter with Editor Autocomplete

From the CCB source root, run `tools/create_lua_mod.py` to create a starter folder plus VS Code / LuaLS autocomplete files (`.ccb-sdk/` and `.luarc.json`):

```sh
# validation: lua-mod-scaffold
python3 tools/create_lua_mod.py /tmp/ccb-mod-check/mods/my_first_mod --template complete
```

Helpful flags:

- `--template minimal`: creates just a tiny `main.lua`.
- `--template complete`: creates a layered template with `content/` and `runtime/` folders.
- `--no-editor`: skips `.ccb-sdk/` and `.luarc.json`.
- `--declarations <path>`: points at a specific release's `ccb_platform_v1.d.lua`.

The folder name becomes the default Mod ID, so avoid `#` or spaces.

### Quick Check Without Opening the Game (`ccb_headless`)

`ccb_headless` runs the game without a window and catches typos or loading errors in seconds:

```sh
# validation: lua-headless-verify
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

Exit code `0` means base data and `my_first_mod` loaded cleanly. Add `--seed` and `--turns` to simulate a few turns:

```sh
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

> Note: `--check-mods` checks discovery and static loading only; it does not start a new game or trigger `world_ready`. Test your welcome message and item use inside a real test world or the Debug Console.

## Companion Examples & Next Chapter

- Tiny example: `examples/complete-lua-mod/`
- Tutorial companion example: `examples/lua-tutorial-mod/`
- Lookup dictionary: [Entrypoint & Core](../api/lua/v1/reference/entrypoint-and-core.md) · [Cheat Sheet](../api/lua/v1/cheatsheet.md#entrypoint-and-mod-lua)

Next up, let's add food, weapons, monsters, and spells: **[Chapter 2: Bulk Content with `.data.lua`](./content-data-lua.md)**.
