---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.declarative-dialogue
title: Declarative Dialogue, Missions, & Widget Predicates Reference
language: en
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- src/scripting/lua_platform/loader/static_dialogue_rules.cpp
- src/scripting/lua_platform/loader/static_dialogue_topic.cpp
- src/scripting/lua_platform/loader/static_regions_misc.cpp
- src/scripting/lua_platform/rt_dialogue/ordered_dialogue.cpp
- src/domains/dialogue/dialogue_predicates.cpp
- src/domains/systems/widget_registry_data.cpp
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- define_dialogue_topic
- widget_conditions
source_queries:
- dialogue_predicates
- dialogue_actions
source_fingerprint: 954577847262d3cdadf557e69e732c166f16079ac9100e77ca36a90338f94021
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 475f34e2dda2497ffaac38a4a9964a58b733538ec0632226c226331c4f988aad
prerequisites:
- api.lua.platform-v1.lifecycle-and-architecture
- api.lua.v1.reference.native-hooks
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/declarative-dialogue/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/declarative-dialogue/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/declarative-dialogue/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/declarative-dialogue/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/scripting/lua_platform/loader/static_dialogue_rules.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/static_dialogue_rules.cpp
- path: src/scripting/lua_platform/loader/static_dialogue_topic.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/static_dialogue_topic.cpp
- path: src/scripting/lua_platform/loader/static_regions_misc.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/static_regions_misc.cpp
- path: src/scripting/lua_platform/rt_dialogue/ordered_dialogue.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/rt_dialogue/ordered_dialogue.cpp
- path: src/domains/dialogue/dialogue_predicates.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/dialogue/dialogue_predicates.cpp
- path: src/domains/systems/widget_registry_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/widget_registry_data.cpp
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.declarative-dialogue%29%3A+&body=Document+ID%3A+api.lua.v1.reference.declarative-dialogue%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Declarative Dialogue, Mission Rewards & Widget Rules

Want to add dialogue lines, conditional choices, or sidebar widget rules inside `*.data.lua` in Mod load order? Use `ccb.content.define_dialogue_topic` and `ccb.content.widget_conditions` directly—no string math expressions needed.

> **When to use `define_dialogue_topic` vs `ccb.dialogue`?**
> - **`define_dialogue_topic` in `*.data.lua`**: Best for layering static replies onto existing topics in Mod data order.
> - **`ccb.dialogue.register_topic` / `extend_topic` in `main.lua`**: Best for fully dynamic Lua callbacks. **Do not register the same topic ID with both.**

---

## 1. Three Short Opening Examples

### 1.1 Add a conditional reply to an existing topic

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

ccb.content.define_dialogue_topic {
    id = "TALK_DONE",
    replies = {
        {
            text = "I brought purification tablets.",
            when = pred.has_item("speaker", "water_purifier"),
            next_topic = "TALK_DONE",
        },
    },
}
```

### 1.2 Take an item and notify the player on click

```lua
local ccb = require("ccb")
local act = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_TRADER",
    line = "Looking to trade?",
    replies = {
        {
            text = "Here is a bottle of clean water.",
            next_topic = "TALK_DONE",
            actions = { act.remove_items("speaker", "water_clean"), act.notify_player("Trade complete!", "good") },
        },
    },
}
```

### 1.3 Guard a sidebar widget clause

```lua
local ccb = require("ccb")
local wc = ccb.content.widget_conditions

