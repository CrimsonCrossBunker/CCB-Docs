---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.dialogue-and-mapgen
title: NPC Dialogue & Mapgen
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
translation_source_fingerprint: 96f44ac6cf2d4938e6d621d4d067d2d7a834e55d74ba6de3e2e7801bcc5e0e2a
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

# NPC Dialogue and Scripted Mapgen

Want to spawn a custom relay outpost out in the wilderness and staff it with a scout NPC who chats over radio, runs persuasion checks, hands out rewards, and upgrades the map around you? This chapter covers both storytelling pillars in depth: NPC dialogue trees first, then custom rooms and live map patches.

Full dictionaries: [Dialogue Dictionary](../api/lua/v1/reference/dialogue.md) · [Declarative Dialogue Guide](../api/lua/v1/reference/declarative-dialogue.md) · [World, Map & Vehicles Services](../api/lua/v1/reference/services-world.md#ccbmapgenapi) · [NPCs, Factions & Missions Services](../api/lua/v1/reference/services-npcs.md).

---

## How Dialogue Works

Before writing your first topic, lock in one naming convention that trips up newcomers:

> In CCB dialogue, **`speaker` is always the player initiating conversation** (native `alpha` / `u`), while **`interlocutor` is the NPC, talking monster, or computer terminal** on the other side (native `beta` / `npc`).

Every conversation node has a string `id` (such as `"TALK_FRIEND"` or `"SAMPLE_SCOUT_HUB"`; jumping to `"TALK_DONE"` closes the dialogue window, and `"TALK_NONE"` steps back). CCB offers two authoring layers depending on whether your dialogue is data-driven or computed live in Lua:

| Authoring layer | Where it lives | Core APIs | Best used for |
| --- | --- | --- | --- |
| **Static declarative dialogue** | `*.data.lua` (`ordered_data_files = true` in `mod.lua`) | `ccb.content.define_dialogue_topic`, `dialogue_predicates`, `dialogue_actions` | Large branching trees, persuasion/skill trials, mission hand-offs, item-iterated reply menus, and ordered Mod overrides without custom closures. |
| **Dynamic scripted dialogue** | `main.lua` (or modules it `require`s) | `ccb.dialogue.register_topic`, `ccb.dialogue.extend_topic` | Computed lines, dynamic choice generation, reading/writing `ccb.state`, or live `PlatformDialogueContext` calls that hot-reload instantly in-game. |

- **Exclusivity rule**: never register the same new topic `id` in both `ccb.dialogue.register_topic` and low-level `ccb.runtime.dialogue_topic`. To add choices to an existing vanilla topic like `TALK_FRIEND`, use either `define_dialogue_topic` or `ccb.dialogue.extend_topic`.

---

## Static Declarative Dialogue

Inside any `*.data.lua` file, `ccb.content.define_dialogue_topic(options)` defines a new topic or appends lines and replies to an existing topic in Mod load order:

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates
local act = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_SAMPLE_TRADER",
    line = ccb.content.text("Clean water is worth more than brass out here. Trading?"),
    insert_before_standard_exits = true,
    replies = {
        {
            text = ccb.content.text("Trade purification tablets for a ration bar."),
            when = pred.has_item("speaker", "water_purifier"),
            next_topic = "TALK_SAMPLE_TRADER",
            actions = {
                act.remove_items("speaker", "water_purifier"),
                act.transfer_items("protein_bar_evac", 1),
                act.notify_player("Deal closed!", "good"),
            },
        },
    },
}
```

Top-level fields accepted by `define_dialogue_topic`:

- `id` (`string | string[]`, required): one topic ID, or a non-empty list of topic IDs receiving the same additions.
- `line` (`StaticDialogueLine`, optional): talker line shown at the top of the window (covered next).
- `replies` (`StaticDialogueReply[]`, optional): ordered list of player reply buttons.
- `repeat_replies` (`StaticDialogueRepeatReply[]`, optional): automatically expands one reply template per matching item or item category in inventory via `{ items?, categories?, interlocutor_inventory?, include_containers?, reply = ... }`.
- `on_enter` (`StaticDialogueEntryRule[]`, optional): rules evaluated whenever the topic opens; each entry accepts `when`, `once` (run once), `actions` / `native_actions`, `opinion`, and `mission_opinion`.
- `insert_before_standard_exits` (`boolean`, optional): places your new replies above standard goodbye/exit buttons.
- `replace_native_replies` (`boolean`, optional): replaces lower-priority vanilla replies on that topic instead of appending.

### Dynamic Talker Lines

Even in static `*.data.lua` topics, `line` supports six expressive forms without needing a Lua callback:

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

local dynamic_greeting = {
    when = pred.conversation_state("radio"),
    yes = ccb.content.text("Static hisses... signal is weak, make it quick."),
    no = {
        choices = {
            ccb.content.text("Keep your weapon holstered and we'll get along."),
            ccb.content.text("A portal storm just swept past here. Watch your step."),
        },
    },
}
```

