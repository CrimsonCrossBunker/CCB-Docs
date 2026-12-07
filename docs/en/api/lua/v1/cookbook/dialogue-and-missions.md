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
- data/mods/dda/dialogue_handlers.lua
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
source_fingerprint: 29c194ccb19866673a21d763e97eacec31d97777ec5b08cbadc16b286c5eea4f
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d15c83b3ec72c8df11a8da3aa8402e13a984c402d90aa7327e501f67deb71993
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/dda/dialogue_handlers.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/dialogue_handlers.lua
- path: data/mods/dda/factions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/factions.lua
- path: data/mods/dda/faction_missions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/faction_missions.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.dialogue-and-missions%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.dialogue-and-missions%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook: Typed NPC Dialogue Trees, Factions, Basecamps & Missions

CCB replaces legacy JSON `talk_topic` trees and EOC scripts with typed Lua dialogue registration (`ccb.dialogue`), domain services for factions/basecamps/missions, and the `ccb.content.Mission` builder.

---

## 1. Registering & Extending NPC Dialogue Trees (`ccb.dialogue`)

Use `ccb.dialogue.register_topic` for new topics and `ccb.dialogue.extend_topic` to inject options into built-in topics such as `TALK_STRANGER_NEUTRAL`. Predicates, persuasion trials (`roll_trial`), trade windows (`start_trade`), and opinion deltas (`success_opinion`) are all typed against `PlatformDialogueContext`:

```lua
local ccb = require("ccb")
local services = ccb.services

-- 1) Extend an existing native topic before standard exit responses
ccb.dialogue.extend_topic {
    id = "TALK_STRANGER_NEUTRAL",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "How are the cleanwater relays holding up?",
            text_translation = {},
            topic = "CB_TALK_RELAY_HUB",
            condition = function(context)
                return context:has_speaker() and context:has_interlocutor()
            end,
        },
    },
}

-- 2) Register a dedicated topic with dynamic text, skill check, and trade
ccb.dialogue.register_topic {
    id = "CB_TALK_RELAY_HUB",
    dynamic_line = function(context)
        local count = context:assigned_mission_count()
        return services.translate("The filters are stable. Active assignments: ") .. tostring(count)
    end,
    responses = {
        {
            text = "[Persuade] Share reserve supplies with our team.",
            text_translation = {},
            topic = "TALK_NONE",
            on_action = function(context)
                if context:roll_trial("PERSUADE", 40, "speech") then
                    context:grant_item_to_speaker(services.types.id("item", "water_clean"))
                    context:set_speaker_variable_string("cb_relay_aid_granted", "yes")
                else
                    context:end_interlocutor_conversation()
                end
            end,
            success_opinion = { trust = 2, value = 1 },
        },
        {
            text = "Let's trade gear.",
            text_translation = {},
            topic = "CB_TALK_RELAY_HUB",
            on_action = function(context)
                context:start_trade()
            end,
        },
        {
            text = "Stay sharp. Goodbye.",
            text_translation = {},
            topic = "TALK_DONE",
        },
    },
}
```

> **Localization Note**: Include `dynamic_line_translation = {}` or `text_translation = {}` to opt static strings into GNU gettext extraction. Inside a `dynamic_line` callback function, translate each source fragment individually with `ccb.services.translate(...)` before concatenating.

---

## 2. Factions & Basecamps (`factions` & `camps`)

Declare new factions with `ccb.content.Faction` and manage reputation, relations, basecamp food, and worker assignments via `ccb.services.factions` and `ccb.services.camps` (all camp mutations require an explicit authorized `manager` Character handle):

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

content.add(content.Faction {
    id = "cb_cleanwater_guild",
    name = content.text("Cleanwater Guild"),
    description = content.text("Engineers maintaining municipal purification relays."),
    likes = 10,
    respects = 10,
    trusts = 5,
    known = true,
    consumes_food = true,
})

ccb.runtime.handler("cb_reward_faction_and_camp", function(speaker, omt_pos)
    local fac_id = services.types.id("faction", "cb_cleanwater_guild")
    services.factions.modify_reputation(fac_id, { trusts = 5, respects = 3 })

    local camp_page = services.camps.list(omt_pos, { limit = 10 })
    if camp_page.ok and camp_page.value and #camp_page.value.items > 0 then
        local camp_handle = camp_page.value.items[1].handle
        services.camps.food.add(camp_handle, speaker, 2500)
    end
end, 1)
```

---

## 3. Missions (`Mission` & `ccb.services.missions`)

Define mission templates with `ccb.content.Mission` and bind `:start_with`, `:finish_with`, and `:fail_with` phase handlers. At runtime, use `reserve -> assign -> set_target -> select` with an explicit Character owner (preserving per-player mission ownership in co-op):

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

ccb.runtime.handler("cb_mission_started", function(payload)
    if payload.character and payload.character:is_valid() then
        services.characters.add_msg_if_player(
            payload.character,
            "Mission started: %s",
            payload.mission_type.value
        )
    end
end, 1)

ccb.runtime.handler("cb_mission_finished", function(payload)
    if payload.character and payload.character:is_valid() then
        services.inventory.give(
            payload.character,
            services.types.id("item", "water_clean"),
            2
        )
    end
end, 1)

local mission_def = content.Mission {
    id = "cb_mission_deliver_cell",
    name = content.text("Deliver Purification Cell"),
    description = content.text("Bring a fresh purification capacitor cell to the relay."),
    goal = "MGOAL_FIND_ITEM",
    difficulty = 2,
    value = 1500,
    origins = { "ORIGIN_SECONDARY" },
    item = "lua_first_cleanwater_cell",
    item_count = 1,
}
mission_def:reward(2, "water_clean")
mission_def:start_with("cb_mission_started")
mission_def:finish_with("cb_mission_finished")
content.add(mission_def)

-- Assign to an explicit speaker from a dialogue action:
local function assign_relay_mission(speaker, omt_target)
    local res = services.missions.reserve(services.types.id("mission", "cb_mission_deliver_cell"))
    if not res.ok or not res.value then
        return false
    end
    local token = res.value.token
    local assigned = services.missions.assign(speaker, token)
    if assigned.ok then
        services.missions.set_target(speaker, token, omt_target)
        services.missions.select(speaker, token)
        return true
    end
    return false
end
```
