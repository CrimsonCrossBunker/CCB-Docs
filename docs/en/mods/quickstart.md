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
translation_source_fingerprint: 327ead42e888cf22bd61079a8e086569804f5ce4963e3ef55bbcd261bde40d0f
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

In this chapter you will create a runnable **Lua Platform v1** Mod with metadata, an activatable item, a crafting recipe, and a `world_ready` welcome message, then verify it with `ccb_headless`.

> **Important convention**: CCB Lua Platform v1 Mods are **manifest-free** — do not create `modinfo.json`. Put optional metadata in a root `mod.lua` returning `ccb.ModDefinition { ... }`.

## 1. Directory Layout

The loader only requires a root `main.lua`:

```text
my_first_mod/
└── main.lua
```

As your Mod grows, splitting definitions and runtime logic is recommended:

```text
my_first_mod/
├── mod.lua             -- Optional: id, name, version, dependencies, load options
├── main.lua            -- Entry: handlers, events, wiring content modules
├── content/            -- Optional: static definitions (.lua or .data.lua)
│   └── items.lua
└── runtime/            -- Optional: runtime callback modules
    └── behaviour.lua
```

`content/`, `runtime/`, and `lib/` are author conventions, not loader requirements.

## 2. Scaffold with `tools/create_lua_mod.py`

Run `tools/create_lua_mod.py` from the CCB source root to create a clean Mod directory complete with LuaLS editor files (`.ccb-sdk/` and `.luarc.json`):

```sh
# validation: lua-mod-scaffold
python3 tools/create_lua_mod.py /tmp/ccb-mod-check/mods/my_first_mod --template complete
```

Useful flags:

- `--template minimal`: creates only a minimal `main.lua`.
- `--template complete`: creates a layered template with `content/token.lua` and `runtime/behaviour.lua`.
- `--no-editor`: skips writing `.ccb-sdk/` and `.luarc.json`.
- `--declarations <path>`: points to `ccb_platform_v1.d.lua` from a specific CCB release.

The target directory name becomes the default Mod ID and must not contain `#` or whitespace.

## 3. Add Optional Metadata in `mod.lua`

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("My First Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
}
```

Key fields (full list in [ModDefinitionOptions](../api/lua/v1/reference/entrypoint-and-core.md)):

- `id`: stable Mod ID (defaults to the directory name when omitted).
- `name` / `description`: plain strings or deferred `ccb.content.text(...)` values.
- `dependencies`: dense array of up to 256 Mod IDs loaded before this Mod.
- `ordered_data_files`: set `true` to load `*.data.lua` files in native data order (covered in the [next chapter](./content-data-lua.md)).
- `entry`: root-relative entry path; defaults to `main.lua`.

> **Lua 5.4 `require` note**: On first load, `require` returns two values (module and loader data). If `mod.lua` forwards another module that returns `ccb.ModDefinition`, write `return (require("metadata"))` so only the first value is returned. `require("ccb")` always returns a single table.

## 4. Write the Minimal Item, Recipe & `main.lua`

This `main.lua` checks the Platform version, registers named handlers, defines an item with an activation callback plus its crafting recipe, and greets the player on a new world:

```lua
local ccb = require("ccb")
assert(ccb.platform_version == 1,
    "This Mod requires CCB Lua Platform v1; got " .. tostring(ccb.platform_version))

ccb.runtime.handler("my_mod_world_ready", function(event)
    if event and event.new_game then
        ccb.services.message("My First Mod is live!")
    end
end, 1)

ccb.runtime.handler("my_mod_use_token", function(context)
    local uses = ccb.state.character.get("token_uses", 0) + 1
    ccb.state.character.set("token_uses", uses)
    context:message("Token activated #" .. uses .. ".")
    return 0
end, 1)

ccb.runtime.on("world_ready", "my_mod_world_ready")

local token = ccb.content.Item {
    id = "my_first_token",
    name = ccb.content.text("clean-water token"),
    description = ccb.content.text("A starter item created purely with Lua Platform v1."),
    symbol = "*",
}
token:mass_grams(25)
token:volume_ml(10)
token:price_cents(500)
token:material("steel", 1)
token:on_use("my_mod_use_token", "Activate token")
ccb.content.add(token)

local recipe = ccb.content.Recipe {
    id = "my_first_token",
    result = "my_first_token",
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

Key takeaways:

- `ccb.runtime.handler(id, fn, payload_version)` registers a named callback referenced by stable string ID in `:on_use`, `ccb.runtime.on`, and persistent tasks — allowing hot reload and save/reload to rebind cleanly.
- `ccb.content.add(...)` stages each typed definition inside the load transaction; invalid fields or missing references roll back the candidate cleanly.

## 5. Verify with `ccb_headless`

Use `ccb_headless` to check discovery, static registration, and base data loading without opening a window:

```sh
# validation: lua-headless-verify
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

Exit code `0` confirms core data and `my_first_mod` loaded cleanly. Add `--seed` and `--turns` to run deterministic simulation turns:

```sh
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

Note: `--check-mods` verifies discovery, static staging, and top-level script execution; it does not fire `world_ready`. Test gameplay callbacks by enabling the Mod in a new test world or running snippets in the Debug Console.

## 6. Companion Examples & Next Step

- Minimal runnable example: `examples/complete-lua-mod/` (`mod.lua` + `main.lua`)
- Tutorial companion example: `examples/lua-tutorial-mod/` (adds `.data.lua`, `ccb.state`, `ccb.tasks`, and choice menu)
- Paired dictionary: [Entrypoint & Core](../api/lua/v1/reference/entrypoint-and-core.md) · [Cheat Sheet](../api/lua/v1/cheatsheet.md#entrypoint-and-mod-lua)

Next: **[Chapter 2: Declarative Content with `.data.lua`](./content-data-lua.md)**.
