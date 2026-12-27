---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.overmap-zones-and-weather
title: Overmap, Zones & Weather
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
- src/scripting/lua_platform/weather/weather_forecast.cpp
- src/scripting/lua_platform/zones/zone_create.cpp
source_symbols:
- CcbOvermapApi
- CcbZonesApi
- CcbWeatherApi
- WeatherType
source_queries: []
source_fingerprint: fc692aec661a51c758e5d6b4d6c4f48cf2eafa68f83262788336a00a4639066e
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 33a4a5f8bf7f098331a31b4a7e7d3d4c6a56729fba18e74da9430e90c80944d5
prerequisites:
- mods.local-map-and-mapgen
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/overmap-zones-and-weather/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/overmap-zones-and-weather/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/overmap-zones-and-weather/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/overmap-zones-and-weather/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/weather/weather_forecast.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/weather/weather_forecast.cpp
- path: src/scripting/lua_platform/zones/zone_create.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/zones/zone_create.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.overmap-zones-and-weather%29%3A+&body=Document+ID%3A+mods.overmap-zones-and-weather%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Overmap, Zones & Weather

In Cataclysm: Cleanwater Bomb, the `24×24` tactical room around the player is just a single pixel of the world. Three engines behind the scenes decide how cities and highways spread across the horizon, where faction companions sort loot or till crops, and when the sky turns into acid mist or a portal storm: the **overmap**, **activity and faction zones**, and **weather and climate**.

Before writing any Lua code, keep four architectural rules in mind:

1. **Load-Time Registration vs. Live Runtime Services**: Static world definitions—overmap terrains, multi-tile specials, city buildings, location predicates, regional biome settings (`ccb.content.OvermapTerrain`, `OvermapSpecial`, `CityBuilding`, `OvermapLocation`, `RegionSettings`), and custom weather definitions (`ccb.content.WeatherType`, `WeatherGenerator`)—register at startup through `ccb.content`. The engine validates every terrain reference, Z-stack length, and occurrence interval during global finalization and rolls back the entire Mod transaction cleanly on error. Once a save loads (`world_ready`), live inspection and mutations run through `ccb.services.overmap`, `ccb.services.zones`, and `ccb.services.weather`.
2. **Typed Coordinate Scales**: CCB never guesses whether a raw `{ x, y, z }` table means a tactical tile or a regional cell. Every function in `ccb.services.overmap` **strictly requires an absolute overmap-terrain coordinate** (`abs_omt`, where each cell spans `24×24` `ms` map squares across 21 vertical Z-levels from `-10` through `+10`). By contrast, `ccb.services.zones` and weather sampling operate on map-square coordinates (`abs_ms` for global world zones, `rel_ms` for avatar-relative personal zones). Passing the wrong coordinate scale raises an immediate validation error.
3. **Generation-Bound Tokens and Optimistic Concurrency**: Single-tile overmap edits use an `OvermapTileToken` paired with a compare-and-swap `expected_revision` integer so concurrent handlers never silently overwrite terrain or player map notes. Zone mutations require a live `ZoneToken` whose `:is_valid()` check turns `false` automatically if the zone is removed or the world reloads.
4. **Explicit Physical and Calendar Units**: Weather durations use game turns (`1 turn = 1 second`) or `TimeDuration` values; temperatures store canonical kelvins (`K`) inside `UnitValue<temperature>` while exposing convenient Celsius numbers (`temperature_c`) on snapshots; wind speeds use miles per hour (`mph`); precipitation rates use millimeters per hour (`mm/h`).

Keep [Content Definitions](../api/lua/v1/reference/content.md) and [World, Map & Vehicle Services](../api/lua/v1/reference/services-world.md) open alongside this chapter whenever you need an exhaustive field listing.

---

## Registering Overmap Content

The overmap governs what each `24×24` map-square cell represents at world generation, how far players can see across it, how dense its static monster groups are, and how road or subway networks link settlements together.

### Overmap Terrains and Locations

An overmap terrain defines the symbol, sight cost, travel cost, monster density, and entry/exit callbacks of a single overmap cell. An `OvermapLocation` groups one or more terrains (or terrain flags) into a named placement pool—such as `"wilderness"`, `"land"`, or your own custom site pool—so multi-tile specials know where they are allowed to spawn.

In `main.lua` (or modules required by it), build terrains and location pools with `ccb.content.OvermapTerrain` and `ccb.content.OvermapLocation`:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Register a named callback fired whenever the player enters this overmap cell
ccb.runtime.handler("my_mod_enter_relay", function()
    ccb.services.messages.add("Your radio picks up a faint purifier beacon carrier.", "info")
end)

-- Define the overmap terrain; name must use singular content.text(), never plural_text
content.add(content.OvermapTerrain {
    id = "cleanwater_relay_tower",
    name = content.text("cleanwater relay tower"),
    symbol = "T",
    color = "c_cyan",
    see_cost = "low",          -- Minimal line-of-sight obstruction on the overmap
    travel_cost = "road",      -- Treated like a road segment by overmap pathfinding
    monster_density = 2,       -- Low baseline static monster-group density
    flags = { "NO_ROTATE" },   -- Keep a single unrotated terrain ID instead of 4 directions
    on_entry = "my_mod_enter_relay",
})
```

Next, group that terrain alongside open fields into a reusable `OvermapLocation` placement pool:

```lua
local content = require("ccb").content