- **Plain or localized text**: a string or `ccb.content.text("...")`.
- **Conditional branch `{ when = predicate, yes = lineA, no = lineB }`**: freely nestable (`no` is optional).
- **Random choice pool `{ choices = { line1, line2, ... } }`**: picks one line at random each time the topic renders.
- **Concatenated fragments `{ joined = { part1, part2, ... } }`**: joins multiple conditional or literal pieces in order.
- **Grammatical gender line `ccb.content.gendered_line(text, participants)`**: passes `{ "speaker" }` or `{ "speaker", "interlocutor" }` to gettext gender contexts.
- **Lua handler fallback `{ handler = "my_line_handler" }`**: invokes a read-only `ccb.runtime.handler` returning a string.

### Predicates and Actions

Each `StaticDialogueReply` can combine visibility predicates, social/skill trials, opinion changes, and state actions:

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates
local act = ccb.content.dialogue_actions

local persuade_reply = {
    text = ccb.content.text("Trust me — lend me your spare filter core."),
    show_when = pred.all({
        pred.negate(pred.actor_state("interlocutor", "hostile")),
        pred.minimum_attribute("speaker", "intelligence", 9),
    }),
    trial = { kind = "persuade", difficulty = 30 },
    success = {
        next_topic = "TALK_DONE",
        opinion = { trust = 2, value = 1 },
        actions = { act.transfer_items("sample_filter_core", 1) },
    },
    failure = {
        next_topic = "TALK_DONE",
        opinion = { anger = 1 },
        actions = { act.notify_player("The scout shakes their head.", "warning") },
    },
}
```

Reply options, predicates, and actions summary:

- **Visibility & alternate text**: `show_when` hides the button when false (cannot combine with `show_always = true`); `when` gates eligibility; `text_when` and `false_text` must be supplied together to swap button text when a check fails.
- **`trial` checks**: `kind` accepts `"none"`, `"persuade"`, `"lie"`, `"intimidate"`, `"skill_check"` (add `skill = "skill_id"`), or `"condition"` (add `when`); `difficulty` sets the trial parameter. When `trial` is present, put `next_topic`, `actions`, and `opinion` inside `success` and `failure`; without `trial`, place `next_topic` and `actions` directly on the reply table (never mix top-level `actions` with `success`).
- **`ccb.content.dialogue_predicates` (18 constructors)**:
  - Combinators & custom check: `all(list)`, `any(list)`, `negate(cond)`, `any_equal(values)`, `handler(id)` (read-only callback).
  - Gear, traits & effects: `has_item(role, id)`, `has_inventory(role, id, count?, charges?)`, `wears(role, id)`, `has_trait(role, id)`, `has_any_trait(role, ids)`, `has_flag(role, id)`, `has_effect(role, id, intensity?, body_part?)` (`intensity` defaults to `-1`).
  - Actor, world & missions: `actor_state(role, state)` (`"friendly"`, `"following"`, `"hostile"`, `"has_weapon"`, `"outside"`, etc.), `conversation_state(state)` (`"radio"`, `"daylight"`, etc.), `minimum_attribute(role, attr, min)`, `has_mission(id)`, `assigned_missions(min, max?)`, `available_missions(role, min, max?)`.
- **`ccb.content.dialogue_actions` (24 constructors + 118 built-in string shorthands)**:
  - Items, effects & companions: `transfer_items(id, count?, debt?)` (`count` default `1`, `debt` default `0`), `remove_items(role, id)`, `add_effect(role, id, { turns = n } | { permanent = true })`, `remove_effects(role, ids, body_part?)`, `replace_mutation(role, id, variant?)`, `purchase_pet(id, opts)`, `give_equipment(allowance)`.
  - Missions, factions & world: `assign_mission(id, deadline?)`, `offer_mission(id)`, `finish_mission(id, { success = true } | { step = n })`, `adjust_faction_trust(amount)`, `set_ally_rule(rule, enabled)`, `set_first_topic(topic)`, `open_conversation(topic)`, `update_map(update_id, terrain?)`, `notify_player(msg, severity?)`.
  - Variables & branching: `set_actor_value(role, key, val)`, `clear_actor_value(role, key)`, `record_turn(role, key)`, `record_time(var_tbl)`, `conditional(when, then_acts, else_acts?)`, `handler(id)`.
  - Built-in parameterless string actions (usable directly inside `actions`): `"start_trade"`, `"follow"`, `"stop_following"`, `"assign_guard"`, `"give_aid"`, `"bionic_install"`, `"hostile"`, `"flee"`, `"end_conversation"`, and 109 more listed in the [Declarative Dialogue Guide](../api/lua/v1/reference/declarative-dialogue.md).

---

## Dynamic Scripted Dialogue

When a topic needs to read `ccb.state`, compute dynamic lists of choices, or run custom Lua callbacks that hot-reload in-game, register it in `main.lua` with `ccb.dialogue.register_topic(descriptor)`. First define a one-time reward option that grants a filter core and `+1` trust:

```lua
local ccb = require("ccb")

