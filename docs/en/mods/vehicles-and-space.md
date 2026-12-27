---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.vehicles-and-space
title: Vehicles & Orbital Space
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
- src/scripting/lua_platform/vehicles/vehicle_live.cpp
source_symbols:
- Vehicle
- VehiclePart
- CcbVehiclesApi
- CcbSpaceApi
- CcbEnvironmentModelsApi
source_queries: []
source_fingerprint: ec209aa034e0cdb482fb1702fa6b8cb5d7304777e3b062c45791cb1488dcb4fb
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4438ae5de6954408a3b5eb8dd877f82c0d64b95b3684ebc6a7f27b23e8b0bbef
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/vehicles-and-space/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/vehicles-and-space/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/vehicles-and-space/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/vehicles-and-space/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/vehicles/vehicle_live.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/vehicles/vehicle_live.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.vehicles-and-space%29%3A+&body=Document+ID%3A+mods.vehicles-and-space%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Vehicles & Orbital Space

From solar-assisted wasteland armored vans and high-altitude rotorcraft to pressurized underground bunkers and cislunar orbital stations, Cataclysm: Cleanwater Bomb links ground vehicles and aerospace environments through a cohesive set of Lua Platform v1 content builders and runtime physics services.

Before authoring custom parts or orbital missions, keep four foundational contracts in mind:

1. **Transactional Blueprints and Deferred Turret Resolution**: Custom vehicle parts (`ccb.content.VehiclePart` / `define_vehicle_part`) and full vehicle prototypes (`ccb.content.Vehicle` / `define_vehicle`) register at load time. During global finalization, the engine validates mount coordinates, structural frame prerequisites, fuel items, and auto-generated weapon turrets (`turret_*`); any unresolved reference or invalid range rolls back the entire Mod candidate cleanly.
2. **Two-Tier Generation-Bound Handles—Never Index Parts by Array Offset**: Once a world loads (`world_ready`), `ccb.services.vehicles` addresses live vehicles inside the reality bubble via `GameHandle` (`kind == "vehicle"`). In part listings, `part.index` is **diagnostic ordering only** and shifts whenever parts break off or get uninstalled. Always pass the stable `part.handle` (`kind == "vehicle_part"`) returned by `vehicles.parts` when toggling engines/lights/turrets or inspecting cargo, and check `:is_valid()` plus `res.ok` on every call.
3. **Pure, Deterministic Environment and Orbital Solvers**: `ccb.services.environment_models` and `ccb.services.space` are side-effect-free mathematical services. They never mutate world state behind your back and can be evaluated safely inside any post-`world_ready` callback—including UI readouts and recurring timers—to compute bunker airlock pressure differentials, high-altitude hypoxia, HF ionospheric radio reflection, ground-station satellite passes, and hull-shielded radiation doses.
4. **Canonical Units**: Vehicle mass reports as `UnitValue<mass>` (canonical milligrams `mg`; call `:value("kilogram")` for `kg`); battery charge reports in kilojoules (`kJ`) and net charge/drain rate in milliwatts (`mW`), while part definitions accept watts (`W`) and cargo capacity in milliliters (`ml`); repair quotes and valuations use `cents`; atmospheric pressure uses pascals (`Pa`) and kelvins (`K`); orbital geometry uses kilometers (`km`), `km/s`, simulation seconds (`s`), and millisieverts (`mSv`).

Keep [Content Definitions](../api/lua/v1/reference/content.md) and [World, Map & Vehicle Services](../api/lua/v1/reference/services-world.md) handy whenever you want to look up an uncommon field signature.

---

## Defining Custom Vehicle Parts and Blueprints

Building a custom vehicle in CCB takes two steps: registering individual **vehicle parts** (`VehiclePart`) that occupy specific mount slots, and laying out frames, powertrains, tanks, batteries, lights, turrets, and cargo trunks across a 2D coordinate grid in a **vehicle prototype** (`Vehicle`).

### Vehicle Part Slots, Powertrains, and Repair Rules

CCB offers two complementary ways to declare vehicle parts depending on where your definition lives:

- **`ccb.content.VehiclePart` (with `content.add`)**: used in `main.lua` modules when attaching a Lua `on_activate` handler ID or configuring explicit numeric SI properties (`power_watts`, `epower_watts`, `size_ml`, aerodynamic `shell`, `transmission`, and `wheel.tire` compounds).
- **`ccb.content.define_vehicle_part`**: used inside ordered `*.data.lua` files (`ordered_data_files = true`), accepting human-readable unit strings (`size = "120 L"`, `folded_volume = "15 L"`, `folding_time = "20 seconds"`, `epower = "180 W"`) and inline install/removal work blocks.

