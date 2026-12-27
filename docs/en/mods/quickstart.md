---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.quickstart
title: 10-Minute Quickstart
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
translation_source_fingerprint: 813713bdf6b4bc17afcf0f5dc722d522d64fb7c6507f94220a17492e944afa77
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

Welcome to Lua modding in *Cataclysm: Cleanwater Bomb* (CCB). By the end of this tutorial, you will have a working Mod that prints a greeting on a new game, adds a custom clean-water charm item, counts how many times the player touches it across save reloads, and registers an autolearned crafting recipe so any fresh survivor can build it right away.

You do not need C++, a compiler, or a `modinfo.json` file — just a folder and a few short blocks of Lua 5.4 code.

## Mod Folder Layout

CCB ships with Lua Platform v1 built directly into the engine. At startup, the game scans the `mods/` directory inside both its data folder and your user save directory. Any folder containing `main.lua` or `mod.lua` is discovered automatically as a first-class Mod.

Every Mod runs inside its own isolated Lua 5.4 state:

- Variables and helper modules never collide with other active Mods.
- Every engine capability enters through `local ccb = require("ccb")`.
- Calling `require("foo.bar")` searches your Mod root first for `foo/bar.lua` or `foo/bar/init.lua`.

You can start by creating an empty folder by hand, or let the bundled scaffold generator set up folder structure and editor autocomplete for you.

### Manual Folder Setup

Inside your user directory's `mods/` folder, create a folder named `my_first_mod` with two empty files:

```text
mods/
└── my_first_mod/
    ├── mod.lua     -- Optional: display title, version, dependencies, data flags
    └── main.lua    -- Entry point: events, handlers, items, and recipes
```

Use letters, digits, or underscores in the folder name (no whitespace and no `#`). Even without `mod.lua`, a folder with `main.lua` alone is already a valid playable Mod.

### Scaffold and Autocomplete

If you have a CCB repository checkout, `tools/create_lua_mod.py` creates a clean starter directory and installs VS Code / LuaLS type declarations (`.ccb-sdk/` and `.luarc.json`) so typing `ccb.` pops up full parameter signatures and hover docs:

```sh
# validation: lua-mod-scaffold
python3 tools/create_lua_mod.py /tmp/ccb-mod-check/mods/my_first_mod --template complete
```

Supported CLI options:

- `target` (required path): destination Mod folder. Its folder name becomes the default Mod ID, and the target must not exist yet (or must be an empty directory).
- `--template minimal` (default): creates a single-file `main.lua` starter.
- `--template complete`: creates a layered starter with `main.lua`, `content/`, and `runtime/`.
- `--no-editor`: skips `.ccb-sdk/` and `.luarc.json` editor metadata files.
- `--declarations <path>`: copies `ccb_platform_v1.d.lua` from a specific CCB release or checkout.

## Writing Mod Metadata

Open `mod.lua` first so your Mod shows a friendly name, description, and dependency order in the World Creation screen. CCB evaluates `mod.lua` in a dedicated metadata sandbox before loading a world; it must return **exactly one** `ccb.ModDefinition` value:

```lua
-- Import the CCB Lua Platform v1 root table
local ccb = require("ccb")

-- Return a single ModDefinition; if id is omitted, CCB uses the folder name
return ccb.ModDefinition {
    id = "my_first_mod",
    -- Wrap display strings in ccb.content.text so translation tools can extract them
    name = ccb.content.text("My First Cleanwater Mod"),
    description = ccb.content.text("A starter lucky charm and wish counter built in 10 minutes."),
    version = "0.1.0",
    authors = { "YourName" },
    category = "content",
    -- Load base game data ("ccb") before our Mod so materials and tools exist
    dependencies = { "ccb" },
}
```

Common `ccb.ModDefinition` fields, defaults, and validation rules:

| Field | Type | Default and behavior |
| --- | --- | --- |
| `id` | `string` | Stable Mod ID (1–256 bytes, `#` forbidden); defaults to the root folder name |
| `name` | `string \| LocalizedText` | Display name in the Mod picker (1–512 bytes); defaults to `id` |
| `description` | `string \| LocalizedText` | Mod summary (up to 4,096 bytes); singular text only — plural text is rejected |
| `version` | `string` | Author-defined version string (1–128 bytes) shown in diagnostics |
| `dependencies` | `string[]` | Dense `1..N` array of up to 256 Mod IDs loaded before yours, typically `{ "ccb" }` |
| `conflicts` | `string[]` | Mod IDs incompatible with yours; prevents enabling conflicting Mods together |
| `authors` / `maintainers` | `string[]` | Dense `1..N` string arrays of author and maintainer names |
| `category` | `string` | Mod-list category ID such as `"content"`, `"rebalance"`, or `"misc_additions"` |
| `entry` | `string` | Root-relative entry script path (up to 4,096 bytes); defaults to `"main.lua"` |
| `ordered_data_files` | `boolean` | Defaults to `false`; `true` auto-loads `*.data.lua` in sorted order (see [Items, Tools & Static Data](content-data-lua.md)) |
| `data_path` | `string` | Restricts static data scanning to a subfolder; `main.lua` and `require` still resolve from root |
| `world_options` | `table` | External world option overrides (booleans, numbers, or strings) applied in Mod load order |

> **Lua 5.4 multi-return note**: The first time Lua 5.4 runs `require("some_module")`, it returns **two values** (the module table and the resolved file path). Because `mod.lua` enforces a strict single-return check, wrap any forwarded metadata module in parentheses — `return (require("metadata"))` — so only the `ModDefinition` is returned. `require("ccb")` itself always returns a single table.

## Entry Script Greeting

Every `main.lua` separates **load-time registration** from **live world execution**:

1. **Load and registration phase**: Before any world or character exists, CCB runs `main.lua` top-to-bottom. Here you register named handlers, subscribe to lifecycle or gameplay events, and stage content definitions.
2. **Live world phase**: Once a world finishes generating or loading from disk, CCB invokes your registered callbacks. Live services (printing messages, inspecting inventories, healing HP) are available inside these callbacks.

Open `main.lua` and write your opening greeting:

```lua
local ccb = require("ccb")
-- Verify the major platform version up front for clear diagnostics across upgrades
assert(ccb.platform_version == 1, "Requires CCB Lua Platform v1")

-- Register a named callback; trailing 1 sets the persisted payload schema version
ccb.runtime.handler("my_mod_welcome", function(event)
    -- Only print on a brand-new character so reloading a save does not spam the log
    if event and event.new_game then
        ccb.services.message("My First Cleanwater Mod is live!")
    end
end, 1)

-- Run "my_mod_welcome" once the world and player avatar finish initializing
ccb.runtime.on("world_ready", "my_mod_welcome")
```

Understanding every line in this block:

- `local ccb = require("ccb")`: fetches the Platform v1 root table containing `content` (static definitions), `runtime` (handlers and events), `services` (live gameplay APIs), `state` (saved data), `tasks` (turn timers), and `presentation` (menus and prompts).
- `ccb.platform_version`: integer constant `1`. Asserting it up front gives players an immediate explanation if a major platform version ever changes.
- `ccb.runtime.handler(id, callback, payload_version?)`: registers a callback under a stable string ID.
    - `id` (`string`, required): unique handler name within your Mod; prefixing with `my_mod_` keeps large projects organized.
    - `callback` (`function`, required): Lua function invoked when the event, item, or timer fires.
    - `payload_version` (`integer`, optional): schema version for persisted task payloads; pass `1` from day one so future save migrations stay effortless.
- `event.new_game`: boolean field on the `world_ready` event payload. It is `true` when starting a fresh character and `false` when loading an existing save, preventing repeated log spam on every reload.
- `ccb.services.message(text)`: appends a line to the in-game message log. **Never** call `ccb.services.*` directly at the top level of `main.lua` — at file load time no world exists yet, so all live calls belong inside handlers.
- `ccb.runtime.on("world_ready", "my_mod_welcome")`: subscribes `"my_mod_welcome"` to run as soon as the world and player avatar are ready.

## Creating Your First Item

Next, append an item definition to `main.lua` using the fluent `ccb.content.Item` builder.

Content builders are **transactional drafts**: `ccb.content.Item { ... }` opens a mutable draft (`ItemDefinition`), chained methods fill in physical properties, and `ccb.content.add(charm)` validates and commits the item in one atomic step. If any field has the wrong type or references a bad value, CCB aborts cleanly with a descriptive error instead of leaving half-built data in the registry.

