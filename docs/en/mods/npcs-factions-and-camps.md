---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.npcs-factions-and-camps
title: NPCs, Followers, Factions & Camps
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
- src/scripting/lua_platform/camps/camps_core.cpp
- src/scripting/lua_platform/trade/trade_service.cpp
source_symbols:
- CcbNpcsApi
- CcbFollowersApi
- CcbFactionsApi
- CcbTradeApi
- CcbCampsApi
source_queries: []
source_fingerprint: 16c298cac245aa117cf95125e530ae53b3d7e7f8d17cc618a59c1b5c68869333
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: be7b37a1e8fac9c1761d7b5377884800f17bf9856b802e380912c5736909285c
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/npcs-factions-and-camps/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/npcs-factions-and-camps/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/npcs-factions-and-camps/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/npcs-factions-and-camps/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/camps/camps_core.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/camps/camps_core.cpp
- path: src/scripting/lua_platform/trade/trade_service.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/trade/trade_service.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.npcs-factions-and-camps%29%3A+&body=Document+ID%3A+mods.npcs-factions-and-camps%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# NPCs, Followers, Factions & Camps

Moving from lone-wolf scavenging to recruiting a tactical squad, trading with survivor settlements, and building an automated faction basecamp is what gives story and management Mods lasting depth. This chapter connects every layer of that ecosystem: defining factions, merchant classes, and NPC templates during data load, then spawning and commanding companions, steering faction diplomacy, executing atomic barter quotes, and running basecamp expansions and worker tasks at runtime.