ccb.content.define_widget {
    id = "my_low_health_warn",
    when = wc.compare("health", "<", 0),
    clauses = {
        { id = "warn", text = "Weakened", when = wc.compare("pain", ">=", 20) },
    },
}
```

---

## 2. Two Easy-to-Mix-Up Concepts

- **`"speaker"` vs `"interlocutor"`**:
  - `"speaker"` = **the player** (`u` in C++);
  - `"interlocutor"` = **the NPC, monster, or terminal being talked to** (`npc` in C++).
- **Typed variable table (`StaticDialogueVariable`)**: pass this table anywhere a predicate or action accepts a variable reference:

```lua
local flag = {
    scope = "speaker", -- "speaker"|"interlocutor"|"global"|"conversation"|"indirect"
    key = "met_trader",
    fallback = "0",    -- optional default
}
```

---

## 3. `define_dialogue_topic(options)` Fields

| Field | Type | Purpose and default |
| --- | --- | --- |
| `id` | `string \| string[]` | Single topic ID or non-empty list of IDs (required) |
| `line` | `StaticDialogueLine?` | NPC line (string, localized text, `{ choices = ... }`, `{ joined = ... }`, `{ when, yes, no }`, `{ handler = id }`, `{ special = ... }`, or `gendered_line(text, participants)`) |
| `replies` | `StaticDialogueReply[]?` | Ordered player reply buttons |
| `repeat_replies` | `StaticDialogueRepeatReply[]?` | Template expanded per item or category (`{ items?, categories?, interlocutor_inventory?, include_containers?, reply }`) |
| `on_enter` | `StaticDialogueEntryRule[]?` | Entry rules (`when?`, `once?`, `actions?`/`native_actions?`, `opinion?`, `mission_opinion?`) |
| `insert_before_standard_exits` | `boolean?` | Insert replies before standard exit options |
| `replace_native_replies` | `boolean?` | Replace lower-priority built-in replies |

Common **`StaticDialogueReply`** fields:
- `text` (required): button text; `when?` gates selection; `show_when?` gates visibility (cannot combine with `show_always = true`); `text_when?` and `false_text?` must appear together.
- `trial?`: skill/persuasion check (`kind` = `"none"|"lie"|"persuade"|"intimidate"|"skill_check"|"condition"`, optional `difficulty`, `skill`, `modifiers`, `when`).
- `next_topic?`, `actions?` / `native_actions?`, `opinion?` / `mission_opinion?` (if you put `actions` directly on the reply, omit `success` and specify `next_topic`).
- `success?` / `failure?`: post-trial destination and actions.

---

## 4. 18 Predicates (`ccb.content.dialogue_predicates.*`)

### 4.1 Logic and custom callbacks

| Constructor | Meaning |
| --- | --- |
| `handler(id)` | Call a read-only `ccb.runtime.handler(id, fn)` returning `boolean` |
| `all(conditions)` | True if every condition is true (AND) |
| `any(conditions)` | True if at least one condition is true (OR) |
| `negate(condition)` | Logical negation (NOT) |
| `any_equal(values)` | True if any two entries evaluate equal |

### 4.2 Traits, items, and effects

| Constructor | Meaning and defaults |
| --- | --- |
| `has_trait(role, id)` / `has_any_trait(role, ids)` | Has trait/mutation `id` (or any in `ids`) |
| `has_flag(role, id)` | Has character flag `id` |
| `wears(role, id)` | Currently wearing item `id` |
| `has_item(role, id)` | Carries at least one item `id` |
| `has_inventory(role, id, count?, charges?)` | Checks count or charges (provide at least one) |
| `has_effect(role, id, intensity?, body_part?)` | Checks effect `id` (min `intensity` defaults to `-1`; omitting `body_part` uses dialogue reason) |

### 4.3 Actor state, attributes, and missions

| Constructor | Meaning |
| --- | --- |
| `has_mission(id)` | Player has assigned mission `id` |
| `actor_state(role, state)` | Checks `"male"`, `"female"`, `"available"`, `"following"`, `"friendly"`, `"hostile"`, `"offers_skill_training"`, `"offers_style_training"`, `"offers_spell_training"`, `"mission_complete"`, `"mission_incomplete"`, `"mission_failed"`, `"has_activity"`, `"has_weapon"`, `"outside"`, `"is_avatar"`, `"is_character"`, `"is_npc"`, `"can_see"`, `"deaf"` |
| `conversation_state(state)` | Checks `"daylight"`, `"has_speaker"`, `"radio"`, `"has_reason"`, `"mission_offers_generic_rewards"` |
| `minimum_attribute(role, attribute, minimum)` | Checks `"strength"\|"dexterity"\|"intelligence"\|"perception"` >= `minimum` |
| `assigned_missions(minimum, maximum?)` | Assigned mission count in `[minimum, maximum?]` |
| `available_missions(role, minimum, maximum?)` | Missions offered by `role` in `[minimum, maximum?]` |

---

## 5. 24 Actions (`ccb.content.dialogue_actions.*`)

### 5.1 Flow and notifications

| Constructor | Meaning and defaults |
| --- | --- |
| `handler(id)` | Call a writable `ccb.runtime.handler` with `PlatformDialogueContext` |
| `conditional(when, then_actions, else_actions?)` | Run `then_actions` if `when` holds, else `else_actions` |
| `open_conversation(topic)` | Jump to topic `topic` |
| `notify_player(message, severity?)` | Post a translated message (`severity` defaults to `"neutral"`) |
| `update_map(id, terrain?)` | Run mapgen update `id` on optional `terrain` |

### 5.2 Variables and time

| Constructor | Meaning and defaults |
| --- | --- |
| `record_time(target)` | Store current turn time in `StaticDialogueVariable` `target` |
| `record_turn(role, key)` | Store current turn in `role`'s variable `key` |
| `set_actor_value(role, key, value)` | Write a fixed string or randomly pick from `string[]` |
| `clear_actor_value(role, key)` | Delete variable `key` from `role` |
| `set_string(target, values, expand_tags?)` | Write a string (or random entry); `expand_tags` defaults to `false` |
| `set_translated_string(target, values, expand_tags?)` | Same as `set_string`, supporting `LocalizedText` |

### 5.3 Missions, factions, and topics

| Constructor | Meaning |
| --- | --- |
| `assign_mission(id, deadline?)` | Assign mission `id` with optional deadline offset |
| `offer_mission(id)` | Mark mission `id` as offered |
| `finish_mission(id, result)` | Pass either `{ success = boolean }` or `{ step = integer }` |
| `set_first_topic(topic)` | Update the NPC's opening `first_topic` |
| `adjust_faction_trust(amount)` | Adjust NPC faction trust by `amount` |

### 5.4 Effects, mutations, items, pets, and allies

| Constructor | Meaning and defaults |
| --- | --- |
| `add_effect(role, id, options)` | Pass either `permanent = true` or `turns = integer` (optional `body_part`, `force`, `intensity`) |
| `remove_effects(role, ids, body_part?)` | Remove effects in `ids` |
| `replace_mutation(role, id, variant?)` | Add or replace mutation `id` |
| `remove_items(role, id)` | Remove item `id` from `role` |
| `transfer_items(id, count?, debt?)` | Transfer items (`count` defaults to `1`, `debt` defaults to `0`) |
| `purchase_pet(id, options)` | Buy pet/monster `id` (`{ cost?, count?, pacified?, name? }`) |
| `set_ally_rule(rule, enabled)` | Toggle an ally AI rule override |
| `give_equipment(allowance)` | Grant NPC gear up to an integer or modifier-scaled budget |

---

## 6. 118 Built-In Action Strings

Use these parameterless names directly inside `actions` or `native_actions`:

- **Missions & trade (12)**: `"assign_mission"`, `"mission_success"`, `"mission_failure"`, `"clear_mission"`, `"mission_reward"`, `"start_trade"`, `"reveal_stats"`, `"end_conversation"`, `"open_dialogue"`, `"u_wants_to_talk"`, `"npc_wants_to_talk"`, `"morale_chat_activity"`
- **Guard, follow & conflict (25)**: `"assign_guard"`, `"stop_guard"`, `"insult_combat"`, `"hostile"`, `"flee"`, `"leave"`, `"follow"`, `"follow_only"`, `"deny_follow"`, `"deny_lead"`, `"deny_equipment"`, `"deny_train"`, `"deny_personal_info"`, `"stop_following"`, `"goto_location"`, `"stranger_neutral"`, `"start_mugging"`, `"player_leaving"`, `"lead_to_safety"`, `"npc_rules_menu"`, `"clear_overrides"`, `"npc_thankful"`, `"copy_npc_rules"`, `"set_npc_pickup"`, `"nothing"`
- **Weapons, items & bulk trade (13)**: `"drop_weapon"`, `"drop_stolen_item"`, `"remove_stolen_status"`, `"player_weapon_away"`, `"player_weapon_drop"`, `"drop_items_in_place"`, `"sort_loot"`, `"npc_gets_item"`, `"npc_gets_item_to_use"`, `"u_bulk_trade_accept"`, `"npc_bulk_trade_accept"`, `"u_bulk_donate"`, `"npc_bulk_donate"`
- **Medical, bionics & character state (32)**: `"give_equipment"`, `"give_aid"`, `"give_all_aid"`, `"lesser_give_aid"`, `"lesser_give_all_aid"`, `"bionic_install"`, `"bionic_remove"`, `"repair_bionic_limbs"`, `"bionic_install_allies"`, `"bionic_remove_allies"`, `"wake_up"`, `"npc_die"`, `"u_die"`, `"u_prevent_death"`, `"npc_prevent_death"`, `"u_vomit"`, `"npc_vomit"`, `"u_marlossify"`, `"npc_marlossify"`, `"u_cancel_activity"`, `"npc_cancel_activity"`, `"u_ranged_attack"`, `"npc_ranged_attack"`, `"barber_beard"`, `"barber_hair"`, `"buy_haircut"`, `"buy_shave"`, `"pick_style"`, `"take_control"`, `"take_control_menu"`, `"u_make_radio_representative"`, `"npc_make_radio_representative"`
- **Training, mounts, vehicles & camp chores (34)**: `"start_training"`, `"start_training_npc"`, `"start_training_seminar"`, `"dismount"`, `"find_mount"`, `"buy_cow"`, `"buy_chicken"`, `"buy_horse"`, `"start_camp"`, `"basecamp_mission"`, `"return_to_camp_duties"`, `"assign_camp"`, `"abandon_camp"`, `"distribute_food_auto"`, `"do_chop_plank"`, `"do_vehicle_deconstruct"`, `"do_vehicle_repair"`, `"select_vehicle_part_service"`, `"quote_vehicle_full_repair"`, `"start_vehicle_full_repair"`, `"do_chop_trees"`, `"do_fishing"`, `"do_construction"`, `"do_mining"`, `"do_mopping"`, `"do_read"`, `"do_eread"`, `"do_read_repeatedly"`, `"do_study"`, `"do_craft"`, `"do_butcher"`, `"do_farming"`, `"do_disassembly"`, `"revert_activity"`
- **Environment (2)**: `"lightning"`, `"next_weather"`

*(Note: 118 unique names in total; authoritative validation list lives in `static_dialogue_rules.cpp:290`.)*

---

## 7. Mission Item Rewards (`StaticMissionItemReward`)

Use inside `define_mission` or dialogue `actions` to grant deterministic items or item groups:

```lua
local reward = {
    item = "water_clean",        -- mutually exclusive with group
    count = 2,                   -- optional, default 1
    container = "bottle_plastic", -- item mode only, default ""
    preview = true,              -- optional, default true (generates preview)
}
```

---

## 8. Widget Conditions (`widget_conditions`) & Callback Notes

- **`widget_conditions.compare(reading, operator, threshold, argument?)`**: `operator` is `"=="|"!="|">"|">="|"<"|"<="`.
  - No `argument`: `"activity_level"`, `"bmi_permil"`, `"body_temp"`, `"body_temp_delta"`, `"bodypart_health"`, `"fine_detail_vision_mod"`, `"health"`, `"instant_thirst"`, `"thirst"`, `"mana_max"`, `"moon_phase"`, `"pain"`, `"power_max"`, `"power_percentage"`, `"sleepiness"`.
  - Requires `argument`: `"bodypart_effect_intensity"` (returns `-1` when absent), `"effect_intensity"`, `"item_radiation"`, `"spell_level"`, `"vitamin"`, `"character_variable"`, `"global_variable"`.
- **`widget_conditions.test(state, argument?)`**: boolean test (equivalent to `compare(state, "!=", 0, argument)`).
  - No `argument`: `"controlling_vehicle"`, `"has_bionics"`, `"oxygen_not_full"`.
  - Requires `argument`: `"movement_mode"`, `"safe_mode_trigger"`, `"visible_monsters"`, `"terrain_type"`, `"wielded_flag"`, `"worn_flag"`.
- **Custom numeric widget**: set `variable = "custom"` and `custom_handler = id`; the callback receives `{ avatar, widget }` and returns `{ value, minimum?, normal_minimum?, normal_maximum?, maximum? }` (use `INT_MIN` / `INT_MAX` for no normal band).
- **Callback safety**: `dialogue_predicates.handler` and mission `complete_when` receive a read-only context—do not mutate game state there. Writable `on_action` callbacks expose `PlatformDialogueContext:set_interlocutor_variable_string(key, value)` (NPCs, monsters, and computer terminals). When `has_interlocutor() == false`, reading interlocutor variables safely returns `nil`. See [ccb.services Return Values & Pitfalls Guide](./services-contracts.md) for `open_dialogue`.