First, here is a roof-mounted solar array in `main.lua` with continuous electrical output, install/repair requirements, and a named activation callback:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Register a named callback invoked when the player activates this part
ccb.runtime.handler("my_mod_solar_array_ping", function()
    ccb.services.messages.add("Roof purifier solar array completed self-cleaning.", "good")
end)
-- Define the roof solar part; name and description reject plural_text
content.add(content.VehiclePart {
    id = "cleanwater_solar_array",
    name = content.text("cleanwater auxiliary solar array"),
    description = content.text("A reinforced self-cleaning photovoltaic vehicle panel."),
    item = "solar_panel",          -- Base item consumed on install and yielded on removal
    location = "on_roof",          -- Mount slot; at most one part per slot on each (x, y) tile
    durability = 180,              -- Maximum part hit points before breaking
    epower_watts = 160,            -- Peak sunlight generation in watts (+ generates, - drains)
    categories = { "energy" },
    flags = { "SOLAR_PANEL", "ENABLED_DRAINS_EPOWER" },
    install = { skills = { mechanics = 3, electronics = 3 }, time_minutes = 30 },
    repair = { id = "welding_standard", multiplier = 1, skills = { mechanics = 2 }, time_minutes = 15 },
    on_activate = "my_mod_solar_array_ping",
})
```

To build a foldable recon cart or bicycle that collapses into an inventory item, **every** installed part must specify a folded volume. In an ordered `*.data.lua` file, `define_vehicle_part` expresses cargo size, `folded_volume`, and folding durations cleanly:

```lua
local ccb = require("ccb")

-- Define a foldable lightweight cargo basket inside an ordered .data.lua file
ccb.content.define_vehicle_part {
    id = "cleanwater_foldable_basket",
    name = ccb.content.text("foldable alloy cargo basket"),
    item = "foldable_wire_basket",
    location = "center",           -- Center slot (mutually exclusive with seats/trunks on that tile)
    durability = 90,
    size = "75 L",                 -- 75 liters (75,000 ml) of cargo volume when unfolded
    folded_volume = "6 L",         -- Volume contributed when folded; omitting prevents folding
    folding_time = "15 seconds",
    unfolding_time = "15 seconds",
    flags = { "CARGO", "FOLDABLE", "BOARDABLE" },
    requirements = {
        install = { skills = { { "mechanics", 1 } }, duration = "10 m" },
        removal = { skills = { { "mechanics", 1 } }, duration = "5 m" },
    },
}
```

How core part fields and flags map to each vehicle subsystem:

| Subsystem Role | Key Options (`VehiclePart` / `define_vehicle_part`) | Essential or Common `flags` |
| :--- | :--- | :--- |
| **Frames, Doors & Armor** | `location` (`"structure"` for base frames; `"armor"` for plating; `"center"` for doors/seats), `durability`, `hardness`, `damage_modifier`, `damage_reduction`, `shell` (`drag_coeff`, `frontal_height_m`, `crumple_absorption`) | `"INITIAL_PART"` (valid starting frame), `"OBSTACLE"`, `"OPAQUE"`, `"DOOR"`, `"OPENCLOSE_INSIDE"` |
| **Engines, Motors & Flight** | `power_watts` / `power` (shaft output), `energy_consumption_watts` / `energy_consumption` (fuel burn), `fuel_type`, `fuel_options`, `displacement_ml`, `rated_rpm`, `idle_rpm` (default `750`), `peak_torque_nm`, `transmission` (`'AT'` / `'MT'` / `'CVT'`), `max_flight_altitude_m` (rotor/balloon ceiling in meters MSL) | `"ENGINE"`, `"E_ALTERNATOR"`, `"E_COLD_START"`, `"ROTOR"` |
| **Batteries, Tanks & Solar** | `size_ml` / `size` sets capacity (`ml` for liquid tanks) paired with `fuel_type` (`"battery"`, `"gasoline"`, `"diesel"`, `"jp8"`, `"water_clean"`); solar/appliances set `epower_watts` / `epower` | `"BATTERY"`, `"FUEL_TANK"`, `"SOLAR_PANEL"` |
| **Turrets & Lighting** | Weapon `item` plus `default_ammo` on `define_vehicle_part`; lights configure beam `bonus` and RGB `light_color` | `"TURRET"`, `"TURRET_MOUNT"`, `"CONE_LIGHT"`, `"CIRCLE_LIGHT"`, `"AISLE_LIGHT"` |
| **Cargo & Foldable Gear** | `size_ml` / `size` (cargo volume in `ml`), `cargo_passable_size`, `folded_volume`, `folding_time`, `unfolding_time`, `folding_tools` | `"CARGO"`, `"COVERED"`, `"LOCKABLE_CARGO"`, `"FOLDABLE"` |
| **Install, Repair & Patching** | `install`, `repair`, `removal`: pass `{ id?, multiplier?, using?, skills?, time_minutes? }` referencing a `Requirement`; when inheriting via `copy_from`, mutate inherited lists safely with `patch = { extend_flags = {...}, delete_flags = {...} }` | `"NEEDS_JACKING"`, `"NO_UNINSTALL"`, `"NO_REPAIR"` |

If your Mod introduces brand-new mount slots or UI tabs, register them first via `content.VehiclePartLocation` and `content.VehiclePartCategory`.

### Vehicle Blueprints, Fuel Loads, and Pre-Stocked Cargo

Once your parts exist, `ccb.content.Vehicle` (or `ccb.content.define_vehicle` in `.data.lua`) assembles them on a 2D chassis coordinate grid `(x, y)`:

- **`x` axis runs fore-and-aft**: **`+x` points toward the front bumper**, `-x` toward the rear bumper.
- **`y` axis runs port-to-starboard**: **`-y` is the left (driver) side**, `+y` is the right (passenger) side.
- **Installation order per `(x, y)` mount**: the first entry placed at any new `(x, y)` coordinate **must be a structural base part** carrying `"INITIAL_PART"` (such as `"frame"` or `"hdframe"`), followed by wheels, seats, `"controls"`, engines, tanks, roofs, and `"turret_mount"` + turret parts.

The snippet below defines an all-wheel-drive patrol rover with a gasoline tank, car battery, roof solar array, and a 100%-loaded laser rifle turret:

```lua
local content = require("ccb").content

