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
translation_source_fingerprint: 60e5ddd1c526b3c9165c4501e62c256ddea813e4034352e4bf906f81e3fcfad1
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

This chapter builds two fun features in short, focused steps: a reward-giving NPC dialogue tree and a metal relay cabin out in the fields.

Dictionary links: [Dialogue Dictionary](../api/lua/v1/reference/dialogue.md) · [Declarative Dialogue Guide](../api/lua/v1/reference/declarative-dialogue.md) · [Services Dictionary: Mapgen](../api/lua/v1/reference/services.md).

## Part 1: NPC Dialogue Trees (`ccb.dialogue`)

> Handy rule to remember: in CCB dialogue, **`speaker` is the player talking, and `interlocutor` is the NPC**.

### 1. Register a Minimal Two-Line Greeting

`register_topic` defines a new conversation topic; `dynamic_line` sets what the NPC says, and `responses` lists player choices:

```lua
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "SAMPLE_SCOUT_GREETING",
    dynamic_line = function(ctx)
        if ctx:by_radio() then
            return ccb.services.translate("Static crackles: State your business.")
        end
        return ccb.services.translate("Stay sharp, traveler.")
    end,
    responses = {
        { text = "I have to go.", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

- `id` (required): unique topic ID; never register the same ID with low-level `ccb.runtime.dialogue_topic` too.
- `dynamic_line` (required): for a plain static string that needs translation, add `dynamic_line_translation = {}`. Inside a function, wrap each text piece in `ccb.services.translate(...)`.
- `responses` (required): list of player choices; omitting `topic` defaults to `"TALK_NONE"`, and `"TALK_DONE"` ends the conversation.
- `text_translation = {}` (optional): marks a choice string for translation extraction; omit to keep it literal.

### 2. Add a Conditional Reward Choice

Want the player to receive one free filter plus `+1` trust? Define this response table and place it inside `responses`:

```lua
local filter_response = {
    text = "Can you spare a purification filter?",
    text_translation = {},
    condition = function(ctx)
        return not ctx:evaluate_conditional("sample_gave_filter")
    end,
    on_action = function(ctx, trial_success)
        if trial_success then
            ctx:set_conditional("sample_gave_filter", true)
            local id = ccb.services.types.id("item", "sample_filter_core")
            ctx:grant_item_to_speaker(id)
        end
    end,
    success_opinion = { trust = 1 },
    topic = "SAMPLE_SCOUT_GREETING",
}
```

- `condition` (optional): returning `false` hides the choice so players cannot farm unlimited filters.
- `on_action(ctx, trial_success)` (optional): runs when picked (return values ignored); `grant_item_to_speaker` requires a typed `ccb.services.types.id("item", "...")`.
- `success_opinion` (optional): adjusts NPC opinion after `on_action` (`trust`, `fear`, `value`, `anger`, `owed`, `sold`).
- You can also add `on_enter = function(ctx) ... end` on the topic itself to run every time it opens.

### 3. Slip One Choice into a Vanilla Topic: `extend_topic`

Add an option to friendly NPCs without replacing `TALK_FRIEND`:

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

- `insert_before_standard_exits = true` (optional): places your button neatly above the goodbye options.
- Handy helpers: `ctx:start_trade()`, `ctx:trial_chance(...)`, `ctx:purchase_pet(...)`, and `ccb.dialogue.limits()` (topic, extension, response, and byte quotas).
- Extra fields: `text_condition` + `false_text`, `switch` / `default`, `success_consequence` (`'none'|'hostile'|'helpless'|'action'`), and `on_select` (dynamic topic override).

## Part 2: Build a Custom Room (Mapgen)

### 4. Apply a Floor Patch with `MapgenPatch`

Register a reusable patch with `add_update_mapgen`, or create one on the fly with `patch()` and `run_update`:

```lua
local ccb = require("ccb")

ccb.content.add_update_mapgen {
    id = "sample_relay_outpost_update",
    build = function(layout)
        layout:keep_orientation()
        layout:preserve_tile_contents()
        layout:terrain({ 8, 15 }, { 8, 15 }, "t_metal_floor")
        layout:furniture(11, 11, "f_sample_terminal")
        layout:spawn_monster("mon_sample_drone", 12, 12, { chance = 100 })
    end,
}
```

And apply a quick one-tile patch right after `world_ready`:

```lua
local function patch_tile_immediate(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_sample_grating")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

| Runtime helper | Rolls back on error? | Best for |
| --- | --- | --- |
| `ccb.services.mapgen.apply(target, token, opts?)` | **Yes** | Safe updates (`ok = true` only when `value.state == "committed"`) |
| `ccb.services.mapgen.run_update(target, token_or_patch, opts?)` | No | Direct `MapgenPatch` edits (external NPC/vehicle/zone changes stay) |
| `ccb.services.mapgen.schedule_update(target, token, delay, key?)` | Scheduled | Running an update after a positive `TimeDuration` delay |

### 5. Build Walls & Floors with `ScriptMapgenContext`

Each overmap tile is `24×24` squares. First register a callback that surrounds tiles `6..17` with metal walls and floor:

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    if not ctx or not ctx:valid() then return end

    for x = 6, 17 do
        for y = 6, 17 do
            local is_wall = (x == 6 or x == 17 or y == 6 or y == 17)
            local ter = is_wall and "t_wall_metal" or "t_metal_floor"
            ctx:set_terrain_id(x, y, ter)
        end
    end
end, 1)
```

Then attach it right after a `field` overmap tile generates:

```lua
ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

- Swap `on_postprocess` for `on_generate` to take over generation from scratch.

### 6. Place Loot, Monsters & Queue NPCs/Zones

At the end of `sample_build_relay_omt`, drop a terminal and filter core, roll a 50% drone spawn, and queue one NPC plus a loot zone:

```lua
-- Place furniture, an item, and mark items as friendly-owned
ctx:set_furniture_id(11, 11, "f_sample_terminal")
ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")
ctx:set_item_faction(10, 10, 14, 14, "your_followers")

if ctx:random_chance(1, 2) then
    ctx:place_monster(13, 13, "mon_sample_drone", 1, false, "", false)
end

-- NPCs and zones must be queued (up to 128 each); zones apply before NPCs
ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
ctx:queue_zone(6, 6, 17, 17, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
```

- **Edit only via `ctx`**: normal `ccb.services.*` writes are paused inside mapgen callbacks, and errors undo walls, items, and queued requests cleanly.
- **`queue_npc` / `queue_zone`**: capped at **128** each per context; `unique_id` prevents spawning duplicate NPCs. Immediate `place_npc` / `place_zone` are unavailable inside mapgen callbacks.
- **Stay within budget**: call `ctx:operations_remaining()` to keep loops bounded.

Final chapter — Debug Console, reading real errors, hot reload, and editor autocomplete: **[Chapter 6: Debug Console & Hot Reload](./debugging-and-testing.md)**.
