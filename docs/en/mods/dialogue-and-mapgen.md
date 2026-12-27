---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.dialogue-and-mapgen
title: Dialogue Trees, Lore & Missions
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
translation_source_fingerprint: 5695fb51603f7d9947b7a4c5e4bbf160ebe5145ca586b02d5cff7a08e8150f9a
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

# Dialogue Trees, Lore & Missions

Want to station a scout NPC out in the wasteland who talks over radio, runs persuasion checks, expands randomized lore snippets, records discovered clues into the player's journal, assigns multi-stage mission chains, and upgrades a relay outpost on completion? This chapter ties together **NPC dialogue trees**, **dynamic text snippets and lore journals**, **mission definitions and runtime lifecycle control**, and **quest-linked mapgen patches**.

For spawning NPCs, AI combat orders, faction reputation, and base camps, pair this chapter with **[NPCs, Factions & Camps](npcs-factions-and-camps.md)**; for deep local map-square editing, traps, fields, and full building generation, see **[Local Map Editing & Mapgen](local-map-and-mapgen.md)**. Companion dictionaries: [Dialogue Dictionary](../api/lua/v1/reference/dialogue.md) · [Declarative Dialogue Guide](../api/lua/v1/reference/declarative-dialogue.md) · [NPCs, Factions & Missions Services](../api/lua/v1/reference/services-npcs.md) · [World, Map & Vehicles Services](../api/lua/v1/reference/services-world.md#ccbmapgenapi).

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

-- Define or extend a static topic; insert_before_standard_exits places replies above goodbye
ccb.content.define_dialogue_topic {
    id = "TALK_SAMPLE_TRADER",
    line = ccb.content.text("Clean water is worth more than brass out here. Trading?"),
    insert_before_standard_exits = true,
    replies = {
        {
            text = ccb.content.text("Trade purification tablets for a ration bar."),
            -- "speaker" is the player initiating dialogue; gate reply on carrying tablets
            when = pred.has_item("speaker", "water_purifier"),
            next_topic = "TALK_SAMPLE_TRADER",
            actions = {
                act.remove_items("speaker", "water_purifier"),
                -- transfer_items defaults to count = 1 and debt = 0 cents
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

-- Show radio static over walkie-talkies; otherwise pick uniformly from choices in person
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

-- Hide button when hostile or INT < 9; trial replies route outcomes through success and failure
local persuade_reply = {
    text = ccb.content.text("Trust me — lend me your spare filter core."),
    show_when = pred.all({
        pred.negate(pred.actor_state("interlocutor", "hostile")),
        pred.minimum_attribute("speaker", "intelligence", 9),
    }),
    -- difficulty = 30 sets the persuasion check parameter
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

-- Supplying text_translation = {} marks the button label for gettext extraction
local filter_response = {
    text = "Can you spare a purification filter?",
    text_translation = {},
    -- condition runs in a read-only phase: inspect flags here without mutating world state
    condition = function(ctx)
        return not ctx:evaluate_conditional("sample_gave_filter")
    end,
    -- on_action runs in a writable phase once selected; grant typed GameId on trial success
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
-- Register dynamic topic; wrap each source string in ccb.services.translate inside functions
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
        -- Jumping to TALK_DONE closes the dialogue UI immediately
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

-- Append a jump into our custom topic onto vanilla friendly NPC conversations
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

## Text Snippets and Lore Journal

Worldbuilding comes alive through scattered terminal logs, flyers, and rumors. CCB separates **tag expansion and snippet lookup** (`ccb.services.snippets`) from **tracking which lore entries the player has discovered** (`ccb.services.lore`).

### Looking Up and Expanding Snippets

During `main.lua` bootstrap, register a custom snippet category with `ccb.content.SnippetCategory` — mixing identified entries (trackable as lore) with anonymous weighted flavor lines:

```lua
local ccb = require("ccb")

-- Register "<relay_log>" so any expanded string containing "<relay_log>" substitutes an entry
local logs = ccb.content.SnippetCategory { id = "<relay_log>" }
logs:entry({
    id = "relay_log_01",
    name = ccb.content.text("East Relay Log #01"),
    text = ccb.content.text("Valve 3 sealed before the storm; spare filter cores locked in North Rack."),
    -- weight defaults to 1; setting 2 doubles selection probability
    weight = 2,
    on_examine = "sample_on_examine_relay_log",
})
logs:text(ccb.content.text("Acid rain smeared the ink, leaving only half a radio frequency."), 1)
ccb.content.add(logs)
```

At runtime, call `ccb.services.snippets` to inspect entries by ID, pick random category entries, or recursively expand `<tag>` placeholders:

```lua
local ccb = require("ccb")
local snippets = ccb.services.snippets

-- Confirm the category exists, then expand tags using this Mod's isolated RNG stream
if snippets.has_category("<relay_log>") then
    local line = snippets.expand("The terminal flickers with an archived note: <relay_log>")
    ccb.services.message(line)

    -- random_named picks only from entries carrying a stable id, returning { id, text, name? }
    local entry = snippets.random_named("<relay_log>")
    if entry then
        ccb.services.messages.add("Recovered [" .. entry.id .. "]: " .. entry.text, "info")
    end
end
```

Key `ccb.services.snippets` and `text.expand_for` methods:

- **Presence & exact lookup**: `snippets.has_category(category)` and `snippets.has(id)` return booleans; `snippets.get(id)` returns `{ id = string, text = string, name? = string }` (or `nil` if unknown).
- **Mod-isolated RNG expansion (recommended for UI & flavor)**: `snippets.expand(text)`, `snippets.random(category)`, and `snippets.random_named(category)` draw from your Mod's private RNG seed so flavor rolls never perturb combat or loot spawns.
- **Shared native RNG expansion**: `snippets.native_expand(text)`, `snippets.native_random(category)`, and `snippets.native_random_id(category)` (returns `"null"` when empty) advance the shared game RNG inside live runtime callbacks.
- **Expanding snippet tags and talker tags together**: call `ccb.services.text.expand_for(text, speaker_handle, interlocutor_handle, item_id?, context?, fallback_to_avatar?)` when a string mixes `<snippet_tag>` with `<u_name>` or `<npc_name>`.

### Recording and Checking Known Lore

Identified snippets double as collectible lore entries in the player's journal. Use `ccb.services.lore` to record discoveries when a player reads a terminal or hears a secret — and gate follow-up dialogue branches on whether the player already knows that clue:

```lua
local ccb = require("ccb")
local lore = ccb.services.lore

-- Record an identified snippet into the avatar's lore journal inside a writable callback
local function unlock_relay_clue()
    local clue_id = "relay_log_01"
    if not ccb.services.snippets.has(clue_id) then
        return
    end
    if not lore.knows_snippet(clue_id) then
        -- remember_snippet returns true only the first time the player learns this ID
        local newly_added = lore.remember_snippet(clue_id)
        if newly_added then
            local all_known = lore.known_snippets()
            ccb.services.messages.add(
                string.format("New lore recorded! Total entries known: %d.", #all_known),
                "good"
            )
        end
    end
end
```

`ccb.services.lore` API summary:

- `lore.knows_snippet(id)`: read-only safe; returns `true` if the player has recorded `id`.
- `lore.remember_snippet(id)`: **requires a writable callback** and an existing identified snippet ID (or `"null"` sentinel; unknown IDs throw an argument error). Records the entry and returns `true` if newly learned, or `false` if already known.
- `lore.known_snippets()`: read-only safe; returns a `1..N` array of all snippet ID strings currently known by the player.

---

## Mission Chains and Lifecycle

To give players tracked objectives in the Missions UI (`M`), overmap target markers, deadlines, reward previews, and automatic follow-up chains, pair load-time `MissionDefinition` builders (or `define_mission`) with runtime `ccb.services.missions`.

### Defining Missions and Phase Handlers

In `main.lua`, construct a `MissionDefinition` with `ccb.content.Mission`, attach `ccb.runtime.handler` callbacks for start/finish/fail phases, and register it via `ccb.content.add`:

```lua
local ccb = require("ccb")

-- Completion callback receives MissionPhasePayload and grants the actual item rewards
ccb.runtime.handler("sample_relay_mission_finish", function(payload)
    if not payload.character or not payload.character:is_valid() then
        return
    end
    -- Deliver 2 filter cores via receive_item so full pockets safely spill at the player's feet
    ccb.services.inventory.receive_item(
        payload.character,
        ccb.services.types.id("item", "sample_filter_core"),
        2
    )
    ccb.services.messages.add("Relay filter mission completed!", "good")
end, 1)

-- Build mission type: value is denominated in cents (250000 cents = $2,500 reward valuation)
local relay_mission = ccb.content.Mission {
    id = "MISSION_SAMPLE_RELAY_FILTERS",
    name = ccb.content.text("Recover Relay Filter Cores"),
    description = ccb.content.text("Bring 2 purification filter cores back to the relay scout."),
    goal = "MGOAL_FIND_ITEM",
    item = "sample_filter_core",
    item_count = 2,
    difficulty = 2,
    value = 250000,
    followup = "MISSION_SAMPLE_RELAY_BOOT",
}

-- Configure origins, random deadline range in turns (43200..86400 = 12..24 hours), UI reward preview, and finish handler
relay_mission:origin("ORIGIN_SECONDARY")
    :deadline(43200, 86400)
    :dialogue("offer", "The purifier pump needs two filter cores. Can you track some down?")
    :dialogue("inquire", "Any luck finding those two filter cores?")
    :dialogue("success", "Right on time — the clean-water pump is back online!")
    :reward(2, "sample_filter_core")
    :finish_with("sample_relay_mission_finish")

ccb.content.add(relay_mission)
```

`MissionDefinition` methods and declarative `ccb.content.define_mission`:

- **Builder methods on `MissionDefinition`**:
  - `:origin(origin_enum)`: adds an origin enum (`"ORIGIN_OPENER_NPC"`, `"ORIGIN_SECONDARY"`, etc.).
  - `:dialogue(phase, text)`: sets mission dialogue lines for `'describe'`, `'offer'`, `'accepted'`, `'rejected'`, `'advice'`, `'inquire'`, `'success'`, `'success_lie'`, and `'failure'`.
  - `:reward(count, item_id, quantity_variable?)`: declares reward preview metadata for the Missions UI (grant the actual items inside `:finish_with` or declarative `finish.item_rewards`).
  - `:deadline(min_turns, max_turns?)` or `:dynamic_deadline(handler_id)`: sets a fixed/ranged turn deadline or computes one dynamically.
  - `:start_with(handler_id)`, `:finish_with(handler_id)`, `:fail_with(handler_id)`: phase callbacks receive `MissionPhasePayload` (`mission` `MissionToken`, `mission_type` `GameId`, `phase` `'start'|'success'|'failure'`, `character` `GameHandle`, and optional `giver` `GameHandle`).
  - `:complete_when(handler_id)` and `:place_when(handler_id)`: `complete_when` switches `goal` to `"MGOAL_CONDITION"` and evaluates your boolean predicate callback.
  - **Chained quests**: setting `followup = "NEXT_MISSION_ID"` automatically chains into the next mission when the current one succeeds!
- **Declarative `*.data.lua` alternative**: call `ccb.content.define_mission(options)` to declare `item_rewards`, overmap `target` reveal rules, and `map_updates` directly inside `start`, `finish`, and `failure` tables.

### Assigning Advancing and Completing Missions

Beyond dialogue's `act.assign_mission`, any terminal, item, or event callback can reserve, assign, retarget, advance, and complete missions programmatically through `ccb.services.missions`:

```lua
local ccb = require("ccb")
local missions = ccb.services.missions
local types = ccb.services.types

local function assign_or_advance_relay_mission(avatar, target_omt_pos)
    if not avatar or not avatar:is_valid() then return end
    local m_id = types.id("mission", "MISSION_SAMPLE_RELAY_FILTERS")

    -- Check whether the player already holds an active instance of this mission
    local active_check = missions.has_active(avatar, m_id)
    if not active_check.ok then return end

    if not active_check.value then
        -- Step 1: reserve an instance to obtain a generation-checked MissionToken (nil = no NPC giver)
        local reserved = missions.reserve(m_id, nil)
        if not reserved.ok then return end
        local token = reserved.value.token

        -- Step 2: assign to the player, select as active HUD target, and pin an abs_omt map marker
        if token:is_valid() and missions.assign(avatar, token).ok then
            missions.select(avatar, token)
            missions.set_target(avatar, token, target_omt_pos)
        end
        return
    end

    -- Otherwise inspect active missions, advance step progress, and complete once goal is met
    local page = missions.active(avatar, { limit = 32 })
    for _, snap in ipairs(page.items) do
        if snap.id == m_id and snap.token:is_valid() then
            missions.step_complete(avatar, snap.token, 1)
            local done = missions.is_complete(avatar, snap.token)
            if done.ok and done.value then
                -- complete honors goal checks unless the optional force boolean is true
                missions.complete(avatar, snap.token, false)
            end
        end
    end
end
```

`ccb.services.missions` lifecycle overview (for NPC mission offer pools see `ccb.services.npcs.missions.*` and **[NPCs, Factions & Camps](npcs-factions-and-camps.md)**):

- **Reserving & assigning**:
  - `missions.reserve(mission_id, npc_id?)` (or `missions.reserve_random(enums.value("MissionOrigin", "ORIGIN_SECONDARY"), abs_omt_pos, npc_id?)`): creates a `'reserved'` instance returning `CcbMissionSnapshot` (`value.token` is a `MissionToken`); call `missions.cancel(token)` if you decide not to assign a reserved token.
  - `missions.assign(owner, token)` and `missions.select(owner, token)`: assign to a character and highlight it as the selected mission.
  - `missions.set_target(owner, token, abs_omt_pos)` and `missions.set_deadline(token, time_point?)`: update overmap marker coordinates or deadline timestamps.
- **Querying state**:
  - `missions.has_active(owner, mission_id)`, `missions.selected(owner)`, and `missions.get(token)` return `CcbResult`.
  - `missions.active(owner, { offset?, limit? })` and `missions.list(owner, { offset?, limit?, status? })` return bounded page tables (`page.items`, `page.has_more`); `missions.definitions(options?)` and `missions.definition(mission_id)` inspect definitions.
- **Advancing & wrapping up**:
  - `missions.step_complete(owner, token, step)` and `missions.is_complete(owner, token, npc_id?)`: advance step counters and test native goal completion.
  - `missions.complete(owner, token, force?)` vs `missions.finish(owner, token)`: `complete` checks goal satisfaction (unless `force = true`), while `finish` wraps up immediately as succeeded without re-querying goal checks; use `missions.fail(owner, token)` or `missions.abandon(owner, token)` for failure or abandonment.

---

## Quest-Linked Mapgen and Live Patches

Missions and NPCs shine brightest when anchored to custom locations that evolve as quests progress — such as spawning a wilderness relay cabin with a scout NPC, then upgrading its broken machinery once the filter mission completes.

Every **Overmap Terrain tile (`OMT`)** expands to **`24×24` local squares** (`x = 0..23`, `y = 0..23`). Below are the three mapgen integration patterns most commonly paired with quests and dialogue; for a full dedicated guide to tile-level terrain/furniture/field editing and architectural mapgen, see **[Local Map Editing & Mapgen](local-map-and-mapgen.md)**.

### Palettes and ASCII Cabins

During `main.lua` bootstrap (before `world_ready`), map single-character glyphs via `ccb.services.mapgen.register_palette` and overlay an `8×6` cabin onto open `field` tiles with `ccb.services.mapgen.define`:

```lua
local ccb = require("ccb")

-- Register a bootstrap palette mapping ASCII glyphs to walls, console furniture, and an 80% tool rack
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

-- primary = false overlays the cabin onto generated vanilla "field" tiles at offset (8, 9)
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

### Procedural Rooms and Staged NPCs

When layout or NPC placement depends on procedural rules, attach a `ccb.runtime.handler` via `ccb.services.mapgen.on_postprocess` (or `on_generate`):

```lua
local ccb = require("ccb")

-- Mapgen callbacks run in a transactional sandbox: errors roll back all tiles and ordinary services writes are locked
ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    -- Always roll deterministic context RNG; build a 12x12 metal outpost on 1 in 5 field tiles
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
    ctx:set_furniture_id(11, 11, "f_console")
    ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")

    -- Stage zones and unique NPCs via queue_* (max 128 each); unique_id prevents duplicate scouts
    ctx:queue_zone(7, 7, 16, 16, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
    ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
end, 1)

ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

### Live Map Updates from Quests and Dialogue

Register reusable named updates at load time with `ccb.content.add_update_mapgen` — callable from dialogue's `act.update_map("sample_relay_activate_update")`, declarative mission `map_updates`, and live Lua callbacks alike:

```lua
local ccb = require("ccb")

-- Register a reusable 1-OMT update that powers up machinery and spawns a relay technician
ccb.content.add_update_mapgen {
    id = "sample_relay_activate_update",
    build = function(layout)
        -- Preserve OMT rotation and keep existing items/furniture when updating floor terrain
        layout:keep_orientation()
        layout:preserve_tile_contents()
        layout:terrain({ 8, 15 }, { 8, 15 }, "t_metal_floor")
        layout:furniture(11, 11, "f_machinery_electronic")
        layout:place_item_group("tools_electronics", { 9, 10 }, 11, { chance = 100 })
        layout:spawn_npc("sample_scout_npc", 12, 12, { unique_id = "sample_relay_tech" })
    end,
}
```

At runtime after `world_ready`, resolve an `OvermapTileToken` (via `ccb.services.overmap.tile_at(abs_omt_coord)`) and run the update transactionally with `mapgen.apply`, dynamically with `mapgen.run_update`, or on a timer with `mapgen.schedule_update`:

```lua
local ccb = require("ccb")

-- Strict transactional runner: preflights collisions and rolls back cleanly on failure
local function upgrade_outpost_safely(omt_token)
    local tok_res = ccb.services.mapgen.update_token(
        ccb.services.types.id("update_mapgen", "sample_relay_activate_update")
    )
    if not tok_res.ok then
        return tok_res
    end
    return ccb.services.mapgen.apply(omt_token, tok_res.value)
end

-- Ad-hoc runtime patch: build a live MapgenPatch clearing fixtures before laying grate flooring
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

Next chapter — supercharge your workflow with VS Code autocomplete, the in-game Debug Console, live hot-reload, offline save inspection, and automated tests: **[Debug, Hot-Reload & Testing](debugging-and-testing.md)**.