-- Assemble a rover: every new (x, y) mount starts with an INITIAL_PART frame first
content.add(content.Vehicle {
    id = "cleanwater_patrol_rover",
    name = content.text("Cleanwater Patrol Rover"),
    drive_layout = "AWD",          -- Populate physical AWD driveline ('FWD' | 'RWD' | 'AWD')
    curb_mass_grams = 950000,      -- Calibrate chassis ballast to 950 kg (950,000 g)
    parts = {
        { x = 1, y = 0, part = "hdframe" }, { x = 1, y = 0, part = "wheel_mount_medium_steerable" },
        { x = 1, y = 0, part = "wheel_offroad" }, { x = 1, y = 0, part = "v6_combustion" },
        { x = 1, y = 0, part = "battery_car" }, { x = 1, y = 0, part = "headlight_reinforced" },
        { x = 0, y = -1, part = "hdframe" }, { x = 0, y = -1, part = "seat" },
        { x = 0, y = -1, part = "controls" }, { x = 0, y = 0, part = "hdframe" },
        { x = 0, y = 0, part = "turret_mount" },
        { x = 0, y = 0, part = "turret_laser_rifle", with_ammo = 100 },
        { x = -1, y = 0, part = "hdframe" }, { x = -1, y = 0, part = "wheel_mount_medium" },
        { x = -1, y = 0, part = "wheel_offroad" }, { x = -1, y = 0, part = "trunk" },
        { x = -1, y = 0, part = "tank_medium", fuel = "gasoline" },
        { x = -1, y = 0, part = "cleanwater_solar_array" },
    },
})
```

Wait—notice how `copy_from` and `patch.extend_parts` let you layer roof floodlights, pre-stocked cargo `items`, and built-in vehicle loot `zones` onto either your own rover or any vanilla vehicle cleanly:

```lua
local ccb = require("ccb")
local content = ccb.content

-- Derive a stocked supply rover variant with extra roof lights, cargo loot, and a zone
content.add(content.Vehicle {
    id = "cleanwater_patrol_stocked",
    copy_from = "cleanwater_patrol_rover",
    name = content.text("Cleanwater Supply Rover"),
    patch = {
        -- Append a roof and floodlight over the driver seat without copying the base parts
        extend_parts = { { x = 0, y = -1, part = "roof" }, { x = 0, y = -1, part = "floodlight" } },
    },
    items = {
        -- Pre-stock the rear trunk (x=-1, y=0) with guaranteed clean water and survival tools
        { x = -1, y = 0, chance = 100, items = { "water_clean", "1st_aid" } },
        { x = -1, y = 0, chance = 80, groups = { "tools_survival" } },
    },
    zones = {
        -- Exposed at runtime in ccb.services.zones as a read-only kind = "vehicle" zone
        { x = -1, y = 0, type = "LOOT_FOOD", name = "Rover Cleanwater Trunk" },
    },
})
```

Additional blueprint placement details:

- **Initial fuel, battery, and turret ammo**: `fuel = "gasoline"` on a tank part sets its factory liquid; `with_ammo` (`0..100` percent), `ammo_types`, and `ammo_quantity = { min, max }` (`min <= max`) configure turret/rack ammunition. Actual fill levels on a spawned instance are scaled by the spawn call's `fuel_percent` (or mapgen vehicle placement rules).
- **World spawn groups**: add your prototype to weighted road or garage spawn pools via `content.add(content.VehicleGroup({ id = "city_parked_cars" }):vehicle("cleanwater_patrol_rover", 15))` (or `define_vehicle_group` in `.data.lua`).

---

## Runtime Vehicle Inspection, Control, and Servicing

Once vehicles exist in the loaded reality bubble, `ccb.services.vehicles` manages discovery, spawning, velocity/mass/battery/fuel telemetry, part power toggles, and NPC mechanic repair/installation workflows.

### Finding, Spawning, and Reading Vehicle Telemetry

To check whether a character is currently aboard a vehicle and inspect its live speed, mass, and battery state, combine `ccb.services.characters.is_in_vehicle` with `ccb.services.vehicles.loaded` and `vehicles.get`:

```lua
local services = require("ccb").services

