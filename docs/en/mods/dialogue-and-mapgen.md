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
translation_source_fingerprint: 753fe9c6607e5bf3f32678238ba6c4024262975782f943a228f0b38ab4fdcc1b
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

# NPC Dialogue Trees & Custom Rooms

Want an NPC who chats with you and hands over a reward? Want a custom metal cabin to spawn out in the fields? Let's build both step by step.

Lookup dictionary: [Dialogue Dictionary](../api/lua/v1/reference/dialogue.md) · [Declarative Dialogue Guide](../api/lua/v1/reference/declarative-dialogue.md) · [Services Dictionary: Map & Mapgen](../api/lua/v1/reference/services.md).

## Part 1: Build a Reward-Giving NPC Conversation (`ccb.dialogue`)

Here is the mini conversation tree: **Scout greets the player → Player picks A (ask for a filter; get one free once plus trust) or B (open trade) or C (walk away)**.

### 1. Register a Topic: `ccb.dialogue.register_topic`

```lua
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "SAMPLE_SCOUT_GREETING",
    -- For a plain static line that should be translated, add dynamic_line_translation = {}
    dynamic_line = function(ctx)
        if ctx:by_radio() then
            return ccb.services.translate("Static crackles: State your business.")
        end
        local name = ctx:get_string("last_topic_tag") or "traveler"
        return ccb.services.translate("Stay sharp, ") .. name .. "."
    end,
    -- Runs whenever this topic opens
    on_enter = function(ctx)
        ctx:set_conditional("sample_greeted", true)
    end,
    -- Player choices
    responses = {
        {
            text = "Can you spare a purification filter?",
            text_translation = {},
            -- Hide once the player already got one
            condition = function(ctx)
                return not ctx:evaluate_conditional("sample_gave_filter")
            end,
            -- Give the reward using a typed item ID
            on_action = function(ctx, trial_success)
                if trial_success then
                    ctx:set_conditional("sample_gave_filter", true)
                    local filter_id = ccb.services.types.id("item", "sample_filter_core")
                    ctx:grant_item_to_speaker(filter_id)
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

How each piece works:

- `id`: unique topic name; any response with `topic = "TALK_DONE"` ends the conversation.
- `dynamic_line`: what the NPC says. Make it a function to switch lines dynamically (like adding radio static).
- `condition`: controls whether the player sees that option. Checking `sample_gave_filter` keeps players from farming infinite filters.
- `on_action`: runs when the player picks that option. Remember this CCB quirk: **`speaker` is the player talking, and `interlocutor` is the NPC** — and `ctx:grant_item_to_speaker(...)` expects a typed `ccb.services.types.id("item", "...")`.
- `success_opinion = { trust = 1 }`: bumps the NPC's trust up by 1.
- `text_translation = {}`: marks the choice line for translation extraction.

### 2. Add One Option to a Vanilla Conversation: `ccb.dialogue.extend_topic`

Want friendly NPCs to mention your scout without replacing `TALK_FRIEND`? Slip in one extra choice:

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

`insert_before_standard_exits = true` places your new button neatly above the goodbye options.

### 3. Handy Dialogue Helpers

- **Who & how**: `ctx:speaker()`, `ctx:interlocutor()`, `ctx:has_speaker()`, `ctx:has_interlocutor()`, `ctx:by_radio()`, `ctx:reason()`.
- **Flags & variables**: `ctx:get/set/remove`, `ctx:get_string/get_number`, `ctx:set_conditional/evaluate_conditional`, `ctx:speaker_variable_string/interlocutor_variable_string`.
- **Skill checks & actions**: `ctx:trial_chance(kind, difficulty, skill)`, `ctx:roll_trial(...)`, `ctx:start_trade()`, `ctx:end_interlocutor_conversation()`, `ctx:purchase_pet(monster_type, options)`.
- **Check quotas**: `ccb.dialogue.limits()` reports topic, extension, response-per-topic, ID, and text-length limits.
- **Extra response tricks**: `text_condition` + `false_text` (swap text when locked), `switch` / `default` (show only the first match), `success_consequence` (`'none'|'hostile'|'helpless'|'action'`), and `on_select` (pick the next topic dynamically).

> **Pick one**: Never register the same `topic_id` with both `ccb.dialogue.register_topic` and the low-level `ccb.runtime.dialogue_topic`.

## Part 2: Build a Custom Room (Mapgen)

Three ways to place things on the map, from simplest to most flexible:

1. **Static blueprints**: `ccb.content.define_mapgen` / `define_mapgen_palette` in `.data.lua`.
2. **Small map patches (`MapgenPatch`)**: short Lua recipes like "put metal floor here, drop a terminal, spawn a drone" — great for tweaking existing spots or applying live updates.
3. **Tile-by-tile Lua (`ScriptMapgenContext`)**: loop over `x, y` to build walls, floors, loot, NPCs, and zones right when a map tile generates.

### 1. Apply a Reusable Patch with `MapgenPatch`

```lua
local ccb = require("ccb")

