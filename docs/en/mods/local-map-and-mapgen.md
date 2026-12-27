---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.local-map-and-mapgen
title: Local Map, Coords & Mapgen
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
- data/lua/types/ccb_platform_v1.d.lua
- src/scripting/lua_platform/world/world_coords_queries.cpp
- src/scripting/lua_platform/world/world_map_mutate.cpp
source_symbols:
- CcbCoordsApi
- CcbMapApi
- CcbWorldApi
- CcbRelocationApi
- ScriptMapgenContext
source_queries: []
source_fingerprint: 245ab68e55fb5c9afc3c7ee7ba45076ba31971502d23577d26ef8431ff3a7ec0
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b402da892e5dc7d35923cd0149ba3c92fd4e0228320780e90113387a1aa8763e
prerequisites:
- mods.scripting-and-services
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/local-map-and-mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/local-map-and-mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/local-map-and-mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/local-map-and-mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/world/world_coords_queries.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/world/world_coords_queries.cpp
- path: src/scripting/lua_platform/world/world_map_mutate.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/world/world_map_mutate.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.local-map-and-mapgen%29%3A+&body=Document+ID%3A+mods.local-map-and-mapgen%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Local Map, Coords & Mapgen

Want to bury a pressurized clean-water bunker three floors underground, wire custom examine and trap callbacks onto its airlock valves, breach doors with live smoke and explosions, teleport a squad out of danger, or inject loot racks and NPCs into vanilla gas stations without touching vanilla map files? In CCB, everything from a single floor tile to a multi-story building rests on typed coordinate spaces and transactional map APIs.