-- Scan loaded vehicles within 6 squares and report the boarded vehicle's mass (kg) & battery (kJ)
local function inspect_boarded_vehicle()
    local avatar = services.handles.avatar()
    if not (avatar:is_valid() and services.characters.is_in_vehicle(avatar).value) then return end
    local list_res = services.vehicles.loaded({ radius = 6 })
    if not list_res.ok then return end
    for _, entry in ipairs(list_res.value.items) do
        local snap = entry.handle:is_valid() and services.vehicles.get(entry.handle)
        if snap and snap.ok and snap.value.state.avatar_passenger then
            local v = snap.value
            services.messages.add(string.format(
                "Aboard %s | Mass %.0f kg | Battery %d / %d kJ",
                v.display_name, v.lift.mass:value("kilogram"),
                v.power.battery_kilojoules, v.power.battery_capacity_kilojoules
            ), "info")
        end
    end
end
```

To spawn a fresh prototype onto an explicit `abs_ms` square with full tanks/batteries and faction ownership, then inspect its liquid fuel tanks and post-Cataclysm trade value:

```lua
local ccb = require("ccb")
local services = ccb.services

local proto = services.types.id("vehicle_prototype", "cleanwater_patrol_stocked")
local pos = services.coords.tripoint_abs_ms(60, 60, 0)

-- Spawn facing east (90 deg), 100% fuel & battery, status 0 (undamaged), owned by player faction
local sp = services.vehicles.spawn(proto, pos, {
    rotation_degrees = 90,
    fuel_percent = 100,        -- -1..100: -1 uses random default fill; 100 fills tanks & batteries
    status = 0,                -- -1..2: -1 light wear, 0 pristine, 1 heavy damage, 2 disabled
    owner = services.types.id("faction", "your_followers"),
})
if sp.ok and sp.value.handle:is_valid() then
    local veh = sp.value.handle
    local fuels = services.vehicles.fuels(veh)
    local val = services.vehicles.value(veh, { post_cataclysm = true })
    if fuels.ok and val.ok then
        -- Valuations report in cents (parts_cents + liquid_engine_fuel_cents = total_cents)
        services.messages.add("Rover deployed; value in cents: " .. tostring(val.value.total_cents), "good")
    end
end
```

Key discovery methods, telemetry sub-tables on `CcbVehicleSnapshot`, and lifecycle helpers:

- **Three ways to locate vehicles**:
    - `services.vehicles.loaded({ center?, radius?, z_min?, z_max? })`: filters loaded vehicles by Chebyshev distance `radius` around `center` (defaults to avatar `abs_ms`). Pass `{ center = tile_pos, radius = 0 }` to find a vehicle whose origin sits on `tile_pos`; to test whether *any* multi-tile hull part covers an arbitrary `abs_ms` square, check `services.map.snapshot(tile_token).value.vehicle_part.present`.
    - `services.world.vehicles({ uses_energy = true, limit = 32 })`: paged reality-bubble summary query with energy filters.
    - `services.vehicles.definitions({ query?, offset?, limit? })`, `definition(proto_id)`, and `prototype_value(proto_id, post_cataclysm?)`: inspect registered vehicle prototypes without spawning a live vehicle.
- **Four sub-snapshots on `vehicles.get(veh)`**:
    - `motion`: `velocity`, `cruise_velocity`, `maximum_velocity`, `safe_velocity`, `acceleration`, `transmission_gear`, `engine_load`, `shaft_power_watts`, `wheel_power_watts`, `driveline_efficiency`, `moving`, `skidding`, and `facing` (`UnitValue<angle>`).
    - `power`: `battery_kilojoules`, `battery_capacity_kilojoules`, `battery_available`, and `net_battery_milliwatts` (positive while solar/alternators net-charge, negative under net drain, in `mW`).
    - `lift`: `mass` (total loaded `UnitValue<mass>` including cargo and passengers, vs. top-level `unloaded_mass`), `rotor_lift_newtons`, `balloon_lift_newtons`, `lift_margin_newtons`, `flying`, and `flyable`.
    - `state`: `engine_on`, `tracking_on`, `locked`, `alarm_on`, `camera_on`, `autopilot_on`, `driven` (matches `vehicles.is_player_controlling(veh)`), `avatar_passenger`, `watercraft`, `floating`, and `sinking`.
- **Relocation, ownership, and destruction**: `vehicles.teleport(veh, dest_abs_ms, { force = false })` translates the vehicle and its linked items; `vehicles.rename(veh, name)` (`1..256` non-control bytes) and `vehicles.set_owner(veh, faction_id)` update identity and ownership; `vehicles.destroy(veh)` removes an unoccupied vehicle (returns `"blocked"` if passengers remain aboard, and retires `veh` immediately with `value.handle_stale == true`).

### Controlling Motion, Engines, Lights, Turrets, and Cargo

To toggle individual engines, headlights, turrets, or onboard electronics, enumerate `vehicles.parts(veh, options?)`, inspect `p.features` and `p.handle`, and pass both `veh` and `p.handle` to `vehicles.set_part_enabled(veh, p.handle, enabled)`:

```lua
local ccb = require("ccb")
local services = ccb.services

