---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.dialogue-and-mapgen
title: Declarative NPC Dialogue & Scripted Mapgen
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
- data/mods/Sky_Island/raid_information.lua
source_symbols:
- CcbPlatformDialogueApi.register_topic
- CcbPlatformDialogueApi.extend_topic
- CcbPlatformDialogueApi.limits
- PlatformDialogueContext
- ScriptMapgenContext
- MapgenPatch
- CcbMapgenApi.apply
- CcbMapgenApi.run_update
- CcbMapgenApi.on_postprocess
source_queries: []
source_fingerprint: e2c29ed5170d2bbf7f5c541fe9924d2a83045e20eb1ad1a6da6fb2eb66ce9867
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 324a5cfb64bc0d30ed1a08cd39b30febc8c48f037749ededdec26f5810a456aa
prerequisites:
- mods.native-hooks-and-events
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
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/dialogue-and-mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/dialogue-and-mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/dialogue-and-mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/dialogue-and-mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Sky_Island/raid_information.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Sky_Island/raid_information.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.dialogue-and-mapgen%29%3A+&body=Document+ID%3A+mods.dialogue-and-mapgen%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Declarative NPC Dialogue & Scripted Mapgen

This chapter covers two cornerstone systems for narrative and worldbuilding Mods: **declarative NPC dialogue (`ccb.dialogue`)** and **scripted/declarative mapgen (`MapgenPatch` / `ScriptMapgenContext`)**.

Paired dictionary: [Dialogue Dictionary](../api/lua/v1/reference/dialogue.md) · [Declarative Dialogue Guide](../api/lua/v1/reference/declarative-dialogue.md) · [Services Dictionary: Map & Mapgen](../api/lua/v1/reference/services.md).

## Part 1: Declarative NPC Dialogue (`ccb.dialogue`)

`ccb.dialogue` registers dialogue topics straight into the native NPC dialogue window, supporting deferred translation, conditions, opinion deltas, skill trials, and action callbacks.

### 1. Register a Topic: `ccb.dialogue.register_topic`

```lua
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "SAMPLE_SCOUT_GREETING",
    -- Static lines need dynamic_line_translation = {} (with optional context) to translate
    dynamic_line = function(ctx)
        if ctx:by_radio() then
            return ccb.services.translate("Static crackles: State your business.")
        end
        local name = ctx:get_string("last_topic_tag") or "traveler"
        return ccb.services.translate("Stay sharp, ") .. name .. "."
    end,
    on_enter = function(ctx)
        ctx:set_conditional("sample_greeted", true)
    end,
    responses = {
        {
            text = "Can you spare a purification filter?",
            text_translation = {},
            condition = function(ctx)
                return not ctx:evaluate_conditional("sample_gave_filter")
            end,
            on_action = function(ctx, trial_success)
                if trial_success then
                    ctx:set_conditional("sample_gave_filter", true)
                    ctx:grant_item_to_speaker("sample_filter_core")
                end
            end,
            success_opinion = { trust = 1 },
            topic = "SAMPLE_SCOUT_GREETING",
        },
        {
            text = "Let's trade.",
            text_translation = {},
            on_action = function(ctx)
                ctx:start_trade()
            end,
            topic = "TALK_DONE",
        },
        {
            text = "I have to go.",
            text_translation = {},
            topic = "TALK_DONE",
        },
    },
}
```

### 2. Extend an Existing Topic: `ccb.dialogue.extend_topic`

Append responses to a native or third-party topic without replacing it:

```lua
local ccb = require("ccb")

ccb.dialogue.extend_topic {
    id = "TALK_FRIEND",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "Tell me about the clean-water relay.",
            text_translation = {},
            topic = "SAMPLE_SCOUT_GREETING",
        },
    },
}
```

### 3. `PlatformDialogueContext` & Limits

Common context methods:

- Participants & context: `ctx:speaker()`, `ctx:interlocutor()`, `ctx:has_speaker()`, `ctx:has_interlocutor()`, `ctx:by_radio()`, `ctx:reason()`.
- Variables & flags: `ctx:get/set/remove`, `ctx:get_string/get_number`, `ctx:set_conditional/evaluate_conditional`, `ctx:speaker_variable_string/interlocutor_variable_string`.
- Trials & native actions: `ctx:trial_chance(kind, difficulty, skill)`, `ctx:roll_trial(...)`, `ctx:start_trade()`, `ctx:end_interlocutor_conversation()`, `ctx:purchase_pet(monster_type, options)`.
- Limits: `ccb.dialogue.limits()` returns topic, extension, response-per-topic, ID-byte, and text-byte limits.
- Advanced response fields: `text_condition` + `false_text`, `switch` / `default`, `success_consequence` (`'none'|'hostile'|'helpless'|'action'`), and `on_select` (override next topic).

