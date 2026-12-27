---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.dialogue-and-missions
title: Dialogue & Missions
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
translation_source_fingerprint: 166add9fbe0d360c9697a7b288381c9f857cc0a4d6119befd27bd93ad58b028a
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

# Dialogue, Factions & Missions

NPC interaction in CCB is built around four connected layers: **topic state-machine resolution**, **speech trials and opinion shifts**, **per-player mission lifecycles**, and **faction reputation with basecamp management**. This manual explains how the dialogue engine evaluates topics, when to choose declarative rules versus runtime Lua callbacks, and how to wire missions, factions, and basecamps safely for singleplayer and co-op.

---

## How Dialogue Resolution Works

Whenever a player speaks with an NPC, talking monster, computer console, or radio contact, the engine opens a generation-tracked dialogue session and evaluates the active topic ID (such as `"TALK_STRANGER_NEUTRAL"`) through a deterministic pipeline:

1. **Candidate response generation**: Evaluates all registered responses (including extensions from downstream Mods) in registration order, running read-only predicates to hide unavailable choices.
2. **Entry effects & line rendering**: Executes writable topic-entry hooks (`on_enter` or `speaker_effects`), then resolves the NPC's `line` / `dynamic_line` and final response labels.
3. **Selection & transition**: When the player picks a response, the engine rolls any configured speech or skill `trial`, runs the winning branch's writable `actions` / `on_action`, applies NPC `opinion` deltas and hostility checks, and transitions to the next `topic` (`"TALK_NONE"` refreshes the current topic in place; `"TALK_DONE"` closes the dialogue window).

### Speaker vs Interlocutor

> [!IMPORTANT]
> Two participant names appear across every dialogue API—never swap them:
> - **`speaker` = the player character initiating the conversation** (native `alpha` / `u`).
> - **`interlocutor` = the entity being spoken to** (native `beta` / `npc`—an NPC, monster, computer terminal, or radio partner).
>
> Rewarding the player uses `ctx:grant_item_to_speaker(...)`, whereas checking a buff on the NPC uses `ctx:has_interlocutor_effect(...)`. In multiplayer co-op there is no hidden global player; `speaker` always identifies the exact player participating in that conversation.

### Static vs Dynamic Topics

CCB provides two complementary dialogue authoring layers across its load stages:

| Approach | Load Stage & Entrypoint | Best For & Key Rules |
| --- | --- | --- |
| Declarative dialogue rules | `ccb.content.define_dialogue_topic` inside `*.data.lua` | Large dialogue trees, native conversation actions, inventory-scanning repeat replies, and Mod-ordered topic merging via `dialogue_predicates` and `dialogue_actions`. |
| Runtime scripted topics | `ccb.dialogue.register_topic` & `extend_topic` inside `main.lua` | Live Lua callbacks reading `ccb.state`, querying `ccb.services`, or driving `PlatformDialogueContext`. **Never register the same topic ID in both `register_topic` and low-level `runtime.dialogue_topic`.** |

Translation extraction rule for `ccb.dialogue`: static strings in `register_topic` and `extend_topic` stay literal unless you attach an explicit `text_translation = {}`, `false_text_translation = {}`, or `dynamic_line_translation = {}` marker table (empty for default gettext context, or `{ context = "..." }`). Inside a `dynamic_line` callback function, translate each fixed phrase separately via `ccb.services.translate("...")` and concatenate dynamic numbers with `..` so gettext keys remain stable.

---

## Declarative Dialogue Topics

During ordered `*.data.lua` loading, `ccb.content.define_dialogue_topic` either creates a new topic or appends replies onto an existing topic of the same ID (unless `replace_native_replies = true` is explicitly set).

### Dynamic & Conditional Lines

The `line` field (`StaticDialogueLine`) on `define_dialogue_topic` accepts seven composable structures beyond plain strings:

```lua
local ccb = require("ccb")
local content = ccb.content
local pred = content.dialogue_predicates

-- Branch NPC greeting in *.data.lua depending on whether the conversation is over radio
content.define_dialogue_topic {
    id = "MY_TALK_WATER_TECH",
    line = {
        when = pred.conversation_state("radio"),
        yes = "[Radio static] Relay telemetry is green. Go ahead.",
        no = {
            -- In person, pick uniformly between a speaker-gendered greeting and a joined status line
            choices = {
                content.gendered_line("Welcome to the pumping station, friend.", { "speaker" }),
                { joined = { "Primary filters are stable. ", "Line pressure looks good." } },
            },
        },
    },
}
```