```lua
-- Open a mutable item draft; item IDs share one global namespace, so prefix yours
local charm = ccb.content.Item {
    id = "my_first_charm",
    name = ccb.content.text("lucky clean-water charm"),
    description = ccb.content.text("A polished steel pendant that feels cool against your palm."),
    symbol = "*",
    color = "light_cyan",
}
-- Weight in grams (25 g) and volume in milliliters (10 ml = 0.01 L); both default to 0
charm:mass_grams(25)
charm:volume_ml(10)
-- Pre-Cataclysm and post-Cataclysm barter values in cents (500 cents = $5.00)
charm:price_cents(500)
charm:price_postapoc_cents(100)
-- Built from 1 portion of steel and marked so NPC traders prefer keeping it
charm:material("steel", 1)
charm:flag("TRADER_KEEP")
-- Seal and commit the draft atomically; charm cannot be mutated after add()
ccb.content.add(charm)
```

Key options, units, and exact defaults on `ccb.content.Item`:

- `id` (`string`, **required**): globally unique item type ID across vanilla data and all active Mods. Prefix every custom ID with your Mod slug (e.g. `my_first_`).
- `name` (`string | LocalizedText`, optional): player-facing name; defaults to `id`. Wrapping strings in `ccb.content.text(...)` marks them for translation extraction; use `ccb.content.plural_text("charm", "charms")` when singular and plural forms differ.
- `description` (`string | LocalizedText`, optional): long item examination text. Descriptions accept **singular text only** — passing `plural_text` raises a load-time error.
- `symbol` and `color` (`string`, optional): single ASCII glyph (defaults to `"?"`) and native color ID (defaults to `"white"`).
- `:mass_grams(grams)` / `:mass_milligrams(mg)`: non-negative integer weight in grams or milligrams; defaults to `0`. In the constructor table, `mass_grams` and `mass_milligrams` are mutually exclusive.
- `:volume_ml(ml)`: non-negative integer volume in milliliters (`250` ml = `0.25 L`); defaults to `0`.
- `:price_cents(cents)` / `:price_postapoc_cents(cents)`: pre-Cataclysm and post-Cataclysm barter value in cents (`500` = `$5.00`); both default to `0`.
- `:material(id, portions)`: adds an existing material ID and positive integer portion weight (`"steel", 1`). Chain multiple calls for composite items.
- `:flag(id)`: attaches a native item flag such as `"TRADER_KEEP"` or `"BELTED"`.
- `ccb.content.add(charm)`: seals and registers the draft. Once added, `charm` cannot be mutated further.

## Adding Item Use Behavior

Right now the charm can sit in a pocket, but pressing `a` (Activate) in-game does nothing yet. Let's bind a custom Lua callback that increments a per-character wish counter and saves it across sessions.

Insert these lines **before** `ccb.content.add(charm)` while the draft is still open:

```lua
-- Register the activation callback; context carries the actor, item handle, and tile coords
ccb.runtime.handler("my_mod_use_charm", function(context)
    -- Read our Mod's per-character saved counter (defaults to 0 on first press) and save +1
    local uses = ccb.state.character.get("charm_uses", 0) + 1
    ccb.state.character.set("charm_uses", uses)
    -- Print green ("good") feedback to the activating player
    context:message("The charm warms up. Total wishes made: " .. uses .. ".", "good")
    -- Return charges consumed: 0 leaves charges untouched so the charm is endlessly reusable
    return 0
end, 1)

-- Bind the registered handler ID to the item's activate menu before ccb.content.add(charm)
charm:on_use(
    "my_mod_use_charm",
    ccb.content.text("Touch the charm"),
    ccb.content.text("Brush the steel pendant and record a wish.")
)
```

How `:on_use`, `ItemUseContext`, and `ccb.state` fit together:

- **`charm:on_use(handler_id, label?, description?, options?)`**: attaches a Lua activation entry to the item's use menu (must be called before `ccb.content.add(charm)`).
    - `handler_id` (`string`, required): string ID registered via `ccb.runtime.handler` (never pass a raw function).
    - `label` (`string | LocalizedText`, optional): text shown in the `a`ctivate menu; defaults to `handler_id` when omitted.
    - `description` (`string | LocalizedText`, optional): explanation shown in the item's info panel.
    - `options` (`table`, optional): supports `{ id = "...", ammo_scale = 1 }` to override the action slot ID or pre-activation charge multiplier.
