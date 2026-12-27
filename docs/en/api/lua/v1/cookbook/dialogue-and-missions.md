---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.dialogue-and-missions
title: 'Cookbook: NPC Dialogue Trees, Factions, Camps & Missions'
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
- data/mods/dda/dialogue_effects.lua
- data/mods/dda/factions.lua
- data/mods/dda/faction_missions.lua
source_symbols:
- extend_topic
- register_topic
- define_mission
- Faction
source_queries:
- PlatformDialogueContext
- CcbMissionsApi
source_fingerprint: c610e072fc1ee01eeea93a2a672020671ce075737652a651eac113a195423ef6
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b433f209e5c4fe7545bb5e2c039929490bfab6821f1a0c2db186b24f933ef974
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/dialogue-and-missions/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/dialogue-and-missions/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/dialogue-and-missions/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/dialogue-and-missions/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/dda/dialogue_effects.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/dialogue_effects.lua
- path: data/mods/dda/factions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/factions.lua
- path: data/mods/dda/faction_missions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/faction_missions.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.dialogue-and-missions%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.dialogue-and-missions%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# NPC Dialogue Trees, Factions, Camps & Missions (Cookbook)

In CCB, Lua lets you write branching NPC dialogue with dynamic lines, speech checks, item rewards, faction reputation, and per-player missions—without wrestling static JSON trees.

> **Remember the two easiest names to mix up!**
> - **`speaker` = the player** (the character initiating the conversation)
> - **`interlocutor` = the NPC** (the character you are talking to)
>
> For example, give clean water to the player with `grant_item_to_speaker`, and check a buff on the NPC with `has_interlocutor_effect`.

---

## 1. Write a New Dialogue Topic with Checks & Rewards (`register_topic`)

Use `ccb.dialogue.register_topic` to add a brand-new conversation node. Build live text inside `dynamic_line`, and run speech checks or rewards inside `on_action`:

```lua
local ccb = require("ccb")
local services = ccb.services

local function try_persuade(ctx)
    if ctx:roll_trial("PERSUADE", 40, "speech") then
        ctx:grant_item_to_speaker(services.types.id("item", "water_clean"))
    else
        ctx:end_interlocutor_conversation()
    end
end
```

Then attach it to a response inside `MY_TALK_RELAY_HUB`:

```lua
ccb.dialogue.register_topic {
    id = "MY_TALK_RELAY_HUB",
    dynamic_line = function(ctx)
        return services.translate("Filters stable. Assignments: ") .. tostring(ctx:assigned_mission_count())
    end,
    responses = {
        {
            text = "[Persuade] Share water.", text_translation = {}, topic = "TALK_NONE",
            on_action = try_persuade, success_opinion = { trust = 2, value = 1 },
        },
        { text = "Goodbye.", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

### What Each Line Does

- **`dynamic_line`**: Accepts either a static string or a function returning a string. **Inside a function**, pass each fixed phrase separately to `services.translate(...)` and join dynamic values with `..` so translation keys stay intact.
- **`text_translation = {}` / `dynamic_line_translation = {}`**: Static lines need this empty marker table to be extracted for translation; without it they stay literal.
- **`ctx:roll_trial(kind, difficulty, skill)`**: Runs a speech check (like `"PERSUADE"`), returning `true` on success.
- **`topic`**: `"TALK_NONE"` keeps you on the same topic; `"TALK_DONE"` closes the conversation.
- **Trading**: Add another response whose `on_action` calls `ctx:start_trade()`.

---

## 2. Safely Add an Option to a Vanilla Topic (`extend_topic`)

Don't replace an entire vanilla topic just to add one button. Use `ccb.dialogue.extend_topic`:

```lua
local ccb = require("ccb")

