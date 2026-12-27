---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.weapons-guns-and-ammo
title: Weapons, Guns & Ammo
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
- data/mods/Lua_First_Example/content/items_and_tools.lua
source_symbols:
- AmmunitionType
- AmmoEffect
- GunMod
- magazine_well
- melee_damage
source_queries: []
source_fingerprint: 86575adc32842c3b5ecd05bc0a322dd6ec99c0c11a446f65a80afe525cde39f6
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: db53bf201221136eb2a3b43b4ed4c49540c745bde8660431497cff1f29f367d3
prerequisites:
- mods.content-data-lua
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/weapons-guns-and-ammo/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/weapons-guns-and-ammo/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/weapons-guns-and-ammo/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/weapons-guns-and-ammo/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/items_and_tools.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.weapons-guns-and-ammo%29%3A+&body=Document+ID%3A+mods.weapons-guns-and-ammo%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Weapons, Guns & Ammo

In [Items, Tools & Static Data](content-data-lua.md), you learned how physical dimensions, materials, and localized strings form the skeleton of an item. Combat equipment builds directly on that foundation: a melee weapon's swing speed emerges from its mass and volume, its to-hit bonus comes from grip and balance geometry, and its martial-art synergy relies on weapon categories and critical techniques. Firearms go even further, linking ammunition families, projectile effects, cartridge items, magazines, gun ballistics, and rail attachments into one cohesive pipeline.

This chapter walks through melee and thrown weapons, detachable-magazine and integral-magazine firearms, custom ammunition families and impact effects, magazines and disintegrating belts, and firearm attachments, finishing with live runtime queries for weapon damage and remaining ammo. Keep the **[Content Dictionary](../api/lua/v1/reference/content.md)**, **[Items, Inventory & Trade](../api/lua/v1/reference/services-items.md)**, and **[Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md)** open for exhaustive signature lookups.

## How Weapon and Ballistic Data Works

Before writing your first blade or rifle, understand how CCB validates and links weapon records across its two authoring surfaces:

1. **Fluent builders (`ccb.content.Item`, `AmmunitionType`, `AmmoEffect`, and `WeaponCategory` in `main.lua`)**: take **exact integer native units** (`g` or `mg` for mass, `ml` for volume, `mm` for length, `cents` for price, `turns` for duration). Builders excel when defining melee weapons with custom `:on_use` callbacks, projectile effects with `:impact_policy` Lua handlers, magazines assembled via `:magazine_ammo` and `:magazine_pocket`, or `copy_from` weapon variants patched with `:magazine_well` and `:ammo_pocket`.
2. **Ordered static data (`ccb.content.define_item` and `define_ammunition_type` in `*.data.lua`)**: accept readable **unit strings** (`"1150 g"`, `"38 cm"`, `"20 L"`). Full firearm ballistics (`gun = { ... }`) and firearm attachments (`gunmod = { ... }`) live directly on `define_item` — note that CCB does **not** have a standalone `ccb.content.GunMod` constructor; sights, suppressors, and underbarrel launchers are regular items carrying a `gunmod` sub-table.

Every working firearm connects four distinct records by ID:

- **Ammunition family (`AmmunitionType`)**: registers a caliber family ID (such as `"sample_68_caseless"`) and its fallback `default_item` ID.
- **Projectile effect (`AmmoEffect`)**: defines tracer trails, incendiary field bursts, explosions with shrapnel, EMP/flashbang blasts, or scripted Lua impact policies.
- **Cartridge item (`Item` with `ammunition`)**: the actual rounds carried in pockets, referencing an `AmmunitionType` and carrying damage, armor penetration, range, dispersion, spent casing ID, and `AmmoEffect` IDs.
- **Magazine and firearm (`Item` with `magazine` / `gun`)**: detachable magazines hold rounds inside a `MAGAZINE` pocket; the firearm declares compatible families in `gun.ammunition` and either accepts magazines via a `MAGAZINE_WELL` pocket or stores loose rounds directly inside an integral `MAGAZINE` / `:ammo_pocket` chamber.

All static references validate atomically before world creation: an unknown material, technique, or ammunition family fails closed at load time rather than corrupting saves. Once `world_ready` fires, runtime inspection and mutation go through `ccb.services.items` and `ccb.services.inventory`, guarded by `handle:is_valid()` and `res.ok`.

## Melee and Thrown Weapons

Any item with melee damage, a realistic longest-side measurement, and an accuracy profile can serve as a melee weapon. CCB automatically derives base swing move cost from the item's mass and volume (roughly +1 move per 65 g and +1 move per 65 ml), so physical proportions directly govern attack speed and stamina drain.

### Melee Damage and Accuracy Profiles

