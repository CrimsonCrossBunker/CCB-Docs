---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.cheatsheet
title: Mod API Cheatsheet (Lua Platform v1)
language: en
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- PlatformCanvasContext
- CcbSpaceApi
source_queries:
- require("ccb_hooks")
source_fingerprint: 3a3e74c01b5a23fefc835f487f9928b20b93bca76f3cc6cc16a07ed3f3a356b4
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b5844e703f5c3ad360c5eeacc8f9694be4d84cdbdc86215492679a464fb729c8
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.cheatsheet%29%3A+&body=Document+ID%3A+api.lua.v1.cheatsheet%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod API Cheatsheet (Lua Platform v1)

One-page quick reference for the most common **Lua Platform v1** (`require("ccb")`) and **Native Hook SDK** (`require("ccb_hooks")`) signatures and patterns. Every signature is verified against CCB commit `190733344837853438b0954ab27d54926f060802`.

> Back to [Mod API Dictionary](index.md) · [Complete A–Z Index](reference/class-index.md) · [Hooks & Events Dictionary](hooks-reference.md) · [Progressive Tutorials](../../../mods/index.md)

<a id="entrypoint-and-mod-lua"></a>

## 1. Entrypoint & `mod.lua`

```lua
-- mod.lua (optional)
local ccb = require("ccb")
return ccb.ModDefinition {
    id = "my_mod",
    name = ccb.content.text("My Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
}
```

```lua
-- main.lua (required)
local ccb = require("ccb")
assert(ccb.platform_version == 1)
```

- **Sole entrypoint:** `require("ccb")` (no global `game.*` table, no `modinfo.json`).
- **Root namespaces:** `ccb.content` · `ccb.runtime` · `ccb.services` · `ccb.dialogue` · `ccb.state` · `ccb.tasks` · `ccb.presentation`.
- Reference: [Entrypoint & Core Types](reference/entrypoint-and-core.md).

<a id="content-builders-and-data-lua"></a>

## 2. Content Definitions: `.data.lua` vs. `main.lua` Builders

| Stage | Recommended API | Count |
| --- | --- | --- |
| `*.data.lua` (shared ordered static VM) | `ccb.content.define_*` | **70** (`define_item`, `define_monster`, `define_magic_type`, `define_dialogue_topic`…) |
| `main.lua` (transactional builders) | `ccb.content.Item { ... }`, `Spell`, `Recipe`, `Monster`… | **159** constructors |
| Patch existing content | `ccb.content.edit_*` (`edit_item`, `edit_martial_art`…) | **121** |
| Insert or update | `ccb.content.upsert_*` (`upsert_item`, `upsert_spell`…) | **10** |
| Localization helpers | `ccb.content.text(text, context?)` · `plural_text(singular, plural, context?)` · `text_without_extraction(singular, plural?, context?)` · `gendered_line(text, participants)` | — |

Reference: [Content Definitions & Builders](reference/content.md) · [Declarative Content Tutorial](../../../mods/content-data-lua.md).

<a id="ccbresult-and-gamehandle"></a>

## 3. `GameHandle`, Hybrid Returns & `CcbResult`

```lua
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

-- 1) Standard CcbResult envelope (most entity reads/mutations)
local snap = ccb.services.characters.snapshot(avatar)
if not snap.ok then return end

-- 2) Hybrid fail-closed queries (nearby / visible_monsters): bare table on success, ok == false on error!
local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
if page.ok == false then return end
for _, entry in ipairs(page.items) do
    -- entry.handle, entry.snapshot
end
```

Reference: [Service Contracts & Return Envelopes](reference/services-contracts.md).

<a id="services-quick-reference"></a>

## 4. High-Frequency `ccb.services.*` Reference

