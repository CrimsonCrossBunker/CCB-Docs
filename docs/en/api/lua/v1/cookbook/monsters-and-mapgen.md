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
source_fingerprint: 1794317f08f3005114749f31945c7b5eade3ac144f73234adc8d05796c9a94f8
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 6999ce0bd12ec931c8232f250404feae418614a4ae0486987807f80b3d9f820e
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/monsters_and_ai.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/monsters_and_ai.lua
- path: data/mods/Lua_First_Example/content/environment_and_emissions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/environment_and_emissions.lua
- path: data/mods/dda/exodii_crash_mapgen.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/exodii_crash_mapgen.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.monsters-and-mapgen%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.monsters-and-mapgen%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Monsters, Special Attacks, Loot Groups & Mapgen (Cookbook)

In CCB, Lua lets you build new monsters, give them custom attacks and AI rules, safely add loot to vanilla drop tables, carve out custom rooms during mapgen, and spawn creatures or NPCs at runtime.

Here are **6 bite-sized recipes**, one task per snippet.

---

## 1. Define a Species, Faction, and Monster Prototype

Most monsters belong to a `Species` and a `MonsterFaction`. Define those first, then reference them from `content.Monster { ... }`:

```lua
local ccb = require("ccb")
local content = ccb.content

content.add(content.Species { id = "MY_SYNTH_GUARD" })
local fac = content.MonsterFaction { id = "my_fac_sentry", base = "passive_machine" }
fac:attitude("neutral", "human")
content.add(fac)

local mon = content.Monster {
    id = "my_mon_sentry", name = "Cleanwater Sentry", plural_name = "Cleanwater Sentries",
    description = "An autonomous patrol drone with a warning pulse.",
    symbol = "d", color = "c_cyan", default_faction = "my_fac_sentry",
    hp = 45, speed = 100, aggression = 0, morale = 100,
}
mon:material("steel", 2)
mon:species("MY_SYNTH_GUARD")
mon:flag("SEES")
content.add(mon)
```

### Key Fields & Defaults

- **`MonsterFaction`**: `base` (optional) inherits faction attitudes from an existing faction, defaulting to the engine root sentinel if omitted.
- **`Monster { ... }` defaults**:
  - `id` (required): Globally unique ID. `symbol` must be **exactly 1 character**.
  - `harvest`: **Defaults to `"human"`**.
  - `death_corpse_type`: **Defaults to `"NORMAL"`** (also `'SPLATTER'`, `'BROKEN'`, `'NO_CORPSE'`).
  - `grab_strength`: **Defaults to `1`**.
  - `aggression` ranges from `-100` to `100`; `tracking_distance`, if set, must be at least `3`.

---

## 2. Add a Custom Lua Special Attack (`MonsterAttack`)

Register a handler returning a boolean, wrap it in `MonsterAttack`, and attach it to your monster:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_sentry_pulse", function(payload)
    if payload.target and payload.target:is_valid() then
        ccb.services.message("The sentry emits a warning pulse.")
        return true
    end
    return false
end, 1)

local atk = ccb.content.MonsterAttack {
    id = "my_atk_sentry_pulse",
    cooldown = 5,
}
atk:policy("my_sentry_pulse")
ccb.content.add(atk)
-- Attach to your monster: mon:attack("my_atk_sentry_pulse", 5)
```

### Key Fields & Defaults

- **`cooldown` (number, optional)**: Finite non-negative default cooldown in turns. **Defaults to `1`**.
- **`:policy(handler_id)`**: Returning `true` triggers cooldown (attack executed); returning `false` skips the attack.

---

## 3. Add a Simple AI Behavior Condition (`Behavior`)

Use `Behavior` to control when a monster chooses a goal like `"patrol"`, gating it with a Lua predicate via `:when(...)`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_should_patrol", function()
    return true
end, 1)

local patrol = ccb.content.Behavior {
    id = "my_bhv_sentry_patrol",
    goal = "patrol",
}
patrol:when("my_should_patrol", "nearby", false)
ccb.content.add(patrol)
-- Attach to your monster: mon:goal("my_bhv_sentry_patrol")
```

### Key Fields & Defaults

- **`goal` vs `:child(...)`**: Leaf nodes set `goal`; branch nodes set `strategy` (`"sequential"`, `"fallback"`, `"utility"`) and call `:child(...)`. Never set both on the same node.
- **`:when(handler_id, scope, default_bool)`**: Delegates the decision to a Lua predicate function.

---

## 4. Create a New Loot Group vs Safely Extend a Vanilla Group

Use `content.add` for brand-new drop tables. To add items to **vanilla or another Mod's existing item group**, always use `content.extend_item_group` so existing entries stay intact:

```lua
local ccb = require("ccb")
local content = ccb.content

-- 1) New loot group ("collection" rolls every item independently; "distribution" picks by weight)
local drops = content.ItemGroup { id = "my_ig_sentry_drops", kind = "collection" }
drops:item("scrap", 70)
drops:item("battery", 40)
content.add(drops)
-- Wire to monster option: death_drops = "my_ig_sentry_drops"

-- 2) Non-destructive patch onto vanilla "electronics"
local patch = content.ItemGroup { id = "electronics", kind = "distribution" }
patch:item("battery", 15)
content.extend_item_group(patch)
```

### Useful Options

- **`kind`**: `"collection"` (each entry rolls independently) or `"distribution"` (weighted draw).
- **Container & ammo options**: `with_ammo` / `with_magazine` (`0..100`), `container`, `sealed` (**defaults to `true`**), and `overflow` (`'none'`, `'spill'`, or `'discard'`).

---

## 5. Build Rooms & Post-Process Generated Maps

### 5.1 Reusable Room Chunks (`add_nested_mapgen`)

Define a square building block (here `4x4` tiles) in `main.lua` that other mapgen rules can stamp onto the map:

```lua
local ccb = require("ccb")

ccb.content.add_nested_mapgen {
    id = "my_nest_relay_pad",
    size = 4,
    build = function(layout)
        layout:erase_before_terrain()
        for x = 0, 3 do
            for y = 0, 3 do
                layout:terrain(x, y, "t_metal_floor")
            end
        end
        layout:furniture(1, 1, "f_console_broken")
        layout:place_item_group("my_ig_sentry_drops", 2, 2, { chance = 100, repetitions = 1 })
    end,
}
```

### 5.2 Edit Freshly Generated Map Tiles (`services.mapgen.on_postprocess`)

Your callback runs safely before the overmap tile commits. Call `queue_zone` or `queue_npc` (up to **128 queued calls each per callback**) to place global zones and static NPCs right after commit:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mapgen_outpost", function(payload)
    local ctx = payload.context
    if not ctx or not ctx:valid() then return end
    ctx:set_terrain_id(12, 12, "t_metal_floor")
    ctx:set_furniture_id(12, 13, "f_table")
    ctx:place_item_group(12, 13, 12, 13, "my_ig_sentry_drops", 100, "")
    ctx:queue_zone(10, 10, 14, 14, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
end, 1)

ccb.services.mapgen.on_postprocess("my_mapgen_outpost", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

- Always guard with `if not ctx or not ctx:valid() then return end`.
- To apply an `add_update_mapgen` blueprint mid-game, fetch an `OvermapTileToken` and `MapgenUpdateToken`, then call `ccb.services.mapgen.apply(target, update)` (conflicts cancel and roll back cleanly).

---

## 6. Spawn Monsters & NPCs Safely (`services.spawns`)

Use `services.spawns.population` to place a group nearby, and always inspect `pop.ok`:

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_spawn_squad", function()
    local snap = services.creatures.snapshot(services.handles.avatar())
    if not snap.ok or not snap.value then return end
    local mon_id = services.types.id("monster", "my_mon_sentry")
    local pop = services.spawns.population(mon_id, snap.value.position, {
        count = 2, min_radius = 2, max_radius = 6,
        outdoor_only = true, friendly = true,
        lifespan = services.time.duration(120, "turn"),
    })
    if pop.ok and pop.value then
        services.message("Deployed sentries: " .. tostring(pop.value.spawned))
    end
end, 1)
```

### `spawns.population` Defaults

- **`monster_type` (required)**: Pass `GameId<monster>` for one prototype, or `GameId<monster_group>` to draw a fresh member per attempt.
- **`count`** (default `1`): Placement attempts; blocked tiles do not error.
- **`hallucinations`** (default `0`): Hallucination placement attempts.
- **`min_radius` / `max_radius`**: Default **`1` / `10`** (range `0..60`, `max_radius >= min_radius`).
- **`outdoor_only` / `indoor_only`**: Mutually exclusive; neither is restricted by default.
- **`temporary_drop_items`**: Whether temporary summons leave corpses/items (**defaults to `false`**).
- **Single spawns**: Use `services.spawns.monster(type, pos, radius, upgrade)` for one monster, or `services.spawns.npc(template_id, pos, { unique_id = ... })` for one NPC.

> **Next steps:** Full mapgen and spawn signatures live in the [Domain Services API Dictionary](../reference/services.md). Continue to [Dialogue Trees, Factions, Camps & Missions](dialogue-and-missions.md).