ccb.dialogue.extend_topic {
    id = "TALK_STRANGER_NEUTRAL",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "How are the cleanwater relays holding up?",
            text_translation = {},
            topic = "MY_TALK_RELAY_HUB",
            condition = function(ctx)
                return ctx:has_speaker() and ctx:has_interlocutor()
            end,
        },
    },
}
```

### What Each Line Does

- **`insert_before_standard_exits = true`**: Places your choice above standard exit lines like "Goodbye" so players actually spot it.
- **`condition(ctx)`**: Shows the button only when returning `true`. Guarding with `has_speaker()` and `has_interlocutor()` confirms both handles exist.

---

## 3. Define a Faction & Update Reputation or Camp Food

Declare a faction with `ccb.content.Faction`, then update reputation via `services.factions` and camp supplies via `services.camps` (always passing an explicit `speaker` manager handle):

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.content.add(ccb.content.Faction {
    id = "my_cleanwater_guild", name = "Cleanwater Guild",
    description = "Engineers keeping municipal purification relays running.",
    likes = 10, respects = 10, trusts = 5, known = true, consumes_food = true,
})

ccb.runtime.handler("my_reward_faction", function(speaker, omt_pos)
    local fac_id = services.types.id("faction", "my_cleanwater_guild")
    services.factions.modify_reputation(fac_id, { trusts = 5, respects = 3 })
    local camps = services.camps.list(omt_pos, { limit = 10 })
    if camps.ok and camps.value and #camps.value.items > 0 then
        services.camps.food.add(camps.value.items[1].handle, speaker, 2500)
    end
end, 1)
```

### Key Details

- **`Faction` defaults**: `name` defaults to `id`; `description` **rejects `plural_text`**.
- **Explicit manager handle**: In co-op there is no hidden "only player", so `services.camps.food.add(camp, manager, kcal)` checks that `manager` is authorized for that camp.

---

## 4. Define & Assign a Per-Player Mission (`Mission`)

Define the mission and reward handler with `content.Mission`, then assign it in four steps: **`reserve` -> `assign` -> `set_target` -> `select`**:

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_mission_done", function(payload)
    if payload.character and payload.character:is_valid() then
        services.inventory.give(payload.character, services.types.id("item", "water_clean"), 2)
    end
end, 1)

local m = ccb.content.Mission {
    id = "my_deliver_cell", name = "Deliver Purification Cell",
    description = "Bring a capacitor cell to the relay station.",
    goal = "MGOAL_FIND_ITEM", difficulty = 2, value = 1500,
    origins = { "ORIGIN_SECONDARY" }, item = "battery", item_count = 1,
}
m:finish_with("my_mission_done")
ccb.content.add(m)
```

Now hand that mission to the dialogue's `speaker` (`:start_with` and `:fail_with` work the same way):

```lua
local function assign_relay_mission(speaker, omt_target)
    local m_id = ccb.services.types.id("mission", "my_deliver_cell")
    local res = ccb.services.missions.reserve(m_id)
    if not res.ok or not res.value then return false end
    local token = res.value.token
    if ccb.services.missions.assign(speaker, token).ok then
        ccb.services.missions.set_target(speaker, token, omt_target)
        ccb.services.missions.select(speaker, token)
        return true
    end
    return false
end
```

### Key Details

- **`item_count` (optional)**: Required count for find-item goals. **Defaults to `1`**.
- **Lifecycle hooks**: `:start_with`, `:finish_with`, and `:fail_with` receive `payload.character` and `payload.mission_type`.
- **Co-op safe**: Every player keeps an independent mission list; always pass the owning `speaker` explicitly.

---

## 5. Define a Camp Dispatch Mission (`FactionMission`)

`FactionMission` defines bulletin-board jobs sent out from faction camps (name, difficulty, risk, duration text, and slots). All text fields **reject `plural_text`**:

```lua
local ccb = require("ccb")

local camp_task = ccb.content.FactionMission {
    id = "my_camp_filter_run",
    name = "Service Filter Pipelines",
    desc = "Send a companion to clear the outer station and retrieve spare media.",
    skill = "mechanics",
    difficulty = "DIFF_EASY",
    risk = "RISK_LOW",
    time = "About 4 hours",
    positions = 2,
    effects = { "Restores a small amount of camp clean water output" },
}
ccb.content.add(camp_task)
```

### Key Details

- **`id`, `name`, `desc` (required)**: `description` is accepted as an alias for `desc`; `positions` must be in `0..65535`.
- **Chaining**: You can also append entries step by step using `:items_label(...)`, `:add_items_possibility(...)`, `:add_effect(...)`, and `:footer(...)`.

> **Next steps:** Full dialogue context methods are in the [Dialogue API Dictionary](../reference/dialogue.md); static `.data.lua` rules are in the [Declarative Dialogue & Widget Reference](../reference/declarative-dialogue.md). Continue to [Hooks, Persistent State & Co-op Ownership](hooks-state-and-coop.md).