On `ccb.content.Item`, chain `:melee_damage` to assign `"bash"`, `"cut"`, or `"stab"` damage channels, and provide a structured `melee_accuracy` profile so the engine computes the ergonomic to-hit modifier automatically:

```lua
local ccb = require("ccb")
local axe = ccb.content.Item {
    id = "sample_breach_axe",
    name = ccb.content.plural_text("tactical breaching axe", "tactical breaching axes"),
    description = ccb.content.text("A compact forged-steel tomahawk balanced for pry work and close combat."),
    symbol = "/",
    color = "dark_gray",
    longest_side_mm = 420, -- 420 mm (42 cm) governs whether the axe fits inside holsters and packs
    melee_accuracy = { grip = "weapon", length = "short", surface = "line", balance = "good" },
    weapon_categories = { "HAND_AXES" },
    techniques = { "WBLOCK_1", "BRUTAL" },
}
axe:mass_grams(980)       -- 980 g drives swing move cost and stamina consumption
axe:volume_ml(650)        -- 650 ml displacement
axe:price_cents(14500)    -- $145.00 pre-Cataclysm value (14,500 cents)
axe:material("steel", 3)
axe:melee_damage("bash", 12)
axe:melee_damage("cut", 22)
axe:flag("DURABLE_MELEE") -- Resists combat wear and fits SHEATH_AXE holsters
axe:flag("SHEATH_AXE")
ccb.content.add(axe)
```

Key melee builder methods, accuracy dimensions, and combat flags:

- **Melee damage methods**:
    - `item:melee_damage(damage_type, amount)`: sets or accumulates base melee damage for a native damage type (`"bash"`, `"cut"`, or `"stab"`; blades typically pair `"bash"` with either `"cut"` or `"stab"`).
    - `item:clear_melee_damage()`: wipes all melee damage inherited via `copy_from` before staging replacement channels.
    - `item:adjust_melee_damage { factors = ..., bonuses = ... }`: multiplies inherited channels first (`factors = { cut = 1.2 }`, omitted types default to `1`) and adds flat offsets second (`bonuses = { bash = 3 }`, omitted types default to `0`).
    - In `.data.lua` `define_item`, pass a table directly: `melee_damage = { bash = 12, cut = 22 }`.
- **Structured `melee_accuracy` vs flat `melee_to_hit` (mutually exclusive — never pass both)**:
    - `grip` (default `"weapon"`): `"bad"` (awkward object), `"none"` (improvised clutter), `"solid"` (tool handle), or `"weapon"` (dedicated combat grip).
    - `length` (default `"hand"`): `"hand"` (knuckles/knives), `"short"` (one-handed swords/axes), or `"long"` (two-handed polearms/greatswords).
    - `surface` (default `"any"`): `"point"` (thrusting tip), `"line"` (aligned blade edge), `"any"` (club/mace head), or `"every"` (effortless contact from any angle).
    - `balance` (default `"neutral"`): `"clumsy"`, `"uneven"`, `"neutral"`, or `"good"`.
    - In `.data.lua` `define_item`, the equivalent field is `accuracy`, which accepts either the four-key table above or a raw integer like `accuracy = 1`.
- **Durability, reach, and sheath flags (`:flag(...)` / `flags`)**:
    - Durability: `"DURABLE_MELEE"` (high resistance to combat chipping), `"FRAGILE_MELEE"` (breaks rapidly), `"UNBREAKABLE_MELEE"` (never degrades from melee strikes).
    - Reach and grip: `"REACH_ATTACK"` (2-tile reach attacks), `"REACH3"` (extends reach to 3 tiles when combined with `"REACH_ATTACK"`), `"POLEARM"` / `"SPEAR"` (brace and anti-charge mechanics), `"ALWAYS_TWOHAND"` (requires both hands).
    - Fast-draw storage: `"SHEATH_KNIFE"`, `"SHEATH_SWORD"`, `"SHEATH_AXE"`, and `"BELT_CLIP"` match the corresponding `allowed_flags` on holsters and scabbards.

### Weapon Categories and Martial Techniques

Martial arts styles (covered in [Spells & Martial Arts](spells-and-martial-arts.md)) unlock weapon compatibility through `weapon_categories`, while `techniques` grant special critical maneuvers and weapon parries. You can also register custom weapon categories linked to combat proficiencies via `ccb.content.WeaponCategory`:

```lua
local ccb = require("ccb")
-- Register a custom weapon category tied to a combat proficiency
local cat = ccb.content.WeaponCategory {
    id = "SAMPLE_SHOCK_BATONS",
    name = ccb.content.text("shock batons"), -- Singular text only; plural_text is rejected
}
cat:proficiency("prof_police_baton")
ccb.content.add(cat)

-- Derive a heavy cavalry baton from vanilla, swapping techniques and adding mounted charge
local baton = ccb.content.Item {
    id = "sample_cavalry_baton",
    copy_from = "baton-extended",
    name = ccb.content.plural_text("heavy shock baton", "heavy shock batons"),
    weapon_categories = { "BATONS", "SAMPLE_SHOCK_BATONS" },
    techniques = { "WBLOCK_2", "RAPID", "SWEEP" },
    remove_techniques = { "WBLOCK_1" },
    minimum_skills = { melee = 2 }, -- Penalizes accuracy and damage below Melee level 2
}
baton:mounted_charge { max_steps = 4, damage_type = "bash", multiplier_per_step = 0.10, max_multiplier = 1.4 }
ccb.content.add(baton)
```

Summary of category, technique, and mounted-charge options:

| Option or Method | Default and Bounds | Purpose and Behavior |
| --- | --- | --- |
| `weapon_categories` | Inherits from `copy_from` | Array of category IDs (`"KNIVES"`, `"LONG_SWORDS"`, `"SPEARS"`) checked by martial arts and predicates |
| `techniques` | Inherits from `copy_from` | Replaces the weapon's technique list: `"WBLOCK_1"`..`"WBLOCK_3"` (parry), `"RAPID"` (50% move cost), `"SWEEP"` (down), `"BRUTAL"` (stun + knockback), `"PRECISE"` (crit stun), `"WIDE"` (cleave), `"IMPALE"` (bleed) |
| `remove_techniques` | Empty | Strips specific inherited or staged techniques after `techniques` is applied |
| `minimum_skills` | Inherits from `copy_from` | Map `{ melee = 2 }` on `Item`; array `{ { id = "melee", count = 2 } }` on `define_item` |
| `:mounted_charge(opts)` | `damage_type = "stab"` | Sets mounted lance/charge scaling: required `max_steps`, `damage_type` (`"stab"`/`"cut"`/`"bash"`), `multiplier_per_step` (`0..0.5`, default `0.10`), `max_multiplier` (`1..2`, default `1.5`); clear with `:clear_mounted_charge()` |

### Throwing Profiles and Slings

By default, thrown items deal mass-derived bash damage. Dedicated throwing knives, darts, and javelins override this via `:throwing_damage` and `throwing_recovery_chance`, while wielded launchers (like slings or spear-throwers) boost compatible projectiles via `:throw_correction`:

```lua
local ccb = require("ccb")

-- Define a weighted war dart with armor-piercing stab damage and 85% post-throw recovery
local dart = ccb.content.Item {
    id = "sample_steel_plumbata",
    name = ccb.content.plural_text("weighted war dart", "weighted war darts"),
    symbol = "/",
    longest_side_mm = 280,
    stackable = true,
    stack_size = 5,
    throwing_recovery_chance = 85, -- 85% chance (0..100) to survive impact intact
}
dart:mass_grams(210)
dart:volume_ml(180)
dart:material("steel", 2)
dart:flag("THROW_WEAPON")
dart:throwing_damage {
    { type = "stab", amount = 18, armor_penetration = 6 },
    { type = "bash", amount = 5 },
}
ccb.content.add(dart)
```

How `:throwing_damage` and `:throw_correction` work:

- `:throwing_damage(entries)`: replaces the throwing damage profile with an ordered `ItemDamageEntry[]` list (an empty table `{}` restores native mass-based derivation). Each entry accepts required `type`, `amount` (default `0`), `armor_penetration` (default `0`), and `armor_multiplier` / `damage_multiplier` / `constant_armor_multiplier` / `constant_damage_multiplier` (all default to `1`). In `.data.lua`, use `thrown_damage` (where flat penetration is named `penetration`).
- `:throw_correction(options)`: turns a wielded item into a projectile launcher (pass `nil` to clear an inherited profile). Match compatible projectiles using `allowed_ammo` (ammunition-type IDs) or `required_flags` (list of flag conjunction clauses), bound projectile size via `min_mass_milligrams`, `max_mass_milligrams`, `max_volume_ml`, and `max_length_mm`, set `full_bonus_skill`, and tune `damage_multiplier`, `range_multiplier`, `dispersion_multiplier`, `stamina_multiplier`, and `speed_multiplier` (all defaulting to `1`).

## Firearms and Ranged Weapons

Firearms, bows, crossbows, energy rifles, and launchers are declared in `*.data.lua` by combining `ccb.content.define_item`'s `gun` sub-table with `pockets`. When a shot fires, CCB sums **the host `gun` modifiers, the chambered cartridge's `ammunition` ballistics, and every installed `gunmod` modifier**.

### Detachable Magazine Firearms