-- Any cell matching one of these terrain IDs satisfies cleanwater_relay_sites
content.add(content.OvermapLocation {
    id = "cleanwater_relay_sites",
    terrains = { "field", "cleanwater_relay_tower" },
})
```

When authoring large terrain catalogs inside ordered `*.data.lua` files (`ordered_data_files = true`), you can also call `ccb.content.define_overmap_terrain(options)`—which supports inline `mapgen`, `directional_mapgen`, `spawns`, `copy_from`, and `abstract` templates—or `ccb.content.patch_overmap_terrain(options)` to patch an array of existing terrain IDs in load order.

Key options and validation pitfalls for overmap terrains and locations:

- **`OvermapTerrain` options**:
    - `id` (`string`, required): stable overmap-terrain ID. Without `"NO_ROTATE"`, rotatable terrains may resolve directional variants (such as `_north`) during native loading.
    - `name` (`string | LocalizedText`): player-facing label shown on the overmap, defaulting to `id`. **Plural text is rejected** here—always use `content.text(...)` or a plain string.
    - `symbol` and `color` (`string`): single Unicode codepoint and native color ID (`"c_cyan"`, `"c_green"`, `"white"`, etc.).
    - `see_cost` and `travel_cost` (`string`): native overmap vision-cost enum (`"none"`, `"low"`, `"medium"`, `"high"`, `"opaque"`) and fast-travel pathfinding cost enum (`"road"`, `"field"`, `"forest"`, `"impassable"`).
    - `vision_levels` (`string`, default `"default"`): references an `OvermapVision` profile controlling how the cell looks at vague, outline, detail, and full recon levels.
    - `on_entry` and `on_exit` (`string`, optional): named `ccb.runtime.handler` callbacks invoked when traversing into or out of the cell.
    - `monster_density` (`integer`, optional) and `flags` (`string[]`, optional): static spawn density and behavior flags such as `"LINEAR"`, `"SHOULD_ROTATE"`, or `"RIVER"`.
- **`patch_overmap_terrain` fill pitfall**: in `.data.lua`, omitting `uniform_terrain` on `patch_overmap_terrain` follows native overmap inheritance rules and **clears** any inherited uniform fill terrain. Re-specify `uniform_terrain` explicitly whenever you want to keep it.
- **`OvermapLocation` and companion builders**:
    - `OvermapLocation` accepts `terrains` and `flags` tables up front and also supports chained `:terrain(terrain_type_id)` and `:terrain_flag(flag)` calls.
    - Pair with `content.OvermapLandUseCode`, `content.OvermapVision`, and `content.OvermapConnection` when introducing custom road, trail, or tunnel networks.

### Overmap Specials and City Buildings

A single `24×24` cell rarely fits a multi-wing laboratory, a two-level underground bunker, or an outpost with an access road. `ccb.content.OvermapSpecial` assembles multiple relative `(dx, dy, dz)` overmap cells into one multi-tile, multi-Z-level landmark, while `ccb.content.CityBuilding` aliases fixed-footprint structures drawn directly by city zoning pools (matching `define_fixed_overmap_special`, `define_mutable_overmap_special`, and `define_city_building` in ordered `.data.lua` files).

The snippet below registers a two-level wilderness bunker (`z = 0` surface tower plus `z = -1` basement) that automatically extends a dirt road link toward the nearest road network, alongside a single-tile kiosk for city shopping districts:

```lua
local content = require("ccb").content

-- Register a 2-Z-level wilderness special spanning surface (z=0) and basement (z=-1)
content.add(content.OvermapSpecial {
    id = "Cleanwater_Field_Bunker",
    terrains = {
        { point = { 0, 0, 0 }, terrain = "cleanwater_relay_tower", locations = { "field" } },
        { point = { 0, 0, -1 }, terrain = "bunker_basement", locations = { "subterranean_empty" } },
    },
    connections = {
        { point = { 0, -1, 0 }, from = { 0, 0, 0 }, connection = "local_road" },
    },
    city_distance = { 6, 30 }, -- Keep 6..30 OMTs away from the nearest city edge
    city_size = { 2, 16 },     -- Only place near towns within size range 2..16
    occurrences = { 1, 2 },    -- Target 1..2 placements per 180x180 OMT overmap sector
    rotate = true,             -- Allow 90-degree rotations of the footprint and road link
    flags = { "SAFE_AT_WORLDGEN" },
})
```

For urban structures drawn by city zoning pools, use `ccb.content.CityBuilding`:

```lua
local content = require("ccb").content