Full dictionaries: [NPCs, Factions & Missions Services](../api/lua/v1/reference/services-npcs.md) · [Items, Inventory & Trade Services](../api/lua/v1/reference/services-items.md#ccbtradeapi) · [Combat, Monsters & Spawns Services](../api/lua/v1/reference/services-combat.md#ccbspawnsapi) · [Content Builders Dictionary](../api/lua/v1/reference/content.md).

---

## How NPCs, Factions & Camps Work

Before writing survivor or basecamp scripts, keep four engine guarantees in mind:

1. **Load-Time Definitions vs Live Runtime Services**:
    - **Content registration phase**: define static factions, classes, shop rules, NPC templates, and camp blueprint recipes in `main.lua` via `ccb.content.Faction`, `ccb.content.NpcClass`, `ccb.content.Npc`, `ShopkeeperWhitelist`, and `Recipe:camp_blueprint`, or inside `*.data.lua` files (`ordered_data_files = true` in `mod.lua`) via `ccb.content.define_npc_class` and `ccb.content.define_npc`. Every Mod's definitions stage inside an atomic transaction that rolls back cleanly if any field or cross-reference fails validation.
    - **Live runtime phase**: call `ccb.services.spawns.npc`, `npcs`, `followers`, `factions`, `trade`, and `camps` only after `world_ready` inside writable callbacks (item `:on_use`, dialogue `on_action`, scheduled tasks, or event hooks).
2. **Explicit Participant Handles**: trade, medical, recruitment, faction-lookup, and basecamp APIs **never infer an implicit global player**. Whether passing a `buyer`, squad `leader`, or camp `manager`, always supply an explicit live `GameHandle` (such as `context.character` or `ccb.services.handles.avatar()`).
3. **Units & Coordinate Spaces**:
    - **Currency & prices**: integer **cents** (`100` cents = 1 USD).
    - **Faction & camp food**: integer **kilocalories** (`kcal`).
    - **Height, durations & coordinates**: fixed NPC height uses **centimeters** (`cm`), trade quote expiry and camp worker jobs use **turns** (`turns`), local NPC placement and guard posts require absolute map squares (`abs_ms`), and founding camps or camp expansions requires absolute overmap terrain coordinates (`abs_omt`).
4. **Generation-Safe Handles & Single-Use Tokens**:
    - Always check `handle:is_valid()` on any `GameHandle` and `res.ok` on `CcbResult` envelopes; never cache handles across turns.
    - Scripted barter issues a `TradeQuoteToken` that invalidates immediately on any inventory, holder, opinion, debt, or pricing change and is permanently single-use once committed. Basecamp expansions and worker assignments issue `CampExpansionToken` and `CampTaskToken` values bound to exact camp, manager, and worker generations.

---

## Defining Factions, Classes & Templates

Every interactive custom survivor is built from three static building blocks: a **faction** (allegiance, food pool, diplomacy, and currency), an **NPC class** (stat distributions, starting gear groups, skills, and shopkeeper restock rules), and an **NPC template** (identity, initial dialogue topic, personality, and death hook).

### Defining Survivor Factions

Call `ccb.content.Faction(options)` during `main.lua` bootstrap to register a faction with initial player reputation, shared calorie reserves, internal currency, and diplomatic flags toward other factions:

```lua
local ccb = require("ccb")

-- Register the Cleanwater Wardens with 50,000 kcal in storage and a custom currency item
ccb.content.Faction {
    id = "cleanwater_wardens",
    name = ccb.content.text("Cleanwater Wardens"),
    description = ccb.content.text("Engineers maintaining underground filtration pumps and water mains."),
    known = true,
    likes = 15,
    respects = 15,
    trusts = 10,
    size = 18,
    power = 40,
    wealth = 120000, -- Initial faction wealth score (cent-scaled baseline)
    food_calories = 50000, -- Shared faction food reserve in kilocalories (kcal)
    consumes_food = true,
    lone_wolf = false,
    currency = "lua_first_cleanwater_cell",
    -- Mutual defense, property protection, and entry permission for the player's party
    relations = { your_followers = { "watch your back", "guard your stuff", "lets you in" } },
}
```

Key `Faction` (`FactionDefinitionOptions`) fields and defaults:

- **Identity & visibility**: `id` (required stable faction ID); `name` (defaults to `id`, translated without gettext context); `description` (**singular text only** — passing `plural_text` raises a load error); `known` (`boolean`, whether the player starts knowing this faction).
- **Reputation & scale**: `likes`, `respects`, and `trusts` (initial attitude toward the player); `size` (member count), `power` (combat strength score), and `wealth`.
- **Food supply & territory**: `food_calories` (initial reserve in `kcal`), `food_vitamins` (`table<string, integer>` keyed by vitamin ID), `consumes_food` (`boolean`, whether members draw from the shared pool), `lone_wolf` (`boolean`), and `limited_area` (`boolean`).
- **Currency, pricing & diplomacy**: `currency` (existing item ID used as faction tender); `monster_faction` (defaults to `"human"`); `relations` (`table<string, string[]>` mapping target faction IDs to native relation flags such as `"kill on sight"`, `"watch your back"`, `"share my stuff"`, `"guard your stuff"`, and `"lets you in"`); `price_rules` (`NpcPriceRuleOptions[]` faction-wide pricing adjustments).

### NPC Classes & Shopkeeper Rules

An NPC class controls stat rolls, starting skills, worn/carried/weapon item groups, traits, and merchant restocking. Define classes in `main.lua` with `ccb.content.NpcClass` or in ordered `*.data.lua` files with `ccb.content.define_npc_class` (which additionally supports `copy_from`, `bionics`, `spells`, `proficiencies`, `restock_interval`, `work_hours`, and `blacklist`):

```lua
local ccb = require("ccb")

-- Define a quartermaster class in *.data.lua with randomized stats, CBMs, and shop restock tiers
ccb.content.define_npc_class {
    id = "NC_CLEANWATER_QUARTERMASTER",
    name = ccb.content.text("Cleanwater Quartermaster"),
    job_description = ccb.content.text("Manages filter core reserves and ration exchange."),
    common = false, -- Keep out of generic random wilderness NPC spawns
    sells_belongings = false, -- Never list equipped personal gear for sale
    strength = { rng = { 8, 11 } },
    intelligence = { dice = { 2, 3 }, add = 6 },
    worn = "NC_SOLDIER_worn",
    carry = "tools_electronics",
    weapon = "guns_pistol_common",
    skills = { { skill = "barter", level = { rng = { 4, 6 } } } },
    bionics = { { id = "bio_ups", chance = 60 } },
    restock_interval = "3 days",
    -- Require 5 faction trust for tools; sell water purifiers at 1.5x and buy back at 1.2x
    shop_groups = { { id = "tools_common", trust = 5, refusal = ccb.content.text("Trusted allies only.") } },
    price_rules = { { item = "water_purifier", markup = 1.5, premium = 1.2 } },
}
```

Class distributions and shopkeeper options summary:

- **Stat & skill distributions (`NpcDistribution`)**: `strength`, `dexterity`, `intelligence`, `perception`, and skill rolls accept `{ constant = 10 }`, `{ rng = { 8, 12 } }` (inclusive interval), `{ dice = { 2, 4 }, add = 3 }`, `{ one_in = 3 }`, and nested `sum` / `mul` arrays. Note that `ccb.content.NpcClass` takes `skills = { barter = { rng = { 4, 6 } } }` and `bonus_skills = { ... }` maps, whereas `define_npc_class` takes an ordered `skills = { { skill = "barter", level = ... } }` array.
- **Traits, bionics & spells**: `traits` accepts a trait-group ID (or inline weighted entries in `define_npc_class`); `define_npc_class` also accepts `bionics = { { id = "...", chance = 0..100 } }`, `spells = { { id = "spell_id", level = 2 } }`, and `proficiencies = { "prof_id" }`.
- **Restock groups (`shop_groups`) & pricing (`price_rules`)**:
    - Each `shop_groups` entry accepts `id` (item-group ID), `trust` (minimum faction trust), `strict` (`boolean`), `rigid` (`boolean`, spawn complete group without value trimming), `refusal` (singular message shown below trust threshold), and `condition_handler` (named predicate receiving `CcbNpcShopConditionContext`).
    - Each `price_rules` entry matches `item`, `group`, or `category` and accepts `price` (fixed override in **cents**), `fixed_adjustment`, `markup` (sale multiplier, default `1`), `premium` (buyback multiplier, default `1`), `message` (singular text), and `condition_handler`.
    - For fine-grained buyback filters and stock digestion rates, define `ccb.content.ShopkeeperWhitelist`, `ShopkeeperBlacklist`, and `ShopkeeperConsumptionRates` in `main.lua` and link their IDs via `whitelist`, `blacklist`, and `consumption_rates`.

### Defining NPC Templates

Pair your class and faction in `ccb.content.Npc` (`main.lua`) or `ccb.content.define_npc` (`*.data.lua`) to register a spawnable character template. **Important ID kind note**: when referencing an NPC template at runtime, always build its typed ID with `"npc_template"` (`ccb.services.types.id("npc_template", "template_id")`):

```lua
local ccb = require("ccb")

-- Register Quartermaster Lynn with a starting dialogue topic and a death-interception handler
ccb.content.Npc {
    id = "cleanwater_quartermaster_npc",
    unique_name = ccb.content.text("Lynn"),
    suffix = ccb.content.text("Quartermaster"),
    gender = "female",
    class = "NC_CLEANWATER_QUARTERMASTER",
    faction = "cleanwater_wardens",
    attitude = 0, -- 0 maps to native neutral conversation attitude (NPCATT_NULL)
    chat = "TALK_SAMPLE_TRADER",
    age = 34,
    height = 172, -- Fixed generated height in centimeters (cm)
    personality = { aggression = -1, bravery = 4, collector = 2, altruism = 5 },
    on_death = "my_mod_quartermaster_death",
}
```

NPC template fields and death hook rules:

- **Identity & physical traits**: `id` (required template ID), `unique_name`, `suffix` / `temporary_suffix` (all singular text only), `gender` (`"male"`, `"female"`, or `"random"`), `age`, `height` (in `cm`), `class` (required NPC-class ID), and `faction` (faction ID).
- **Dialogue & personality**: `attitude` (native integer attitude enum), `mission` (native stationary mission enum name), `chat` (opening dialogue topic ID), `stole_item_chat` (topic opened on theft confrontation), `snippets` (slot-to-text overrides), and `personality` (`{ aggression, bravery, collector, altruism }`). Ordered `define_npc` also accepts `friend_chat`, `friend_guard_chat`, `farewell`, and `missions_offered`.
- **`on_death` callback**: invokes a named `ccb.runtime.handler` with `CcbNpcDeathContext` (`npc_template_id`, `npc`, optional `killer`, and `abs_ms` `position`). Calling `ctx.prevent_death()` restores vital body-part HP through the native death-prevention path, while `ctx.cast_spell(types.id("spell", "..."))` fires a level-zero spell at the dying NPC's square.

---

## Spawning, Inspecting & Directing NPCs

Once `world_ready` fires, spawn NPCs from templates using `ccb.services.spawns.npc` and control live individuals through `ccb.services.npcs` and its six sub-APIs (`orders`, `medical`, `grooming`, `training`, `missions`, and `dialogue`).

### Spawning & Querying Live NPCs

For story characters that must never duplicate, query `npcs.find_unique` first and pass the same `unique_id` to `spawns.npc` when placing them near the avatar:

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- Return the existing handle if Lynn was already spawned anywhere in this world
local found = ccb.services.npcs.find_unique("warden_lynn_01")
if found.ok then
    return found.value.handle
end

-- Read the avatar's loaded abs_ms position and spawn within a 2..5 tile ring
local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then return nil end
local pos = ccb.services.creatures.snapshot(avatar).value.position

local spawned = ccb.services.spawns.npc(
    types.id("npc_template", "cleanwater_quartermaster_npc"),
    pos,
    { min_radius = 2, max_radius = 5, unique_id = "warden_lynn_01" }
)
if spawned.ok then
    return spawned.value.handle
end
```

Spawning and inspection methods reference:

- `ccb.services.spawns.npc(template_id, position, options?)`:
    - Requires `GameId<npc_template>` and a loaded `abs_ms` `TripointCoord`.
    - `options` (`CcbNpcSpawnOptions`): `min_radius` and `max_radius` (`0..60` map squares, both defaulting to `0` with `max >= min`); mutually exclusive `outdoor_only` / `indoor_only` plus `open_air_allowed`; `unique_id` (up to `256` non-NUL bytes); `traits` (up to `128` extra `GameId<mutation>` entries); `hallucination` (`boolean`, adds `HALLUCINATION` and clears `unique_id`); `lifespan` (`TimeDuration` or `{ minimum, maximum }` up to `10000` days). Placement failures return `res.ok == false` with `blocked`, `spawn_rejected`, or `spawn_unavailable`.
- **Live & definition queries on `ccb.services.npcs`**:
    - `npcs.get(handle)` and `npcs.find_unique(unique_id)`: return `CcbResult` wrapping a detached `CcbNpcSnapshot` (exact `handle`, name, position, class, faction, attitude, and opinion).
    - `npcs.loaded()` and `npcs.visible_allies()`: return `CcbResult` wrapping dense `CcbNpcSnapshot[]` arrays in native scene order (capture once before moving NPCs so mid-loop relocations do not shift iteration).
    - `npcs.list(options?)`, `npcs.classes(options?)`, and `npcs.class(class_id)`: support `{ offset, limit, query }` pagination (`classes` and `class` read static definitions and return bare tables without `CcbResult`).
    - `npcs.has_role_nearby(origin, role, radius?)` and `npcs.has_follower_nearby(origin, class_id, radius?)`: check same-Z distance within `0..1000` tiles (default `48`).

### Attitude, Opinion & Guard Orders

Adjusting personal opinion (trust, fear, owed credit), issuing tactical orders, and assigning guard posts live on `ccb.services.npcs` and `ccb.services.npcs.orders`:

```lua
local ccb = require("ccb")

-- Verify the NPC handle is still valid, then boost trust and add 500 cents of owed credit
if npc and npc:is_valid() then
    local op_res = ccb.services.npcs.modify_opinion(npc, {
        trust = 3,
        value = 2,
        fear = -1,
    })
    -- Credit 500 cents toward the player on this NPC's personal debt ledger
    ccb.services.npcs.add_debt(npc, 500)

    -- Dismount if riding and lock onto an explicit abs_ms guard post
    ccb.services.npcs.orders.run(npc, "dismount")
    ccb.services.npcs.set_guard_position(npc, guard_pos)
    ccb.services.npcs.set_guarding(npc, true)
end
```

Opinion, social state, and movement/order controls:

- **Personal opinion & credit**:
    - `npcs.modify_opinion(npc, deltas)`: applies signed integer deltas to `trust`, `fear`, `value`, `anger`, `owed`, and `sold`.
    - `npcs.add_debt(npc, amount_cents)` and `npcs.add_faction_rep(npc, amount)`: adjust personal credit owed to the player (in cents) or faction reputation via this NPC.
- **Disposition, dialogue & stolen goods**:
    - `npcs.set_attitude(npc, attitude)`, `make_thankful`, `make_neutral`, `become_hostile`, `start_fleeing`, and `start_mugging`; inside active conversations, `npcs.dialogue.provoke_combat(npc)` and `npcs.dialogue.finish(npc)` escalate or close dialogue cleanly.
    - `npcs.request_talk(npc)` (prompts visible NPCs to initiate chat), `set_first_topic(npc, topic_id)`, and `open_dialogue(target, speaker, topic?)` (requires explicit `speaker` avatar handle and returns a detached `CcbNpcDialogueResult` once the UI closes).
    - Item hand-offs and theft resolution: `offer_item(recipient, giver, item_handle, use_item?)`, `clear_stolen_item_claim(npc)`, `drop_stolen_items(npc)`, and `drop_weapon(npc)`.
- **Guard posts, travel & `npcs.orders`**:
    - Positioning: `set_guarding(npc, enabled)`, `set_guard_position(npc, abs_ms_pos)`, `plan_travel(npc, goal_pos)`, `set_goal(npc, goal_pos)`, `lead_to(npc, goal_pos)`, and `destinations(npc)`.
    - `npcs.orders.run(npc, order)`: executes `"dismount"`, `"drop_carried_items"`, `"drop_weapon"`, `"wake"`, `"clear_temporary_rules"`, or `"lead_to_safety"`.
    - UI panels: `orders.open_pickup_rules(npc)`, `orders.choose_combat_style(npc)`, and `orders.open_character_sheet(npc)`.

### Medical Aid, Bionics & Training

Build camp medics, cybernetic surgeons, and martial-arts or spell instructors directly with `npcs.medical` and `npcs.training`:

```lua
local ccb = require("ccb")

-- Have a medic NPC treat the avatar and nearby allies, then repair damaged bionic limbs
local aid_res = ccb.services.npcs.medical.provide_aid(medic_npc, avatar, "advanced", true)
if aid_res.ok then
    ccb.services.npcs.medical.repair_bionic_limbs(medic_npc, avatar)
end

-- Inspect everything a trainer can teach the avatar and start the first offered skill lesson
local offers = ccb.services.npcs.training.offerings(trainer_npc, avatar)
if offers.ok and offers.value.skill_count > 0 then
    local first_skill = offers.value.skills[1] -- Already a typed GameId<skill>
    ccb.services.npcs.training.start(trainer_npc, { avatar }, first_skill)
end
```

Service sub-APIs breakdown:

- **Medical care & CBM surgery (`ccb.services.npcs.medical`)**:
    - `provide_aid(provider, patient, level?, include_allies?)`: `patient` must be the active avatar; `level` accepts `"basic"` or `"advanced"`, and `include_allies = true` extends treatment to party allies.
    - `open_bionic_service(provider, operation, patient)`: opens `"install"` or `"remove"` CBM surgery on any live `Character` `patient` (including the provider, with no ally restriction).
    - `repair_bionic_limbs(provider, patient)`: repairs damaged bionic limbs on the active avatar.
- **Skill, proficiency, style & spell instruction (`ccb.services.npcs.training`)**:
    - `offerings(teacher, student)`: returns `CcbNpcTrainingOfferings` containing typed `GameId[]` lists for `skills`, `proficiencies`, `styles` (martial arts), and `spells`, exact counts, and `has_any`.
    - `start(teacher, students, subject_id)`: starts a training activity immediately for `students` (`GameHandle[]`) on any teachable `GameId<skill|proficiency|martial_art|spell>`.
    - `start_selected(provider, student, mode)`: runs the NPC's dialogue-selected course in `"player"`, `"seminar"` (lets the player include nearby followers), or `"npc"` (player teaches the NPC) mode.
- **Grooming & mission ledgers (`npcs.grooming` / `npcs.missions`)**:
    - `grooming.open_style(provider, client, "hair" | "beard")` and `grooming.provide(provider, client, "haircut" | "shave")`.
    - `missions` manages NPC quest offerings and rewards via `state(provider)`, `available_count(provider)`, `offer(provider, mission_id)`, `add_assigned(provider, avatar, mission_id)`, `select(provider, mission_token)`, `succeed_selected(provider, owner, force?)`, `fail_selected`, `claim_selected_reward`, and `open_selected_reward_trade`.

---

## Recruiting Followers & Party Rules

Recruiting a companion involves both persistent follower-roster membership and per-NPC tactical rules (engagement distance, stealth, grenade safety, CBM power reserves, and auto-pickup). Use `npcs.follow` for full native recruitment and `ccb.services.followers` for direct roster queries and membership edits:

```lua
local ccb = require("ccb")

-- Recruit the scout into the player's party (updates roster, faction, cash, and prior goals)
local rec = ccb.services.npcs.follow(scout_npc, avatar)
if rec.ok then
    -- Restrict combat to close threats, enforce quiet weapons, and forbid grenades
    ccb.services.npcs.set_ai_policy(scout_npc, "engagement", "close")
    ccb.services.npcs.set_ally_rule(scout_npc, "use_silent", true)
    ccb.services.npcs.set_ally_rule(scout_npc, "use_grenades", false)
end

-- Inspect the persistent follower roster across loaded and unloaded overmap sectors
local roster = ccb.services.followers.list()
if roster.ok then
    ccb.services.message("Persistent party followers: " .. tostring(#roster.value))
end
```

Recruitment, roster, and AI policy rules:

- **Persistent follower roster (`ccb.services.followers`)**:
    - `followers.list()`: returns `CcbResult` with the persistent follower list (unlike `npcs.visible_allies()`, which lists only loaded allies currently in view).
    - `followers.add(npc)` and `followers.remove(npc)`: add or remove an exact live NPC handle from the persistent follower roster.
- **Full recruitment, dismissal & avatar swap (`ccb.services.npcs`)**:
    - `npcs.follow(follower, leader)` and `npcs.join_player(npc, avatar)`: switch the NPC into the player's faction, transfer cash, clear stale guard/mission goals, and update the roster; `npcs.leave_player(npc, avatar)` dismisses them.
    - `npcs.follow_temporarily(npc)` and `npcs.stop_temporary_following(npc)`: escort the player temporarily **without** changing the NPC's faction.
    - `npcs.count_allies(global?)`: returns an integer ally count (`global = true` counts across the whole world).
    - **Control transfer invalidation**: `npcs.take_control(allied_npc, avatar)` and `npcs.open_control_menu(avatar?)` can transfer player control to a follower; when `handles_invalidated` is `true`, discard old character handles and re-fetch `handles.avatar()`.
- **Engagement policies & ally rules**:
    - Discover all valid rule identifiers dynamically with `npcs.ai_rule_catalog()`, and read an NPC's active configuration via `npcs.ai_rules(npc)`.
    - `npcs.set_ai_policy(npc, family, rule)`: sets `"aim"`, `"engagement"`, `"cbm_recharge"`, or `"cbm_reserve"` policies.
    - `npcs.set_ally_rule(npc, rule, enabled?)` (omitting `enabled` toggles the effective flag), `set_ally_override(npc, rule, "inherit" | "allow" | "deny")`, `copy_ai_rules(target_npc, source_npc)`, and `open_rules(npc)`.

---

## Faction Diplomacy & Scripted Trade

When your Mod scales up to inter-faction alliances and scripted commerce, `ccb.services.factions` governs macro reputation, calorie reserves, and diplomacy, while `ccb.services.trade` provides both interactive barter windows and two-phase atomic item settlements.

### Faction Reputation, Food & Diplomacy

Construct `GameId<faction>` values with `types.id("faction", ...)` to read or mutate faction reputation, shared food supplies, and bilateral diplomatic flags:

```lua
local ccb = require("ccb")
local types = ccb.services.types

local wardens = types.id("faction", "cleanwater_wardens")
local followers = types.id("faction", "your_followers")

-- Reward quest completion with higher respect/trust and 12,000 kcal added to faction stores
local rep_res = ccb.services.factions.modify_reputation(wardens, {
    likes = 5,
    respects = 8,
    trusts = 10,
})
if rep_res.ok then
    ccb.services.factions.modify_food(wardens, 12000)
    -- Sign a mutual defense pact and grant entry into Warden territory
    ccb.services.factions.set_relationship(wardens, followers, {
        kill_on_sight = false,
        watch_your_back = true,
        guard_your_stuff = true,
        lets_you_in = true,
    })
end
```

`ccb.services.factions` method overview:

- **Snapshots & rosters**: `factions.list(options?)` (`{ offset, limit, query }`), `factions.get(faction_id)`, `factions.for_character(character)` (requires an explicit live `Character` handle), `factions.members(faction_id, options?)`, and `factions.food(faction_id, options?)` (returns `kcal` and vitamin totals).
- **Reputation, resources & policy mutations**:
    - `modify_reputation(id, deltas)` (signed deltas) and `set_reputation(id, values)` (absolute values, preserving omitted fields) over `likes`, `respects`, and `trusts`.
    - `modify_resources(id, deltas)` over `size`, `power`, and `wealth`.
    - `modify_food(id, kcal_delta)` (positive adds, negative consumes, in `kcal`).
    - `rename(id, name)`, `set_known(id, boolean)`, and `set_policy(id, { consumes_food?, stealing? })`.
- **Diplomacy**: `relationship(id, target_id)`, `relationships(id, options?)`, and `set_relationship(id, target_id, options)` (`kill_on_sight`, `watch_your_back`, `share_my_stuff`, `guard_your_stuff`, `lets_you_in`).

### Barter UI & Two-Phase Trade Quotes

To open the native barter window or collect a service fee in cents, call `trade.open` or `trade.pay`. To execute a scripted, duplication-proof item transaction between two characters, follow the **`selling_offers` → `quote` → `commit`** pipeline with `TradeQuoteToken`:

```lua
local ccb = require("ccb")

-- Step 1: Query live merchant offers and lock a read-only 1-turn quote for the first offer
local offers = ccb.services.trade.selling_offers(trader_npc)
if not offers.ok or #offers.value == 0 then return end
local pick = offers.value[1]

local quoted = ccb.services.trade.quote(trader_npc, avatar, {
    {
        direction = "seller_to_buyer",
        item = pick.item,
        quantity = pick.quantity, -- Full charge stack for charge items, 1 for whole items
        source_holder = pick.source_holder,
        destination_holder = { kind = "character", character = avatar, slot = "inventory" },
    },
}, {
    settlement = { strategy = "npc_debt", currency = "cash" },
    expiry_turns = 1, -- Quote expires automatically after 1 turn
})
```

Once `trade.quote` returns a valid snapshot, verify `token:is_valid()` and publish the atomic transfer with `trade.commit`:

```lua
-- Step 2: Confirm the single-use TradeQuoteToken is still valid and commit atomically
if quoted.ok and quoted.value.token:is_valid() then
    local done = ccb.services.trade.commit(quoted.value.token, {
        strategy = "npc_debt",
        currency = "cash",
    })
    if not done.ok then
        ccb.services.message("Trade commit rejected: " .. done.error.code, "warning")
    end
end
```

`ccb.services.trade` methods and transactional guarantees:

- **Interactive barter & custom-order pricing**:
    - `trade.open(seller_npc, buyer_avatar, cost_cents, title, use_delegate?)`: opens the native trade UI with a nonnegative `cost_cents` fee (`use_delegate` defaults to `false`; only the active avatar may be `buyer`); `res.value` is `true` when accepted.
    - `trade.pay(seller_npc, buyer_avatar, cost_cents)`: settles `cost_cents` from existing NPC credit or falls back to the barter window.
    - `trade.order_price(seller_npc, buyer_char, item_id, count)`: computes the read-only price (`value.cost_cents`) for `1..1,000,000` units/charges of an item prototype under active shopkeeper and faction rules.
- **Two-phase atomic barter (`TradeQuoteToken`)**:
    - `trade.quote(seller, buyer, lines, options)` performs **zero mutations** and returns a `CcbTradeQuoteSnapshot` (inspectable later via `trade.get(token)`). Each line specifies `direction` (`"seller_to_buyer"` or `"buyer_to_seller"`), exact `item` handle, `quantity`, `source_holder` (`"inventory"`, `"worn"`, `"wielded"`, or nested `"contained"` with `container` and zero-based `pocket_index`), and `destination_holder` (`slot = "inventory"`).
    - **Settlement strategies**: `quote` preflight accepts `"cash"`, `"npc_debt"`, or `"npc_allowance"` (granting an `allowance` budget where `price < owed + allowance`); `trade.commit` publishes `"npc_debt"` or `"npc_allowance"` (`currency = "cash"`).
    - **Fail-closed epoch invalidation**: any item movement anywhere in the world, any debt/opinion/faction/pricing mutation, reaching `expires_turn`, or saving/reloading immediately flips `token:is_valid()` to `false`. `trade.commit` consumes the token once on success or fails closed with typed codes (`stale_holder`, `pricing_changed`, `consumed_quote`, `destination_capacity`), preventing partial transfers.

---

## Basecamps, Blueprints & Camp Workers

Faction basecamps turn an overmap tile into an operational headquarters with shared calorie stores, virtual building-material ledgers, adjacent expansion tiles, and persistent background NPC worker tasks.

### Registering Camp Upgrade Blueprints

Every camp building upgrade is a `ccb.content.Recipe` with `:camp_blueprint(options)` attached. Completing the upgrade applies a registered `update_mapgen` patch to the target tile and unlocks `CampBlueprintToken` capabilities:

```lua
local ccb = require("ccb")

-- Attach a camp upgrade blueprint that requires a well and unlocks a purified water network
ccb.content.Recipe {
    id = "faction_base_cleanwater_tower_1",
    result = "faction_base_cleanwater_tower_1",
    category = "CC_BUILDING",
    subcategory = "CSC_BUILDING_BASES",
    skill = "mechanics",
    difficulty = 4,
    duration_moves = 180000, -- Base build time in move points (100 moves = 1 second = 1 turn)
    autolearn = true,
}:component("pipe", 8):component("sample_filter_core", 2):camp_blueprint {
    update = "sample_relay_activate_update", -- Registered add_update_mapgen ID
    name = ccb.content.text("Pressurized Filtration Tower"),
    requires = { { id = "well_water_supply", amount = 1 } },
    provides = { { id = "purified_water_network", amount = 1 } },
    excludes = { { id = "contaminated_cistern", amount = 1 } },
    resources = { "water_clean" },
    check_needs = true, -- Default true: merge & validate mapgen material requirements
}
```

`:camp_blueprint` (`CampBlueprintOptions`) fields:

- `update` (`string`, required): registered `update_mapgen` ID applied upon construction (see [NPC Dialogue and Scripted Mapgen](dialogue-and-mapgen.md)).
- `provides`, `requires`, `excludes` (`CampBlueprintToken[]`, optional): arrays of `{ id = "capability_id", amount? = 1 }`. The recipe's own ID is automatically added to `provides` and `excludes` so upgrades do not repeat accidentally.
- `resources` (`string[]`, optional): item IDs made available by the completed upgrade.
- `needs` (`CampBlueprintNeeds`, optional) and `check_needs` (`boolean`, default `true`): add explicit `duration_moves`, `skills`, `components`, `tools`, or `qualities`, or let the engine derive requirements from the mapgen patch.

### Founding Camps, Reserves & Workers

Every `ccb.services.camps` call verifies **manager authorization**: `manager` must be a live avatar or NPC belonging to the camp's owner faction:

```lua
local ccb = require("ccb")
local types = ccb.services.types

local faction_id = types.id("faction", "your_followers")
-- Found a camp at an explicit abs_omt coordinate; camp names must be 1..25 printable bytes
local created = ccb.services.camps.create(
    faction_id,
    avatar,
    omt_pos,
    "Cleanwater Hub",
    { type = "faction_base_bare_bones_NPC_camp_0" }
)
if not created.ok then return end
local camp = created.value.handle

-- Deposit 8,000 kcal into the camp's faction larder and assign an NPC companion as worker
if camp:is_valid() then
    ccb.services.camps.food.add(camp, avatar, 8000)
    ccb.services.camps.assign_worker(camp, avatar, worker_npc)
end
```

Camp lifecycle, reserves, and worker assignment APIs:

- **Founding, discovery & administration (`ccb.services.camps`)**:
    - `camps.create(owner_faction, manager, abs_omt_pos, name, { type = "..." })`: `type` must be a valid camp identifier beginning with `"faction_base_"`; `name` must be **`1..25` printable ASCII/UTF-8 bytes** with no control characters. Creation builds a detached candidate first and rolls back cleanly on `camp_conflict` or `invalid_terrain`.
    - `camps.list(center_abs_omt, { radius_omt? = 0, limit? = 64 })` (`radius_omt` `0..360`, `limit` `0..256`), `camps.get(camp, manager)`, and `camps.has_player_owned_camp()`.
    - `camps.rename`, `camps.set_owner`, `camps.set_board_position(camp, manager, abs_ms_pos)`, and `camps.remove(camp, manager)`.
    - **Workers**: `camps.assign_worker(camp, manager, worker_npc)` and `camps.recall_worker(camp, manager, worker_npc)`.
- **Calorie reserves, virtual resources & storage tiles (`food` / `resources` / `inventory`)**:
    - `camps.food.add(camp, manager, kcal)` and `camps.food.consume(camp, manager, kcal)`: mutate the owner faction's food reserve (up to `10^9 kcal`), returning `CcbCampFoodMutation`.
    - `camps.resources.snapshot(camp, manager, { offset?, limit? })`, single-resource `resources.add` / `resources.consume(camp, manager, fake_item_id, amount)`, and atomic batch `resources.adjust(camp, manager, changes)` (up to `64` `{ id, delta }` entries preflighted together).
    - `camps.inventory.storage_tiles(camp, manager, options?)`: returns `CcbItemHolder` map-tile descriptors ready for `ccb.services.items.page`.

### Camp Expansions & Escrowed Tasks

Expand a basecamp onto neighboring overmap tiles via `camps.expansions` (`CampExpansionToken`), and dispatch persistent timed worker jobs via `camps.tasks` (`CampTaskToken`):

```lua
local ccb = require("ccb")
local types = ccb.services.types
local wood_id = types.id("item", "2x4")

-- Create an 1,800-turn resource job spending 300 kcal to produce twelve 2x4 planks
local task_res = ccb.services.camps.tasks.create(camp, avatar, worker_npc, "resource_work", {
    food_input_kcal = 300,
    resource_outputs = { { id = wood_id, amount = 12 } },
    duration_turns = 1800,
})
if task_res.ok and task_res.value.token and task_res.value.token:is_valid() then
    local tok = task_res.value.token
    -- Start the job, reserving the worker and 300 kcal liability across saves
    ccb.services.camps.tasks.start(camp, avatar, worker_npc, tok, 1800)
end
```

Expansions and escrowed task lifecycle rules:

- **Expansion tiles (`ccb.services.camps.expansions`)**:
    - `expansions.create(camp, manager, abs_omt_pos, type, name)` registers an adjacent `abs_omt` sector and issues a `CampExpansionToken`; inspect or retire sectors with `expansions.list`, `expansions.get`, and `expansions.remove`.
- **Persistent worker tasks & zero-loss item escrow (`ccb.services.camps.tasks`)**:
    - **Four task kinds**: `"worker_reservation"` (reserves a worker with no descriptor), `"resource_work"` (virtual resources and `kcal`), `"recipe_work"` (crafts a recipe from character item holders), and `"upgrade_work"` (applies a camp blueprint recipe to `{ kind = "camp_core", ... }` or `{ kind = "expansion", expansion = exp_token, ... }`).
    - **Lifecycle transitions**: `tasks.create` (`pending`) → `tasks.start` (`running`, moving real components and borrowed tools into task-owned `recipe_escrow`) → `tasks.complete` when due (or `tasks.cancel` / `tasks.recall` mid-run).
    - **Escrow safety**: `recipe_work` and `upgrade_work` tasks never silently drop tools or refunded components if an inventory is full. Instead they enter `"completed_unclaimed"` or `"refund_pending"` until you call `tasks.claim(camp, manager, worker, token, destination_holder)` (or `tasks.retry` / `tasks.resolve`) to deliver every escrowed item atomically, after which the `CampTaskToken` retires.

---

## Related Tutorials & API Dictionaries

- **Companion tutorials**:
    - Build branching dialogue trees, persuasion trials, and `add_update_mapgen` patches for your NPCs and camps in [NPC Dialogue and Scripted Mapgen](dialogue-and-mapgen.md).
    - Learn crafting recipes, tool qualities, and construction requirements behind camp blueprints in [Recipes, Uncrafting & Construction](recipes-and-construction.md).
    - Search overmap coordinates for camp placement and manage companion loot zones in [Overmap, Zones & Weather](overmap-zones-and-weather.md) and [Scripting & Game Services](scripting-and-services.md).
- **API dictionary volumes**:
    - [NPCs, Factions & Missions Services](../api/lua/v1/reference/services-npcs.md) (complete `npcs`, `followers`, `factions`, `camps`, and `missions` reference cards)
    - [Items, Inventory & Trade Services](../api/lua/v1/reference/services-items.md#ccbtradeapi) (`trade` quote/commit schemas, holder locators, and error codes)
    - [Combat, Monsters & Spawns Services](../api/lua/v1/reference/services-combat.md#ccbspawnsapi) (`spawns.npc` placement options)
    - [Content Builders Dictionary](../api/lua/v1/reference/content.md) (`Faction`, `NpcClass`, `Npc`, `define_npc_class`, and `define_npc` option tables)