- **`context` (`ItemUseContext`)**: live activation context passed to your handler:
    - `context.character` (`GameHandle?`): generation-safe handle for the character activating the item (player or NPC, or `nil` if triggered by a map mechanism with no actor).
    - `context.item` (`GameHandle`): handle for this exact activated item instance.
    - `context.item_id` (`string`), `context.charges` (`integer`), `context.damage_level` (`integer`): item type ID, current charges, and discrete damage state.
    - `context.position` (`bub_ms` reality-bubble coordinate) and `context.item_position` (`abs_ms` absolute map-square coordinate).
    - `context:message(text, severity?)`: prints feedback for the using character when they are the player (optional severity such as `"good"`, `"warning"`, `"bad"`, or `"info"`, defaulting to neutral).
    - `context:require_wielded()`: checks that the actor currently wields this item, showing the native prompt and returning `false` otherwise.
    - `context:transform(target_item_id, active?)`: converts this exact item instance into another `ccb.services.types.id("item", "...")`.
- **Return value (charges consumed)**: returning `0` consumes zero charges so the charm stays endlessly reusable; returning a positive integer `n` deducts `n` charges from charged tools or consumables.
- **`ccb.state.character.get(key, fallback)` and `set(key, value)`**: your Mod's private per-character persistent key-value store. On first use, `"charm_uses"` does not exist yet so `get` returns `0`; after `set`, the count is written directly into the character save and survives quitting to desktop.

## Adding a Crafting Recipe

To make the charm craftable on turn 1 from 1 piece of scrap metal (or a steel chunk) using either a hammer or a rock, paste this recipe block at the very bottom of `main.lua`:

```lua
-- Open a crafting recipe draft; id usually matches the crafted result item ID
local recipe = ccb.content.Recipe {
    id = "my_first_charm",
    result = "my_first_charm",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    -- Craft time in moves: 100 moves = 1 turn (1 second at speed 100), so 500 = 5 seconds
    duration_moves = 500,
    -- autolearn defaults to true on Recipe; reversible allows disassembling back to scrap
    autolearn = true,
    reversible = true,
}
-- Consumed ingredient alternatives: 1 scrap metal OR 1 steel chunk satisfies this slot
recipe:component_any {
    { id = "scrap", count = 1 },
    { id = "steel_chunk", count = 1 },
}
-- Unconsumed nearby tool alternatives: either a hammer OR any roadside rock works
recipe:tool_any {
    { id = "hammer", count = 1 },
    { id = "rock", count = 1 },
}
-- Validate and commit the recipe
ccb.content.add(recipe)
```

Core `ccb.content.Recipe` fields, units, and builder methods:

- `id` (`string`, **required**): unique recipe ID, usually matching `result` (append a suffix like `"my_first_charm_alt"` if multiple recipes craft the same item).
- `result` (`string`, optional): crafted output item ID (omitted only for named scripted-output recipes).
- `category` / `subcategory` (`string`, optional): crafting menu tab and sub-tab; default to `"CC_OTHER"` and `"CSC_OTHER_OTHER"` when omitted.
- `skill` (`string`, optional) and `difficulty` (`integer`, optional, default `0`): primary crafting skill (`"fabrication"`) and target skill level.
- `duration_moves` (`integer`, optional, default `100`): base crafting time in **moves**. At normal speed `100`, 100 moves equal 1 second of in-game time, so `500` takes 5 seconds.
- `autolearn` (`boolean`, optional, defaults to `true` on `ccb.content.Recipe`): automatically learned once skill requirements are met. For book-only recipes, pass `autolearn = false` and chain `recipe:book("book_id", level)`.
- `reversible` (`boolean`, optional, default `false`): `true` allows disassembling the item back into recoverable components.
- `:component_any(choices)` and `:component(id, count, requirement?, recoverable?)`: consumed ingredients. `component_any` accepts a dense `1..128` list of interchangeable choices (1 `scrap` **or** 1 `steel_chunk`); `recoverable` defaults to `true`.
- `:tool_any(choices)` and `:tool(id, count)`: non-consumed tools required nearby (a `hammer` **or** any `rock`). To match by tool quality instead of specific item IDs, chain `recipe:quality("HAMMER", 1, 1)`.

## Testing and Checking Logs

Your complete starter Mod is ready — just `mod.lua` and `main.lua`! Here is how to enable it in-game, verify it from the command line, and read error logs when troubleshooting.

### Enabling Your Mod In-Game