-- Register a single-tile city building eligible for weighted city shop pools
content.add(content.CityBuilding {
    id = "city_cleanwater_kiosk",
    terrains = { { point = { 0, 0, 0 }, terrain = "cleanwater_kiosk" } },
    locations = { "land" },
    flags = { "CLASSIC" },
})
```

To append custom flags to an existing vanilla special without duplicating its layout, call `ccb.content.extend_overmap_special_flags("evac_center", { "MY_MOD_SAFE_HAVEN" })`.

Core options on `OvermapSpecial` and `CityBuilding`:

| Field | Type & Default | Purpose & Validation Rules |
| :--- | :--- | :--- |
| `terrains` | `OvermapSpecialTerrainOptions[]` | Relative footprint tiles. Each entry specifies `point = { dx, dy, dz }`, `terrain` (omit or leave empty to enforce a location check without placing a terrain), optional per-tile `locations`, faction camp fields `camp` / `camp_name`, and `flags`. |
| `connections` | `OvermapSpecialConnectionOptions[]` | Automatic road, subway, or sewer links. `point` is the relative exit coordinate, `from` is the optional source tile inside the special, `connection` names an `OvermapConnection` ID (e.g. `"local_road"`), and `existing = true` requires an already-built connection at the target. |
| `locations` | `string[]` (optional) | Default `OvermapLocation` IDs applied to every footprint tile that omits its own `locations` list. |
| `city_distance` | `[min, max]` (optional) | Inclusive minimum and maximum distance in OMT cells from a city boundary (wilderness specials). |
| `city_size` | `[min, max]` (optional) | Inclusive city-size interval `[min, max]` required for placement. |
| `occurrences` | `[min, max]` | Inclusive per-overmap count interval by default, or global/percentage semantics when paired with `"GLOBALLY_UNIQUE"` or probability flags. |
| `rotate` | `boolean` (default `true`) | Whether the special may rotate in four cardinal directions. Set `false` when using unrotatable directional terrains that must stay north-aligned. |
| `priority` | `integer` (default `0`) | Sector placement priority; higher values claim valid sites before lower-priority specials. |
| `condition_handler` / `on_place` | `string` (optional) | Optional `ccb.runtime.handler` IDs for custom placement eligibility checks and post-placement hooks. |

### Regional Settings and Biome Patches

Registering a `CityBuilding` or `WeatherGenerator` makes the definition exist, but regional settings control where and how often the world generator actually spawns it. `ccb.content.RegionSettingsCity` configures urban zoning weights, while `ccb.content.RegionSettings` governs terrain strata, forests, rivers, highways, and regional climate.

Using `extends = "default"` snapshots the vanilla region first so you can patch individual pools—such as `add_shops`—without wiping out vanilla houses and stores:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Clone the default city profile and inject our kiosk into the shop pool at weight 150
content.add(content.RegionSettingsCity {
    id = "cleanwater_city_profile",
    extends = "default",
    add_shops = {
        { "city_cleanwater_kiosk", 150 },
    },
})

-- Clone the default regional settings, wire in the city profile, and disable highways
content.add(content.RegionSettings {
    id = "cleanwater_region",
    extends = "default",
    cities = "cleanwater_city_profile",
    highways = false,          -- Pass false to disable an inherited biome/network feature
    place_swamps = true,       -- Keep swamp generation active
    max_urbanity = 6,          -- Cap maximum urban density (vanilla default is 8)
})
```

Important rules when patching or replacing regional settings:

- **Additive vs. replacement building pools**: on `RegionSettingsCity`, `add_houses`, `add_shops`, and `add_parks` append to or reweight entries in the inherited pool. Setting `houses`, `shops`, or `parks` **replaces the entire inherited pool**—ideal for total-conversion exoplanet or wasteland Mods.
- **Exact 21-layer `default_oter` stack**: when overriding vertical strata via `default_oter`, you **must pass an array of exactly 21 overmap terrain IDs** ordered strictly from the highest sky layer (`z = +10`) down to the deepest cavern layer (`z = -10`).
- **Disabling inherited biome features**: `forests`, `forest_trails`, `rivers`, `lakes`, `ocean`, `highways`, and `ravines` accept either a sub-profile ID string (built via `RegionSettingsForest`, `RegionSettingsRiver`, `RegionSettingsLake`, `RegionSettingsHighway`, etc.) or `false` to disable the inherited generator completely. Boolean switches `place_roads` (default `true`), `place_railroads` (default `false`), and `place_specials` (default `true`) toggle major passes.
- **Activating your region**: replace `"default"` via `content.replace(...)` to modify the primary world, or bind a custom region to a pocket/alternate dimension via `content.DimensionRegionLayout` (`uniform_region = "cleanwater_region"`) and `content.Dimension`.

---

## Runtime Overmap Queries and Markers

Once the world is live, `ccb.services.overmap` lets quest scripts, recon drones, radio terminals, and faction events project coordinates, reveal fog of war, read or mutate overmap terrains and player map notes, and search for nearby cities or specials.

### Coordinate Conversion and Map Reveal

Creature and vehicle snapshots report positions in absolute map squares (`abs_ms`). Before calling any `ccb.services.overmap` function, project that position to the `omt` scale via `:project_to("omt")` (or `ccb.services.coords.project_to(pos, "omt")`):