Modern repeating firearms pair a `MAGAZINE_WELL` pocket with a `gun` configuration table. Here is a closed-bolt 9mm carbine supporting semi-automatic and 3-round-burst fire plus four accessory rail slots:

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_carbine_9mm",
    name = ccb.content.plural_text("modular 9mm carbine", "modular 9mm carbines"),
    description = ccb.content.text("A lightweight closed-bolt carbine chambered in 9mm with full accessory rails."),
    mass = "2450 g", volume = "2200 ml", length = "68 cm", price = "950 USD",
    materials = { "steel", "plastic" }, symbol = "(", color = "dark_gray", flags = { "NEVER_JAMS" },
    -- Magazine well pocket: newly spawned carbines default to the first magazine in allowed_items
    pockets = { { kind = "MAGAZINE_WELL", capacity = "2 L", mass_limit = "3 kg", holster = true, rigid = true,
                  allowed_items = { "sample_mag_9mm_30", "glockmag" } } },
    gun = {
        skill = ccb.content.text("smg", "gun_type_type"), ammunition = { "9mm" },
        damage = { type = "bullet", amount = 4, penetration = 2 }, range = 4, recoil = 30,
        dispersion = 140, sight_dispersion = 30, durability = 8, barrel_length = "32 cm",
        reload_time = 100, chamber_capacity = 1, bolt_hold_open = true, -- Closed bolt +1 & slide lock
        modes = {
            { id = "DEFAULT", label = ccb.content.text("semi-auto"), quantity = 1 },
            { id = "AUTO", label = ccb.content.text("3-rd burst"), quantity = 3, rpm = 750 },
        },
        mod_locations = { { id = "sights", count = 1 }, { id = "muzzle", count = 1 }, { id = "rail", count = 1 }, { id = "underbarrel", count = 1 } },
    },
}
```

Core `gun` (`StaticItemGun`) fields, units, and mechanical rules:

| Field | Type and Units | Default Behavior and Mechanics |
| --- | --- | --- |
| `skill` | `string \| LocalizedText` | Governing marksmanship skill (`"pistol"`, `"smg"`, `"rifle"`, `"shotgun"`, `"launcher"`, `"archery"`); use `ccb.content.text("rifle", "gun_type_type")` so gunmod `targets` match cleanly |
| `ammunition` | `string[]` | Accepted ammunition-family IDs (revolvers can list `{ "38", "357mag" }` simultaneously) |
| `damage` | `StaticItemDamage` | Bonus (or short-barrel penalty) added to cartridge damage and penetration; single table or array |
| `range` / `recoil` | `integer` | Flat range modifier (tiles) and extra recoil modifier (weapon mass naturally dampens ammo recoil) |
| `dispersion` / `sight_dispersion` | `integer` | Intrinsic barrel dispersion and iron-sight dispersion in minutes of arc (MOA; lower is tighter) |
| `handling` / `durability` | `integer` | Recoil recovery handling and structural durability (`1..10`, governing jam rate and melee wear) |
| `loudness` / `reload_time` | `integer` | Gunshot loudness delta (negative for integrally suppressed barrels) and base reload move cost |
| `barrel_length` / `barrel_volume` | `string` | Barrel length (`"45 cm"`, matched against ammo barrel-velocity tables) and sawed-off barrel volume |
| `modes` | `StaticItemGunMode[]` | Firing modes: `id`, `label`, `quantity` (rounds per trigger pull), `rpm` (cyclic rate), and `flags` (e.g. `"MELEE"`, `"NPC_AVOID"`) |
| `mod_locations` | `{ id, count }[]` | Attachment slot capacities (`"sights"`, `"muzzle"`, `"rail"`, `"underbarrel"`, `"stock"`, `"grip"`, `"mechanism"`, `"barrel"`) |
| `built_in_mods` / `default_mods` | `string[]` | Irremovable integral mods vs removable mods pre-installed on newly spawned guns |
| `open_bolt` / `chamber_capacity` | `boolean` / `integer` | `open_bolt = true` disables `+1` chambering; closed-bolt guns use `chamber_capacity = 1` and optional `bolt_hold_open = true` |
| `energy_drain` / `ammo_per_shot` | `string` / `integer` | Per-shot UPS/battery draw (`"15 kJ"`) for laser/coil guns, and rounds consumed per shot (default `1`) |
| `heat_per_shot` / `cooling` / `overheat_threshold` | `number` | Sustained-fire thermal buildup, per-turn cooling, and overheating fault threshold |

### Integral Chambers and Magazine Wells

Pump shotguns, revolvers, bolt-action rifles, and break-open launchers feed directly from an **integral magazine** instead of a detachable box. In `.data.lua`, pair `gun.clip_size` with a `kind = "MAGAZINE"` pocket; when patching an existing weapon via `ccb.content.Item` in `main.lua`, use `:ammo_pocket` or `:magazine_well`:

```lua
local ccb = require("ccb")
-- Define a tube-fed 12-gauge pump shotgun in .data.lua with 6+1 shell capacity
ccb.content.define_item {
    id = "sample_trench_shotgun",
    name = ccb.content.plural_text("purifier trench shotgun", "purifier trench shotguns"),
    description = ccb.content.text("A rugged pump-action 12-gauge shotgun with a 6-shell underbarrel tube."),
    mass = "3400 g", volume = "2800 ml", length = "98 cm", price = "620 USD",
    materials = { "steel", "wood" }, symbol = "(", color = "brown",
    flags = { "RELOAD_ONE" }, -- Loads one shell per reload step rather than all 6 at once
    pockets = { { kind = "MAGAZINE", ammunition = { shot = 6 }, rigid = true } },
    gun = {
        skill = ccb.content.text("shotgun", "gun_type_type"),
        ammunition = { "shot" },
        clip_size = 6,
        chamber_capacity = 1,
        reload_time = 95,
        dispersion = 320,
        durability = 9,
    },
}
```

When deriving or re-chambering an inherited weapon with `ccb.content.Item` in `main.lua`, pass `replace_pockets = true` to discard inherited pockets before attaching the new magazine well or integral chamber:

```lua
local ccb = require("ccb")

