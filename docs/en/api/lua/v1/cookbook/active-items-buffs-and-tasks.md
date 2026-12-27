---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.active-items-buffs-and-tasks
title: 'Cookbook: Active Items, Effects, Mutations, CBMs, Spells & Tasks'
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
- data/mods/Lua_First_Example/content/magic_and_spells.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
- data/mods/Lua_First_Example/runtime/tasks_and_state.lua
- data/mods/dda/bionics.lua
- data/mods/dda/mutations.lua
source_symbols:
- on_use
- lua_impact
- EffectType
- define_spell
source_queries:
- ccb.tasks
- CcbPlatformContent.Bionic
- define_mutation
source_fingerprint: a4efcd2914065cfbb2e48a277b683b7e15a69b2613106b6eebb07bd50214772c
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 18e1621cbb71c536a9a8bec80899e25b529f1594bb712d82d725e42b137875b1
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/active-items-buffs-and-tasks/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/active-items-buffs-and-tasks/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/magic_and_spells.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/magic_and_spells.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
- path: data/mods/Lua_First_Example/runtime/tasks_and_state.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/tasks_and_state.lua
- path: data/mods/dda/bionics.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/bionics.lua
- path: data/mods/dda/mutations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/mutations.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.active-items-buffs-and-tasks%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.active-items-buffs-and-tasks%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Active Items, Effects, Mutations, CBMs, Spells & Tasks (Cookbook)

Whenever you want an item click, mutation toggle, bionic (CBM), spell impact, or delayed follow-up ("run this again in 10 turns") to work cleanly across saves, CCB gives you direct Lua building blocks—and scheduled tasks survive save/reload automatically.

Below are **5 standalone mini-recipes** you can copy and adapt one at a time.

---

## 1. Make an Active Item with Cooldown (`on_use`)

Attach `:on_use(...)` to a named handler and store the cooldown deadline in `ccb.state.character` so reloading a save never resets it.

```lua
local ccb = require("ccb")
local injector = ccb.content.Item { id = "my_stim_injector", name = "Stim Injector", symbol = "!" }
injector:mass_grams(80)
injector:volume_ml(50)
injector:on_use("my_use_stim", "Inject stimulant")
ccb.content.add(injector)

ccb.runtime.handler("my_use_stim", function(ctx)
    local actor = ctx.character
    if not actor or not actor:is_valid() then return 0 end
    local now = ccb.services.time.now().turn
    if ccb.state.character.get("my_stim_ready", 0) > now then
        ctx:message("Injector is cooling down."); return 0
    end
    ccb.state.character.set("my_stim_ready", now + 60)
    ctx:message("Stimulant injected.")
    return 0
end, 1)
```

### What Each Line Does

- **`injector:on_use(handler_id, label?)`**: Links item activation to a named handler. `label` defaults to `handler_id`.
- **`ccb.runtime.handler(id, fn, payload_version?)`**: Registers a callback that engines and saves can reference by name. Passing an explicit integer `payload_version` (like `1`) helps if you ever evolve saved payloads later.
- **`ctx.character`**: The actual character using the item (player or NPC). Always check `actor:is_valid()` first.
- **`ccb.services.time.now().turn`**: Current game turn (`integer`), ideal for cooldown math.
- **Return value `0`**: Charges to consume (`0` for reusable or cooldown-based items).

---

## 2. Define a Status Effect (Buff) & Apply It

An `EffectType` shows up in the character's status panel with a name, timer, and intensity stacks, and other scripts can query it cleanly.

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.EffectType {
    id = "my_stim_surge",
    name = "Stimulant Surge",
    description = "Stamina is recovering in pulses.",
    rating = "good",
    maximum_intensity = 3,
})

local function apply_surge(actor)
    local eff_id = ccb.services.types.id("effect", "my_stim_surge")
    local dur = ccb.services.time.duration(31, "turn")
    return ccb.services.effects.add(actor, eff_id, dur, { intensity = 1 })
