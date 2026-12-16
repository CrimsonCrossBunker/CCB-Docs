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
source_fingerprint: d1b3d76e062af69e03cc115dfe1034d1b2709390aa124fcf47d84c96bea0d33a
authority: api-contract
verified_commit: 6fcb4dc9389451a22f23a1322134ce9b4a416300
verified_at: '2026-12-16'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 6f909b67b424cec977fde4df00b00812498b17e9ea2e8dd3dfed2555c0ba5605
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/6fcb4dc9389451a22f23a1322134ce9b4a416300
source_urls:
- path: src/scripting/lua_platform/loader/static_dialogue_rules.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/loader/static_dialogue_rules.cpp
- path: src/scripting/lua_platform/loader/static_dialogue_topic.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/loader/static_dialogue_topic.cpp
- path: src/scripting/lua_platform/loader/static_regions_misc.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/loader/static_regions_misc.cpp
- path: src/scripting/lua_platform/rt_dialogue/ordered_dialogue.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/rt_dialogue/ordered_dialogue.cpp
- path: src/domains/dialogue/dialogue_predicates.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/domains/dialogue/dialogue_predicates.cpp
- path: src/domains/systems/widget_registry_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/domains/systems/widget_registry_data.cpp
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.declarative-dialogue%29%3A+&body=Document+ID%3A+api.lua.v1.reference.declarative-dialogue%0ALanguage%3A+en%0AVerified+commit%3A+6fcb4dc9389451a22f23a1322134ce9b4a416300%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Declarative Dialogue & Widget Rules Reference

Platform v1 eliminates the legacy EOC interpreter (`effect_on_condition`) and string `math_parser` expressions from dialogue, mission phases, and status widgets. Ordered data (`*.data.lua`) declares structured topics, predicates, actions, item rewards, and widget conditions natively through `ccb.content`:

- `ccb.content.define_dialogue_topic(options)` + `ccb.content.gendered_line(text, participants)`
- `ccb.content.dialogue_predicates.*` (**18** typed predicate constructors)
- `ccb.content.dialogue_actions.*` (**24** typed action constructors) + **118** built-in string dialogue actions
- `StaticMissionItemReward` (`item` / `group`, `count`, `container`, `preview`)
- `ccb.content.widget_conditions.{compare, test}` (and `custom_handler` for custom widgets)

> **Ordered Data (`define_dialogue_topic`) vs Runtime Dialogue (`ccb.dialogue`)**:
> Use `ccb.content.define_dialogue_topic` in `*.data.lua` when extending or layering static `talk_topic` entries in Mod data order without colliding with runtime topic ownership. A topic ID defined with `define_dialogue_topic` cannot also be registered with `ccb.dialogue.register_topic`. Runtime `ccb.dialogue.{register_topic, extend_topic}` instead uses pure Lua callback functions (`dynamic_line`, `condition`, `text_condition`, `on_action`, `on_select`, `on_enter` / `speaker_effects`, `responses`).

## Shared Types: Roles & Dialogue Variables

- **Participant roles** (`StaticDialogueRole`): `"speaker"` (native `u`) or `"interlocutor"` (native `npc`).
- **Typed dialogue variable reference** (`StaticDialogueVariable`):
  Where a predicate or action accepts a `string` or `StaticDialogueVariable`, passing a variable table reads from native `var_info` without string-parser syntax:
  ```lua
  {
      scope = "speaker" | "interlocutor" | "global" | "conversation" | "indirect",
      key = "var_name",
      fallback = "optional_default", -- string (or LocalizedText in translated_string)
  }
  ```

## `ccb.content.define_dialogue_topic(options)`