local filter_response = {
    text = "Can you spare a purification filter?",
    text_translation = {},
    condition = function(ctx)
        return not ctx:evaluate_conditional("sample_gave_filter")
    end,
    on_action = function(ctx, trial_success)
        if trial_success then
            ctx:set_conditional("sample_gave_filter", true)
            ctx:grant_item_to_speaker(ccb.services.types.id("item", "sample_filter_core"))
        end
    end,
    success_opinion = { trust = 1 },
    topic = "SAMPLE_SCOUT_GREETING",
}
```

Then register `SAMPLE_SCOUT_GREETING` with a radio-aware `dynamic_line` and attach `filter_response` inside `responses`:

```lua
ccb.dialogue.register_topic {
    id = "SAMPLE_SCOUT_GREETING",
    dynamic_line = function(ctx)
        if ctx:by_radio() then
            return ccb.services.translate("Static crackles: State your business.")
        end
        return ccb.services.translate("Stay sharp, traveler.")
    end,
    responses = {
        filter_response,
        { text = "I have to go.", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

Topic and response fields, defaults, and quotas:

- **Topic descriptor (`CcbPlatformDialogueTopicDescriptor`)**:
  - `id` (`string`, required): topic ID (up to `256` bytes).
  - `dynamic_line` (`string | fun(ctx): string`, required): static strings stay literal unless paired with `dynamic_line_translation = { context? = "..." }`; inside a function, wrap each source fragment in `ccb.services.translate(...)` and concatenate with `..`.
  - `responses` (`array | fun(ctx): array`, required): array of response tables, or a callback returning one (up to `1024` responses per topic; inspect full quotas via `ccb.dialogue.limits()`).
  - `on_enter` (`fun(ctx)`, optional): writable callback run after responses generate; `speaker_effects` (function or function array) runs in the same stage and takes precedence over `on_enter`.
- **Response descriptor (`CcbPlatformDialogueResponseDescriptor`)**:
  - `text` (`string`, required, ≤ 4096 bytes) and optional `text_translation` (`{}` marks it for translation extraction; omit to keep literal).
  - `topic` (`string`, optional): defaults to `"TALK_NONE"`; `"TALK_DONE"` closes dialogue.
  - `condition` (`boolean | fun(ctx): boolean`, optional): hides the option when `false`.
  - `text_condition` + `false_text` (+ optional `false_text_translation`): keeps the option visible when `text_condition` is false, swapping its label to `false_text`.
  - `switch` and `default` (`boolean`, optional): displays only the first matching `switch = true` option, falling back to `default = true`.
  - `on_action(ctx, trial_success)` (optional): writable callback executed when chosen (return values ignored).
  - `success_opinion` (`table`, optional): adjusts NPC opinion after `on_action` (`trust`, `fear`, `value`, `anger`, `owed`, `sold`).
  - `success_consequence` (optional): `'none' | 'hostile' | 'helpless' | 'action'`, defaulting to `'none'`.
  - `on_select(ctx)` (optional): runs after response effects and may return a topic ID string (or `{ topic = "..." }`) to override the destination dynamically.

### Extending Vanilla Topics

To add an entry point into a built-in topic like `TALK_FRIEND` without replacing vanilla options, call `ccb.dialogue.extend_topic`:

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

- Each Mod runtime can register up to `8192` topic extensions, and `responses` accepts either a static array or `function(ctx) ... end`.

### Dialogue Context Methods

The `ctx` (`PlatformDialogueContext`) passed to callbacks is **strictly callback-scoped** (never cache it across frames; check `ctx:valid()` if unsure). Remember that `dynamic_line`, `responses` builders, and `condition` run in a **read-only phase**; mutations require `on_action`, `on_enter`, or `speaker_effects`.

| Group | Key `PlatformDialogueContext` methods | Phase & behavior notes |
| --- | --- | --- |
| **Session & talkers** | `ctx:by_radio()`, `ctx:topic()`, `ctx:has_speaker()`, `ctx:has_interlocutor()`, `ctx:speaker()`, `ctx:interlocutor()`, `ctx:interlocutor_at_safe_space()` | Read-only safe; inspects live participants, radio contact, and safe-space checks. |
| **Reading flags & vars** | `ctx:evaluate_conditional(key)`, `ctx:get(key)`, `ctx:get_string(key)`, `ctx:get_number(key)`, `ctx:speaker_variable_string(key)`, `ctx:interlocutor_variable_string(key)` | Read-only safe; reading interlocutor vars when no interlocutor exists safely returns `nil`. |
| **Writing flags & vars** | `ctx:set_conditional(key, bool)`, `ctx:set(key, val)`, `ctx:remove(key)`, `ctx:set_speaker_variable_string(key, val)`, `ctx:set_interlocutor_variable_string(key, val)` | Writable phase required; `set_interlocutor_variable_string` works on NPCs, monsters, and furniture computers. |
| **Items, trade & pets** | `ctx:grant_item_to_speaker(item_id)`, `ctx:start_trade()`, `ctx:purchase_pet(mon_id, opts?)`, `ctx:offer_item_to_interlocutor(use_item)` | Requires **writable `on_action`**; `item_id` and `mon_id` must use typed `ccb.services.types.id(...)`. |
| **Trials, missions & text** | `ctx:trial_chance(kind, diff, skill?)`, `ctx:roll_trial(kind, diff, skill?)`, `ctx:assigned_mission_count()`, `ctx:succeed_selected_mission()`, `ctx:fail_selected_mission()`, `ctx:clear_selected_mission()`, `ctx:expand_text(text, item_id?)`, `ctx:gendered_text(text, participants)` | Queries and text expansion work in read callbacks; mission state changes require writable `on_action`. |

---

## How Mapgen Works

CCB divides the overmap into **Overmap Terrain tiles (`OMT`)**, where every single OMT expands to a **`24×24` local square grid** (`x = 0..23`, `y = 0..23`).

Depending on what you are building, CCB gives you three mapgen tools:

1. **Palettes and `24×24` ASCII rows**: paint walls, doors, furniture, loot groups, and terminals visually with single-character glyphs.
2. **Procedural `ScriptMapgenContext`**: run deterministic Lua loops during initial generation (`on_generate`) or right after base mapgen (`on_postprocess`).
3. **Reusable updates & `MapgenPatch`**: package targeted tile/spawn edits with `add_update_mapgen` or live `mapgen.patch()` and apply them to already-generated locations when quests or dialogues fire.

---

## Palettes and ASCII Rows

To paint structured rooms cleanly, register a **palette** mapping glyphs to terrain, furniture, loot, and fixtures, then reference that palette from an ASCII `rows` layout.

During `main.lua` bootstrap, use `ccb.services.mapgen.register_palette` and `ccb.services.mapgen.define` (in static `*.data.lua` files, the ordered-data equivalents are `ccb.content.define_mapgen_palette` and `ccb.content.define_mapgen`):

```lua
local ccb = require("ccb")

ccb.services.mapgen.register_palette {
    id = "sample_relay_palette",
    symbols = {
        ["#"] = "t_wall_metal",
        ["."] = "t_metal_floor",
        ["+"] = "t_door_metal_c",
        ["T"] = { terrain = "t_metal_floor", furniture = "f_console" },
        ["L"] = { terrain = "t_metal_floor", furniture = "f_rack", item_group = "tools_common", item_group_chance = 80 },
    },
}
```

Now place an `8×6` metal relay cabin onto open `field` tiles using `offset_x` and `offset_y` so you do not even need to pad all 24 rows:

```lua
ccb.services.mapgen.define {
    id = "sample_field_relay_cabin",
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
    primary = false,
    offset_x = 8,
    offset_y = 9,
    palettes = { "sample_relay_palette" },
    rows = {
        "########",
        "#T....L#",
        "#......#",
        "#......#",
        "#......#",
        "###+####",
    },
}
```

Key options, defaults, and symbol capabilities:

- **Bootstrap-only registration**: `register_palette` and `define` must run before `world_ready`. Query quotas via `ccb.services.mapgen.limits()` (`4096` palettes, `4096` definitions, `24×24` dimensions).
- **Three value forms in `symbols` (or alias `mapping`)**:
  - **Plain string**: `["#"] = "t_wall_metal"` sets the square's terrain ID directly.
  - **Callback `function(ctx, x, y, glyph)`**: runs custom `ScriptMapgenContext` code at each matching square.
  - **Descriptor table**: supports `chance` (`0..100`, default `100`), `repeat` (`1..64`, default `1`), `one_of` (uniform choice array), `sequence` (ordered step array), `terrain`, `furniture`, `trap`, `field` (`field_intensity`, `field_age_turns`), `item` (`item_quantity`, `item_charges`, `item_faction`), `item_group` (`item_group_chance`), `monster` (`monster_chance`, `monster_count`, `monster_friendly`), `monster_group`, `computer` (`name`, `security`, `options`, `failures`, `access_handler`, `chat_topics`), `sealed_item`, `vending`, `gas_pump`, `sign`, `graffiti`, `rubble`, `corpse`, and `callback`. Tile/spawn IDs also accept weighted choice arrays like `{ "t_metal_floor", { "t_grate", 2 } }`.
- **`define` layout fields**:
  - `primary` (`boolean`, defaults to `true`): `true` acts as the primary OMT generator; `false` overlays your layout onto the finished vanilla terrain (ideal for adding structures to `"field"`).
  - `z_min` / `z_max` (`integer`, optional): inclusive z-level filter (`0` is ground level).
  - `offset_x` / `offset_y` (`0..23`, defaults to `0`) and `rows` (up to `24` equal-width UTF-8 display strings where `offset_x + width <= 24` and `offset_y + height <= 24`).
  - `fill_terrain` (`string`, optional): base terrain painted before `rows`.
  - `palettes` (`string[]`, optional): parent palette IDs merged in order before local `symbols`.
  - `before_generate` / `after_generate` (`fun(ctx)`, optional): procedural hooks run right before or after painting `rows`.

---

## Procedural Script Mapgen

When room geometry, doors, or encounters depend on procedural math or neighboring road/building orientations, register a `ccb.runtime.handler` and attach it with `ccb.services.mapgen.on_generate` (primary generator) or `ccb.services.mapgen.on_postprocess` (post-generation pass):

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    if not ctx or not ctx:valid() or not ctx:random_chance(1, 5) then
        return
    end
    for x = 6, 17 do
        for y = 6, 17 do
            local is_wall = (x == 6 or x == 17 or y == 6 or y == 17)
            ctx:set_terrain_id(x, y, is_wall and "t_wall_metal" or "t_metal_floor")
        end
    end
    ctx:set_terrain_id(11, 17, "t_door_metal_c")
end, 1)

ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

**Transactional sandbox rules**:

- Ordinary `ccb.services.*` write calls are **locked out** while a mapgen callback runs; perform every mutation through `payload.context` (`ScriptMapgenContext`).
- Every callback runs inside a submap transaction: if Lua raises an error partway through, all walls, items, and queued requests **roll back automatically**.
- Contexts enforce an operation budget (`ctx:operations_remaining()` and `ctx:operations_used()`); always roll randomness through deterministic `ctx:random_int(min, max)` and `ctx:random_chance(num, den)`.

### Placing Loot and Actors

Inside `sample_build_relay_omt`, use `ctx` to place furniture, faction-owned items, monsters, and staged zones or NPCs:

```lua
-- Place a console, drop a filter core, and mark floor loot as friendly-owned
ctx:set_furniture_id(11, 11, "f_console")
ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")
ctx:set_item_faction(7, 7, 16, 16, "your_followers")

if ctx:random_chance(1, 2) then
    ctx:place_monster(13, 13, "mon_zombie_scientist", 1, false, "", false)
end

-- Zones and static NPCs must be staged via queue_* (max 128 each)
ctx:queue_zone(7, 7, 16, 16, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
```

Core `ScriptMapgenContext` methods at a glance:

- **Inspect current tile & neighbors**: `ctx:id()`, `ctx:zlevel()`, `ctx:north()` / `east()` / `south()` / `west()` / `above()` / `below()` (neighboring OMT `GameId`s), `ctx:get_rotation()`, `ctx:terrain_at(x, y)`, `ctx:furniture_at(x, y)`, `ctx:trap_at(x, y)`.
- **Mutate terrain, furniture, traps & fields**: `ctx:reset(terrain_id)`, `ctx:set_terrain_id(x, y, id)`, `ctx:set_furniture_id(x, y, id)`, `ctx:set_trap_id(x, y, id)` (typed `set_terrain` / `set_furniture` / `set_trap` also accept `nil` to clear furniture/traps), `ctx:add_field(x, y, field_id, intensity, age_turns)`, `ctx:remove_field(x, y, field_id)`, `ctx:make_rubble(...)`, `ctx:fill_groundcover()`.
- **Place items, fixtures & computers**: `ctx:place_item(x, y, item_id, qty, charges, faction_id)`, `ctx:place_item_group(x1, y1, x2, y2, group_id, chance, faction_id)`, `ctx:set_item_faction(x1, y1, x2, y2, faction)`, `ctx:place_sealed_item(...)`, `ctx:place_liquid(x, y, item_id, charges)`, `ctx:place_vending_machine(...)`, `ctx:place_gas_pump(...)`, `ctx:place_sign(x, y, text, furn_id)`, `ctx:set_graffiti(x, y, text)`, `ctx:place_computer(x, y, name, security, denied_msg, mission_target)` (with `add_computer_option`, `add_computer_failure`, `set_computer_access_handler`, `add_computer_chat_topic`).
- **Spawn monsters & corpses**: `ctx:place_monster(x, y, mon_id, count, friendly, name, mission_target)`, `ctx:place_monster_group(x1, y1, x2, y2, group_id, chance, density, individual, friendly, name, mission_target)`, `ctx:place_corpse(x, y, mon_id, age_days)`.
- **Queue zones & NPCs**: immediate `place_npc` / `place_zone` calls do not exist inside mapgen callbacks. Stage up to **128** requests each via `ctx:queue_zone(x1, y1, x2, y2, zone_type, faction, name, filter)` and `ctx:queue_npc(x, y, template_id, unique_id)`. After the submap transaction commits, **zones publish first, followed by NPCs**; existing `unique_id` values (≤ 256 bytes) are skipped so unique NPCs never duplicate.

---

## Map Updates and Patches

Need to remodel an already-generated overmap tile after a dialogue choice, lever pull, or camp upgrade? Author a `MapgenPatch`.

Register named, reusable one-OMT updates during content loading via `ccb.content.add_update_mapgen` (callable from both Lua and declarative dialogue's `act.update_map("id")`!) or `1..24`-square sub-chunks via `ccb.content.add_nested_mapgen`:

```lua
local ccb = require("ccb")

ccb.content.add_update_mapgen {
    id = "sample_relay_activate_update",
    build = function(layout)
        layout:keep_orientation()
        layout:preserve_tile_contents()
        layout:terrain({ 8, 15 }, { 8, 15 }, "t_metal_floor")
        layout:furniture(11, 11, "f_machinery_electronic")
        layout:place_item_group("tools_electronics", { 9, 10 }, 11, { chance = 100 })
        layout:spawn_npc("sample_scout_npc", 12, 12, { unique_id = "sample_relay_tech" })
    end,
}
```

Methods available on `MapgenPatch` (`layout` inside `build`, or a live object from `ccb.services.mapgen.patch()`):

- **Orientation & pre-clearing**: `keep_orientation()`, `preserve_tile_contents()` (keeps existing furniture, traps, and items when changing terrain), `erase_before_terrain()` (wipes furniture, traps, and items on squares receiving terrain), `clear_items(x1, y1, x2, y2)`.
- **Terrain & furniture** (`x` and `y` accept an integer `0..23` or inclusive `{ min, max }` pair; IDs accept a string or weighted `{ "t_a", { "t_b", weight } }` list): `terrain(x, y, id_or_choices)`, `furniture(x, y, id_or_choices)`.
- **Items & ownership**: `place_item_group(group, x, y, { chance? = 100, repetitions? = 1 })`, `set_faction_owner(faction, x, y)`.
- **Monsters & NPCs**: `spawn_monster(mon_id, x, y, { chance?, repetitions? })`, `spawn_group(group_id, x, y, { repetitions?, pack_size?, mission_target?, name? })`, `spawn_npc(template_id, x, y, { repetitions?, mission_target?, unique_id? })`, `remove_npc(template_id, unique_id)`.
- **Nested stamps**: `stamp_named(nested_id_or_choices, x, y, z?)`, `stamp(other_patch, x, y, { z? = 0, chance? = 100 })`.

### Applying Live Patches

At runtime after `world_ready`, resolve the target tile's `OvermapTileToken` (for example with `ccb.services.overmap.tile_at(abs_omt_coord)`) and choose one of the three `ccb.services.mapgen` runners:

```lua
local ccb = require("ccb")

local function upgrade_outpost_safely(omt_token)
    local tok_res = ccb.services.mapgen.update_token(
        ccb.services.types.id("update_mapgen", "sample_relay_activate_update")
    )
    if not tok_res.ok then
        return tok_res
    end
    return ccb.services.mapgen.apply(omt_token, tok_res.value)
end

local function patch_grating_now(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_grate")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

How the three live runners compare:

| Runner signature | Accepted update argument | Transactional rollback? | Result & best use case |
| --- | --- | --- | --- |
| `mapgen.apply(target, token, opts?)` | Registered `MapgenUpdateToken` only | **Yes** (with preflight safety check) | `ok = true` only when `value.state == "committed"`; failures report `error.state` (`'rejected' \| 'rolled_back' \| 'rollback_failed'`). Best for strict base upgrades where partial edits are unacceptable. |
| `mapgen.run_update(target, update, opts?)` | `MapgenUpdateToken` or ad-hoc `MapgenPatch` | **No** (external NPC/vehicle/zone side effects persist) | `opts` accepts `{ mission?, mission_source?, cancel_on_collision? = true }`; `value` is the runner boolean. Best for ad-hoc `patch()` edits or binding mission targets. |
| `mapgen.schedule_update(target, token, delay, key?)` | Registered `MapgenUpdateToken` only | Runs later via native `UPDATE_MAPGEN` timed event | Requires a positive `TimeDuration` `delay` (processed 1 second after `delay`); `value` returns the scheduled `TimePoint`. Best for delayed construction timers. |

Final chapter — supercharge your workflow with VS Code autocomplete, the in-game Debug Console, live hot-reload, offline save inspection, and automated tests: **[Debug, Reload & Testing](./debugging-and-testing.md)**.