end
```

### What Each Line Does

- **`content.EffectType { ... }`**:
  - `id` (`string`, required): Globally unique effect ID.
  - `rating` (optional): `'neutral'`, `'good'`, `'bad'`, or `'mixed'`. **Defaults to `'neutral'`**.
  - `maximum_intensity` (integer, optional): Max stack level. **Defaults to `1`**.
  - `duration_add_percent` (integer, optional): Duration stacking percentage. **Defaults to `100`**.
  - `show_intensity` (boolean, optional): Display stack level in UI. **Defaults to `true`**.
- **`services.effects.add(creature, effect, duration, options?)`**: Convert string IDs with `services.types.id("effect", id)` and build durations with `services.time.duration(n, "turn")`. Returns a `CcbResult` (`ok`, `value`, `error`). Intensity defaults to `1`.

---

## 3. Schedule Delayed & Repeating Pulses (`ccb.tasks.after`)

To make "restore stamina 3 times, 10 turns apart" survive save/load, use `ccb.tasks.after` instead of keeping counters in module tables.

```lua
local ccb = require("ccb")
ccb.runtime.handler("my_stim_pulse", function(task)
    local actor = task.actor
    if not actor or not actor:is_valid() then return end
    local res = ccb.services.needs.modify(actor, { stamina = 1000 })
    if not res.ok then return end
    local left = (task.payload and task.payload.remaining or 1) - 1
    if left > 0 then
        ccb.tasks.after(10, "my_stim_pulse", { remaining = left }, 1, "character", actor)
    else
        ccb.services.effects.remove(actor, ccb.services.types.id("effect", "my_stim_surge"))
    end
end, 1)
-- Start at the end of Section 1's on_use:
-- ccb.tasks.after(10, "my_stim_pulse", { remaining = 3 }, 1, "character", actor)
```

### What Each Line Does

- **`ccb.tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`**: Returns an integer `task_id`.
  - `turns` (required): Turns until the callback fires.
  - `payload` (optional): Plain numbers, booleans, strings, `TripointCoord`, or small dense arrays only—**never** `GameHandle` or functions.
  - `scope` (optional): `'character'` or `'world'`.
  - `actor` (optional): Persisted as a stable ID; after reloading, CCB resolves a fresh `task.actor` handle before calling your handler.
- **`services.needs.modify(actor, { stamina = 1000 })`**: Adds `1000` stamina. Use `services.needs.set(actor, { stamina = 10000 })` to assign an exact value.
- **Repeating & cancelling**: Use `ccb.tasks.every(interval_turns, handler_id, payload, version, scope, actor)` for recurring jobs, and save the returned `task_id` to stop it with `ccb.tasks.cancel(task_id)`.

---

## 4. Create a Toggleable Mutation with a Callback

Set `active = true` and `on_activate` on `content.Mutation` to run Lua code whenever a player activates the trait.

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.MutationCategory {
    id = "MY_CYBER_CAT", name = "Cybernetic Resonance",
    mutagen_message = "Your nerves hum with conductive clarity.",
    memorial_message = "Adapted to cybernetic resonance.", skip_consistency_test = true,
})
ccb.runtime.handler("my_optic_on", function(p)
    if p.character and p.character:is_valid() then
        ccb.services.characters.add_msg_if_player(p.character, "Filter enabled: %s", p.mutation.value)
    end
end, 1)
ccb.content.add(ccb.content.Mutation {
    id = "MY_OPTIC_FILTER", name = "Optic Filter", description = "Active optical polarization trait.",
    active = true, activation_stays_on = true,
    on_activate = "my_optic_on", categories = { "MY_CYBER_CAT" },
})
```

### What Each Line Does

- **`on_activate` / `on_deactivate`**: Named handler IDs. **Both require `active = true`**. The callback receives `payload.character` and `payload.mutation` (`GameId`).
- **`activation_stays_on` (boolean, optional)**: Keeps the mutation toggled on after activation. **Defaults to `false`**.
- **Runtime management**: Use `ccb.services.mutations` to inspect, grant, or remove mutations.

---

## 5. Bionic Implants (CBMs) & Spells

### 5.1 Define a CBM & Read Current Bionic Power

Define slot use and energy cost (in **millijoules**) with `ccb.content.Bionic`, and query charge levels with `ccb.services.bionics.summary(actor)`:

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.Bionic {
    id = "my_bio_capacitor", name = "Micro Capacitor",
    description = "Stores emergency bionic power in the torso.",
    activation_energy_millijoules = 50000,
    flags = { "BIONIC_TOGGLED", "BIONIC_NPC_USABLE" },
    occupied_bodyparts = { { bodypart = "torso", slots = 4 } },
})

ccb.runtime.handler("my_check_bionic", function(payload)
    local actor = payload.character
    if not actor or not actor:is_valid() then return end
    local sum = ccb.services.bionics.summary(actor)
    if sum.ok and sum.value then
        ccb.services.messages.add("Bionic power (mJ): " .. tostring(sum.value.power.value), "info")
    end
end, 1)
```

- **`services.bionics.summary(actor)`**: Returns a `CcbResult`; on success read `sum.value.power.value` (millijoules).
- **`services.messages.add(text, type?)`**: Posts a colored message log line (`"info"`, `"good"`, `"bad"`, etc.).

### 5.2 Define a Magic System & a Spell with a Lua Impact Handler

Pick the energy source with `MagicType`, then attach `:lua_impact(...)` to a `Spell`:

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.MagicType {
    id = "my_magic_pulse", energy = "mana", energy_color = "c_light_blue",
    failure_cost_fraction = 0.5, failure_experience_fraction = 0.25,
})
ccb.runtime.handler("my_spell_pacify_hit", function(impact)
    local target = impact.target_creature
    if target and target:is_valid() and target.subtype == "monster" then
        ccb.services.monsters.set_friendly(target, true)
    end
end, 1)
local spell = ccb.content.Spell {
    id = "my_spell_pacify", name = "Pacify Pulse", description = "Calms a hostile creature on impact.",
    valid_targets = { "hostile" }, magic_type = "my_magic_pulse",
    min_range = 6, max_range = 6, base_casting_time = 100, shape = "blast",
}
spell:lua_impact("my_spell_pacify_hit")
ccb.content.add(spell)
```

### Defaults & Tips

- **`MagicType`**: `energy` (`'hp'`, `'mana'`, `'stamina'`, `'bionic'`, `'vitamin'`, or `'none'`) **defaults to `'none'`**. `energy_color` **defaults to `'cyan'`**. When `energy = 'vitamin'`, you must also supply `vitamin`.
- **`Spell`**: `skill` **defaults to `'spellcraft'`**; passing `message = ""` suppresses the casting message.
- **Impact callback**: Check `impact.target_creature:is_valid()` and `target.subtype == "monster"` before calling `services.monsters.set_friendly`. To cast a spell from Lua, use `services.characters.cast_spell`.

> **Next steps:** Check all state, task, and prompt methods in the [State, Tasks & Presentation API Dictionary](../reference/state-tasks-presentation.md), or move on to [Monsters, Special Attacks, Loot Groups & Mapgen](monsters-and-mapgen.md).