local function secure_and_light_up(veh)
    if not veh or not veh:is_valid() then return end
    -- Halt motion, shut down engines, cancel autopilot, and turn off overmap tracking
    services.vehicles.stop(veh)
    services.vehicles.set_tracking(veh, false)

    local parts_res = services.vehicles.parts(veh, { limit = 128 })
    if not parts_res.ok then return end
    for _, p in ipairs(parts_res.value.items) do
        -- Only toggle live, non-broken parts that expose a stable VehiclePart GameHandle
        if p.handle and p.handle:is_valid() and p.available and not p.broken then
            if p.features.light or p.features.turret then
                services.vehicles.set_part_enabled(veh, p.handle, true)
            end
        end
    end
end
```

To inspect items stored inside a specific cargo trunk or turret rack, pass **both** the owning `vehicle` handle and the exact `part` handle (`p.handle`) to `ccb.services.items.page`—part indices are never accepted:

```lua
local ccb = require("ccb")
local services = ccb.services

local function count_cargo_entries(veh, cargo_part_handle)
    -- Both handles must be valid and cargo_part_handle must belong to veh
    if not veh:is_valid() or not cargo_part_handle:is_valid() then return 0 end
    local page = services.items.page({
        kind = "vehicle_cargo",
        vehicle = veh,
        part = cargo_part_handle,
    })
    return page.ok and page.value.returned or 0
end
```

Operational notes for motion and part controls:

- **Fast flag checks**: call `vehicles.has_part_flag(veh, "CONE_LIGHT", true)` to test in one step whether a vehicle has at least one part with `"CONE_LIGHT"` currently enabled (omit `enabled` or pass `false` to check mere installation).
- **Cruise speed clamping & stopping**: `vehicles.set_cruise_velocity(veh, velocity)` clamps `velocity` to `[max_reverse_velocity, max_velocity]` and reports `{ before, after, minimum, maximum, clamped }`; `vehicles.stop(veh, options?)` stops motion, engines, and autopilot together when `options` is omitted.
- **Part snapshot telemetry (`CcbVehiclePartSnapshot`)**: exposes `hp`, `durability`, `damage_percent`, `broken`, `enabled`, door/hatch state (`open`, `locked`, `inside`), turret magazine state (`ammo.id`, `ammo.remaining`, `ammo.remaining_capacity`), and live powertrain metrics (`engine.rpm`, `transmission.ratios`, `tire.overall_diameter_m`). Always inspect `res.value.part_stale` on `CcbVehiclePartMutationResult` in case a mutation retired the part handle.

### Part Installation, Repair, Removal, and Mechanic Services

For replay- and multiplayer-safe runtime part installation, removal, single-part repair, and full-vehicle overhauls, `ccb.services.vehicles` exposes three mechanic-driven service APIs—`quote_full_repair`, `start_full_repair`, and `open_part_service`—backed by any live NPC `GameHandle`:

```lua
local ccb = require("ccb")
local services = ccb.services