-- Register a patch that runs when loading map updates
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

-- Or build and apply a patch on the fly after world_ready
local function patch_tile_immediate(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_sample_grating")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

Three ways to apply map updates at runtime:

| Helper | Rolls back on error? | Best for |
| --- | --- | --- |
| `ccb.services.mapgen.apply(target, update_token, options?)` | **Yes — all or nothing** | Safe updates (`ok = true` only when `value.state == "committed"`; otherwise reports `rejected` / `rolled_back` / `rollback_failed`) |
| `ccb.services.mapgen.run_update(target, token_or_patch, options?)` | No — runs immediately | Passing a `MapgenPatch` directly (external NPC, vehicle, and zone changes stay) |
| `ccb.services.mapgen.schedule_update(target, update_token, delay, key?)` | Scheduled | Running an update after a positive `TimeDuration` delay |

### 2. Build a Metal Relay Cabin Tile by Tile (`ScriptMapgenContext`)

After a `field` overmap tile generates (each tile is `24×24` squares), this callback builds a metal cabin from `6..17`, adds a terminal and filter core, has a 50% chance to spawn a drone, and queues one scout NPC plus a loot zone:

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    if not ctx or not ctx:valid() then
        return
    end

    -- Metal walls around the border, metal floor inside
    for x = 6, 17 do
        for y = 6, 17 do
            if x == 6 or x == 17 or y == 6 or y == 17 then
                ctx:set_terrain_id(x, y, "t_wall_metal")
            else
                ctx:set_terrain_id(x, y, "t_metal_floor")
            end
        end
    end

    -- Drop furniture, an item, and mark items as friendly-owned
    ctx:set_furniture_id(11, 11, "f_sample_terminal")
    ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")
    ctx:set_item_faction(10, 10, 14, 14, "your_followers")

    -- 50% chance of a patrol drone
    if ctx:random_chance(1, 2) then
        ctx:place_monster(13, 13, "mon_sample_drone", 1, false, "", false)
    end

    -- Queue NPCs and zones; the game places them right after the room finishes (up to 128 each)
    ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
    ctx:queue_zone(6, 6, 17, 17, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
end, 1)

ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

### Four Quick Rules While Building Rooms

- **Edit only through `ctx`**: normal `ccb.services.*` writes are paused during mapgen callbacks so you do not accidentally alter unrelated tiles. Use `on_generate` instead of `on_postprocess` to take over generation from scratch.
- **Errors undo cleanly**: if your callback errors halfway through, walls, floors, items, and queued NPC/zone requests are all undone.
- **Zones first, then NPCs**: once the room saves, the game places queued zones first and NPCs second (using `unique_id` to prevent duplicates). Immediate `place_npc` / `place_zone` are not available inside mapgen callbacks.
- **Watch your step budget**: call `ctx:operations_remaining()` to make sure a loop cannot run wild.

Final chapter — opening the debug console, reading errors, hot-reloading, and editor autocomplete: **[Chapter 6: Debug Console & Hot Reload](./debugging-and-testing.md)**.