-- Derive a pistol variant in main.lua and replace its inherited magazine well
local custom_pistol = ccb.content.Item {
    id = "sample_custom_pistol",
    copy_from = "glock_19",
    name = ccb.content.plural_text("converted tactical pistol", "converted tactical pistols"),
    replace_pockets = true, -- Clear glock_19's inherited pockets before adding our own
}
custom_pistol:magazine_well {
    max_volume_ml = 500,            -- 500 ml pocket volume ceiling
    max_weight_milligrams = 800000, -- 800 g (800,000 mg) mass ceiling
    rigid = true,
    holster = true,
    allowed_items = { "glockmag", "glockbigmag" }, -- First entry spawns loaded by default
}
ccb.content.add(custom_pistol)
```

- `item:magazine_well(options)`: appends a `MAGAZINE_WELL` pocket (`MagazineWellDefinitionOptions`). Restrict compatible magazines via `allowed_items` (its first ID becomes the default spawned magazine unless `default_magazine` is set explicitly) or `flags` / `allowed_flags`.
- `item:ammo_pocket(ammo_type, capacity)`: accumulates capacities by ammunition family into a single appended rigid ammunition pocket without changing the item's native subtype into a standalone magazine (call it twice on a revolver to accept both `"38"` and `"357mag"`).
- **Stripper and en-bloc clips**: add `allowed_speedloaders = { "clip_id" }` on an integral `MAGAZINE` pocket to support fast clip loading, and pair `MAG_EJECT` clips with `clip_eject = "on_last_shot"` and `clip_eject_noise = ccb.content.text("ping!")` on `gun` for authentic M1 Garand clip ejection.

## Custom Ammunition and Ammo Effects

Creating new calibers — whether caseless tungsten penetrators, thermite incendiary rounds, EMP grenades, or smart bullets that run a Lua callback on hit — starts by registering the `AmmunitionType` and `AmmoEffect`, followed by the physical cartridge `Item`.

### Ammunition Families and Projectile Effects

In `main.lua`, register your caliber family with `ccb.content.AmmunitionType` and chain flight/impact behaviors on `ccb.content.AmmoEffect`:

```lua
local ccb = require("ccb")

-- 1. Register a 6.8mm caseless ammo family (use upsert_ammunition_type if shared across optional Mods)
ccb.content.add(ccb.content.AmmunitionType {
    id = "sample_68_caseless",
    name = ccb.content.text("6.8mm caseless"), -- Singular text only
    default_item = "sample_68_ap_inc",
})

-- 2. Register a named Lua impact callback invoked whenever the projectile lands
ccb.runtime.handler("sample_thermite_impact", function(impact)
    -- source and target are generation-checked GameHandles; target is nil on ground misses
    if impact.target and impact.target:is_valid() and impact.dealt_damage > 10 then
        ccb.services.messages.add("Thermite core sears through target armor!", "good")
    end
end)

-- 3. Chain a smoke tracer trail, an incendiary burst at impact, and the Lua impact policy
ccb.content.add(ccb.content.AmmoEffect { id = "SAMPLE_THERMITE_AP", trigger_chance = 100 }
    :trail { field = "fd_smoke", intensity_min = 1, intensity_max = 1, chance = 40 }
    :field_burst { field = "fd_fire", intensity_min = 1, intensity_max = 2, radius = 1, chance = 65 }
    :impact_policy("sample_thermite_impact"))