local function service_player_rover(veh, mechanic_npc)
    if not veh:is_valid() or not mechanic_npc:is_valid() then return end
    -- 1. Quote a full repair across all damaged parts at a 0.8x allied discount (in cents & turns)
    local quote = services.vehicles.quote_full_repair(veh, mechanic_npc, 0.8)
    if quote.ok and quote.value.status == "quoted" then
        services.messages.add(string.format(
            "%d damaged parts quoted at %s (%s work time).",
            quote.value.part_count, quote.value.cost_text, quote.value.time_text
        ), "info")
    end
    -- 2. Open the part repair / removal / batch-installation service UI (0.8x repair, 1.0x install)
    local svc = services.vehicles.open_part_service(veh, mechanic_npc, 0.8, 1.0)
    if svc.ok and svc.value.status == "installing" then
        services.messages.add("The mechanic begins installing your selected vehicle parts.", "good")
    end
end
```

Preconditions and status outcomes for the mechanic service family:

| Function | Arguments & Bounds | Preconditions & Returned `status` |
| :--- | :--- | :--- |
| `vehicles.quote_full_repair(veh, mechanic, repair_mult?)` | `mechanic`: live NPC `GameHandle`; `repair_mult` in `(0, 1000]`, default `1.0` | Computes full-vehicle repair pricing without charging payment, returning `status`, `part_count`, `cost_cents`, `cost_text`, `time_turns`, and `time_text`. |
| `vehicles.start_full_repair(veh, mechanic, repair_mult?)` | Same as above | Quotes first, charges the NPC's trading/credit ledger when `status == "quoted"` and `cost_cents > 0`, and assigns the repair activity (`"payment_cancelled"` if the player declines payment). |
| `vehicles.open_part_service(veh, mechanic, repair_mult?, install_mult?)` | `repair_mult` and `install_mult` in `(0, 1000]`, default `1.0` | Requires a writable runtime callback; `veh` **must belong to the player and must not currently be under the player's driving control**. Supports single-part repair, removal, installation, and rectangular `BATCH_INSTALL` across up to `4,096` mounts. **Removal additionally requires** a loaded `f_counter` near the mechanic inside their faction's `"VEHICLE_SERVICE_OUTPUT"` zone. Returns immediate `status` (`"repairing"`, `"installing"`, `"removing"`, `"cancelled"`, `"payment_cancelled"`, `"no_output"`, etc.). |

For non-interactive cutscene swaps—such as upgrading a parked shuttle or replacing an intact car with a battle-scarred variant—author a `copy_from` + `patch` prototype and swap via `vehicles.destroy` followed by `vehicles.spawn(..., { status = 1 })` at the captured `position`.

---

## Atmospheric Models and Cislunar Orbital Space

When your Mod ventures into deep subterranean bunkers, pressurized exoplanet habitats, stratospheric aircraft, or low-Earth and lunar orbits, `ccb.services.environment_models` and `ccb.services.space` supply deterministic atmospheric, ionospheric, orbital, pass-prediction, and ionizing-radiation models.

### Atmosphere, Ionosphere, and Sealed Habitat Models

`ccb.services.environment_models` evaluates dry hydrostatic tropospheric columns, D/E/F Chapman ionospheric electron profiles, and fast near-Earth two-body orbits:

```lua
local ccb = require("ccb")
local env = ccb.services.environment_models

-- 1. Sample an underground bunker (-300 m) vs. high-altitude flight (8,500 m MSL)
local deep_bunker = env.troposphere(-300)
local high_flight = env.troposphere(8500)
-- Estimate ambient O2 partial pressure (20.95% dry-air molar fraction); < 10 kPa requires masks
local o2_partial_pa = high_flight.pressure_pa * 0.2095

-- 2. Custom reference baseline: model a sealed habitat dome regulated to 295.15 K and 82 kPa
local habitat_air = env.troposphere(15, {
    altitude_m = 0,
    temperature_k = 295.15,
    pressure_pa = 82000,
})
-- 3. Sample ionospheric electron density & plasma frequency at 320 km, 40 deg solar elevation
local iono = env.ionosphere(320, 40)
if deep_bunker.pressure_pa > 101325 and o2_partial_pa < 10000 and iono.plasma_frequency_hz > 0 then
    ccb.services.messages.add("Exterior hypoxia alert! Sealed dome & F-layer link nominal.", "warning")