```lua
local ccb = require("ccb")
local services = ccb.services

-- Project the avatar's live map-square position (abs_ms) to an overmap tile (abs_omt)
local avatar = services.handles.avatar()
if avatar:is_valid() then
    local snap = services.creatures.snapshot(avatar)
    if snap.ok then
        local center_omt = snap.value.position:project_to("omt")
        -- Reveal existing overmap tiles within a 5-OMT square radius (bounded to 0..30)
        local rev = services.overmap.reveal(center_omt, 5)
        if rev.ok then
            -- rev.value.changed reports how many tiles gained a higher vision level
            local target_omt = center_omt + services.coords.tripoint_rel_omt(12, 0, 0)
            -- Reveal a travel route 12 OMTs east (per-node radius 1; false allows off-road detours)
            services.overmap.reveal_route(center_omt, target_omt, 1, false)
        end
    end
end
```

How coordinate projection and the three reveal methods differ:

- **Scale conversions (`ccb.services.coords`)**:
    - `abs_ms_pos:project_to("omt")` floors a map-square coordinate to its enclosing `abs_omt` tile; `abs_ms_pos:project_remain("omt")` extracts the `0..23` sub-tile offset within that OMT.
    - `abs_omt_pos:project_to("ms")` converts an `abs_omt` coordinate back to its northwest corner in `abs_ms` map squares. You can also construct coordinates directly with `services.coords.tripoint_abs_omt(x, y, z)` and `tripoint_rel_omt(dx, dy, dz)`.
- `overmap.reveal(center, radius)`: bounded, non-generating square reveal (`radius` `0..30`). Inspects **already existing** overmap tiles only (`existing_only = true`) without forcing unvisited overmap sectors to generate, returning `CcbResult<CcbOvermapRevealResult>` (`scanned`, `existing`, `changed`, `vision`).
- `overmap.reveal_native(center, radius)`: native `CIRCLEDIST`-aware reveal (`radius` `0..36`) that **may lazily generate missing overmaps** along sector borders, returning `true` if at least one tile's vision level changed.
- `overmap.reveal_route(start_abs_omt, end_abs_omt, radius, road_only)`: searches for a same-Z-level path between two `abs_omt` points and reveals `0..30` tiles around each node (`road_only = true` restricts routing to the starting road/tunnel network; `false` penalizes off-road tiles while rejecting rivers). Inspect runtime bounds anytime via `overmap.limits()`.

### Reading and Editing Terrain and Player Notes

Reading or mutating an individual overmap cell—whether changing its terrain, marking it explored, or placing a dangerous player map note—follows a three-step compare-and-swap workflow: acquire an `OvermapTileToken`, read its `CcbOvermapTileSnapshot`, and pass `snap.revision` to `overmap.edit`:

```lua
local services = require("ccb").services

-- Acquire an OvermapTileToken and verify its sector exists before editing
local tok_res = services.overmap.tile_token(services.coords.tripoint_abs_omt(10, 15, 0))
if tok_res.ok and tok_res.value:is_valid() then
    local snap_res = services.overmap.snapshot(tok_res.value)
    if snap_res.ok and snap_res.value.exists then
        local full_vision = services.enums.value("OmVisionLevel", "full")
        -- Supply snap.revision for optimistic concurrency; write vision and a danger note
        local edit_res = services.overmap.edit(tok_res.value, snap_res.value.revision, {
            set_seen = full_vision,
            set_explored = true,
            set_note = { value = "Contaminated reservoir: caustic runoff!" },
            set_note_danger = { dangerous = true, radius = 3 },
        })
        if edit_res.ok and edit_res.value.changed then
            services.messages.add("Marked hazard radius on your overmap.", "warning")
        end
    end
end
```

Key fields on `CcbOvermapTileSnapshot` and `CcbOvermapTileChanges`:

- **Snapshot fields (`overmap.snapshot(token)`)**:
    - `exists` (`boolean`): `false` if the enclosing overmap sector has not been generated yet (in which case terrain/note fields are `nil`, leaving only `position`, `epoch`, and `revision`).
    - `revision` (`integer`): per-tile compare-and-swap revision required by `overmap.edit(token, expected_revision, changes)`.
    - `terrain` (`GameId<overmap_terrain>`), `terrain_type` (base terrain string stripped of direction/connection suffixes), `name`, `visible_name`, `rotation`, and `generated` (`true` once tactical mapgen has run on that OMT).
    - `vision` (`GameEnum<OmVisionLevel>`: `"unseen"`, `"vague"`, `"outlines"`, `"details"`, or `"full"`), `seen` (`boolean`), and `explored` (`boolean`).
    - `note` (`string | nil`), `note_dangerous` (`boolean`), `note_danger_radius` (`integer`, `-1` when not dangerous; auto-travel avoids dangerous radii), `extra`, `has_camp`, and `has_vehicle`.
- **Mutation fields (`CcbOvermapTileChanges`)**:
    - `set_terrain`: `GameId<overmap_terrain>` constructed via `services.types.id("overmap_terrain", "...")`.
    - `set_seen`: `GameEnum<OmVisionLevel>` constructed via `services.enums.value("OmVisionLevel", "...")`; `set_explored` accepts a `boolean`.
    - `set_note`: **mutually exclusive shape**—pass `{ value = "text" }` to set/replace a note, or `{ clear = true }` (`clear` must be literally `true`) to erase an existing note.
    - `set_note_danger`: requires both fields `{ dangerous = boolean, radius = integer }` with `radius` in `0..100`.