```

In ordered `.data.lua` files, you can also declare pure static caliber families with `ccb.content.define_ammunition_type { id = "sample_68_caseless", name = ccb.content.text("6.8mm caseless"), default_item = "sample_68_ap_inc" }`.

All chainable methods on `ccb.content.AmmoEffect { id = ..., trigger_chance? = 0..100 }`:

| Builder Method | Key Options and Ordering Constraints | Ballistic Behavior |
| --- | --- | --- |
| `:trail(opts)` | Required `field`, `intensity_min` (default `1`), `intensity_max`, `chance` (`0..100`) | Deposits smoke, sparks, or glowing fields along tiles traversed in flight |
| `:field_burst(opts)` | Required `field`, `intensity_min` (default `1`), `intensity_max`, `radius`, `height`, `chance`, `passable_only`, `footprint` | Erupts fire (`"fd_fire"`), toxic gas, acid, or electricity around the impact tile |
| `:on_hit(opts)` | Required `effect`, `duration_turns`, `intensity`, `touch_skin` (`boolean`) | Applies a status effect to the struck creature (`touch_skin = true` requires penetrating armor) |
| `:area_effect(opts)` | Required `effect`, `duration_turns`, `intensity_min`/`max`, `radius`, `chance`, `hits_min`/`max` or `all_body_parts` | Applies a character status effect across creatures within `radius` |
| `:explosion(opts)` | Required non-negative `power`, `distance_factor` (`0..1`), `max_noise`, `fire`, `light` | Triggers a concussive blast at the impact point |
| `:shrapnel(opts)` | `casing_mass`, positive `fragment_mass`, `recovery` (`0..100`), `drop` (item ID) | Adds fragmentation lethality; **must be chained immediately after `:explosion(...)`** |
| `:flashbang()` / `:emp()` / `:foamcrete()` | No arguments | Enables native flashbang stun/blindness, EMP electronics disruption, or expanding foamcrete |
| `:spell(spell_id, opts?)` | `opts = { level? = integer, self? = boolean }`; pair with `:cast_spells_on_miss(true)` | Casts a native spell at impact (or on the shooter when `self = true`) |
| `:impact_policy(handler_id)` | Named `ccb.runtime.handler`; receives `AmmoImpactPolicyPayload` | Payload provides `ammo_effect_id`, `dealt_damage`, `source` (`GameHandle\|nil`), `target` (`GameHandle\|nil`), `position`, and `absolute_position` (`TripointCoord`) |

### Cartridge Items and Casing Drops

With the family and projectile effect registered, define the physical ammunition `Item` in `.data.lua` using `define_item`'s `ammunition` sub-table:

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_68_ap_inc",
    category = "ammo",
    name = ccb.content.plural_text("6.8mm thermite-AP round", "6.8mm thermite-AP rounds"),
    description = ccb.content.text("Caseless tungsten-core ammunition tipped with a reactive thermite cap."),
    mass = "11 g",     -- Mass of a single cartridge (11 g)
    volume = "200 ml", -- IMPORTANT: volume represents a full stack_size box (40 rounds), NOT 1 round!
    price = "60 USD",
    stack_size = 40,
    materials = { "steel", "powder" },
    symbol = "=",
    color = "yellow",
    ammunition = {
        type = "sample_68_caseless",
        count = 40, -- Default charges spawned per box
        damage = { type = "bullet", amount = 34, penetration = 14 },
        range = 36, dispersion = 35, recoil = 1150, loudness = 155,
        effects = { "COOKOFF", "INCENDIARY", "SAMPLE_THERMITE_AP" },
    },
}
```

In `main.lua`, `ccb.content.Item` also offers `item:ammunition { type = "sample_68_caseless", count = 40, stack_size = 40, dispersion = 35, recovery_chance = 0, damage = { { type = "bullet", amount = 34, armor_penetration = 14 } } }`, preserving any unspecified inherited ballistics and effects.

Three essential cartridge pitfalls to avoid:

- **`volume` applies to `stack_size` rounds, whereas `mass` applies to 1 round**: if you set `volume = "200 ml"` and forget `stack_size = 40`, each individual bullet will occupy 200 ml (8 liters for 40 rounds!). Always pair `volume` with `stack_size`.
- **Spent brass (`casing`) vs recoverable projectiles (`drop` / `recovery_chance`)**: brass cartridges set `casing = "9mm_casing"` so spent brass ejects on firing (caseless rounds omit `casing`). Arrows, crossbow bolts, and harpoons omit `casing` and instead set `recovery_chance = 85` (or `drop = "broken_arrow", drop_chance = 0.25`) so intact shafts remain at the target tile.
- **Multi-pellet buckshot and flechettes**: configure `projectile_count = 9`, `shot_spread = 3`, and per-pellet `shot_damage = { type = "bullet", amount = 6 }` for authentic shotgun pellet spread.