end
```

All three `ccb.services.environment_models` functions validate input bounds strictly (**out-of-range numbers raise a Lua error**, so clamp dynamic inputs with `math.max` / `math.min` or wrap exploratory calls in `pcall`):

| Function Signature | Valid Input Bounds & Defaults | Returned Fields & Gameplay Applications |
| :--- | :--- | :--- |
| `environment_models.troposphere(altitude_m, reference?)` | `altitude_m`: `-500..11000 m`; optional `reference` defaults to `{ altitude_m = 0, temperature_k = 288.15, pressure_pa = 101325 }` (bounds: `-500..11000 m`, `180..340 K`, `10000..120000 Pa`) | Returns `CcbTroposphereSample`: `temperature_k` (`K`), `pressure_pa` (`Pa`), `density_kg_m3` (`kg/m³`), and `speed_of_sound_m_s` (`m/s`). Drives airlock $\Delta P$ structural checks, sealed-habitat gas/thermal life support, rotorcraft density ceilings, and high-altitude hypothermia. |
| `environment_models.ionosphere(altitude_km, solar_elevation_deg)` | `altitude_km`: `60..1000 km`; `solar_elevation_deg`: `-90..90 deg` | Returns `CcbIonosphereSample`: `d_electrons_m3`, `e_electrons_m3`, `f_electrons_m3`, `total_electrons_m3` (`e⁻/m³`), and `plasma_frequency_hz` (`Hz`) for day/night HF skywave and orbital comms link scripts. |
| `environment_models.near_earth_orbit(elements, elapsed_s)` | `perigee_altitude_km >= 160`, `apogee_altitude_km` in `perigee..2000`, `inclination_deg` `0..180`, node/perigee/anomaly `0..360`; finite `elapsed_s` | Returns `CcbNearEarthOrbitState` (`position_km`, `velocity_km_s`, `altitude_km` above the `6,371 km` reference sphere, `period_s`). Fast LEO-only helper; use `ccb.services.space` below when you need lunar ephemeris, ground passes, eclipse shadows, or radiation. |

### Orbital Ephemeris, Ground-Station Passes, and Space Radiation

`ccb.services.space` operates in a unified offline `'simulation_inertial'` coordinate frame (`+Z` north, Earth prime meridian aligned with `+X` at `t = 0`, shared simulation seconds `time_s` within `±1e11 s`, independent of real-world UTC/J2000 calendars).

First, here is how to propagate a low-Earth orbital depot tied to the game clock, predict its next visibility pass above a `10°` elevation mask over a surface bunker, test whether its solar panels are sunlit, and check Earth/Moon occultation along a lunar relay link:

```lua
local services = require("ccb").services
local space = services.space

-- Map native game turns to shared simulation seconds (1 turn = 1 s) for a 405x420 km LEO depot
local t_s = services.time.now().turn
local orbit = { center = "earth", periapsis_altitude_km = 405, apoapsis_altitude_km = 420, inclination_deg = 51.6 }
local bunker_site = { latitude_deg = 42.36, longitude_deg = -71.06, altitude_km = 0.05 }

-- Propagate current state, evaluate live tracking, and search 3 hours ahead for a >10 deg pass
local st = space.propagate(orbit, t_s)
local obs = space.observe(st, bunker_site, 10)
local pass = space.next_pass(orbit, bunker_site, t_s, t_s + 10800, 10)

-- Check eclipse shadow (Sun toward +X) and Earth/Moon line-of-sight to the Moon
local in_sun = space.sunlit(st, { x = 1, y = 0, z = 0 })
local los = space.line_of_sight(st, space.moon_ephemeris(t_s))
if obs.visible or (pass ~= nil and in_sun and los.visible) then
    services.messages.add("Orbital depot downlink window acquired!", "good")
end
```

For cislunar mission planning and crew life-support hazards, `space.plan_lunar_transfer` computes a coplanar Hohmann-like transfer and capture $\Delta v$ budget, while `space.radiation` evaluates galactic cosmic rays, trapped radiation-belt flux, and solar particle events behind hull shielding (`g/cm²`):

```lua
local ccb = require("ccb")
local space = ccb.services.space

-- 1. Plan a coplanar transfer from a 250 km Earth parking orbit to a 100 km lunar orbit
local plan = space.plan_lunar_transfer(0, 250, 100)
-- Translate the Moon-centered entry state back to Earth-centered inertial axes
local entry_earth = space.recenter(plan.lunar_entry, "earth")

-- 2. Sample crew radiation mid-transfer behind 15 g/cm² hull shielding during a solar event
local mid_state = space.propagate(plan.earth_leg, (plan.departure_s + plan.lunar_entry_s) * 0.5)
local rad = space.radiation(mid_state, {
    shield_g_cm2 = 15,         -- Effective hull areal density (0..10000 g/cm², default 0)
    solar_event_strength = 20, -- Solar particle event intensity scale (0..100, default 0)
    duration_s = 3600,         -- 1-hour exposure window for dose_msv = total_msv_h * hours
})
if entry_earth.time_s > 0 and rad.dose_msv > 1.5 then
    ccb.services.messages.add(string.format(
        "Lunar transfer Delta-V %.2f km/s; 1h cabin dose %.2f mSv!",
        plan.total_delta_v_km_s, rad.dose_msv
    ), "warning")