1. Confirm `my_first_mod/` sits inside your user directory's `mods/` folder with both `mod.lua` and `main.lua`.
2. Launch CCB, open **World Creation**, switch to the **Mods** tab, find **My First Cleanwater Mod**, and add it to the active list.
3. Create a character in that world and enter gameplay:
    - Check the message log (press `P` for full history) to see `"My First Cleanwater Mod is live!"`.
    - Pick up a rock and a piece of scrap metal, press `&` to open crafting, search for `lucky clean-water charm`, and craft it.
    - Press `a` and select **Touch the charm** — the log prints `"The charm warms up. Total wishes made: 1."` in green.
    - Save and quit, then reload the save: the new-game greeting stays quiet, and touching the charm advances straight to `2`!

### Headless Command Checks

If you have the windowless `ccb_headless` binary, you can verify Mod discovery, Lua syntax, and every staged item/recipe field in a couple of seconds from your terminal:

```sh
# validation: lua-headless-verify
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

What each command checks:

- `--verify-only`: loads and validates base game data, exiting with code `0` when clean.
- `--check-mods <mod_id...>`: discovers and executes `mod.lua`, any `*.data.lua` files, and `main.lua` registration transactions for the listed Mods without opening a window. Any typo in an item field, unknown material ID, or Lua syntax error prints the offending file and line and exits non-zero.

Because `--check-mods` validates static registration without generating a world, it does not fire `world_ready`. To run a deterministic 20-turn live world smoke test as well, pass `--seed` and `--turns`:

```sh
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

### Reading Error Logs

CCB fails closed and isolates Mod errors so mistakes are easy to spot:

- **Load-time definition errors**: CCB displays the exact Mod ID, script filename, item/recipe ID, and rejected field, rolling back the broken entry cleanly.
- **Runtime callback errors**: if an `:on_use` or event callback hits a Lua error (such as indexing `nil`), CCB aborts only that callback, reports the error, and keeps the game loop alive.
- **Full stack traces**: open `config/debug.log` inside your user directory and search for `my_first_mod` to read the complete Lua stack trace with line numbers. For the interactive in-game Lua Console and zero-restart hot reload, see [Debug, Hot-Reload & Testing](debugging-and-testing.md).

## Splitting Into Modules

As your Mod grows from one charm to a dozen items and systems, split static definitions and live callbacks into clean subfolders connected with `require`:

```text
my_first_mod/
├── mod.lua                 -- Mod title, dependencies, and data flags
├── main.lua                -- Wiring hub: handlers, events, and modules
├── content/
│   └── charm.lua           -- Exports register(ccb) for Item and Recipe drafts
└── runtime/
    └── behaviour.lua       -- Exports welcome(event) and use_charm(context)
```

With modules separated, `main.lua` stays short and readable at any scale:

```lua
local ccb = require("ccb")
-- require resolves module paths from your Mod root (content/charm.lua and runtime/behaviour.lua)
local charm_content = require("content.charm")
local behaviour = require("runtime.behaviour")

-- Wire named runtime callbacks and lifecycle event subscriptions (payload version 1)
ccb.runtime.handler("my_mod_welcome", behaviour.welcome, 1)
ccb.runtime.handler("my_mod_use_charm", behaviour.use_charm, 1)
ccb.runtime.on("world_ready", "my_mod_welcome")

-- Commit static item and recipe drafts exported by the content submodule
charm_content.register(ccb)
```

Ready-to-run companion references:

- Docs repository examples: `examples/complete-lua-mod/` (minimal two-file Mod) and `examples/lua-tutorial-mod/` (layered tutorial Mod).
- Bundled CCB showcase Mod: `data/mods/Lua_First_Example/`.
- Reference dictionary: [Entrypoint & Core Types](../api/lua/v1/reference/entrypoint-and-core.md) · [Content Builders](../api/lua/v1/reference/content.md) · [Quick Cheatsheet](../api/lua/v1/cheatsheet.md).

## Next Steps

With your first playable Mod running, continue through the next three chapters to master multi-file projects, non-destructive vanilla edits, and bulk item catalogs:

- **[Mod Layout & Load Rules](layout-and-loading.md)**: organize multi-file Mods, order `mod.lua` dependencies and conflicts, and understand load-time registration vs. saved runtime state.
- **[Editing Vanilla & Localization](editing-vanilla-and-i18n.md)**: patch vanilla items and creatures cleanly with `copy_from` and `inheritance`, and extract `.po` translation catalogs.
- **[Items, Tools & Static Data](content-data-lua.md)**: enable `ordered_data_files = true` to batch-define items, battery-powered tools, and item categories in `.data.lua`, plus convert physical units safely in Lua.
