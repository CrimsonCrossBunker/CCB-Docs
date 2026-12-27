---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.cdda-eoc-migration
title: 'Cookbook: Migrating CDDA JSON + EOC to CCB Lua Platform v1'
language: en
status: active
doc_type: how-to
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/main.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
source_symbols:
- ModDefinition
- EffectType
- define_item
source_queries:
- CcbCharactersApi
- CcbPlatformTasks
source_fingerprint: 9bd488b0e30984736f6516d0a1d30e83cda47769ef028a2d9d97ff2fed339a19
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 607519c7413eb7c467e787b4a70e8326e27b9a7da6e2e3077ecadfe415ce0795
prerequisites:
- api.lua.platform-v1.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/cdda-eoc-migration/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/cdda-eoc-migration/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.cdda-eoc-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.cdda-eoc-migration%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Migrating CDDA JSON + EOC to CCB Lua (Cookbook)

CCB has **completely removed `effect_on_condition` (EOC)**. Everything you used to stitch together with nested JSON conditions and EOC blocks is now ordinary Lua `if`/`for` code plus CCB service calls—shorter, clearer, and far easier to debug.

Start with the quick mapping table, then copy from **5 concise Before/After task comparisons**.

---

## Quick Mapping Table

| Old CDDA Pattern | CCB Lua Equivalent | In One Line |
| --- | --- | --- |
| `modinfo.json` | Root `main.lua` + optional `mod.lua` | Folder is auto-discovered; no JSON metadata file needed |
| `type: "TOOL"` / `"ARMOR"` | `ccb.content.Item` / `define_item` | Builders in `main.lua`, `define_item` in `*.data.lua` |
| `use_action` + EOC | `item:on_use` + `ccb.runtime.handler` | Callback receives typed `ctx.character` |
| `eoc_type: "EVENT"` | `ccb.runtime.on` / `ccb.runtime.hook` | Listen to lifecycle/game events or block native actions |
| `time_in_future` / `RECURRING` | `ccb.tasks.after` / `ccb.tasks.every` | Saved automatically across restarts |
| `u_val` / `global_val` | `ccb.state.character` / `ccb.state.world` | Scoped per Mod and per character |
| `condition` / `u_has_*` | Lua `if` + `services.*` queries | Real control flow instead of JSON trees |
| Legacy `game.*` globals | `local ccb = require("ccb")` | The only supported scripting entry point |

---

## 1. Run Logic on World Start or a Game Event

### Before (JSON + EOC — no longer works in CCB)

```json
{
  "type": "effect_on_condition",
  "id": "EOC_WELCOME",
  "eoc_type": "EVENT",
  "required_event": "game_begin",
  "effect": [ { "u_message": "Welcome to Cleanwater!" } ]
}
```

### After (CCB Lua)

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_welcome", function()
    ccb.services.message("Welcome to Cleanwater!")
end, 1)

ccb.runtime.on("world_ready", "my_welcome")
```

- **Why it's nicer**: `world_ready`, `character_ready`, `before_save`, and `game:<event>` all share `ccb.runtime.on`.

---

## 2. Run Something After a Delay or on a Timer

### Before (JSON + EOC — no longer works in CCB)

```json
{
  "type": "effect_on_condition",
  "id": "EOC_DELAY_PULSE",
  "effect": [
    { "run_eocs": [ "EOC_FOLLOWUP" ], "time_in_future": "10 s" }
  ]
}
```

### After (CCB Lua)

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_followup", function(task)
    if task.actor and task.actor:is_valid() then
        ccb.services.characters.adjust(task.actor, { sleepiness = -5 })
    end
end, 1)

-- Schedule 10 turns later from an item use or event handler:
-- ccb.tasks.after(10, "my_followup", {}, 1, "character", actor)
```

- **Why it's nicer**: Swap in `ccb.tasks.every` for repeating jobs; CCB re-resolves `task.actor` automatically after a reload.

---

## 3. Read & Write Player and World Variables

### Before (JSON + EOC — no longer works in CCB)

```json
[
  { "math": [ "u_charges = u_charges + 1" ] },
  { "math": [ "global_day_flag = 1" ] }
]
```

### After (CCB Lua)

```lua
local ccb = require("ccb")

local charges = ccb.state.character.get("my_charges", 0)
ccb.state.character.set("my_charges", charges + 1)

ccb.state.world.set("my_day_flag", 1)
```

- **Why it's nicer**: No formula string syntax, and `ccb.state.character` isolates each player automatically in co-op.

---

## 4. Activate an Item: Check, Consume & Apply a Buff

### Before (JSON + EOC — no longer works in CCB)

```json
{
  "type": "effect_on_condition",
  "id": "EOC_PURIFIER_PULSE",
  "condition": { "u_has_item": "battery" },
  "effect": [
    { "u_consume_item": "battery", "count": 1 },
    { "u_add_effect": "purified_aura", "duration": "60 s" }
  ]
}
```

### After (CCB Lua)

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_use_badge", function(ctx)
    local actor = ctx.character
    if not actor or not actor:is_valid() then return 0 end
    local used = services.inventory.consume(actor, services.types.id("item", "battery"), 1)
    if not used.ok then ctx:message("Requires 1 battery."); return 0 end
    local eff = services.types.id("effect", "purified_aura")
    services.effects.add(actor, eff, services.time.duration(60, "turn"))
    return 0
end, 1)
```

- **Why it's nicer**: Instead of silently skipping when a battery is missing, `used.ok` is `false` so you can tell the player clearly.

---

## 5. Intercept Fatal Damage (Prevent Death Once)

### Before (JSON + EOC — no longer works in CCB)

```json
{
  "type": "effect_on_condition",
  "id": "EOC_PREVENT_DEATH",
  "eoc_type": "PREVENT_DEATH",
  "effect": [ { "u_message": "Death prevented!" } ]
}
```

### After (CCB Lua)

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_prevent_death", function(payload)
    if not ccb.state.character.get("my_totem_used", false) then
        ccb.state.character.set("my_totem_used", true)
        ccb.services.characters.add_msg_if_player(payload.character, "%s", "Totem shattered—saved!")
        return { allow = false }
    end
    return true
end, 1)

ccb.runtime.hook("on_avatar_fatal", "my_prevent_death", { priority = 100 })
```

- **Why it's nicer**: Returning `{ allow = false }` (or `false`) cancels death explicitly, and `priority` controls execution order across Mods.

---

## 3 Common Migration Traps

1. **Don't look for a generic JSON/EOC loader**: `effect_on_condition` trees are not parsed in CCB.
2. **Always check `result.ok`**: Failed service calls report failure explicitly instead of skipping silently.
3. **Pass the real actor**: Use `ctx.character` on item use, `task.actor` in tasks, and `ctx:speaker()` (player) vs `ctx:interlocutor()` (NPC) in dialogue.

> **Next steps:** Look up exact service signatures in the [Domain Services API Dictionary](../reference/services.md), or move cross-Mod extension points in [Migrating to Cross-Mod Hooks & Typed Rules](native-hooks-migration.md).
