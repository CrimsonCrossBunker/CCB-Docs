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
source_fingerprint: 31556be73f79c777955939afb586e2ddbc3929679c2c2eda48c39e80b74c6baf
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 001b893a9413463a14bab563f0aec555feffdf4839f13469fdebeabc75cf9b1a
prerequisites:
- api.lua.platform-v1.overview
depends_on:
- json.overview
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/main.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/runtime/nano_tonic.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.cdda-eoc-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.cdda-eoc-migration%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook: CDDA JSON + EOC to CCB Lua Platform v1 Migration Cheat Sheet

The CCB engine has **100% removed `effect_on_condition` (EOC)**. When porting or modernizing Mods from upstream CDDA, translate `effect_on_condition`, `use_action` blocks, and dynamic JSON hooks into native **CCB Lua Platform v1** code.

---

## 1. Side-by-Side Mapping (CDDA JSON + EOC -> CCB Lua Platform v1)

| Upstream CDDA Concept | CCB Lua Platform v1 Equivalent | Notes |
| --- | --- | --- |
| `modinfo.json` | Root `main.lua` + optional `mod.lua` (`ccb.ModDefinition`) | Directory-based discovery; no JSON manifest |
| `type: "TOOL"` / `"GENERIC"` / `"ARMOR"` JSON | `ccb.content.Item { ... }` or `ccb.content.define_item { ... }` | Builders in `main.lua`; `define_item` in `*.data.lua` |
| `use_action` / `iuse` / `effect_on_condition` activation | `item:on_use("handler_id", label)` + `ccb.runtime.handler` | Handler receives `ItemUseContext` |
| `eoc_type: "EVENT"` / `required_event` | `ccb.runtime.on("game:<event>", "handler_id")` or `ccb.runtime.hook(...)` | Uses native event bus and checked hooks |
| `eoc_type: "RECURRING"` / `run_eoc_with_beta` + `time_in_future` | `ccb.tasks.after(...)` / `ccb.tasks.every(...)` | Survives save/load and rebinds `task.actor` |
| `u_val` / `npc_val` / `global_val` | `ccb.state.character` / `ccb.state.world` (or `ccb.services.variables`) | Per-Mod isolated; supports `services.types.null` & dense arrays |
| `condition` (`u_has_effect`, `u_has_trait`, `u_has_item`) | Plain Lua `if` + `ccb.services.effects.has` / `mutations.has` / `inventory.has_items` | Ordinary Lua control flow replaces nested JSON |
| `u_add_effect` / `u_consume_item` / `u_spawn_monster` | `ccb.services.effects.add` / `inventory.consume` / `spawns.monster` | Returns typed `CcbResult` (`ok`, `value`, `error`) |
| `math` string formulas | Native Lua math expressions + `math.*` / `ccb.services.random` | No string-formula parser needed |
| `foreach` loops | Plain Lua `for` loops over bounded `ccb.services.*` snapshots | Explicit pagination and early exit |
| `type: "talk_topic"` with inline EOC effects | `ccb.dialogue.register_topic` / `extend_topic` | Typed `condition`, `on_action`, and `PlatformDialogueContext` |
| `type: "item_group"` patching native groups | `ccb.content.extend_item_group(patch)` | Entry-only non-destructive patch with rollback |
| Legacy Lua v5 `game.*` global | `local ccb = require("ccb")` | Sole supported runtime entry point |

---

## 2. Before & After Comparison

### Before: Upstream CDDA `JSON + EOC` (Removed in CCB)

```json
[
  {
    "type": "TOOL",
    "id": "purifier_badge",
    "name": "purifier badge",
    "use_action": {
      "type": "effect_on_condition",
      "effect_on_conditions": [ "EOC_PURIFIER_PULSE" ]
    }
  },
  {
    "type": "effect_on_condition",
    "id": "EOC_PURIFIER_PULSE",
    "condition": { "and": [ { "u_has_item": "battery" }, { "not": { "u_has_effect": "purified_aura" } } ] },
    "effect": [
      { "u_consume_item": "battery", "count": 1 },
      { "u_add_effect": "purified_aura", "duration": "60 s" },
      { "run_eocs": [ "EOC_PURIFIER_FOLLOWUP" ], "time_in_future": "10 s" }
    ]
  }
]
```

### After: CCB `Lua Platform v1` (`main.lua`)

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

-- 1. Native content definitions (EffectType + Item)
content.add(content.EffectType {
    id = "purified_aura",
    name = "Purified Aura",
    description = "Protected by active purification pulses.",
    maximum_intensity = 1,
})

local badge = content.Item {
    id = "purifier_badge",
    name = content.text("purifier badge"),
    description = content.text("Consumes a battery to emit a purifying aura."),
    symbol = "*",
}
badge:mass_grams(50)
badge:volume_ml(30)
badge:on_use("use_purifier_badge", content.text("Activate purifier badge"))
content.add(badge)

-- 2. Replace EOC condition + effect + time_in_future with plain Lua
ccb.runtime.handler("use_purifier_badge", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then
        return 0
    end
    local eff_id = services.types.id("effect", "purified_aura")
    local has_eff = services.effects.has(actor, eff_id)
    if has_eff.ok and has_eff.value then
        context:message("Purified aura is already active.")
        return 0
    end
    local consumed = services.inventory.consume(actor, services.types.id("item", "battery"), 1)
    if not consumed.ok then
        context:message("Requires 1 battery.")
        return 0
    end
    services.effects.add(actor, eff_id, services.time.duration(60, "turn"))
    ccb.tasks.after(10, "purifier_followup", { step = 1 }, 1, "character", actor)
    context:message("Purifier badge activated.")
    return 0
end, 1)

ccb.runtime.handler("purifier_followup", function(task)
    local actor = task.actor
    if not actor or not actor:is_valid() then
        return
    end
    services.characters.adjust(actor, { sleepiness = -5 })
end, 1)
```

---

## 3. Common Migration Pitfalls

1. **Do not look for a raw JSON/EOC pass-through**: `ccb.content` consists of typed native builders/registrars; it does not forward legacy EOC keys.
2. **Always check `CcbResult.ok`**: Where EOC silently skipped failed clauses, Platform services return explicit `CcbResult` envelopes so your Lua code decides how to respond to missing items or stale handles.
3. **Track explicit participants**: Never rely on an ambient global player; use `context.character` in `on_use`, `task.actor` in tasks, and `context:speaker()` / `context:interlocutor()` in dialogue.
4. **Consult the 7-Volume Reference**: Check exact signatures in the [Domain Services API Reference](../reference/services.md) or `data/lua/types/ccb_platform_v1.d.lua` before wiring each call.
