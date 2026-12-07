---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.monsters-and-mapgen
title: 'Cookbook: Monsters, Special Attacks, Item Groups & Mapgen'
language: en
status: active
doc_type: how-to
audiences:
- mod-author
- api-user
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/content/monsters_and_ai.lua
- data/mods/Lua_First_Example/content/environment_and_emissions.lua
- data/mods/dda/exodii_crash_mapgen.lua
source_symbols:
- define_monster
- define_monster_attack
- extend_item_group
- add_nested_mapgen
source_queries:
- on_postprocess
- spawns
- ScriptMapgenContext
source_fingerprint: 626cb16a9001bea5d5098d38d6b7797b20274694fedbf5928fe388c6f50cb139
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 562c0a33c04779dd3d65a65178be4f5d32a67677134b91685d0d31b37570698e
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/monsters-and-mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/monsters-and-mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/monsters_and_ai.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/content/monsters_and_ai.lua
- path: data/mods/Lua_First_Example/content/environment_and_emissions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/content/environment_and_emissions.lua
- path: data/mods/dda/exodii_crash_mapgen.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/exodii_crash_mapgen.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.monsters-and-mapgen%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.monsters-and-mapgen%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook: Monsters, Special Attacks, Item Groups, Mapgen & Scripted Spawning

This guide covers custom monsters, behavior trees, non-destructive item-group extensions, procedural `mapgen` callbacks, and runtime scripted spawning.

---

## 1. Custom Monsters, Special Attacks, Behavior Trees & Item Groups

Define `MonsterFaction`, `Species`, `MonsterAttack` (bound to a named Lua policy), `Behavior` (`:when` / `:score`), `ItemGroup`, and `Monster` using `ccb.content`. To patch an **existing native or cross-Mod item group**, use `ccb.content.extend_item_group` so prior entries and rollback boundaries stay intact:

```lua
local ccb = require("ccb")
local content = ccb.content

content.add(content.Species { id = "CB_SYNTH_GUARD" })

local fac = content.MonsterFaction {
    id = "cb_fac_sentry",
    base = "passive_machine",
}
fac:attitude("neutral", "human")
content.add(fac)

ccb.runtime.handler("cb_sentry_pulse", function(payload)
    if payload.target and payload.target:is_valid() then
        ccb.services.message("The sentry emits a warning pulse.")
        return true
    end
    return false
end, 1)

local atk = content.MonsterAttack {
    id = "cb_atk_sentry_pulse",
    cooldown = 5,
}
atk:policy("cb_sentry_pulse")
content.add(atk)

ccb.runtime.handler("cb_sentry_should_patrol", function()
    return true
end, 1)

local patrol = content.Behavior {
    id = "cb_bhv_sentry_patrol",
    goal = "patrol",
}
patrol:when("cb_sentry_should_patrol", "nearby", false)
content.add(patrol)

-- New custom drop group
local drops = content.ItemGroup {
    id = "cb_ig_sentry_drops",
    kind = "collection",
}
drops:item("scrap", 70)
drops:item("battery", 40)
content.add(drops)

-- Non-destructive extension to a native group
local patch_group = content.ItemGroup {
    id = "electronics",
    kind = "distribution",
}
patch_group:item("battery", 15)
content.extend_item_group(patch_group)

local mon = content.Monster {
    id = "cb_mon_sentry_unit",
    name = content.text("cleanwater sentry"),
    plural_name = "cleanwater sentries",
    description = content.text("An autonomous patrol drone with a warning pulse."),
    symbol = "d",
    color = "c_cyan",
    default_faction = "cb_fac_sentry",
    death_drops = "cb_ig_sentry_drops",
    hp = 45,
    speed = 100,
    aggression = 0,
    morale = 100,
}
mon:material("steel", 2)
mon:species("CB_SYNTH_GUARD")
mon:flag("SEES")
mon:flag("ELECTRONIC")
mon:attack("cb_atk_sentry_pulse", 5)
mon:goal("cb_bhv_sentry_patrol")
content.add(mon)
```

---

## 2. Nested Mapgen, Procedural Generation & Transactional Updates

### Pattern A: `add_nested_mapgen` / `add_update_mapgen`

Build reusable layout chunks directly in Lua using `MapgenPatch`:

```lua
local ccb = require("ccb")

ccb.content.add_nested_mapgen {
    id = "cb_nest_relay_pad",
    size = 4,
    build = function(layout)
        layout:erase_before_terrain()
        for x = 0, 3 do
            for y = 0, 3 do
                layout:terrain(x, y, "t_metal_floor")
            end
        end
        layout:furniture(1, 1, "f_console_broken")
        layout:place_item_group("cb_ig_sentry_drops", 2, 2, { chance = 100, repetitions = 1 })
    end,
}
```

### Pattern B: `ccb.services.mapgen.on_generate` / `on_postprocess`

Register OMT generation or post-processing callbacks receiving `{ context = ScriptMapgenContext }`. Callbacks execute inside a submap transaction and may stage up to 128 `queue_zone` and 128 `queue_npc` requests to publish after the map commits:

```lua
local ccb = require("ccb")

ccb.runtime.handler("cb_mapgen_outpost_hook", function(payload)
    local ctx = payload.context
    if not ctx or not ctx:valid() then
        return
    end
    ctx:set_terrain_id(12, 12, "t_metal_floor")
    ctx:set_furniture_id(12, 13, "f_table")
    ctx:place_item_group(12, 13, 12, 13, "cb_ig_sentry_drops", 100, "")
    ctx:queue_zone(10, 10, 14, 14, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
end, 1)

ccb.services.mapgen.on_postprocess("cb_mapgen_outpost_hook", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

To apply a registered `update_mapgen` during live gameplay, acquire an `OvermapTileToken` via `ccb.services.overmap.tile_token(omt)` and a `MapgenUpdateToken` via `ccb.services.mapgen.update_token(id)`, then call `ccb.services.mapgen.apply(target, update)` (strict transactional preflight + rollback) or `schedule_update`.

---

## 3. Scripted Spawning (`ccb.services.spawns`)

Spawn monsters, populations, or NPCs from runtime handlers and always inspect the returned `CcbResult`:

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("cb_spawn_patrol_squad", function()
    local avatar = services.handles.avatar()
    local snap = services.creatures.snapshot(avatar)
    if not snap.ok or not snap.value then
        return
    end
    local pos = snap.value.position

    -- Spawn 2 friendly sentries outdoors within 2..6 tiles
    local pop = services.spawns.population(
        services.types.id("monster", "cb_mon_sentry_unit"),
        pos,
        {
            count = 2,
            min_radius = 2,
            max_radius = 6,
            outdoor_only = true,
            friendly = true,
            lifespan = services.time.duration(120, "turn"),
        }
    )
    if pop.ok and pop.value then
        services.message("Deployed sentries: " .. tostring(pop.value.spawned))
    end
end, 1)
```

Use `services.spawns.monster(monster_type, position, radius, upgrade)` for single-monster placement and `services.spawns.npc(template_id, position, { unique_id = ... })` for NPC templates.