> **Mutual exclusion**: A single `topic_id` cannot be registered with both `ccb.dialogue.register_topic` and the low-level renderer hook `ccb.runtime.dialogue_topic`.

## Part 2: Declarative & Scripted Mapgen

CCB offers three levels of mapgen control:

1. **Static ordered layouts**: `ccb.content.define_mapgen` / `define_mapgen_palette` in `.data.lua`.
2. **Structured patches (`MapgenPatch`)**: pure-Lua layout builders usable both at load time (`add_update_mapgen`) and at runtime (`ccb.services.mapgen.patch()`).
3. **Procedural OMT callbacks (`ScriptMapgenContext`)**: per-tile reading/writing of terrain, furniture, traps, items, computers, and post-commit queued NPC/zone spawns.

### 1. Reusable Updates with `MapgenPatch`

```lua
local ccb = require("ccb")

-- Register a load-time update_mapgen definition
ccb.content.add_update_mapgen {
    id = "sample_relay_outpost_update",
    build = function(layout)
        layout:keep_orientation()
        layout:preserve_tile_contents()
        layout:terrain({ 8, 15 }, { 8, 15 }, "t_metal_floor")
        layout:furniture(11, 11, "f_sample_terminal")
        layout:spawn_monster("mon_sample_drone", 12, 12, { chance = 100, repetitions = 1 })
    end,
}

-- Or construct a patch dynamically after world_ready
local function patch_tile_immediate(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_sample_grating")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

Runtime application modes:

| API | Transactional | Notes |
| --- | --- | --- |
| `ccb.services.mapgen.apply(target, update_token, options?)` | **Strict transaction** | Returns `ok = true` only when `value.state == "committed"`; reports `rejected` / `rolled_back` / `rollback_failed` otherwise |
| `ccb.services.mapgen.run_update(target, token_or_patch, options?)` | Immediate, non-transactional | Accepts a `MapgenPatch` directly; external NPC, vehicle, and zone effects do not roll back |
| `ccb.services.mapgen.schedule_update(target, update_token, delay, key?)` | Deferred timed event | `delay` must be a positive `TimeDuration` |

### 2. Procedural Generation with `ScriptMapgenContext`

Register a primary generator via `ccb.services.mapgen.on_generate(handler_id, options?)` or a post-processor via `on_postprocess(handler_id, options?)`. Your handler receives `{ context = ScriptMapgenContext }`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    if not ctx or not ctx:valid() then
        return
    end

    for x = 6, 17 do
        for y = 6, 17 do
            if x == 6 or x == 17 or y == 6 or y == 17 then
                ctx:set_terrain_id(x, y, "t_wall_metal")
            else
                ctx:set_terrain_id(x, y, "t_metal_floor")
            end
        end
    end

    ctx:set_furniture_id(11, 11, "f_sample_terminal")
    ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")
    ctx:set_item_faction(10, 10, 14, 14, "your_followers")

    if ctx:random_chance(1, 2) then
        ctx:place_monster(13, 13, "mon_sample_drone", 1, false, "", false)
    end

    -- External NPCs and global zones are queued for post-commit publication (128 each per callback)
    ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
    ctx:queue_zone(6, 6, 17, 17, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
end, 1)

ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

### Transaction Boundary Notes

- Ordinary `ccb.services.*` writes remain blocked during mapgen callbacks; mutate the current OMT solely via `ScriptMapgenContext`.
- On callback failure, submap mutations and `set_item_faction` roll back and queued `queue_npc` / `queue_zone` requests are discarded.
- After commit, the engine publishes zones first and then NPCs (with `unique_id` deduplication). Immediate `place_npc` / `place_zone` remain unavailable inside mapgen callbacks.
- Monitor `ctx:operations_remaining()` to stay within the operation budget.

Next: **[Chapter 6: Debugging Console, Hot Reload, LuaLS & Testing](./debugging-and-testing.md)**.