Supported `StaticDialogueLine` forms and `on_enter` rules:

- **Plain, localized & gendered lines**: Pass a string, `content.text(...)`, or `content.gendered_line(text, { "speaker", "interlocutor" })` for grammatical gender agreement.
- **Random & joined lines**: `{ choices = { line1, line2, ... } }` picks one entry using the native dialogue RNG; `{ joined = { line1, line2, ... } }` concatenates pieces in order.
- **Conditional, special & handler lines**: `{ when = predicate, yes = line, no = line }` branches live; `{ special = "hint" | "consume_reason" | "list_faction_camp_sites" }` invokes built-in generators; `{ handler = "my_line_fn" }` calls a registered runtime string handler.
- **Entry rules (`on_enter`)**: Accepts `StaticDialogueEntryRule[]` entries supporting `when`, `once = "marker_key"` (automatically persists a once-per-speaker marker under the primary topic ID), `actions`, `opinion`, and `mission_opinion`.

### Predicates & Combinators

`ccb.content.dialogue_predicates` is available during ordered data loading and builds type-checked condition trees without brittle string expressions:

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

ccb.content.define_dialogue_topic {
    id = "MY_TALK_WATER_TECH",
    -- Place extension replies above "Goodbye." so multiple Mods never bury this option
    insert_before_standard_exits = true,
    replies = {
        {
            text = "I brought spare purifier cartridges and a wrench.",
            -- Short-circuit AND: requires face-to-face talk, >= 2 water_purifier on the player (speaker), and INT >= 9
            when = pred.all({
                pred.negate(pred.conversation_state("radio")),
                pred.has_inventory("speaker", "water_purifier", 2),
                pred.minimum_attribute("speaker", "intelligence", 9),
            }),
            next_topic = "MY_TALK_TECH_REWARD",
        },
    },
}
```

`dialogue_predicates` categories (`role` is `"speaker"` or `"interlocutor"`):

- **Logical combinators & custom predicates**:
  - `pred.all({ p1, p2, ... })`: Short-circuit logical AND across an ordered list.
  - `pred.any({ p1, p2, ... })`: Short-circuit logical OR across an ordered list.
  - `pred.negate(p)`: Logical NOT; `pred.any_equal({ v1, v2, ... })`: true when at least two evaluated string/variable values match.
  - `pred.handler(handler_id)`: Calls a runtime predicate handler receiving a read-only dialogue context.
- **Traits, flags, gear, inventory & effects**:
  - `pred.has_trait(role, id)`, `pred.has_any_trait(role, { id1, id2 })`, `pred.has_flag(role, flag_id)`, `pred.wears(role, item_id)`.
  - `pred.has_item(role, item_id)`: True when carrying at least 1 item or 1 charge.
  - `pred.has_inventory(role, item_id, count?, charges?)`: Applies native count and charge-counted inventory rules.
  - `pred.has_effect(role, effect_id, intensity?, body_part?)`: Checks active status effects and optional minimum intensity.
- **Actor, conversation & mission state**:
  - `pred.actor_state(role, state)`: Checks 20 native states including `'following'`, `'friendly'`, `'hostile'`, `'available'`, `'has_weapon'`, `'outside'`, `'is_avatar'`, `'is_npc'`, `'can_see'`, `'deaf'`, `'mission_complete'`, `'mission_incomplete'`, and `'offers_skill_training'`.
  - `pred.conversation_state(state)`: Checks `'daylight'`, `'has_speaker'`, `'radio'`, `'has_reason'`, or `'mission_offers_generic_rewards'`.
  - `pred.minimum_attribute(role, attr, min)`: Tests `'strength'`, `'dexterity'`, `'intelligence'`, or `'perception'`.
  - `pred.has_mission(mission_id)`, `pred.assigned_missions(min, max?)`, and `pred.available_missions(role, min, max?)`.
- **Variable references (`StaticDialogueVariable`)**: Wherever a `StaticDialogueStringValue` is accepted, you can pass either a literal string or `{ scope = "speaker"|"interlocutor"|"global"|"conversation"|"indirect", key = "var_name", fallback = "" }`.

### Actions, Trials & Opinions

Each `StaticDialogueReply` supports speech or skill checks (`trial`) with separate `success` and `failure` outcomes powered by `ccb.content.dialogue_actions`:

```lua
local ccb = require("ccb")
local act = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "MY_TALK_TECH_REWARD",
    line = "Those cartridges will keep the pump alive. What do you need?",
    replies = {
        {
            text = "[Persuade] Unlock the relay storeroom for my crew.",
            -- Roll a base-45 persuasion trial and split into success/failure outcomes and opinion deltas
            trial = { kind = "persuade", difficulty = 45 },
            success = {
                next_topic = "TALK_DONE", opinion = { trust = 2, value = 1 },
                actions = {
                    -- Hand 2 purifiers from player to NPC, run the registered OMT map update, and log feedback
                    act.transfer_items("water_purifier", 2),
                    act.update_map("my_upd_unlock_relay"),
                    act.notify_player("The technician unbolts the relay gate!", "good"),
                },
            },
            failure = { next_topic = "TALK_DONE", opinion = { trust = -1, anger = 1 } },
        },
    },
}
```

Key trial, action, and reply capabilities:

- **Trial kinds (`trial.kind`)**: `'none'`, `'lie'`, `'persuade'`, `'intimidate'`, `'skill_check'` (requires `skill = "mechanics"`, etc.), or `'condition'` (uses a `when` predicate). `modifiers = { { score = "...", scale = ... } }` adds native trial modifiers.
- **`dialogue_actions` categories**:
  - **Items & effects**: `transfer_items(id, count?, debt?)`, `remove_items(role, id)`, `give_equipment(allowance)`, `purchase_pet(mon_id, { cost, count, pacified, name })`, `add_effect(role, id, { turns, permanent, body_part, intensity, force })`, `remove_effects(role, ids, body_part?)`, and `replace_mutation(role, id, variant?)`.
  - **Missions, factions & map updates**: `offer_mission(id)`, `assign_mission(id, deadline?)`, `finish_mission(id, { success = true } | { step = N })`, `adjust_faction_trust(amount)`, `set_ally_rule(rule, enabled)`, and `update_map(update_id, terrain?)`.
  - **Variables, notifications & branching**: `set_actor_value`, `clear_actor_value`, `record_turn`, `record_time`, `set_string`, `set_translated_string`, `notify_player(msg, severity?)`, `set_first_topic`, `open_conversation`, `conditional(when, then_actions, else_actions?)`, and `handler(id)`.
  - **Built-in native action strings (`StaticDialogueNativeAction`)**: Mix built-in strings directly inside `actions`, such as `"start_trade"`, `"follow"`, `"stop_following"`, `"assign_guard"`, `"give_aid"`, `"start_camp"`, `"basecamp_mission"`, `"hostile"`, `"flee"`, or `"end_conversation"`.
- **Alternate labels, switch blocks & repeat replies**: Use `text_when` + `false_text` to swap button labels, `switch = true` + `default = true` to display only the first matching branch, and `repeat_replies` to generate one reply per matching item or item category in either participant's inventory. See the full catalog in the [Declarative Dialogue Reference](../reference/declarative-dialogue.md).

---

## Runtime Scripted Dialogue

When conversation text or effects depend on `ccb.state` tables, live domain service snapshots, or custom Lua control flow, register or extend topics in `main.lua` via `ccb.dialogue`.

### Registering Dynamic Topics

Write your writable action callback first, then wire it into `ccb.dialogue.register_topic`:

```lua
local ccb = require("ccb")
local services = ccb.services