Full API dictionaries: [World, Map & Coords Services](../api/lua/v1/reference/services-world.md#ccbcoordsapi) · [Terrain & Mapgen Content Builders](../api/lua/v1/reference/content.md#scriptmapgencontext) · [NPC Dialogue and Scripted Mapgen](dialogue-and-mapgen.md).

---

## Coordinate Spaces & Z-Levels

The single most common mistake in map scripting is passing a raw `{ x = 10, y = 20, z = 0 }` table to a world service, or saving a local reality-bubble coordinate across turns as if it were global. Every `PointCoord` and 3D `TripointCoord` in CCB carries explicit **origin** and **scale** tags, and mixing incompatible frames fails closed immediately.

### Coordinate Scales, Origins and Z-Levels

Horizontally, CCB nests five integer coordinate scales; vertically, every 3D coordinate shares the same Z-level axis (`-10..10`, where `z = 0` is ground level, negative Z-levels are basements/caverns, and positive Z-levels are upper stories and open air):

| Scale tag | Name | Exact geometric ratio | Primary role in Mods |
| --- | --- | --- | --- |
| **`ms`** | Map Square | `1×1` tactical tile | Creature positions, furniture/trap placement, `ccb.services.map` & `world` queries. |
| **`sm`** | Submap | `12×12` map squares | Streaming chunk unit used by disk serialization and submap snapshots. |
| **`omt`** | Overmap Terrain | `2×2` submaps = **`24×24` map squares** | One overmap cell icon, and the exact **`24×24` canvas of building mapgen**. |
| **`seg`** | Segment | `32×32` overmap terrains | Mid-tier overmap storage partition. |
| **`om`** | Overmap | `180×180` overmap terrains | Regional worldgen sector (`180×180` OMTs per Z-level). |

Pairing a scale with an **origin tag** defines what `(0, 0)` means:

- **`abs` (World-global absolute origin)**: fixed global coordinates (`abs_ms`, `abs_omt`, `abs_sm`) that never drift when the player walks. **Virtually all `ccb.services.map`, `world`, `relocation`, `spawns`, and `overmap` APIs require `abs_ms` or `abs_omt`**.
- **`bub` (Local reality-bubble origin)**: sliding local window (`bub_ms`, `bub_sm`, typically `11×11` submaps = `132×132` map squares) centered around the active player. Because the reality bubble shifts as the player moves, never persist `bub_ms` in state; convert live coordinates via `ccb.services.world.to_absolute(bub_pos)` and `to_bubble(abs_pos)`.
- **`omt` / `sm` (Intra-tile remainder)**: `omt_ms` coordinates always fall in `0..23`, matching local `x, y` offsets inside a `24×24` mapgen layout.
- **`rel` (Relative delta offset)**: vector displacements (`rel_ms`, `rel_omt`) added to or subtracted from matching `abs` or `bub` coordinates.

### Coordinate Conversions, Distances and Shapes

`ccb.services.coords` provides pure, allocation-bounded coordinate constructors, scale projections, distance metrics, and geometric range iterators:

```lua
local ccb = require("ccb")

local function inspect_coordinate_frames(avatar_abs_ms)
    local coords = ccb.services.coords
    -- 1. Project fine abs_ms up to its enclosing overmap tile (abs_omt) and 0..23 remainder (omt_ms)
    local omt_pos = coords.project_to(avatar_abs_ms, "omt")
    local local_rem = coords.project_remain(avatar_abs_ms, "omt")
    -- project_combine losslessly recombines a coarse coordinate with its fine remainder
    local rebuilt = coords.project_combine(omt_pos, local_rem)

    -- 2. Offset 4 tiles east and 3 tiles south on the same Z-level using a rel_ms delta
    local target = rebuilt + coords.tripoint_rel_ms(4, 3, 0)
    -- game_distance honors the active world's square or trigonometric distance setting
    local dist = rebuilt:game_distance(target)

    -- 3. Trace an inclusive 3D line of points (capped by coords.max_range_points)
    local ray = coords.line(rebuilt, target, 32)
    return omt_pos, dist, #ray
end
```

Core `ccb.services.coords` constructors and coordinate methods:

- **Typed constructors**: 3D helpers `tripoint_abs_ms(x, y, z)`, `tripoint_abs_omt(x, y, z)`, `tripoint_abs_sm(x, y, z)`, `tripoint_bub_ms(x, y, z)`, `tripoint_omt_ms(x, y, z)`, `tripoint_rel_ms(dx, dy, dz)`, `tripoint_rel_omt(dx, dy, dz)`; 2D counterparts use `point_*`, or call generic `coords.tripoint(origin, scale, x, y, z)` (`coords.kinds()` lists every valid frame).
- **Vector math & reflection**: matching frames support `+`, `-`, `*` (`:scale_by(factor)`), 3D point reflection `pos:mirror_around(center)`, and 2D projection `pos:xy()`.
- **Four distance metrics**: `:game_distance(other)` (world trig/square setting), `:square_distance(other)` (Chebyshev chessboard distance), `:manhattan_distance(other)`, and `:euclidean_distance(other)` (floating-point).
- **Bounded shape generators**: `coords.line(from, to, max_points)`, `coords.rectangle(from2d, to2d, max_points)`, and `coords.box(from3d, to3d, max_points)`, where `max_points <= coords.max_range_points`.

---

## Defining Terrain, Furniture, Traps & Fields

Each map square layers one base **Terrain** (floor, wall, water), at most one **Furniture** object (console, rack, valve), at most one **Trap**, and zero or more stacked **Fields** (smoke, gas, electricity). All four prototypes register at load time via `ccb.content.*`.

### Custom Terrain, Furniture and Examine Callbacks

Author base tiles with `ccb.content.Terrain` and interactive fixtures with `ccb.content.Furniture`. To run custom Lua logic whenever a character examines (`e`) the tile, register a `ccb.runtime.handler` and bind it via `:on_examine(handler_id)`:

```lua
local ccb = require("ccb")
-- Register the examine callback (payload.position is a plain abs_ms table; convert to TripointCoord)
ccb.runtime.handler("cleanwater_valve_examine", function(payload)
    local p = payload.position
    local pos = ccb.services.coords.tripoint_abs_ms(p.x, p.y, p.z)
    ccb.services.message(string.format("Valve pressure nominal. Tile light level: %d.", ccb.services.world.light_level(pos)))
end, 1)

-- Define blast-resistant glass wall terrain inheriting vanilla t_reinforced_glass
local glass = ccb.content.Terrain {
    id = "t_cleanwater_reinforced_glass",
    copy_from = "t_reinforced_glass",
    name = ccb.content.text("clean-water blast window"),
    move_cost = 0, transparent = true, -- move_cost = 0 without passable flags makes a solid wall
    bash = { minimum_strength = 45, maximum_strength = 90, result = "t_metal_floor", drops = "ig_glass_shards" },
}
glass:flag("NOITEM")
ccb.content.add(glass)
```

Next, define the immovable valve furniture and bind `cleanwater_valve_examine`:

```lua
local ccb = require("ccb")
-- Define an immovable purifier valve furniture (volumes in ml, mass in g)
local valve = ccb.content.Furniture {
    id = "f_cleanwater_purifier_valve",
    name = ccb.content.text("high-pressure purifier valve"),
    symbol = "&", color = "c_light_cyan",
    move_cost_mod = -1,    -- Negative move_cost_mod makes furniture impassable
    required_str = -1,     -- -1 prevents characters from grabbing/pushing the fixture
    max_volume_ml = 50000, -- 50000 ml (50 L) item storage; omission uses DEFAULT_TILE_VOLUME
    mass_grams = 85000,    -- 85000 g (85 kg) fixture mass
    transparent = true,
}
valve:flag("TRANSPARENT"):on_examine("cleanwater_valve_examine")
ccb.content.add(valve)
```

Key `Terrain`, `Furniture`, and examine callback details:

- **Passability rules**: `Terrain` uses non-negative `move_cost` (`2` is standard flat floor; `0` blocks movement), whereas `Furniture` uses signed `move_cost_mod` (positive adds extra move cost; **any negative integer makes the furniture impassable**).
- **Shared & specialized fields**: Both accept `coverage`, `light_emitted`, `comfort`, `max_volume_ml` (`ml`), `open` / `close` / `lockpick_result`, and `bash` (`minimum_strength`, `maximum_strength`, `drops`, `result` — furniture defaults `result` to `"f_null"`). `Terrain` adds `shoot` (ballistic/laser reduction), `heat_radiation`, `roof`, `trap`, and wall auto-joining `connect_groups` / `connects_to`; `Furniture` adds `mass_grams` (`g`), `keg_capacity_ml` (`ml`), `crafting_pseudo_item`, and `deconstruct_drops`.
- **`:on_examine` payload**: receives `{ target_kind = "terrain" | "furniture", target_id, terrain_id, furniture_id, character = GameHandle, position = { coordinate_space = "abs_ms", x, y, z } }`.

### Custom Traps, Trigger Callbacks and Field Types

`ccb.content.FieldType` defines decaying gas, liquid, solid, or plasma clouds across multiple intensity tiers; `ccb.content.Trap` defines pressure plates or hazards whose `:on_trigger(handler_id)` callback can handle or chain into native trap actions:

```lua
local ccb = require("ccb")
-- Define a 2-tier purifying mist gas field (15-turn half-life, 40% spread chance)
local mist = ccb.content.FieldType {
    id = "fd_cleanwater_mist", phase = "gas",
    half_life_turns = 15, percent_spread = 40, moppable = false,
}
mist:intensity { name = ccb.content.text("thin purifying mist"), symbol = "*", color = "c_cyan", transparent = true }
mist:intensity { name = ccb.content.text("dense purifying mist"), symbol = "*", color = "c_light_cyan", scent_neutralization = 15 }
mist:immune_monster("mon_cleanwater_drone") -- Patrol drones ignore effects from this field
ccb.content.add(mist)
```

Then register the step trigger callback and define a single-use pressure plate `Trap`:

```lua
local ccb = require("ccb")
-- Release tier-2 mist on the stepped tile; return false to mark handled (true runs native action too)
ccb.runtime.handler("cleanwater_plate_triggered", function(ctx)
    local pos = ccb.services.coords.tripoint_abs_ms(ctx.position.x, ctx.position.y, ctx.position.z)
    local tok = ccb.services.map.tile(pos)
    local snap = (tok.ok and tok.value:is_valid()) and ccb.services.map.snapshot(tok.value) or nil
    if snap and snap.ok then
        local fid = ccb.services.types.id("field", "fd_cleanwater_mist")
        ccb.services.map.edit(tok.value, snap.value.revision, {
            field = { id = fid, intensity = 2, age = ccb.services.time.duration_from_turns(0) },
        })
    end
    return false
end, 1)
-- Thrown items >= 500 g (default) or footsteps trigger it; CONSUME_ON_TRIGGER removes it once handled
local trap = ccb.content.Trap {
    id = "tr_cleanwater_mist_plate", name = ccb.content.text("purifying mist pressure plate"),
    symbol = "^", color = "c_cyan", visibility = 3, avoidance = 4, difficulty = 6,
    action = "none", trigger_weight_grams = 500,
}
trap:flag("CONSUME_ON_TRIGGER"):drop("scrap", 2, 1):on_trigger("cleanwater_plate_triggered")
ccb.content.add(trap)
```

- **`FieldType` tiers and contact effects**: each `:intensity(options)` call appends tier `1`, `2`, `3` in order; `:effect(one_based_intensity, options)` attaches status effects to a 1-based tier (`effect`, `duration_min_turns`, `duration_max_turns`, `intensity`, `body_part`, `environmental`); `:block_monster(id)` bars specific monsters from stepping into the cloud.
- **`Trap` options and `CcbTrapTriggerContext`**: `difficulty` spans `0..99` (`0` never fails disarming; `:drop(item_id, qty?, charges?)` defines disarm salvage); `trigger_weight_grams` defaults to `500` g. `ctx` supplies `trap_id`, `position`, optional `creature` (`nil` when triggered by thrown items or environment), and `trigger_kind` (`'creature' | 'item' | 'environment'`). With `:flag("CONSUME_ON_TRIGGER")`, returning `false`/`nil` from Lua removes the spent trap automatically.

---

## Live Map Inspection, World Actions & Relocation

At runtime, three complementary services divide live map work cleanly: `ccb.services.map` performs **token-gated single-tile reads and atomic edits**, `ccb.services.world` handles **spatial queries, item drops, and area transforms**, and `ccb.services.relocation` executes **safe teleportation and entity moves**.

### Token-Gated Tile Snapshots and Edits

To prevent nested callbacks from clobbering tile state mid-mutation, `ccb.services.map` enforces a three-step Compare-And-Swap (`CAS`) workflow: issue a `MapTileToken` from an `abs_ms` coordinate, read a detached `CcbMapTileSnapshot` containing the current `revision`, and pass `snap.revision` into `map.edit`:

```lua
local ccb = require("ccb")
local function breach_door_with_smoke(door_abs_ms)
    -- Step 1: Resolve a generation-bound MapTileToken (rejects local bubble coords and raw tables)
    local tok_res = ccb.services.map.tile(door_abs_ms)
    if not tok_res.ok or not tok_res.value:is_valid() then return tok_res end
    -- Step 2: Capture a detached tile snapshot and its optimistic-concurrency revision integer
    local snap_res = ccb.services.map.snapshot(tok_res.value, { field_limit = 16 })
    if not snap_res.ok then return snap_res end
    -- Step 3: Atomically replace the door with metal floor, clear fixtures/traps, and add smoke
    return ccb.services.map.edit(tok_res.value, snap_res.value.revision, {
        terrain = ccb.services.types.id("terrain", "t_metal_floor"),
        furniture_clear = true,
        trap_clear = true,
        field = {
            id = ccb.services.types.id("field", "fd_smoke"),
            intensity = 2,
            age = ccb.services.time.duration_from_turns(0),
        },
    })
end
```

`ccb.services.map` snapshot contents and rollback guarantees:

- **`CcbMapTileSnapshot` fields**: exposes `position`, `terrain` / `terrain_name`, `furniture?` / `furniture_name?`, `trap?` / `trap_name?` / `trap_benign?`, bounded `fields`, `signage` (up to `4096` bytes), `vehicle_part` (`present`, `hp`, `broken`, `inside`, etc.), `item_count`, and `revision`.
- **Transactional rollback & conflict detection**: `map.edit(tile, expected_revision, changes)` accepts `terrain`, `furniture` (or `furniture_clear = true`), `trap` (or `trap_clear = true`), `field` / `fields`, and `remove_field`. Stale revisions fail closed with `error.code == "revision_conflict"`; illegal state combinations (such as placing a liquid field onto a `SWIMMABLE` tile or a non-gas field onto an open-air `NO_FLOOR` tile) automatically **roll back terrain, furniture, trap, and all fields** to their pre-edit snapshot.
- **Re-applying native traps**: `map.trap_set(tile, expected_revision, trap_id)` invokes `map::trap_set` directly even if the same trap ID is already present.

### World Queries, Item Spawning, Noise and Blasts

Use `ccb.services.world` alongside `sound.emit` and `characters.explosion` to search nearby terrain/items, check ambient light and field strength, drop loot onto the map, emit audible noise, and trigger physical blasts or terrain transforms:

```lua
local ccb = require("ccb")
local function trigger_cache_breach(actor_handle, origin_abs_ms)
    -- Locate a passable tile anchored near an electronics rack within 20 map squares
    local found = ccb.services.world.find_location(origin_abs_ms, {
        kind = "furniture", id = ccb.services.types.id("furniture", "f_rack"),
    }, { target_max_radius = 20, passable_only = true })
    local pos = found.found and found.position or origin_abs_ms

    -- Inspect ambient light and field intensity (0 if absent), then spawn an ItemGroup
    local light = ccb.services.world.light_level(pos)
    local mist_str = ccb.services.world.field_strength(pos, ccb.services.types.id("field", "fd_cleanwater_mist"))
    ccb.services.world.spawn_item_group(pos, ccb.services.types.id("item_group", "tools_electronics"))

    -- Emit a volume-80 gameplay noise (alerts hearing monsters) and detonate a breaching blast
    ccb.services.sound.emit(pos, 80, "combat", ccb.services.translate("A metallic bulkhead blows open!"))
    if actor_handle:is_valid() then
        ccb.services.characters.explosion(actor_handle, { target = pos, power = 25, fire = false, max_noise = 90 })
    end
    return light, mist_str
end
```

Quick reference for `ccb.services.world` and companion environmental actions:

| Goal | Exact APIs | Key parameters & behavior |
| --- | --- | --- |
| **Bubble bounds & frame shifts** | `world.bounds()`, `world.dimension()`, `world.to_absolute(p)`, `world.to_bubble(p)` | `bounds()` returns loaded `minimum` / `maximum` (`abs_ms`), `map_squares`, `submaps`, and current `z`. |
| **LoS, light, flags & fields** | `world.has_line_of_sight(p1, p2, range?, with_fields?)`, `world.light_level(pos)`, `world.field_strength(pos, field_id)`, `world.tile_has_flag(pos, layer, flag)` | `tile_has_flag` accepts `layer = "terrain"` or `"furniture"`; `field_id` requires `GameId<"field">`. |
| **Area, item & feature searches** | `world.region(center, opts?)`, `world.items_nearby(origin, opts?)`, `world.points_nearby(origin, opts?)`, `world.find_location(origin, selector?, opts?)`, `world.vehicles(opts?)` | `find_location` `selector.kind` supports `"terrain"`, `"furniture"`, `"field"`, `"trap"`, `"monster"`, `"species"`, `"npc"`, `"zone"`. |
| **Item drops & trap cleanup** | `world.spawn_item(pos, item_id, qty, allow_overflow?, flags?)`, `world.spawn_item_group(pos, group_id, flags?)`, `world.spawn_item_in_container(...)`, `world.remove_item(pos, handle)`, `world.remove_trap(pos)` | `spawn_item` returns `CcbWorldSpawnItemResult` with live `GameHandle` entries (non-charge items capped at `100` instances per call). |
| **Area transforms & emissions** | `world.transform_radius(pos, radius, transform_id, opts?)`, `world.transform_line(p1, p2, transform_id)`, `world.emit(pos, emit_id, chance?)` | Applies `TerrainTransform` rules across `0..60` tiles (`opts.delay` queues timed events); `schedule_location_revert` / `schedule_location_copy` snapshot and restore whole OMTs. |
| **Explosions, bash, noise & rads** | `characters.explosion(actor, opts)`, `sound.emit(pos, vol, cat, desc)`, character/item radiation APIs | `explosion` supports `target`, `power`, `fire`, `emp_blast`, `flashbang` and bashes tiles natively; `sound.emit` takes volume `0..1000`; inspect/apply radiation via character snapshots, `inventory.item_radiation`, or static mapgen `tile_edits` `'radiation'`. |

### Safe Teleportation and Entity Relocation

Always move live creatures, vehicles, and ground items through `ccb.services.relocation`, which cleanly maintains vehicle boarding state, container links, distant submap loading, and reality-bubble recentering:

```lua
local ccb = require("ccb")

local function evacuate_team_and_crate(avatar_handle, crate_item_handle, safe_abs_ms)
    -- 1. Safely teleport the avatar: force_safe picks a nearby unoccupied passable tile without teleglow
    local tp_res = ccb.services.relocation.teleport_avatar(avatar_handle, safe_abs_ms, {
        force_safe = true,
    })
    if not tp_res.ok or not tp_res.value.accepted then
        return false
    end
    -- 2. Relocate a top-level map crate: item_at preserves the source item if destination placement fails!
    if crate_item_handle:is_valid() then
        local item_res = ccb.services.relocation.item_at(crate_item_handle, tp_res.value.position)
        return item_res.ok and item_res.value.accepted
    end
    return true
end
```

Choosing the right `ccb.services.relocation` function:

- **Strict token-gated move `relocation.move(entity, map_tile_token, { strict = true })`**: accepts exact `Avatar`, `NPC`, `Monster`, or **`Vehicle`** handles (keeping `VehiclePart` handles valid across the move!), with zero fallback — fails closed if obstructed.
- **Safe creature teleportation**: `teleport_avatar(avatar, abs_ms, opts)`, `teleport_character(char, abs_ms, opts)`, and monster-capable `teleport_creature(creature, abs_ms, opts)`. Pass `{ force_safe = true }` to slide onto a nearby free tile without telefragging, or `{ force = true }` to allow telefrag fallback (distant avatar teleports automatically load/recenter the map, with zero involuntary teleglow). Direct raw placement is available via `set_position(creature, abs_ms)`.
- **Two distinct item relocation semantics**: `item_at(item, abs_ms)` preserves separate stacks and **retains the original item untouched if the destination rejects it**; `teleport_item(item, abs_ms)` merges charge stacks and **always consumes the source item even on destination rejection** (always check both `res.value.accepted` and `source_removed`).
- **Overmap & dimension travel**: `travel_to_omt(avatar, omt_token)` shifts the avatar to an `OvermapTileToken`; `local_at(abs_ms)` recenters the reality bubble; `travel_to_dimension(dim_id, opts)` transitions dimensions along with nearby followers (`npc_travel_radius`, `npc_travel_filter`), ground items (`item_travel_radius`), and an occupied vehicle (`take_vehicle = true`).

---

## Procedural Building Mapgen & Non-Destructive Patches

Every Overmap Terrain tile (`OMT`) expands into a **`24×24` map-square canvas** (`x = 0..23, y = 0..23`). Note the exact Lua Platform v1 entrypoints across `ccb.content` and `ccb.services.mapgen` for palettes, ASCII layouts, procedural scripts, and `MapgenPatch` updates:

### Palettes and ASCII Row Layouts

For structured rooms, bind single-character glyphs in a **palette** and draw up to 24 `rows` of ASCII art. At startup in `main.lua`, call `ccb.services.mapgen.register_palette` and `ccb.services.mapgen.define` (in ordered `*.data.lua` files, the static declarative equivalents are `ccb.content.define_mapgen_palette` and `ccb.content.define_mapgen`, which also support `tile_edits` operations like `'radiation'`, `'bash'`, and `'burn'`):

```lua
local ccb = require("ccb")
-- Register a reusable glyph palette during startup (before world_ready)
ccb.services.mapgen.register_palette {
    id = "cleanwater_bunker_palette",
    symbols = {
        ["#"] = "t_wall_metal", ["."] = "t_metal_floor", ["+"] = "t_door_metal_c",
        ["V"] = { terrain = "t_metal_floor", furniture = "f_cleanwater_purifier_valve" },
        ["S"] = { terrain = "t_metal_floor", furniture = "f_rack", item_group = "tools_electronics", item_group_chance = 90 },
    },
}
-- Overlay an 8x5 metal pump hut onto surface (z = 0) open fields without replacing base field mapgen
ccb.services.mapgen.define {
    id = "cleanwater_field_pump_hut",
    terrain_ids = { "field" }, z_min = 0, z_max = 0,
    primary = false, offset_x = 8, offset_y = 9,
    palettes = { "cleanwater_bunker_palette" },
    rows = { "########", "#V....S#", "#......#", "#......#", "###+####" },
}
```

- **Startup-only registration & bounds**: `register_palette` and `define` must run before `world_ready` (quotas inspectable via `ccb.services.mapgen.limits()`: up to `4096` palettes and `4096` definitions, requiring `offset_x + width <= 24` and `offset_y + height <= 24`).
- **Primary vs. overlay**: `primary = true` (default) acts as the main generator for custom `terrain_ids`; `primary = false` stamps your `rows` on top of vanilla terrain after primary generation completes. Also accepts `fill_terrain`, `before_generate`, and `after_generate`.

### Procedural Callbacks with ScriptMapgenContext

When room geometry, doorway alignment, or hazards depend on neighbor OMTs (`ctx:north()`, etc.) and seeded RNG, attach a `ccb.runtime.handler` via `ccb.services.mapgen.on_generate` or `on_postprocess` receiving `{ context = ScriptMapgenContext }`:

```lua
local ccb = require("ccb")
ccb.runtime.handler("build_cleanwater_outpost", function(payload)
    local ctx = payload and payload.context
    -- Validate context and roll a deterministic 1-in-4 spawn chance via ctx:random_chance
    if not ctx or not ctx:valid() or not ctx:random_chance(1, 4) then return end
    -- Carve a 10x10 metal chamber inside the 24x24 OMT and place a north-facing door
    for x = 7, 16 do
        for y = 7, 16 do
            local border = (x == 7 or x == 16 or y == 7 or y == 16)
            ctx:set_terrain_id(x, y, border and "t_wall_metal" or "t_metal_floor")
        end
    end
    ctx:set_terrain_id(11, 7, "t_door_metal_c")
    ctx:set_furniture_id(10, 10, "f_cleanwater_purifier_valve")
    ctx:place_item_group(12, 9, 14, 11, "tools_electronics", 85, "your_followers")
    -- Stage loot zones and static NPCs via queue_*; published automatically once the submap commits
    ctx:queue_zone(12, 9, 14, 11, "LOOT_UNSORTED", "your_followers", "Purifier Parts", "")
    ctx:queue_npc(11, 12, "cleanwater_field_scout", "cleanwater_outpost_guard_01")
end, 1)
ccb.services.mapgen.on_postprocess("build_cleanwater_outpost", { terrain_ids = { "field" }, z_min = 0, z_max = 0 })
```

`ScriptMapgenContext` sandbox rules and method groups:

- **Transactional submap sandbox**: **ordinary `ccb.services.*` write calls are forbidden inside mapgen callbacks**. Every `ctx:*` mutation runs inside an operation-budgeted submap transaction (`ctx:operations_remaining()`), rolling back every wall, item, and queued NPC automatically if an error occurs. Always use deterministic `ctx:random_int(min, max)` and `ctx:random_chance(num, den)`.
- **Neighbor & tile access**: inspect `ctx:id()`, `ctx:zlevel()`, `ctx:get_rotation()`, `ctx:north()` / `east()` / `south()` / `west()` / `above()` / `below()`, and `terrain_at` / `furniture_at` / `trap_at`; mutate tiles with `reset(ter_id)`, `set_terrain_id`, `set_furniture_id`, `set_trap_id`, `add_field` / `remove_field`, `make_rubble`, and `fill_groundcover`.
- **Props, terminals, creatures & staged queues**: place objects with `place_item`, `place_item_group`, `set_item_faction`, `place_sealed_item`, `place_liquid`, `place_vending_machine`, `place_gas_pump`, `place_computer` (plus `add_computer_option` / `set_computer_access_handler` / `add_computer_chat_topic`), `place_sign`, `set_graffiti`, `place_monster`, `place_monster_group`, and `place_corpse`. Stage zones and NPCs with `queue_zone` and `queue_npc` (up to `128` each; existing `unique_id` NPCs skip placement automatically).

### Non-Destructive Vanilla Patches and MapgenUpdateToken

To add custom loot racks, workstations, or quest NPCs into vanilla buildings **without copying or overriding vanilla mapgen definitions**, author a `MapgenPatch` at load time via `ccb.content.add_update_mapgen` (or `add_nested_mapgen`), then resolve its `MapgenUpdateToken` at runtime to upgrade any `OvermapTileToken`:

```lua
local ccb = require("ccb")
-- Register a reusable non-destructive OMT patch during Mod loading (layout is a MapgenPatch)
ccb.content.add_update_mapgen {
    id = "cleanwater_upgrade_relay_room",
    build = function(layout)
        layout:keep_orientation()       -- Respect the target OMT's existing rotation
        layout:preserve_tile_contents() -- Keep existing furniture, traps, and items when laying floor
        layout:terrain({ 9, 14 }, { 9, 14 }, "t_metal_floor")
        layout:furniture(11, 11, "f_cleanwater_purifier_valve")
        layout:place_item_group("tools_electronics", { 12, 13 }, 11, { chance = 100 })
        layout:spawn_npc("cleanwater_field_scout", 10, 12, { unique_id = "relay_chief_01" })
    end,
}
```

Once in-game, resolve the target `OvermapTileToken` alongside your registered `MapgenUpdateToken` and commit transactionally:

```lua
local ccb = require("ccb")
local function apply_relay_upgrade(target_abs_omt)
    local omt_res = ccb.services.overmap.tile_token(target_abs_omt)
    local upd_res = ccb.services.mapgen.update_token(
        ccb.services.types.id("update_mapgen", "cleanwater_upgrade_relay_room")
    )
    if not omt_res.ok or not upd_res.ok then return false end
    -- apply runs collision preflight + atomic rollback; ok is true only when state == "committed"
    local tx = ccb.services.mapgen.apply(omt_res.value, upd_res.value)
    return tx.ok and tx.value.state == "committed"
end
```

`MapgenPatch` methods and runtime execution modes:

- **`MapgenPatch` builder methods** (`x` and `y` accept either `0..23` or an inclusive `{ min, max }` range): `keep_orientation()`, `preserve_tile_contents()` vs. `erase_before_terrain()`, `clear_items(x1, y1, x2, y2)`, `terrain(x, y, id_or_weighted)`, `furniture(x, y, id_or_weighted)`, `place_item_group(group, x, y, opts?)`, `set_faction_owner(faction, x, y)`, `spawn_monster`, `spawn_group`, `spawn_npc`, `remove_npc(tpl, unique_id)`, plus nested stamping via `stamp_named(nested_id, x, y, z?)` and `stamp(other_patch, x, y, opts?)`.
- **`mapgen.apply(omt_tok, upd_tok, opts?)`**: accepts a registered `MapgenUpdateToken` only, providing **preflight collision checks and full transactional rollback** (`error.state` reports `'rejected' | 'rolled_back' | 'rollback_failed'`).
- **`mapgen.run_update(omt_tok, upd_or_patch, opts?)`**: accepts either a `MapgenUpdateToken` or an ad-hoc `ccb.services.mapgen.patch()` built live at runtime, and supports `{ mission = ... }` binding, without rolling back external NPC/vehicle/zone side effects.
- **`mapgen.schedule_update(omt_tok, upd_tok, delay, key?)`**: schedules a positive `TimeDuration` delayed update (firing 1 second after `delay` via native `UPDATE_MAPGEN` timed events).

---

## Related Tutorials & API Reference

- **Related Modding Tutorials**:
  - [Runtime Scripting & Services](scripting-and-services.md): read/write callback phases, generation-safe handles, and `CcbResult` error envelopes.
  - [NPC Dialogue and Scripted Mapgen](dialogue-and-mapgen.md): trigger `add_update_mapgen` upgrades directly from dialogue choices via `act.update_map`.
  - [Overmap, Zones & Weather](overmap-zones-and-weather.md): `ccb.services.overmap` searches, placing multi-tile `OvermapSpecial` facilities, and loot zones.
  - [Monsters, Loot Tables & Hordes](monsters-loot-and-hordes.md): authoring `ItemGroup` loot pools, `MonsterGroup` defenders, and overmap horde beacons.
  - [Recipes & Construction](recipes-and-construction.md): letting players build your custom `Terrain` and `Furniture` in-game via `ccb.content.Construction`.
  - [Vehicles & Orbital Space](vehicles-and-space.md): vehicle prototypes, part manipulation, and orbital radiation models.
- **API Dictionary Volumes**:
  - [World, Map & Vehicles Services](../api/lua/v1/reference/services-world.md#ccbcoordsapi): complete function cards for `ccb.services.coords`, `map`, `world`, `relocation`, `mapgen`, and `overmap`.
  - [Content Builders Reference](../api/lua/v1/reference/content.md#terraindefinition): complete parameter cards for `TerrainDefinition`, `FurnitureDefinition`, `TrapDefinition`, `FieldTypeDefinition`, `ScriptMapgenContext`, and `MapgenPatch`.
  - [Lua Platform v1 Cheatsheet](../api/lua/v1/cheatsheet.md).