end
```

Complete reference of all 9 `ccb.services.space` functions:

| Function | Parameter Bounds & Defaults | Return Value & Physical Semantics |
| :--- | :--- | :--- |
| `space.propagate(elements, time_s)` | `center`: `'earth'` (apoapsis radius `<= 450,000 km`) or `'moon'` (`<= 66,100 km`); `periapsis_altitude_km > 0`; angles default to `0` | Returns `CcbSpaceOrbitalState` (`position_km`, `velocity_km_s`, `altitude_km`, `period_s`) via unperturbed two-body propagation. |
| `space.moon_ephemeris(time_s)` | `time_s` within `±1e11 s` | Returns the geocentric Moon `CcbSpaceState` (`center = "earth"`) from an offline deterministic ephemeris. |
| `space.recenter(target, center)` | `target`: `CcbSpaceState`, `center`: `'earth' \| 'moon'` | Translates position and velocity origin between Earth and Moon without rotating the inertial axes. |
| `space.plan_lunar_transfer(dep_s, earth_alt_km, lunar_alt_km)` | `earth_alt_km`: `160..100000`; `lunar_alt_km`: `20..20000` | Returns `CcbSpaceLunarTransfer` (`earth_leg` valid over `departure_s..lunar_entry_s`, `departure_delta_v_km_s`, `capture_delta_v_km_s`, `total_delta_v_km_s`, `required_parking_state`, and Moon-centered `lunar_entry`). |
| `space.observe(target, site, min_elev_deg?)` | `site`: `latitude_deg` `-90..90`, `longitude_deg` `-180..180`, `altitude_km` `0..100` (default `0`); `min_elev_deg` in `[0, 90)` default `0` | Computes topocentric `CcbSpaceObservation` (`azimuth_deg` clockwise from north, `elevation_deg`, `distance_km`, `range_rate_km_s`, and `visible` above the geometric mask) on a rotating spherical Earth. |
| `space.next_pass(elements, site, begin_s, end_s, min_elev_deg?)` | Search interval `[begin_s, end_s]`; `min_elev_deg` in `[0, 90)` default `0` | Returns the first sampled `CcbSpacePass` (`rise_s`, `peak_s`, `set_s`, `peak_elevation_deg`, `clipped_at_start`, `clipped_at_end`) or `nil` if none occurs (very brief grazing passes can be skipped over wide intervals). |
| `space.line_of_sight(from, to)` | Two simultaneous `CcbSpaceState` values | Returns `CcbSpaceSightline` (`earth_blocked`, `moon_blocked`, `visible`, `distance_km`, and one-way `light_time_s`). |
| `space.sunlit(target, direction_to_sun)` | Non-zero inertial vector `{ x, y, z }` pointing toward the Sun | Tests cylindrical Earth and Moon umbra shadows (no penumbra), returning `true` when sunlit. |
| `space.radiation(target, options?)` | `shield_g_cm2` (`0..10000`, default `0`), `solar_event_strength` (`0..100`, default `0`), `duration_s` (`0..1e9`, default `0`) | Returns gameplay ionizing radiation `CcbSpaceRadiationSample` (`galactic_msv_h`, `trapped_msv_h`, `solar_msv_h`, `total_msv_h`, and point-sampled `dose_msv`). |

---

## Related Tutorials and API Reference

- **Mapgen Placement, Overmap Routing, and Zones**: place parked vehicles inside custom garages in [Local Map & Mapgen](local-map-and-mapgen.md), and manage faction/vehicle zones or surface climate in [Overmap, Zones & Weather](overmap-zones-and-weather.md).
- **Repair Requirements, Mechanics, and Radiation Effects**: author custom `Requirement` specs and tool qualities in [Recipes & Construction](recipes-and-construction.md), manage camp mechanics and faction ownership in [NPCs, Factions & Camps](npcs-factions-and-camps.md), and apply hypoxia or radiation sickness effects in [Effects, Mutations & Bionics](effects-mutations-and-bionics.md).
- **API Dictionary Volumes**:
    - [Content Definitions](../api/lua/v1/reference/content.md) (`VehiclePart`, `define_vehicle_part`, `Vehicle`, `define_vehicle`, `VehicleGroup`, `VehiclePartLocation`, and `VehiclePartCategory`)
    - [World, Map & Vehicle Services](../api/lua/v1/reference/services-world.md) (`ccb.services.vehicles`, `ccb.services.space`, and `ccb.services.environment_models`)
    - [Item, Inventory & Trade Services](../api/lua/v1/reference/services-items.md) (`ccb.services.items.page` for `vehicle_cargo` holders)
    - [Time, Coords, Units & Utility Services](../api/lua/v1/reference/services-utility.md) (`UnitValue` mass/angle conversions and `TripointCoord` constructors)
    - [Quick Reference Cheatsheet](../api/lua/v1/cheatsheet.md)