| Domain | Key Signatures | Volume |
| --- | --- | --- |
| Handles & messages | `services.handles.avatar()` · `services.message(msg)` · `services.turn()` | [services.md](reference/services.md) |
| Characters / creatures | `services.characters.snapshot(ch)` · `services.creatures.nearby(obs, opts?)` | [services.md](reference/services.md) |
| Effects & pain | `services.effects.{add,has,get,remove,remove_with_pain_delta}` · `services.needs.{get,modify,modify_pain,get_base_pain,set_base_pain,modify_base_pain,relieve_pain}` | [services.md#ccbeffectsapi](reference/services.md#ccbeffectsapi) |
| Wounds & thermal snapshots | `services.wounds.{snapshot,add,remove,count,remove_all_parts,save_thermal_snapshot,restore_thermal_snapshot,record_last_damage,revert_last_damage}` | [services.md#ccbplatformwoundsapi](reference/services.md#ccbplatformwoundsapi) |
| World / overmap / spawns | `services.world.{bounds,has_line_of_sight,items_nearby,vehicles}` · `services.overmap.{closest,search}` · `services.spawns.{monster_configured,monster_from_group}` | [services.md](reference/services.md) |
| Orbital & atmosphere models | `services.space.{propagate,moon_ephemeris,recenter,plan_lunar_transfer,observe,next_pass,line_of_sight,sunlit,radiation}` · `services.environment_models.{ionosphere,troposphere,near_earth_orbit}` | [services.md#ccbspaceapi](reference/services.md#ccbspaceapi) |
| Coords / time / units | `services.coords.{point,tripoint,line,rectangle,box}` · `services.time.{snapshot,calendar,advance}` · `services.units.new(...)` | [services.md](reference/services.md) |
| Text expansion | `services.text.expand_for(text, speaker, interlocutor, item_id, context, fallback_to_avatar)` | [services.md](reference/services.md) |

> `ccb.services` exposes **68** sub-services and **22** top-level helpers; see [Domain Services](reference/services.md) for the full directory.

<a id="state-and-tasks"></a>

## 5. Persistent State `ccb.state` & Timers `ccb.tasks`

```lua
-- Scoped key-value storage (scalars, TripointCoord, services.types.null, dense arrays; no GameHandle)
ccb.state.world.set("my_mod.counter", 1)
local n = ccb.state.world.get("my_mod.counter", 0)
ccb.state.character.set("visited", true)
local page = ccb.state.character.keys(nil, 50)

-- Persistent turn timer (survives save/load)
local task_id = ccb.tasks.after(10, "my_handler", { step = 1 }, 1, "character", avatar)
ccb.tasks.cancel(task_id)
```

- Other `ccb.tasks` methods: `after_character_turn` · `has_character_turn` · `after_avatar_turn` · `ensure_avatar_turn` · `has_avatar_turn` · `every` · `get` · `list` · `next`.
- Reference: [State, Tasks & Presentation](reference/state-tasks-presentation.md).

<a id="presentation-and-canvas"></a>

## 6. Non-Blocking UI & Canvas Input `ccb.presentation`

```lua
local choice = ccb.presentation.choose("Choose an action", {
    { id = "yes", label = "Continue" },
    { id = "no", label = "Cancel" },
})
local text = ccb.presentation.input_text("Enter name", {})
local ok = ccb.presentation.confirm("Proceed?")
ccb.presentation.notice("Done")

-- Interactive canvas (with keyboard & mouse polling)
ccb.presentation.canvas({ title = "Demo", width = 320, height = 200 }, function(ctx)
    if ctx:key_pressed("escape") then ctx:close() return end
    local mouse = ctx:mouse()
    ctx:rect(0, 0, 320, 200, 16, 20, 28, 255)
    ctx:text(12, 12, string.format("mouse: %d,%d", mouse.x, mouse.y), 255, 255, 255, 255)
    if ctx:button("close", "Close", 12, 48, 80, 28, false) then ctx:close() end
end)
```

- Full `PlatformCanvasContext` API: `:is_open()` · `:close()` · `:key_down(key)` · `:key_pressed(key)` · `:mouse()` · `:rect(...)` · `:text(...)` · `:sprite(...)` · `:button(...)`.
- Reference: [State, Tasks & Presentation](reference/state-tasks-presentation.md#platformcanvascontext).

<a id="dialogue"></a>

## 7. Dialogue: `ccb.dialogue` & Declarative `define_dialogue_topic`

- **Runtime callback dialogue:** `ccb.dialogue.register_topic(descriptor)` · `ccb.dialogue.extend_topic(descriptor)` · `ccb.dialogue.limits()`.
- **Ordered declarative dialogue (`.data.lua`):** `ccb.content.define_dialogue_topic(options)` + `ccb.content.dialogue_predicates.*` (18) + `ccb.content.dialogue_actions.*` (24).
- Reference: [NPC Dialogue System](reference/dialogue.md) · [Declarative Dialogue & Widgets](reference/declarative-dialogue.md).

<a id="native-hooks-and-std"></a>

## 8. Native Hook SDK (`require("ccb_hooks")`) & `std.*`

```lua
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:sample.greet",
    kind = "action", -- "action" | "query" | "event"
    params = { actor = "character?" },
    run = function(p)
        ccb.services.message("Hello from hook!")
    end,
}
hooks.wrap("my_mod:sample.greet", function(next_fn, p)
    return next_fn(p)
end)
-- Call after hooks_frozen:
hooks.call("my_mod:sample.greet", { actor = avatar }, { optional = true })
hooks.schedule(5, "my_mod:sample.greet", { actor = avatar })
```

- **Engine hooks (62):** `ccb.runtime.hook("on_craft_result", "my_handler")` / `ccb.runtime.on("world_ready", "my_handler")`.
- **Standard modules:** `require("std.table")` · `require("std.math")` · `require("std.variables")` · `require("std.task_migrations")`.
- Reference: [Native Hooks & Events Dictionary](hooks-reference.md).

<a id="cli-and-tooling"></a>

## 9. Scaffolding, Checks & Headless CLI

```sh
# Scaffold a new Mod with LuaLS config
python3 tools/create_lua_mod.py /path/to/my_mod --template complete

# Refresh LuaLS declarations and run static checks
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod

# Headless verification, deterministic run & hook inspection
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --list-hooks --json
```