local function bargain_for_water(ctx)
    -- Roll a difficulty-45 persuasion check (advances shared RNG inside writable on_action)
    if ctx:roll_trial("PERSUADE", 45, "speech") then
        -- Grant clean water to the speaking player (drops at feet if full) and record a per-player claim flag
        ctx:grant_item_to_speaker(services.types.id("item", "water_clean"))
        ctx:set_speaker_variable_string("relay_water_claimed", "yes")
    else
        ctx:end_interlocutor_conversation()
    end
end
```

Attach `bargain_for_water` to `MY_TALK_RELAY_HUB` and compose live translated fragments inside `dynamic_line`:

```lua
ccb.dialogue.register_topic {
    id = "MY_TALK_RELAY_HUB",
    dynamic_line = function(ctx)
        -- trial_chance previews percentage odds read-safely without consuming RNG; translate static phrases separately
        local chance = ctx:trial_chance("PERSUADE", 45, "speech")
        return services.translate("Filters stable. Active assignments: ")
            .. tostring(ctx:assigned_mission_count())
            .. services.translate(" | Persuade chance: ") .. tostring(chance) .. "%"
    end,
    responses = {
        {
            -- text_translation = {} opts static text into gettext extraction; TALK_NONE refreshes the current topic
            text = "[Persuade] Request an emergency water ration.", text_translation = {},
            topic = "TALK_NONE", on_action = bargain_for_water,
            success_opinion = { trust = 2, value = 1 },
            condition = function(ctx)
                return ctx:speaker_variable_string("relay_water_claimed") ~= "yes"
            end,
        },
        { text = "Let's trade supplies.", text_translation = {}, topic = "TALK_NONE",
          on_action = function(ctx) ctx:start_trade() end },
        { text = "Goodbye.", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

Descriptor options and execution order on `register_topic`:

- **Static array or dynamic generator for `responses`**: Pass either a table array or `function(ctx) return { ... } end`. Query engine quotas at any time via `ccb.dialogue.limits()` (`topics`, `extensions`, `responses_per_topic`, `id_bytes = 256`, `text_bytes = 4096`).
- **`on_enter` vs `speaker_effects`**: Both run in the writable speaker-effect stage right after response generation; **`speaker_effects` takes precedence over `on_enter`** if both are set and accepts an ordered array of functions. Persist any one-time guard explicitly on the intended actor.
- **Three-step response selection order**:
  1. `on_action(ctx, trial_success)` runs in the writable effect stage before opinion and hostility checks (return values are ignored).
  2. `success_opinion` (`trust`, `fear`, `value`, `anger`, `owed`, `sold`) and `success_consequence` (`'none'|'hostile'|'helpless'|'action'`) apply.
  3. `on_select(ctx)` runs last and may return a topic string or `{ topic = "..." }` **to dynamically override the next topic** (`nil` keeps the descriptor's `topic`, which defaults to `"TALK_NONE"`).
- **Alternate response text**: Combine `text_condition`, `false_text`, and `false_text_translation = {}` to toggle button text without duplicating responses.

### Extending Existing Topics

To inject a custom option into a vanilla NPC topic such as `"TALK_STRANGER_NEUTRAL"` or `"TALK_FRIEND"` without replacing existing dialogue, always use `ccb.dialogue.extend_topic`:

```lua
local ccb = require("ccb")

-- Append an entry onto vanilla TALK_STRANGER_NEUTRAL without overwriting existing replies
ccb.dialogue.extend_topic {
    id = "TALK_STRANGER_NEUTRAL",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "Do you know how the cleanwater relays are holding up?",
            text_translation = {},
            topic = "MY_TALK_RELAY_HUB",
            condition = function(ctx)
                -- Guard against radio calls or detached computer sessions lacking live participants
                return ctx:has_speaker() and ctx:has_interlocutor() and not ctx:by_radio()
            end,
        },
    },
}
```

- **`insert_before_standard_exits = true`**: Inserts your responses above standard exit choices ("Goodbye.") so they remain visible even when multiple Mods extend the same vanilla menu.
- **Participant guards**: Conversations can be opened over radio or against non-creature computer talkers; checking `ctx:has_speaker()`, `ctx:has_interlocutor()`, and `not ctx:by_radio()` prevents invalid assumptions.

### Dialogue Context Methods

`PlatformDialogueContext` is strictly callback-scoped (its `ctx:generation()` advances as the session steps—**never cache `ctx` outside a callback**). Methods divide cleanly into **read-safe anywhere** versus **writable callbacks only** (`on_action`, `on_enter`, `speaker_effects`):

| Category | Core Methods | Stage Rules & Behavior |
| --- | --- | --- |
| Session & framing | `ctx:valid()`, `generation()`, `topic()`, `topic_item()`, `by_radio()`, `has_reason()`, `reason()` | **Read-safe**. Verifies context liveness, radio contact state, current item ID string, and dialogue reason string. |
| Participants & effects | `ctx:has_speaker()`, `has_interlocutor()`, `speaker()`, `interlocutor()`, `interlocutor_at_safe_space()`, `has_interlocutor_effect(effect_id)` | **Read-safe**. `speaker()` and `interlocutor()` return a live `GameHandle` for creatures/items/vehicles or a detached snapshot (`CcbDetachedDialogueParticipant`) for computers and zones. |
| Trials & text expansion | `ctx:trial_chance(kind, diff, skill?)`, `roll_trial(kind, diff, skill?)`, `expand_text(text, item_id?)`, `gendered_text(text, roles)` | `trial_chance`, `expand_text`, and `gendered_text` are read-safe during rendering; `roll_trial` advances the shared RNG and returns boolean success. |
| Dialogue & actor variables | `ctx:get(k)`, `get_string(k)`, `get_number(k)`, `speaker_variable_string(k)`, `interlocutor_variable_string(k)`, `evaluate_conditional(k)` | **Read-safe**. Mutators `set(k, v)`, `remove(k)`, `set_conditional(k, bool)`, `set_speaker_variable_string`, and `set_interlocutor_variable_string` require a **writable callback**. |
| Trade, items & pets | `ctx:start_trade()`, `grant_item_to_speaker(item_id)`, `offer_item_to_interlocutor(use_item)`, `purchase_pet(mon_id, opts?)` | **Writable `on_action` only**. `grant_item_to_speaker` takes a typed `GameId<item>` (adding or dropping at feet with native popup feedback); `start_trade` queues properly for remote co-op players. |
| Mission wrap-up & exit | `ctx:assigned_mission_count()`; writable: `succeed_selected_mission()`, `fail_selected_mission()`, `clear_selected_mission()`, `end_interlocutor_conversation()` | `assigned_mission_count` is read-safe; the four mutators run native TALK mission wrap-up (including NPC opinion and faction reputation shifts) or close the conversation in `on_action`. |

Full signatures are documented in the [Dialogue API Reference](../reference/dialogue.md).

---

## Mission Lifecycle & API

CCB separates **static mission definitions** (`MissionDefinition`, registered during content loading) from **live per-player mission instances** (identified by `MissionToken` and managed through `CcbMissionsApi` on `ccb.services.missions`).

### Mission Origins & Callbacks

In `main.lua`, `ccb.content.Mission` defines mission goals, origins, UI reward previews, and start/success/failure Lua handlers (for purely declarative missions with inline `followup`, `deadline`, `map_updates`, and 9-slot `dialogue` tables in `*.data.lua`, use `ccb.content.define_mission`):

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_cell_mission_start", function(payload)
    -- Message only the player who accepted the mission so co-op peers are not spammed
    services.characters.add_msg_if_player(payload.character, "%s", "Relay coordinates logged. Bring a battery cell.")
end, 1)

ccb.runtime.handler("my_cell_mission_finish", function(payload)
    -- Verify the mission owner handle is still live before granting 3 clean water portions
    if payload.character and payload.character:is_valid() then
        services.inventory.give(payload.character, services.types.id("item", "water_clean"), 3)
    end
end, 1)
```

Once the phase handlers are registered, build `content.Mission` and attach reward metadata and lifecycle hooks:

```lua
local m = ccb.content.Mission {
    id = "my_deliver_cell",
    name = "Deliver Purification Cell",
    description = "Carry a capacitor battery cell to the outer cleanwater relay.",
    -- value is mission reward worth in cents (1500 cents = $15.00); item_count defaults to 1
    goal = "MGOAL_FIND_ITEM", difficulty = 2, value = 1500,
    origins = { "ORIGIN_SECONDARY" }, item = "battery", item_count = 1,
}
-- :reward declares UI preview metadata only; actual items are granted in :finish_with
m:reward(3, "water_clean")
m:start_with("my_cell_mission_start")
m:finish_with("my_cell_mission_finish")
ccb.content.add(m)
```

Key `MissionDefinition` fields and callback rules:

- **Goals (`goal`) & item counts**: Common native goal enums include `"MGOAL_FIND_ITEM"` (`item_count` **defaults to `1`**), `"MGOAL_GO_TO_TYPE"`, `"MGOAL_KILL_MONSTER"`, `"MGOAL_KILL_MONSTER_SPEC"`, `"MGOAL_ASSASSINATE"`, and `"MGOAL_CONDITION"` (paired with a `complete_when` predicate in `define_mission`).
- **Origins & follow-up chains**: `origins` lists native enums such as `"ORIGIN_OPENER_NPC"`, `"ORIGIN_SECONDARY"`, or `"ORIGIN_COMPUTER"`. In `define_mission`, `followup = "next_mission_id"` chains multi-part questlines automatically, and `deadline` sets fixed or `[min, max]` completion windows.
- **`:reward(count, item_id, quantity_variable?)`**: Declares **UI and query preview metadata only**; grant the actual reward items inside `:finish_with` (or `finish.item_rewards` in `define_mission`).
- **Phase payload (`MissionPhasePayload`)**: `:start_with`, `:finish_with`, and `:fail_with` receive `{ mission = MissionToken, mission_type = GameId, phase = "start"|"success"|"failure", character = GameHandle, giver = GameHandle? }`.

### Assigning & Advancing Missions

To issue a mission from Lua through `ccb.services.missions` (`CcbMissionsApi`), follow the four-step lifecycle: **`reserve` → `assign` → `set_target` / `set_deadline` → `select`**:

```lua
local ccb = require("ccb")
local services = ccb.services

local function assign_relay_mission(speaker, target_omt, npc_giver_id)
    -- Mission logs are isolated per player; verify the explicit speaker handle and skip duplicates
    if not speaker or not speaker:is_valid() then return false end
    local m_id = services.types.id("mission", "my_deliver_cell")
    if services.missions.has_active(speaker, m_id).value == true then return false end

    -- Step 1: reserve an instance and verify res.ok before reading MissionToken
    local res = services.missions.reserve(m_id, npc_giver_id)
    if not res.ok or not res.value then return false end
    local token = res.value.token

    -- Step 2: assign to speaker; cancel the reservation if assignment fails so no orphan leaks
    if not services.missions.assign(speaker, token).ok then
        services.missions.cancel(token)
        return false
    end
    -- Step 3: point the mission at target_omt and mark it as speaker's tracked quest
    services.missions.set_target(speaker, token, target_omt)
    services.missions.select(speaker, token)
    return true
end
```

Querying, advancing, and concluding missions safely:

- **Explicit per-player `owner` & pagination**: Every player in co-op maintains an isolated mission log. `missions.list(owner, { offset, limit, status })`, `missions.active(owner, { offset = 0, limit = 256 })`, `missions.selected(owner)`, and `missions.has_active(owner, id)` **never infer a global player**. When scanning `missions.active`, continue advancing `offset = offset + page.returned` while `page.has_more == true`.
- **`complete` vs `finish`**: `missions.is_complete(owner, token, npc_id?)` checks whether goal conditions are satisfied; `missions.complete(owner, token, force?)` concludes the mission through native goal checking (`force = true` overrides the check), whereas `missions.finish(owner, token)` wraps up immediately as a success without querying goal completion (matching dialogue `finish_mission`).
- **Steps, failure & cleanup**: Advance multi-step missions via `missions.step_complete(owner, token, step)`, fail active missions via `missions.fail(owner, token)`, abandon assigned missions via `missions.abandon(owner, token)`, and release unassigned reserved tokens via `missions.cancel(token)`. Always check `token:is_valid()` if holding a token across callbacks.

---

## Factions & Basecamps

A `Faction` governs NPC diplomacy, trade markups, custom currencies, shared calorie pools, and ownership of map basecamps.

### Faction Definitions & Reputation

Define a faction during bootstrap with `ccb.content.Faction`, then query or mutate diplomacy and shared supplies at runtime with `ccb.services.factions`:

```lua
local ccb = require("ccb")
local services = ccb.services

-- Define a faction: wealth is initial wealth score, food_calories is in kcal, monster_faction defaults to "human"
ccb.content.add(ccb.content.Faction {
    id = "my_cleanwater_guild",
    name = "Cleanwater Guild",
    description = "Surviving municipal engineers maintaining purification relays.",
    likes = 15, respects = 15, trusts = 10,
    known = true, size = 35, power = 100, wealth = 500000,
    currency = "water_clean", monster_faction = "human",
    consumes_food = true, food_calories = 120000,
    relations = {
        ["your_followers"] = { "watch your back", "lets you in", "knows your voice" },
    },
})

ccb.runtime.handler("my_boost_guild_rep", function()
    local fac = services.types.id("faction", "my_cleanwater_guild")
    -- Apply signed reputation deltas and add 3500 kcal to the faction's shared food pool
    services.factions.modify_reputation(fac, { likes = 5, respects = 5, trusts = 8 })
    services.factions.modify_food(fac, 3500)
end, 1)
```

`Faction` options and `services.factions` contracts:

- **Builder defaults & constraints**: `name` defaults to `id`; **`description` and `price_rules` messages reject `plural_text`**; `monster_faction` **defaults to `"human"`**; `currency` binds an item ID as faction scrip; `relations` maps target faction IDs to diplomatic flags (`"watch your back"`, `"share my stuff"`, `"guard your stuff"`, `"lets you in"`, `"defends your space"`, `"knows your voice"`, `"kill on sight"`).
- **Runtime diplomacy & food pools**: `factions.modify_reputation(id, { likes, respects, trusts })` applies signed deltas, while `factions.set_reputation(id, values)` assigns exact values while preserving omitted fields; `factions.modify_resources(id, { size, power, wealth })` updates macro stats; `factions.food(id, opts)` and `factions.modify_food(id, kcal)` inspect and adjust faction calories and vitamins; `factions.for_character(char)` returns a character's faction without any ambient avatar fallback.

### Basecamp Jobs & Supplies

Basecamp authoring splits into `ccb.content.FactionMission` (bulletin-board job cards defined during content load) and `ccb.services.camps` (live camp creation, calories, storage tiles, expansions, and escrow-backed worker tasks).

```lua
local ccb = require("ccb")
local services = ccb.services

-- Register a camp bulletin-board job card: positions is 0..65535; all text fields require singular strings (no plural_text)
local job = ccb.content.FactionMission {
    id = "my_camp_filter_run",
    name = "Service Outer Filter Station",
    desc = "Send a companion to clear the outer pump room and salvage filter media.",
    skill = "mechanics", difficulty = "LOW", risk = "VERY_LOW",
    activity = "LIGHT_EXERCISE", time = "About 4 hours", positions = 2,
    items_label = "Expected Salvage",
}
job:add_items_possibility("purifier tablets and filter cartridges")
job:add_effect("Restores a small reserve of camp clean water")
ccb.content.add(job)
```

At runtime, every `services.camps` call requires **an explicit overmap coordinate center** (for spatial queries) and **an explicit authorized `manager` character handle**:

```lua
local function supply_nearest_camp(manager, omt_pos)
    -- Camp APIs never infer an ambient player; verify manager liveness and query within a 4-OMT radius
    if not manager or not manager:is_valid() then return false end
    local page = services.camps.list(omt_pos, { radius_omt = 4, limit = 10 })
    if not page.ok or not page.value or #page.value.items == 0 then return false end

    -- Deposit 4000 kcal into the first camp's food reserve; res.ok confirms manager authorization succeeded
    local camp_handle = page.value.items[1].handle
    local res = services.camps.food.add(camp_handle, manager, 4000)
    return res.ok
end
```

Key `FactionMission` and `services.camps` rules:

- **`FactionMission` constraints**: `id`, `name`, and `desc` (or alias `description`) are required; `positions` must be in `0..65535`; **every text field on `FactionMission` (`name`, `desc`, `time`, `items_label`, `effects`, `footer`) rejects `plural_text`**.
- **Explicit co-op authorization (`manager`)**: Multiple factions and player crews can run camps simultaneously. `camps.list(center_omt, { radius_omt = 0..360, limit = 0..256 })` never infers a player position, and `camps.create`, `camps.remove`, `camps.food`, `camps.resources`, `camps.inventory.storage_tiles`, `camps.expansions`, and `camps.tasks` all verify that `manager` is authorized for that camp.
- **Escrow-protected camp tasks (`camps.tasks`)**: Recipe and upgrade tasks started through `tasks.create` and `tasks.start` move input items into task-owned escrow. Calling `tasks.cancel`, `tasks.recall`, or `tasks.complete` transitions into `refund_pending` or `completed_unclaimed` without ever dropping escrowed items on the floor; recover them atomically into an explicit `destination_holder` via `tasks.claim` or `tasks.retry`.

> **Where to go next:** See full signatures in [NPC, Faction & Mission Services](../reference/services-npcs.md), the [Dialogue API Reference](../reference/dialogue.md), and the [Declarative Dialogue Reference](../reference/declarative-dialogue.md). Continue to [Hooks, State & Co-op](hooks-state-and-coop.md) to master engine hooks, save serialization, and multiplayer determinism.