Registers or extends a talk topic at its ordered load position (`StaticDialogueTopicOptions`):

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string \| string[]` | Topic ID or dense non-empty array of topic IDs/aliases. |
| `line` | `StaticDialogueLine?` | NPC spoken line(s). |
| `replies` | `StaticDialogueReply[]?` | Ordered player response options. |
| `repeat_replies` | `StaticDialogueRepeatReply[]?` | Item/category repeated response templates. |
| `on_enter` | `StaticDialogueEntryRule[]?` | Topic-entry rules evaluated after response generation (`when?`, `once?`, `actions?`/`native_actions?`, `opinion?`, `mission_opinion?`). |
| `insert_before_standard_exits` | `boolean?` | Insert contributed replies above native exit choices. |
| `replace_native_replies` | `boolean?` | Discard lower-priority native responses on the topic (`replace_built_in_responses`). |

### `StaticDialogueLine` Shapes

- `string | LocalizedText`
- `{ choices = StaticDialogueLine[] }` (randomly selected)
- `{ joined = StaticDialogueLine[] }` (concatenated in order)
- `{ when = StaticDialoguePredicate, yes = StaticDialogueLine, no = StaticDialogueLine }`
- `{ handler = string }` (invokes `ccb.runtime.handler` returning a single `string`)
- `{ special = "hint" | "consume_reason" | "list_faction_camp_sites" }`
- `ccb.content.gendered_line(text, participants)` (`participants` accepts up to 2 roles from `"speaker" | "interlocutor"`)

### `StaticDialogueReply` & `StaticDialogueRepeatReply`

`StaticDialogueReply` fields:
- `text`: `string | LocalizedText`
- `when`: `StaticDialoguePredicate?` (controls visibility / eligibility)
- `show_when?`: `StaticDialoguePredicate?` (mutually exclusive with `show_always = true`)
- `show_always?`: `boolean`
- `show_reason?`: `string`
- `text_when?` & `false_text?`: `StaticDialoguePredicate` + `string | LocalizedText` (must be supplied together)
- `switch?`: `boolean`, `default?`: `boolean`
- `failure_topic?`: `string`, `failure_explanation?`: `string | LocalizedText`
- `trial?`: `{ kind = "none"|"lie"|"persuade"|"intimidate"|"skill_check"|"condition", difficulty?: integer, skill?: string, modifiers?: { { score = string, scale = integer } }[], when?: StaticDialoguePredicate }`
- `next_topic?`: `string` (`topic`)
- `actions?` / `native_actions?`, `opinion?` / `mission_opinion?` (`{ trust?, fear?, value?, anger?, owed?, sold? }`) — top-level `actions` on a reply cannot coexist with `success` and require `next_topic`
- `success?` / `failure?`: `StaticDialogueOutcome` (`next_topic?`, `actions?` or `native_actions?`, `opinion?`, `mission_opinion?`)

`StaticDialogueRepeatReply` fields: `{ items?: string[], categories?: string[], interlocutor_inventory?: boolean, include_containers?: boolean, reply: StaticDialogueReply }`.

## `ccb.content.dialogue_predicates.*` (18 Constructors)

All constructors return a `StaticDialoguePredicate` evaluated natively by C++ without parsing JSON EOC conditions:

| Constructor | Parameters & Semantics |
| --- | --- |
| `handler(id)` | Calls named `ccb.runtime.handler` predicate (`function(ctx) -> boolean`). |
| `all(conditions)` | Logical AND over `StaticDialoguePredicate[]`. |
| `any(conditions)` | Logical OR over `StaticDialoguePredicate[]`. |
| `negate(condition)` | Logical NOT of a `StaticDialoguePredicate`. |
| `any_equal(values)` | Returns `true` if any two entries in `(string \| StaticDialogueVariable)[]` evaluate equal. |
| `has_trait(role, id)` | Participant `role` possesses trait/mutation `id`. |
| `has_any_trait(role, ids)` | Participant `role` possesses any trait/mutation in `ids`. |
| `has_flag(role, id)` | Participant `role` has character flag `id`. |
| `wears(role, id)` | Participant `role` wears item `id`. |
| `has_item(role, id)` | Participant `role` has at least 1 unit of item `id`. |
| `has_inventory(role, id, count?, charges?)` | Checks item inventory (`count` and/or `charges` — at least one required). |
| `has_effect(role, id, intensity?, body_part?)` | Checks effect `id` (optional min `intensity`, default `-1`; optional `body_part`, defaulting to `d.reason` when omitted in widgets/dialogue). |
| `has_mission(id)` | Checks whether mission `id` is currently assigned. |
| `actor_state(role, state)` | Native boolean state on `role`: `"male"`, `"female"`, `"available"`, `"following"`, `"friendly"`, `"hostile"`, `"offers_skill_training"`, `"offers_style_training"`, `"offers_spell_training"`, `"mission_complete"`, `"mission_incomplete"`, `"mission_failed"`, `"has_activity"`, `"has_weapon"`, `"outside"`, `"is_avatar"`, `"is_character"`, `"is_npc"`, `"can_see"`, `"deaf"`. |
| `conversation_state(state)` | Native conversation state: `"daylight"`, `"has_speaker"`, `"radio"`, `"has_reason"`, `"mission_offers_generic_rewards"`. |
| `minimum_attribute(role, attribute, minimum)` | `attribute` in `"strength" \| "dexterity" \| "intelligence" \| "perception"`, `minimum: number`. |
| `assigned_missions(minimum, maximum?)` | Count of active player missions lies in `[minimum, maximum?]` (`integer`). |
| `available_missions(role, minimum, maximum?)` | Count of missions available from `role` lies in `[minimum, maximum?]`. |

## `ccb.content.dialogue_actions.*` (24 Constructors)

Used in `actions` arrays (alongside built-in string action names and mission item rewards):

| Constructor | Parameters & Semantics |
| --- | --- |
| `handler(id)` | Invokes named `ccb.runtime.handler` with writable `PlatformDialogueContext`. |
| `update_map(id, terrain?)` | Runs `mapgen_update_id` `id` on optional `terrain`. |
| `notify_player(message, severity?)` | Displays translated message (`game_message_type`, defaults to `"neutral"`). |
| `open_conversation(topic)` | Transitions conversation to `topic`. |
| `record_time(target)` | Stores current turn time into `StaticDialogueVariable` `target`. |
| `set_actor_value(role, key, value)` | Sets actor value `key` to string or uniformly chosen entry from `string[]`. |
| `record_turn(role, key)` | Stores current turn on `role` under `key`. |
| `clear_actor_value(role, key)` | Clears variable `key` on `role`. |
| `set_string(target, values, expand_tags?)` | Assigns `StaticDialogueVariable` `target` from string list (optional `expand_tags`, default `false`). |
| `set_translated_string(target, values, expand_tags?)` | Same as `set_string` with `LocalizedText` choices. |
| `assign_mission(id, deadline?)` | Assigns mission `id` with optional turn offset `deadline`. |
| `offer_mission(id)` | Marks mission `id` as offered in dialogue. |
| `finish_mission(id, result)` | Completes mission `id`: supply either `{ success = boolean }` or `{ step = integer }`. |
| `set_first_topic(topic)` | Updates interlocutor's opening conversation topic. |
| `adjust_faction_trust(amount)` | Adds numeric delta `amount` to NPC faction trust. |
| `conditional(when, then_actions, else_actions?)` | Branches on `StaticDialoguePredicate` `when`, running single or dense array of `StaticDialogueAction` steps. |
| `add_effect(role, id, options)` | Applies effect `id` (`options`: either `permanent = true` OR `turns = integer`, plus optional `body_part`, `force`, `intensity`). |
| `remove_effects(role, ids, body_part?)` | Removes effects `ids` from `role` (optional `body_part`). |
| `replace_mutation(role, id, variant?)` | Mutates `role` to trait/mutation `id` (optional `variant`). |
| `remove_items(role, id)` | Removes item `id` from `role`. |
| `set_ally_rule(rule, enabled)` | Toggles NPC follower override rule `rule` to `enabled` (`boolean`). |
| `purchase_pet(id, options)` | Purchases monster/pet `id` (`options`: `{ cost?, count?, pacified?, name? }`). |
| `transfer_items(id, count?, debt?)` | Transfers `count` (default `1`) of item `id`, adjusting debt by `debt` (default `0`). |
| `give_equipment(allowance)` | Grants NPC starting gear within integer `allowance` or `{ { score = string, scale = integer } ... }[]`. |

## Built-in String Dialogue Actions (118 Names)

Pass any of the 118 validated built-in action strings inside `actions` (mixed freely with `dialogue_actions.*` and `StaticMissionItemReward` tables) or inside `native_actions` (`string[]`):

- **Missions & Dialogue**: `"assign_mission"`, `"mission_success"`, `"mission_failure"`, `"clear_mission"`, `"mission_reward"`, `"start_trade"`, `"reveal_stats"`, `"end_conversation"`, `"open_dialogue"`, `"u_wants_to_talk"`, `"npc_wants_to_talk"`, `"morale_chat_activity"`
- **Guard, Follow & Combat**: `"assign_guard"`, `"stop_guard"`, `"insult_combat"`, `"hostile"`, `"flee"`, `"leave"`, `"follow"`, `"follow_only"`, `"deny_follow"`, `"deny_lead"`, `"deny_equipment"`, `"deny_train"`, `"deny_personal_info"`, `"stop_following"`, `"goto_location"`, `"stranger_neutral"`, `"start_mugging"`, `"player_leaving"`, `"lead_to_safety"`, `"npc_rules_menu"`, `"clear_overrides"`, `"npc_thankful"`, `"copy_npc_rules"`, `"set_npc_pickup"`, `"nothing"`
- **Weapons, Items & Bulk Trade**: `"drop_weapon"`, `"drop_stolen_item"`, `"remove_stolen_status"`, `"player_weapon_away"`, `"player_weapon_drop"`, `"drop_items_in_place"`, `"sort_loot"`, `"npc_gets_item"`, `"npc_gets_item_to_use"`, `"u_bulk_trade_accept"`, `"npc_bulk_trade_accept"`, `"u_bulk_donate"`, `"npc_bulk_donate"`
- **Medical, Bionics & Character State**: `"give_equipment"`, `"give_aid"`, `"give_all_aid"`, `"lesser_give_aid"`, `"lesser_give_all_aid"`, `"bionic_install"`, `"bionic_remove"`, `"repair_bionic_limbs"`, `"bionic_install_allies"`, `"bionic_remove_allies"`, `"wake_up"`, `"npc_die"`, `"u_die"`, `"u_prevent_death"`, `"npc_prevent_death"`, `"u_vomit"`, `"npc_vomit"`, `"u_marlossify"`, `"npc_marlossify"`, `"u_cancel_activity"`, `"npc_cancel_activity"`, `"u_ranged_attack"`, `"npc_ranged_attack"`, `"barber_beard"`, `"barber_hair"`, `"buy_haircut"`, `"buy_shave"`, `"pick_style"`, `"take_control"`, `"take_control_menu"`, `"u_make_radio_representative"`, `"npc_make_radio_representative"`
- **Training, Mounts, Vehicles & Basecamp Tasks**: `"start_training"`, `"start_training_npc"`, `"start_training_seminar"`, `"dismount"`, `"find_mount"`, `"buy_cow"`, `"buy_chicken"`, `"buy_horse"`, `"start_camp"`, `"basecamp_mission"`, `"return_to_camp_duties"`, `"assign_camp"`, `"abandon_camp"`, `"distribute_food_auto"`, `"do_chop_plank"`, `"do_vehicle_deconstruct"`, `"do_vehicle_repair"`, `"select_vehicle_part_service"`, `"quote_vehicle_full_repair"`, `"start_vehicle_full_repair"`, `"do_chop_trees"`, `"do_fishing"`, `"do_construction"`, `"do_mining"`, `"do_mopping"`, `"do_read"`, `"do_eread"`, `"do_read_repeatedly"`, `"do_study"`, `"do_craft"`, `"do_butcher"`, `"do_farming"`, `"do_disassembly"`, `"revert_activity"`
- **Environment**: `"lightning"`, `"next_weather"`

## `StaticMissionItemReward` (`mission_item_reward`)

Grant deterministic item or item-group rewards inside `define_mission` (`start`/`finish`/`failure` `actions` or `item_rewards`) or dialogue `actions`:

```lua
{
    item = "water_clean", -- Mutually exclusive with `group`
    -- group = "some_item_group", -- Cannot combine with `container`
    count = 2,            -- Optional, defaults to 1
    container = "bottle_plastic", -- Optional when `item` is set, defaults to ""
    preview = true,       -- Optional, defaults to true (`likely_rewards` preview)
}
```

## `ccb.content.widget_conditions.{compare, test}`

Used in `ccb.content.define_widget` clause `when` fields (which also accept `dialogue_predicates.*` or a named `ccb.runtime.handler` predicate receiving `{ avatar, widget, clause, bodypart }`):

- **`widget_conditions.compare(reading, operator, threshold, argument?)`**:
  - `operator`: `"==" | "!=" | ">" | ">=" | "<" | "<="`
  - `reading` (`WidgetReading`, evaluated natively without `math_parser`):
    - No `argument`: `"activity_level"`, `"bmi_permil"`, `"body_temp"`, `"body_temp_delta"`, `"bodypart_health"` (uses displayed widget `bodypart`), `"fine_detail_vision_mod"`, `"health"`, `"instant_thirst"`, `"thirst"`, `"mana_max"`, `"moon_phase"`, `"pain"`, `"power_max"`, `"power_percentage"`, `"sleepiness"`.
    - With `argument`: `"bodypart_effect_intensity"` (effect ID; returns `-1` if absent), `"effect_intensity"` (effect ID), `"item_radiation"` (item flag ID), `"spell_level"` (spell ID), `"vitamin"` (vitamin ID), `"character_variable"` (var key), `"global_variable"` (var key).
- **`widget_conditions.test(state, argument?)`** (equivalent to `compare(state, "!=", 0, argument)`):
  - No `argument`: `"controlling_vehicle"`, `"has_bionics"`, `"oxygen_not_full"`.
  - With `argument`: `"movement_mode"` (move-mode ID), `"safe_mode_trigger"` (`cardinal_direction` compass dir), `"visible_monsters"` (`cardinal_direction`), `"terrain_type"` (terrain ID), `"wielded_flag"` (flag ID), `"worn_flag"` (flag ID, checked on displayed widget `bodypart` when present).
- **Custom numeric widgets**: Set `variable = "custom"` and `custom_handler = "<handler_id>"` on `define_widget`. The handler receives `{ avatar, widget }` and returns `{ value = integer, minimum? = integer, normal_minimum? = integer, normal_maximum? = integer, maximum? = integer }` (pass `INT_MIN` / `INT_MAX` for `normal_minimum` / `normal_maximum` when no normal band is used).

## Ordered Callback Context (`handler(id)`)

- **`dialogue_predicates.handler(id)` & `complete_when`**: Receives a **read-only** context object (`valid()`, `speaker()`, `interlocutor()`, `has_speaker()`, `has_interlocutor()`, `by_radio()`, `has_reason()`, `reason()`, `assigned_mission_count()`, `topic()`, `topic_item()`, `get(k)`, `get_string(k)`, `get_number(k)`, `evaluate_conditional(k)`, `speaker_variable_string(k)`, `interlocutor_variable_string(k)`). Predicate callbacks cannot mutate game state.
- **`dialogue_actions.handler(id)` & `{ handler = id }` lines**: Receives a live `PlatformDialogueContext` (`allow_write` is `true` for actions and `false` for dynamic lines).
- **Interlocutor variable writes & no-beta safety**: Writable `on_action` callbacks expose `PlatformDialogueContext:set_interlocutor_variable_string(key, value)` (symmetric with `set_speaker_variable_string`, supporting NPCs, monsters, and `talker_furniture` computers). When a dialogue has no beta interlocutor (`has_interlocutor() == false`), `interlocutor_variable_string(key)` returns `nil` safely without emitting `debugmsg` or falling back to alpha.
- **Opening dialogue & computer talkers**: `ccb.services.npcs.open_dialogue(target, speaker, topic?)` accepts NPC `GameHandle`, talkative `monster` `GameHandle`, or `computer` (`GameHandle` / `CcbDialogueParticipant`) targets, and makes `topic` optional (opening default `chat_topics` when omitted). `ccb.services.variables.*` also accepts computer talker tables directly. See [Domain Services Calibration & Stage E Reference](./services-contracts.md).