## Magazines, Ammo Belts, and Gun Mods

### Detachable Magazines and Ammo Belts

A detachable magazine is an `Item` that combines magazine subtype metadata with a `MAGAZINE` storage pocket. In `main.lua`, chain `:magazine_ammo`, `:magazine_capacity`, and `:magazine_pocket`; for machine-gun ammo belts, attach `:assemble_ammo_belt` onto the metallic belt-link item so players can link loose rounds by hand:

```lua
local ccb = require("ccb")
local mag = ccb.content.Item {
    id = "sample_mag_68_30",
    category = "magazines",
    name = ccb.content.plural_text("6.8mm 30-round polymer magazine", "6.8mm 30-round polymer magazines"),
    description = ccb.content.text("A translucent ribbed polymer box magazine for 6.8mm caseless rifles."),
    symbol = "#", color = "light_gray", longest_side_mm = 195,
}
mag:mass_grams(130)
mag:volume_ml(250)
mag:price_cents(3200)
mag:material("plastic", 3)
mag:material("steel", 1)
mag:magazine_ammo("sample_68_caseless", 30) -- Declare accepted ammo family and capacity
mag:magazine_capacity(30)                   -- Set nominal magazine capacity
mag:magazine_pocket { ammo_capacities = { sample_68_caseless = 30 }, rigid = true }
mag:flag("MAG_COMPACT")                     -- Fits standard tactical magazine pouches
ccb.content.add(mag)
```

For belt-fed machine guns, attach `:assemble_ammo_belt` onto the loose metallic link item so activating links in inventory assembles a loaded belt:

```lua
local ccb = require("ccb")
-- Build disintegrating belt links that assemble into a 100-round machine-gun belt on use
local link = ccb.content.Item {
    id = "sample_belt_link_68",
    name = ccb.content.plural_text("6.8mm disintegrating belt link", "6.8mm disintegrating belt links"),
    symbol = ",",
    stackable = true,
    stack_size = 100,
}
link:mass_grams(4)
link:volume_ml(120) -- 120 ml per stack of 100 links
link:material("steel", 1)
link:assemble_ammo_belt("sample_belt_68_100") -- Target belt item assembled when activated
ccb.content.add(link)
```

In `.data.lua`, the belt item itself (`"sample_belt_68_100"`) pairs `pockets = { { kind = "MAGAZINE", ammunition = { sample_68_caseless = 100 }, rigid = false } }` (`rigid = false` lets the belt shrink as rounds fire) with `magazine = { ammunition = { "sample_68_caseless" }, capacity = 100, count = 100, reload_time = 130, jam_multiplier = 1.0, linkage = "sample_belt_link_68" }` so every shot automatically ejects one `"sample_belt_link_68"` link alongside any spent casing.

### Sights, Suppressors, and Underbarrel Mods