### Searching Nearest Specials and Cities

`ccb.services.overmap` provides two complementary search families: **bounded buffer queries** (`search`, `closest`, `random`, `closest_city`) that scan already-loaded overmaps without generating new world sectors, and **mission-grade target resolution** (`find_target`) that can optionally place a missing `OvermapSpecial` on demand:

```lua
local ccb = require("ccb")
local services = ccb.services

local origin_omt = services.coords.tripoint_abs_omt(0, 0, 0)

-- 1. Locate the nearest city already seen by the player (known = true)
local city_res = services.overmap.closest_city(origin_omt, true)
if city_res.ok and city_res.value ~= nil then
    services.messages.add("Locked onto nearest known settlement.", "info")
end

-- 2. Locate an unseen special; set fallback_to_origin = false so misses return nil!
local bunker_omt = services.overmap.find_target(origin_omt, "cleanwater_relay_tower", {
    special = services.types.id("overmap_special", "Cleanwater_Field_Bunker"),
    unseen_only = true,
    create_special = true,      -- Attempt dynamic placement if none exists in search_range
    fallback_to_origin = false, -- Crucial: return nil on a miss instead of origin_omt!
})
if bunker_omt ~= nil then
    services.overmap.reveal(bunker_omt, 1)
end
```

Comparison of overmap search and predicate methods:

| Function | Return Type | Purpose & Common Pitfalls |
| :--- | :--- | :--- |
| `overmap.search(origin, options?)` | `table` page | Returns a bounded page of `CcbOvermapTileSnapshot` entries filtered by `types`, `exclude_types`, `special`, `minimum_radius`, `radius`, `radius_z`, `seen`, `explored`, `offset`, and `limit`. |
| `overmap.closest(origin, options?)` | `CcbResult` | Returns the closest matching `CcbOvermapTileSnapshot` (or `nil` in `value` on miss); use `overmap.random(origin, options?)` for uniform random selection. |
| `overmap.closest_city(origin, known?)` | `CcbResult` | Finds the closest city snapshot (`known` defaults to `false`). |
| `overmap.find_target(origin, selector, options?)` | `TripointCoord \| nil` | Mission-style target finder. **Watch out**: `options.fallback_to_origin` **defaults to `true`**, returning `origin` when a search misses! Always set `fallback_to_origin = false` when your script needs to detect misses cleanly. |
| `overmap.matches(pos, selector, match?)` | `boolean` | Tests a single `abs_omt` against a terrain ID/selector with optional `GameEnum<OtMatchType>` (defaults to `"type"`); `matches_terrain(pos, terrain_id)` compares normalized base IDs without direction/connection suffixes. |
| `overmap.matches_location(pos, loc_id)` | `boolean` | Tests whether a cell matches an `OvermapLocation` ID (or `"FACTION_CAMP_ANY"` / `"FACTION_CAMP_START"`); use `matches_location_near(origin, loc_id, radius)` for `0..30` square-radius checks. |
| `overmap.is_in_city(pos)` / `is_safe(pos)` | `boolean` | Checks whether `pos` lies inside a city boundary or has only safe monster groups; camp checks also offer `is_camp(pos, include_legacy?)` and `is_camp_start(pos)`. |

---

## Activity and Faction Zones

Player- and faction-designated zones (`Y` menu)—loot-sorting piles, farm plots, construction blueprints, and no-pickup exclusions—drive both avatar batch activities and autonomous NPC camp labor. `ccb.content.ZoneType` lets you register new zone categories at startup, while `ccb.services.zones` creates, queries, resizes, toggles, and deletes zones at runtime via `ZoneToken`.

### Creating Loot, Farm, Construction, and No-Pickup Zones

Every zone belongs to one of three storage and coordinate kinds (`kind`), which determines its coordinate frame and mutability:

- **`"global"` (world/faction-anchored zones)**: stored in absolute map-square coordinates (`abs_ms`). Used for base loot sorting (`"LOOT_FOOD"`, `"LOOT_UNSORTED"`, `"LOOT_TOOLS"`), agriculture (`"FARM_PLOT"`), building layouts (`"CONSTRUCTION_BLUEPRINT"`), and mechanic benches (`"VEHICLE_SERVICE_OUTPUT"`).
- **`"personal"` (avatar-following zones)**: anchored to the avatar using **relative map-square offsets** (`rel_ms`, where `(0, 0, 0)` is the avatar's square). Ideal for personal exclusions like `"NO_AUTO_PICKUP"` and `"NO_NPC_PICKUP"`.
- **`"vehicle"` (vehicle-mounted read-only views)**: cargo/service zones attached to vehicle blueprints. They appear as read-only projections on the loaded map in `zones.list` and `zones.at`, but **cannot** be created with `zones.create` or mutated with `rename`, `set_position`, `set_enabled`, or `remove` (attempts fail closed with `error.code == "unsupported_vehicle_mutation"`).

> [!IMPORTANT]
> Because `end` is a reserved keyword in Lua, you **must** write `["end"] = ...` inside the options table passed to `zones.create`, and read snapshot/token end coordinates as `snap["end"]` or `token["end"]`. Writing bare `.end` or `end =` is a Lua syntax error.

The example below creates a `5×5` global faction `FARM_PLOT` east of the avatar and a `3×3` personal `NO_AUTO_PICKUP` buffer centered on the avatar:

```lua
local services = require("ccb").services

local snap = services.creatures.snapshot(services.handles.avatar())
if snap.ok then
    local c = snap.value.position
    -- Global faction farm zone: requires abs_ms coordinates and bracketed ["end"]
    local farm_res = services.zones.create({
        name = "East Purifier Crop Plot",
        type = services.types.id("zone", "FARM_PLOT"),
        faction = services.types.id("faction", "your_followers"),
        start = c + services.coords.tripoint_rel_ms(2, -2, 0),
        ["end"] = c + services.coords.tripoint_rel_ms(6, 2, 0),
        kind = "global",
        enabled = true,
    })
    if farm_res.ok then
        services.messages.add("Designated East Purifier Crop Plot.", "good")
    end
end
```

For an avatar-following exclusion zone, set `kind = "personal"` and supply `rel_ms` offsets relative to `(0, 0, 0)`:

```lua
local services = require("ccb").services

-- Personal no-pickup zone: kind = "personal" requires rel_ms relative offsets
local nopick_res = services.zones.create({
    name = "Personal Drop Buffer",
    type = services.types.id("zone", "NO_AUTO_PICKUP"),
    start = services.coords.tripoint_rel_ms(-1, -1, 0),
    ["end"] = services.coords.tripoint_rel_ms(1, 1, 0),
    kind = "personal",
})
```

To introduce a custom zone type for your own Mod activities, register `ccb.content.add(ccb.content.ZoneType { id = "MY_MOD_PURIFIER_INPUT", name = ccb.content.text("Purifier: Raw Water Input"), description = ccb.content.text("Drop untreated water containers here.") })` during content loading (singular text only), and inspect registered types anytime via `services.zones.types({ query = "LOOT" })` or `services.zones.type(zone_id)`.

### Listing, Resizing, Toggling, and Deleting Zones

Every `CcbZoneSnapshot` returned by `zones.create`, `zones.list`, or `zones.at` includes a generation-bound `ZoneToken` (`z.token`). Always verify `z.token:is_valid()` before passing it to `contains`, `set_position`, `rename`, `set_enabled`, `set_temporary_disabled`, or `remove`:

```lua
local ccb = require("ccb")
local services = ccb.services

-- List global zones (supports optional faction, type, kind, query, offset, and limit filters)
local page_res = services.zones.list({ kind = "global", limit = 32 })
if page_res.ok then
    for _, z in ipairs(page_res.value.items) do
        -- Confirm the token is still live and not a read-only vehicle-bound zone
        if z.token:is_valid() and not z.vehicle and z.name == "East Purifier Crop Plot" then
            -- Expand the southeast corner by 2 map squares (set_position takes start, finish)
            local new_end = z["end"] + services.coords.tripoint_rel_ms(2, 2, 0)
            services.zones.set_position(z.token, z.start, new_end)
            -- Pause the zone for winter without deleting it; use zones.remove(z.token) to delete
            local toggle_res = services.zones.set_enabled(z.token, false)
            if toggle_res.ok and toggle_res.value.changed then
                services.messages.add("Expanded and paused East Purifier Crop Plot.", "info")
            end
        end
    end
end
```

Summary of `ccb.services.zones` operations and coordinate round-trip rules:

- **Queries and spatial tests**:
    - `zones.list(options?)`: returns `CcbResult<CcbZoneListPage>` filtered by `faction`, `type`, `kind` (`"global" | "personal" | "vehicle"`), case-insensitive `query`, `offset`, and `limit`.
    - `zones.at(position, options?)`: lists zones covering a specific `abs_ms` map square.
    - `zones.get(token)`: resolves a `ZoneToken` to a fresh `CcbZoneSnapshot` (`center`, `invert`, `enabled`, `temporarily_disabled`, `displayed`, and `options` key/value descriptions).
    - `zones.contains(token, position)`: returns `CcbResult<boolean>` testing whether an `abs_ms` coordinate falls inside the zone (honoring `invert`).
- **Mutations and deletion (rejected on `"vehicle"` tokens)**:
    - `zones.set_position(token, start, finish)`: resizes or moves a zone. **Personal-zone round-trip rule**: on a personal zone (`z.personal == true`), `z.start` and `z["end"]` hold the current **absolute `abs_ms` view**, whereas `set_position` requires **relative `rel_ms` offsets**! Always read `z.relative_start` and `z.relative_end` when resizing a personal zone.
    - `zones.rename(token, name)`: updates the bounded zone name, returning `CcbResult<CcbZoneMutationResult>`.
    - `zones.set_enabled(token, enabled)` and `zones.set_temporary_disabled(token, disabled)`: toggle the persistent user switch or the engine's short-term activity-skip flag respectively.
    - `zones.remove(token)`: deletes the zone (`CcbResult<CcbZoneRemoveResult>`) and invalidates `token` immediately.

---

## Custom Weather and Climate Control

Weather in CCB drives far more than visual raindrops: it penalizes ranged accuracy and sight range, attenuates noise and solar irradiance, interrupts dangerous outdoor tasks, and applies passive environmental effects to exposed survivors.

### Defining Weather Types and Weather Generators

`ccb.content.WeatherType` constructs a weather definition whose fluent methods attach turn durations, particle animations, screen color tints, prerequisite transition chains, passive outdoor effects, and dynamic climate selection predicates.

The example below defines a high-priority `"cleanwater_acid_mist"` weather type that triggers when humidity reaches `85` under low barometric pressure, tints the screen yellow-green, cuts sunlight to `25%`, and corrodes unshielded travelers who are not sheltered inside a vehicle cabin:

```lua
local content = require("ccb").content

-- Step 1: configure optical, precipitation, temperature, and acoustic penalties
local acid_mist = content.WeatherType {
    id = "cleanwater_acid_mist",
    name = content.text("Caustic Acid Mist"),
    color = "light_green",
    map_color = "green",
    symbol = "%",
    sun_symbol = "☣",
    precipitation = "light",       -- 'none' | 'very_light' | 'light' | 'heavy'
    rains = true,                  -- Falls as liquid rain (affects wetness & rain catchers)
    dangerous = true,              -- Prompts players to interrupt ongoing outdoor activities
    sight_penalty = 1.15,          -- Per-tile visibility penalty factor (>= 1.0)
    ranged_penalty = 2,
    light_modifier = -25,
    sun_multiplier = 0.25,         -- Scales incoming solar irradiance to 25%
    temperature_delta_kelvin = -2, -- Drops effective ambient temperature by 2 K (2 °C)
    sound_attenuation = 3,
    sound_category = "drizzle",
    priority = 65,                 -- Higher priority replaces lower-priority eligible weather
}
```

Next, register the climate selection predicate, chain duration, screen tint, prerequisite weather, and outdoor passive corrosion, and commit with `content.upsert`:

```lua
local ccb = require("ccb")

-- Selection predicate receives a read-only WeatherConditionPayload and returns a boolean
ccb.runtime.handler("my_mod_acid_mist_cond", function(sample)
    return sample.humidity >= 85 and sample.pressure < 1005
end)

acid_mist:duration(300, 1800)      -- Lasts 300..1800 turns (5..30 minutes) per roll
    :tint({ red = 170, green = 220, blue = 120, strength = 0.25 })
    :requires("cloudy")
    :condition("my_mod_acid_mist_cond")
    :passive_effect({
        effect = "corroding",
        minimum_duration_turns = 5,
        maximum_duration_turns = 15,
        immune_inside_vehicle = true, -- Enclosed vehicle occupants stay protected
        chance_outside_vehicle = 25,  -- 25% application chance per check when exposed
        environmental_resistance = { torso = 4, head = 4 },
        message = ccb.content.text("Caustic mist stings your exposed skin!"),
    })
ccb.content.upsert(acid_mist)
```

To add or exclude weather types in a region's climate cycle, define a `ccb.content.WeatherGenerator` (`inherits = "default"`, optional `base_temperature`, `base_humidity`, `base_pressure`, `base_wind`, seasonal modifiers, plus `:whitelisted_weather("cleanwater_acid_mist")` or `:blacklisted_weather("portal_storm")`) and reference its `id` in `RegionSettings.weather`.

Additional fluent methods on `WeatherType`:

- `:condition(handler_id)`: without a condition handler, the weather is **unconditionally eligible** whenever its `:requires(...)` chain and generator lists allow. The callback's `sample` (`WeatherConditionPayload`) provides `daylight`, `dimension`, `temperature_kelvin`, `temperature_celsius`, `humidity`, `pressure`, `windpower`, `wind_direction`, `turn`, and `location`.
- `:animation({ factor, color, symbol })`: configures ASCII/overlay particle density and glyph color.
- `:debug_actions({ enter_handler?, leave_handler? })`: invoked **only** when forcing weather transitions from the debug weather menu (in leave-then-enter order), never during natural weather rolls.

### Inspecting Forecasts and Overriding Live Weather

At runtime, `ccb.services.weather` lets scripts inspect current meteorology and multi-hour forecasts, or override weather conditions, temperature, wind, lightning, and ambient sky light during scripted events:

```lua
local services = require("ccb").services

-- Read live weather and sample a 6-hour forecast in 1-hour steps (limit bounded to 0..168)
local cur = services.weather.current()
local fc = services.weather.forecast({
    step = services.time.duration(1, "hours"),
    limit = 6,
    respect_override = true,
})
if fc.returned > 0 and cur.precise.sun_irradiance > 200 and cur.precise.humidity < 90 then
    services.messages.add(string.format(
        "Ambient %.1f°C; next hour forecast: %s", cur.temperature_c, fc.items[1].weather.value
    ), "info")
end
```

During a scripted climax, lock in persistent weather, temperature, and wind overrides (and call `services.weather.clear_overrides()` afterward to restore natural climate rolls):

```lua
local services = require("ccb").services

-- Force a snowstorm at -15°C (converted to Kelvin UnitValue) with 35 mph northwest winds
local storm_id = services.types.id("weather_type", "snowstorm")
local freeze_temp = services.units.new("temperature", -15, "celsius")
local w_res = services.weather.set_override(storm_id)
local t_res = services.weather.set_temperature_override(freeze_temp)
local v_res = services.weather.set_wind({ speed_mph = 35, direction_degrees = 315 })
if w_res.ok and t_res.ok and v_res.ok then
    services.weather.activate_lightning()
end
```

Reference breakdown of `ccb.services.weather`—pay special attention to **persistent overrides** versus **transient single-sample setters**:

| Function | Bounds & Units | Behavior & Pitfalls |
| :--- | :--- | :--- |
| `weather.current()` | No arguments; returns `CcbWeatherCurrentSnapshot` | Reports `weather` (`GameId<weather_type>`), `temperature` (`UnitValue<temperature>` in K), `temperature_c` (°C), `wind_speed_mph`, `wind_direction_degrees`, `lightning_active`, active `*_override` fields, and `precise` (`humidity`, `pressure`, `precipitation_mm_per_hour`, `sunlight`, `sun_irradiance`, `moonlight`, `is_day`, `is_night`). |
| `weather.forecast(options?)` | `step`: `1m..24h`; `limit`: `0..168` | Samples future `CcbWeatherPointSnapshot` entries starting at `start` (default current turn) and `position` (default avatar `abs_ms`). Set `respect_override = true` to apply active overrides. |
| `weather.types(options?)` / `type(id)` / `generator()` | `options`: `query`, `dangerous`, `rains`, `offset`, `limit` | Inspects loaded `WeatherType` definitions or the active regional `WeatherGenerator` snapshot. |
| `weather.set_override(id)` / `clear_override()` | `GameId<weather_type>` | **Persistently locks** the active weather across refreshes until `clear_override()` or `clear_overrides()` runs. |
| `weather.set_temperature_override(uv)` / `clear_temperature_override()` | `UnitValue<temperature>` (`"kelvin"`, `"celsius"`, `"fahrenheit"`) | **Persistently locks** temperature. By contrast, `set_current_temperature(uv)` (`0..1000 K`), `set_humidity(n)`, `set_pressure(n)`, and `set_windpower(n)` mutate **only the current sample** and are replaced on the next normal weather refresh. |
| `weather.set_wind(options)` / `clear_overrides()` | `{ speed_mph?, direction_degrees?, clear_speed?, clear_direction? }` | Locks or clears wind speed (`mph`) and compass direction (`degrees`); `clear_overrides()` clears weather, temperature, and wind overrides all at once. |
| `weather.refresh()` / `request_update()` | No arguments | `refresh()` recomputes weather immediately and returns the updated snapshot; `request_update()` marks the normal update due this turn without immediate recomputation. |
| `weather.override_light(level, duration, key?)` | `level`: integer, `duration`: `TimeDuration` | Applies a keyed timed sky-light override (e.g. flares or eclipses; matching `key` replaces an existing pending event with `replaced = true`). Use `append_light_event` for unkeyed native appends, and `activate_lightning()` to trigger a lightning flash. |

---

## Related Tutorials and API Reference

- **Tactical Map Tiles and Mapgen**: populate the overmap terrains you registered here with walls, furniture, loot groups, and runtime update patches in [Local Map & Mapgen](local-map-and-mapgen.md).
- **Vehicles, Bunker Atmospheres, and Orbital Mechanics**: learn how vehicle-bound zones are authored on vehicle blueprints and how tropospheric/ionospheric physics complement surface weather in [Vehicles & Orbital Space](vehicles-and-space.md).
- **Faction Camps, Hordes, and Environmental Protection**: wire overmap camp sites and worker jobs in [NPCs, Factions & Camps](npcs-factions-and-camps.md), track overmap monster migrations in [Monsters, Loot & Hordes](monsters-loot-and-hordes.md), and configure effect resistances in [Effects, Mutations & Bionics](effects-mutations-and-bionics.md).
- **API Dictionary Volumes**:
    - [Content Definitions](../api/lua/v1/reference/content.md) (`OvermapTerrain`, `OvermapSpecial`, `CityBuilding`, `OvermapLocation`, `RegionSettings`, `ZoneType`, `WeatherType`, and `WeatherGenerator`)
    - [World, Map & Vehicle Services](../api/lua/v1/reference/services-world.md) (`ccb.services.overmap`, `ccb.services.zones`, and `ccb.services.weather`)
    - [Time, Coords, Units & Utility Services](../api/lua/v1/reference/services-utility.md) (`ccb.services.coords`, `ccb.services.units`, `ccb.services.enums`, and `ccb.services.time`)
    - [Quick Reference Cheatsheet](../api/lua/v1/cheatsheet.md)