Firearm attachments are authored in `*.data.lua` using `define_item`'s `gunmod` sub-table (`StaticOrderedGunmod`). Each mod occupies one slot in the host firearm's `mod_locations` matching `gunmod.location`, and checks compatibility against `gunmod.targets`. Better yet, an **underbarrel grenade launcher or masterkey shotgun** is simply an item declaring *both* `gun` and `gunmod` alongside `subtype_order = { "gun", "gunmod" }`!

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_68_suppressor",
    name = ccb.content.plural_text("6.8mm baffle suppressor", "6.8mm baffle suppressors"),
    description = ccb.content.text("A titanium multi-baffle sound suppressor threaded for 6.8mm barrels."),
    mass = "360 g", volume = "280 ml", length = "17 cm", price = "540 USD",
    integral_volume = "220 ml", -- Effective added volume while mounted (defaults to outer volume)
    materials = { "steel" }, symbol = ":", color = "dark_gray",
    gunmod = {
        location = ccb.content.text("muzzle"), -- Consumes 1 "muzzle" slot on the host firearm
        targets = {
            ccb.content.text("smg", "gun_type_type"),
            ccb.content.text("rifle", "gun_type_type"),
        },
        install_time = "15 s",
        loudness_modifier = -42,   -- Reduces gunshot report by 42 loudness units
        handling_modifier = 2,     -- Dampens muzzle rise (+2 handling)
        dispersion_modifier = -5,  -- Tightens mechanical dispersion by 5 MOA
    },
}
```

Essential `gunmod` (`StaticOrderedGunmod`) options and attachment patterns:

- **Mounting slots, target weapon classes, and installed footprint**:
    - `location` (`string | LocalizedText`): slot name (`"sights"`, `"muzzle"`, `"rail"`, `"underbarrel"`, `"stock"`, `"grip"`, `"mechanism"`, `"bore"`). Installation is blocked when the host weapon has zero free slots at that location.
    - `targets` (array): compatible firearm skill classes wrapped in `ccb.content.text("rifle", "gun_type_type")`. Add `compatible_ammo` to restrict which calibers the host gun must use prior to conversion.
    - `install_time` (duration string like `"30 s"` or `"5 m"`) and outer `minimum_skills` (`{ { id = "gun", count = 2 } }`): installation duration and skill requirements.
    - Outer `integral_volume`, `integral_mass`, and `integral_length`: override how much bulk the mod adds once mounted (rail optics commonly set `integral_volume = "0 L"`).
- **Optics, suppressors, and ballistic tuning**:
    - Optics: `sight_dispersion` (replaces iron-sight MOA when lower; reflex sights sit around `15`–`30`, telescopic scopes `0`–`5`), `aim_speed_modifier` (positive speeds up target acquisition; magnified scopes use negative values), and `field_of_view`, typically paired with outer `flags = { "DISABLE_SIGHTS" }`.
    - Muzzle and action tuning: `loudness_modifier`, `dispersion_modifier`, `damage_modifier`, `range_modifier`, `handling_modifier`, and `reload_modifier`.
    - Wipe/improvised suppressors: add outer flag `"CONSUMABLE"` with `consume_chance` and `consume_divisor` on `gunmod` to wear out after repeated shots.
- **Slot expansion, exclusions, caliber conversions, and underbarrel weapons**:
    - `added_slots` (`{ { id = "rail", count = 2 } }`): handguards and scope mounts that grant extra accessory slots!
    - `incompatible_slots` and `incompatible_mods`: block conflicting slots (e.g. an integrally suppressed barrel blocking `"muzzle"`) or specific mod IDs.
    - `ammo_types` and `magazine_adapters`: caliber-conversion kits replace host ammunition via `ammo_types = { "22" }` and swap accepted magazines via `magazine_adapters = { { ammo_type = "22", magazines = { "ruger1022mag" } } }`.
    - Bayonets and underbarrel guns: bayonets set `bayonet = true` with a `"MELEE"` entry in `modes`; underbarrel launchers declare `subtype_order = { "gun", "gunmod" }`, `gun = { ... }`, and `gunmod = { location = ccb.content.text("underbarrel"), ... }`.

Finally, during live gameplay (such as custom tactical HUDs, active weapon skills, or companion combat scripts), inspect effective melee/ranged damage, techniques, and loaded ammo through `ccb.services.items`:

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- Fetch the exact physical wielded item handle; wielded.value is nil when unarmed
    local wielded = ccb.services.inventory.wielded(avatar)
    if wielded.ok and wielded.value and wielded.value:is_valid() then
        local gun = wielded.value
        -- Compute total ranged damage including currently loaded ammo (with_ammo defaults to true)
        local dmg = ccb.services.items.gun_damage(gun, nil, true)
        -- Verify the weapon holds enough ammo or power for at least 3 shots
        local enough = ccb.services.items.ammo_sufficient(gun, avatar, nil, 3)
        if dmg.ok and enough.ok then
            ccb.services.message(string.format("Ranged damage: %.1f | Ready for 3-rd burst: %s", dmg.value, tostring(enough.value)))
        end
    end
end
```

- `ccb.services.items.melee_damage(handle, damage_type?)`: returns a `CcbResult` with integer melee damage (pass `ccb.services.types.id("damage_type", "cut")` for one channel, or `nil` for total melee damage).
- `ccb.services.items.gun_damage(handle, damage_type?, with_ammo?)`: returns a `CcbResult` with total or per-type ranged damage (`with_ammo` defaults to `true`).
- `ccb.services.items.has_ammo(item_handle, character)` and `ammo_sufficient(item_handle, character, method?, quantity?)`: check whether an item has usable ammo or enough charges for `quantity` (default `1`) activations.
- `ccb.services.items.has_technique(handle, technique_id)` and `set_technique(handle, technique_id, enabled)`: inspect or dynamically toggle instance-level martial techniques on a specific live weapon!

## Related Tutorials and API Dictionaries

- **Companion Tutorials**: [Items, Tools & Static Data](content-data-lua.md) · [Armor & Multi-Pocket Gear](armor-and-pockets.md) · [Recipes, Disassembly & Construction](recipes-and-construction.md) · [Spells & Martial Arts](spells-and-martial-arts.md)
- **API Reference Volumes**: [Content Dictionary](../api/lua/v1/reference/content.md) · [Items, Inventory & Trade](../api/lua/v1/reference/services-items.md) · [Combat, Monsters & Spells](../api/lua/v1/reference/services-combat.md) · [Cheat Sheet](../api/lua/v1/cheatsheet.md)
