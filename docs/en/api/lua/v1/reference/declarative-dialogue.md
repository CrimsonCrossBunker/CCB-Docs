---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.declarative-dialogue
title: Dialogue Conditions & Actions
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
translation_source_fingerprint: 654ae0c1b044c615f476165909310bdd6cda37c04885f08f932f245d8ec715fd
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

# Dialogue Conditions & Actions

Inside ordered data files (`*.data.lua`), CCB provides a declarative rule DSL—`ccb.content.define_dialogue_topic`, `ccb.content.dialogue_predicates`, `ccb.content.dialogue_actions`, and `ccb.content.widget_conditions`—that compiles directly into native C++ dialogue and HUD widget trees at load time.

Declarative rules require zero stringified math expressions and incur zero Lua boundary overhead while rendering dialogue menus or refreshing the HUD each frame, while still offering `handler(id)` escape hatches into `main.lua` callbacks whenever custom runtime logic is needed.

---

## Declarative Rule Mechanics

### Static Versus Dynamic Dialogue

CCB offers two dialogue authoring APIs; pick the one matching your file phase and **never register the same primary topic ID under both**:

- **`ccb.content.define_dialogue_topic` in `*.data.lua`** (with `ordered_data_files = true` in `mod.lua`): Merges directly into the native topic registry in Mod data load order. Calling it on an existing topic ID (such as `"TALK_DONE"` or `"TALK_STRANGER_FRIENDLY"`) appends replies or updates lines in place—ideal for bulk static branches and non-destructive vanilla NPC extensions.
- **`ccb.dialogue.register_topic` / `extend_topic` in `main.lua`**: Evaluates live Lua callbacks each time the conversation window renders; see the [Dynamic Dialogue API Reference](dialogue.md).

### Participant Roles and Variables

Every declarative predicate and action shares consistent participant names and typed variable descriptors:

- **Participant roles (`StaticDialogueParticipant`)**:
    - `"speaker"`: **The player initiating dialogue** (native C++ `alpha` / `u`).
    - `"interlocutor"`: **The NPC, talkable monster, or computer terminal furniture** on the other side (native C++ `beta` / `npc`).
- **Dynamic string variables (`StaticDialogueVariable`)**: Anywhere a parameter below is typed as `StaticDialogueStringValue`, you can pass either a literal string (such as `"water_clean"`) or a variable lookup table resolved dynamically when the conversation runs:

```lua
-- Dynamic variable lookup descriptor usable anywhere StaticDialogueStringValue is expected
local target_item_var = {
    scope = "interlocutor", -- 'speaker'|'interlocutor'|'global'|'conversation'|'indirect'
    key = "requested_supply_id", -- entity variable key read from the NPC/monster/terminal
    fallback = "water_clean", -- optional fallback item ID when unset (defaults to "")
}
```

- **5 `scope` values**: `"speaker"` reads entity variables on the player; `"interlocutor"` reads entity variables on the NPC/monster/terminal; `"global"` reads world variables; `"conversation"` reads temporary per-conversation frame slots; `"indirect"` reads the variable's value and uses it as a second variable key. Localized message slots also accept `StaticDialogueLocalizedVariable` where `fallback` can be `ccb.content.text(...)`.

---

## Dialogue Topic Structure

### Topic Options and Lines

`ccb.content.define_dialogue_topic(options)` targets a single topic ID or an array of topic aliases and supports eight composable NPC line forms:

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

-- Attach one declarative opening-line rule to two medic topic aliases in *.data.lua
ccb.content.define_dialogue_topic {
    id = { "TALK_MY_MEDIC_A", "TALK_MY_MEDIC_B" },
    line = {
        -- Check whether the player speaker has "bleed" anywhere (default min intensity is -1)
        when = pred.has_effect("speaker", "bleed"),
        yes = ccb.content.text("You're bleeding—sit down so I can patch that!"),
        no = {
            -- Pick uniformly among calm greetings using the native dialogue RNG
            choices = {
                ccb.content.text("Quiet shift around the clinic today."),
                -- Adapt grammatical gender translation to the player speaker
                ccb.content.gendered_line("Stay safe out there, traveler.", { "speaker" }),
            },
        },
    },
    -- Place added replies above standard farewell/exit options (defaults to false)
    insert_before_standard_exits = true,
}
```

| Topic Field | Type | Purpose & Defaults |
| --- | --- | --- |
| `id` | `string \| string[]` | **Required**. Single topic ID (`"TALK_MY_GUARD"`) or non-empty list of topic IDs |
| `line` | `StaticDialogueLine?` | NPC opening line, accepting any of:<br>1. Plain `string` or `ccb.content.text(...)`;<br>2. `{ choices = StaticDialogueLine[] }` (uniform pick via native dialogue RNG);<br>3. `{ joined = StaticDialogueLine[] }` (concatenated in order);<br>4. `{ when = predicate, yes = line?, no = line? }` (conditional line);<br>5. `ccb.content.gendered_line(text, participants)` (grammatical gender translation for `{"speaker"}` / `{"interlocutor"}`);<br>6. `{ special = 'hint'\|'consume_reason'\|'list_faction_camp_sites' }`;<br>7. `{ handler = "my_line_handler" }` (calls a read-only runtime handler returning `string`) |
| `replies` | `StaticDialogueReply[]?` | Ordered player response buttons |
| `repeat_replies` | `StaticDialogueRepeatReply[]?` | Reply template expanded automatically per matching item or item category |
| `on_enter` | `StaticDialogueEntryRule[]?` | Entry rules executed in order after reply generation |
| `insert_before_standard_exits` | `boolean?` | When `true`, inserts replies ahead of standard farewell/exit options |
| `replace_native_replies` | `boolean?` | When `true`, replaces lower-priority built-in replies on the topic |

### Reply Buttons and Trials

Each `StaticDialogueReply` supports availability/visibility predicates, conditional button text, persuasion/intimidation/lie/skill trials, and separate `success` / `failure` outcomes:

```lua
local ccb = require("ccb")
local p, a = ccb.content.dialogue_predicates, ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_GATEKEEPER",
    replies = {
        {
            text = ccb.content.text("Step aside—I'm an inspector from headquarters."),
            -- Gate availability on player intelligence >= 9 (hidden when false unless show_always/show_when is set)
            when = p.minimum_attribute("speaker", "intelligence", 9),
            -- Run a lie check with base difficulty 35, boosted by 2x the NPC's current trust score
            trial = { kind = "lie", difficulty = 35, modifiers = { { score = "trust", scale = 2 } } },
            -- When trial is active, place next_topic, opinion deltas, and actions inside success/failure
            success = {
                next_topic = "TALK_GATE_OPEN", opinion = { trust = 2, value = 1 },
                actions = { a.notify_player(ccb.content.text("The guard buys your story."), "good") },
            },
            failure = {
                -- End conversation, trigger built-in action "hostile", and penalize NPC opinion
                next_topic = "TALK_DONE", actions = { "hostile" }, opinion = { anger = 3, trust = -2 },
            },
        },
    },
}
```

- **Visibility & alternate button text**:
    - `text` (`string | LocalizedText`): Primary button label. To switch text dynamically, **supply `text_when` and `false_text` together**.
    - `when` (`StaticDialoguePredicate?`): Controls whether the reply is selectable; unavailable replies hide unless `show_when`, `show_always = true` (`show_when` and `show_always = true` are mutually exclusive), `show_reason`, `failure_topic`, or `failure_explanation` is set.
    - `switch` and `default` (`boolean?`): Among consecutive `switch = true` replies, the first matching reply stops later `switch` entries; `default = true` marks the fallback branch.
- **Trial options (`StaticDialogueTrial`)**:
    - `kind`: `'none'|'lie'|'persuade'|'intimidate'|'skill_check'|'condition'`.
    - `difficulty` (`integer?`): Required for active trials; `skill` (`string`) is required when `kind == "skill_check"`, and `when` (`StaticDialoguePredicate`) is required when `kind == "condition"`.
    - `modifiers` (`{ score: string, scale: integer }[]?`): Native dialogue trial score modifiers.
- **Outcome placement rules**:
    - Without a trial, place `next_topic`, `actions` (mutually exclusive with `native_actions`), `opinion`, and `mission_opinion` directly on the reply (**if `actions` is set directly on the reply, omit `success` and provide `next_topic`**).
    - With a trial, place post-check outcomes inside `success` and `failure`. `StaticDialogueOpinion` supports integer deltas on `trust`, `fear`, `value`, `anger`, `owed`, and `sold`.

### Repeat Replies and Entry

Use `repeat_replies` to expand one button per matching item in the speaker's or interlocutor's inventory, and `on_enter` for topic-entry side effects:

```lua
local ccb = require("ccb")
local a = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_COLLECTOR",
    on_enter = {
        -- once persists a per-speaker marker under TALK_MY_COLLECTOR so the greeting fires only once
        { once = "greeted_collector", actions = { a.notify_player(ccb.content.text("The collector eyes your pack.")) } },
    },
    repeat_replies = {
        {
            -- Scan player inventory by default (interlocutor_inventory defaults to false), including nested containers
            categories = { "books" }, include_containers = true,
            reply = {
                -- [<topic_item>] expands to the matched book's localized display name
                text = ccb.content.text("Offer book: [<topic_item>]"),
                -- Inside the writable action handler, call ctx:topic_item() to read the selected item ID
                next_topic = "TALK_MY_COLLECTOR", actions = { a.handler("my_sell_topic_item") },
            },
        },
    },
}
```

- **`StaticDialogueRepeatReply` fields**: `items` (`string[]` of item IDs), `categories` (`string[]` of item category IDs), `interlocutor_inventory` (`true` to scan the NPC's inventory instead of the player's), `include_containers` (`true` to inspect container contents for category matches), and `reply` (`StaticDialogueReply`; read the active item ID inside a handler via `ctx:topic_item()`).
- **`StaticDialogueEntryRule` fields**: `when` (checked after reply generation), `once` (persists a once-per-speaker marker under the primary topic ID), `actions`, `opinion`, and `mission_opinion`.

---

## Dialogue Predicate Reference

Access all **18** declarative predicates via `local p = ccb.content.dialogue_predicates`.

### Logic and Custom Handlers

```lua
local p = require("ccb").content.dialogue_predicates

-- p.all short-circuits on the first false: reject hostile interlocutors before checking clearance
local can_enter = p.all {
    p.negate(p.actor_state("interlocutor", "hostile")),
    -- Accept either a character JSON flag or a read-only runtime predicate handler (never mutate state in p.handler)
    p.any { p.has_flag("speaker", "BADGE_MARSHAL"), p.handler("my_custom_clearance") },
}
```

| Predicate Signature | Semantics & Rules |
| --- | --- |
| `p.handler(id)` | Invokes a **read-only** `ccb.runtime.handler(id, fn)` receiving `PlatformDialogueContext` and returning `boolean` (must not mutate state) |
| `p.all(conditions)` | Logical AND across `StaticDialoguePredicate[]`; short-circuits on the first `false` |
| `p.any(conditions)` | Logical OR across `StaticDialoguePredicate[]`; short-circuits on the first `true` |
| `p.negate(condition)` | Logical NOT of a single `StaticDialoguePredicate` |
| `p.any_equal(values)` | Evaluates `StaticDialogueStringValue[]` and returns `true` when at least two resolved strings match |

### Traits Gear and Effects

| Predicate Signature | Parameters, Defaults & Validation |
| --- | --- |
| `p.has_trait(role, id)` | True when `role` (`"speaker"` or `"interlocutor"`) has trait/mutation `id` (`StaticDialogueStringValue`) |
| `p.has_any_trait(role, ids)` | True when `role` has any trait/mutation in non-empty `ids` |
| `p.has_flag(role, id)` | True when `role` currently has character JSON flag `id` |
| `p.wears(role, id)` | True when `role` is wearing item `id` |
| `p.has_item(role, id)` | True when `role` carries at least `1` item or `1` charge of `id` |
| `p.has_inventory(role, id, count?, charges?)` | Checks native item count or charges on `role`; **supply at least one of `count` or `charges`** (the omitted side defaults to `0`) |
| `p.has_effect(role, id, intensity?, body_part?)` | Checks effect `id` on `role`. Minimum `intensity` defaults to `-1` (any intensity); omitting `body_part` falls back to the body part named by the dialogue `reason` (or whole body) |

### Actor State and Missions

| Predicate Signature | Supported Values & Range Semantics |
| --- | --- |
| `p.has_mission(id)` | True when `"speaker"` owns an active assigned mission of type `id` |
| `p.actor_state(role, state)` | Tests one of 20 actor states on `role`:<br>• Identity & gender: `"male"`, `"female"`, `"is_avatar"`, `"is_npc"`, `"is_character"`<br>• Attitude & party: `"available"`, `"following"`, `"friendly"`, `"hostile"`<br>• Training offers: `"offers_skill_training"`, `"offers_style_training"`, `"offers_spell_training"`<br>• Mission status: `"mission_complete"`, `"mission_incomplete"`, `"mission_failed"`<br>• Activity & senses: `"has_activity"`, `"has_weapon"`, `"outside"`, `"can_see"`, `"deaf"` |
| `p.conversation_state(state)` | Tests one of 5 conversation flags: `"daylight"`, `"has_speaker"`, `"radio"`, `"has_reason"`, `"mission_offers_generic_rewards"` |
| `p.minimum_attribute(role, attribute, minimum)` | True when `role`'s `"strength"\|"dexterity"\|"intelligence"\|"perception"` is `>= minimum` |
| `p.assigned_missions(minimum, maximum?)` | True when assigned mission count in the conversation is `>= minimum` (and `<= maximum` when supplied) |
| `p.available_missions(role, minimum, maximum?)` | True when missions offered by `role` fall within `[minimum, maximum?]` |

---

## Dialogue Action Reference

Access all **24** structured dialogue actions via `local a = ccb.content.dialogue_actions`.

### Flow Messages and Mapgen

```lua
local ccb = require("ccb")
local p = ccb.content.dialogue_predicates
local a = ccb.content.dialogue_actions

-- Branch at runtime on whether the player carries at least 1 military ID card (or 1 charge)
local act = a.conditional(
    p.has_item("speaker", "id_military"),
    -- True branch: apply update_mapgen on the nearest "bunker_entrance" OMT, refresh map caches, and log a good notice
    { a.update_map("my_bunker_door_open", "bunker_entrance"), a.notify_player("Blast door unlocked!", "good") },
    -- False branch: show a red warning message (severity defaults to "neutral" when omitted)
    { a.notify_player("Military keycard required.", "bad") }
)
```

| Action Signature | Parameters & Execution Behavior |
| --- | --- |
| `a.handler(id)` | Runs a writable `ccb.runtime.handler(id, fn)` receiving `PlatformDialogueContext` |
| `a.conditional(when, then_actions, else_actions?)` | Evaluates `when`: executes `then_actions` (single action or array) when true, else optional `else_actions` |
| `a.open_conversation(topic)` | Opens `topic` for the avatar speaker (an empty string reopens the current interlocutor's default topic) |
| `a.notify_player(message, severity?)` | Shows a translated message/interruption prompt and logs it; `severity` defaults to `"neutral"` (`"good"`, `"bad"`, `"warning"`) |
| `a.update_map(id, terrain?)` | Runs mapgen update `id` at the speaker's OMT or nearest matching `terrain` and refreshes map caches |

### Variables and Turn Timestamps

| Action Signature | Parameters & Defaults |
| --- | --- |
| `a.record_time(target)` | Writes the current game turn as a **number** into `StaticDialogueVariable` `target` |
| `a.record_turn(role, key)` | Writes the current game turn as a **string** into `role`'s entity variable `key` |
| `a.set_actor_value(role, key, value)` | Writes a string (or random pick from non-empty `string[]`) to `role`'s variable `key` and emits the variable-changed event |
| `a.clear_actor_value(role, key)` | Deletes variable `key` from `role` |
| `a.set_string(target, values, expand_tags?)` | Randomly picks one entry from non-empty `values` (`StaticDialogueStringValue[]`), resolves it, and writes `target`; `expand_tags` defaults to `false` |
| `a.set_translated_string(target, values, expand_tags?)` | Same as `set_string`, accepting `LocalizedText` and `StaticDialogueLocalizedVariable` candidates |

### Missions Factions and Topics

| Action Signature | Parameters & Validation Rules |
| --- | --- |
| `a.assign_mission(id, deadline?)` | Assigns a new mission of type `id` to the speaker. `deadline` is an **absolute turn measured from turn zero**; omitting it or passing `0` uses the mission definition's own deadline |
| `a.offer_mission(id)` | Marks mission type `id` as offered by the interlocutor |
| `a.finish_mission(id, result)` | Completes or advances mission `id`: pass **either** `{ success = boolean }` **or** `{ step = integer }` (supplying both or neither throws an error) |
| `a.set_first_topic(topic)` | Updates the interlocutor's opening `first_topic` for future conversations |
| `a.adjust_faction_trust(amount)` | Adjusts the interlocutor's faction trust toward the player by `amount` |

### Effects Items and Allies

```lua
local a = require("ccb").content.dialogue_actions

local reward_actions = {
    -- Hand over 2 units/charges of clean water from speaker to interlocutor with 0 cents added to owed debt
    a.transfer_items("water_clean", 2, 0),
    -- Grant 3,600 turns of iodine radiation protection to the player (defaults to whole body when body_part is omitted)
    a.add_effect("speaker", "iodine", { turns = 3600, intensity = 1 }),
    -- Purchase 1 pacified pet dog from the interlocutor for 500 cents ($5.00)
    a.purchase_pet("mon_dog", { cost = 500, count = 1, pacified = true }),
}
```

| Action Signature | Parameters, Defaults & Notes |
| --- | --- |
| `a.add_effect(role, id, options)` | Applies effect `id` to `role`. `options` requires `turns = integer` (temporary) or `permanent = true` (permanent), plus optional `body_part` (whole body default), `force`, and `intensity` |
| `a.remove_effects(role, ids, body_part?)` | Removes all matching effects in `ids` from `role`; `body_part` accepts a part ID, `"bp_null"` (default), or `"ALL"` |
| `a.replace_mutation(role, id, variant?)` | Grants or upgrades into mutation `id` on `role` (with optional `variant` ID) |
| `a.remove_items(role, id)` | Removes **all matching items** of type `id` from `role`'s inventory (use `transfer_items` for bounded counts) |
| `a.transfer_items(id, count?, debt?)` | Transfers `count` items/charges (default `1`) from speaker to interlocutor, adding `debt` (default `0`) to interlocutor owed balance on success |
| `a.purchase_pet(id, options)` | Buys pet monster `id` with `{ cost?: integer, count?: integer, pacified?: boolean, name?: string\|LocalizedText }` |
| `a.set_ally_rule(rule, enabled)` | Enables or disables ally AI rule override `rule` (`enabled` is `boolean`) |
| `a.give_equipment(allowance)` | Lets the player claim free NPC gear up to an integer budget or `StaticDialogueTrialModifier[]` formula |

---

## Built-In Actions and Rewards

### Native Action Name Strings

All **118** parameterless built-in conversation operations below can appear directly inside `actions` or `native_actions` arrays (validated at load time in `static_dialogue_rules.cpp`):

- **Missions & trade session (12)**: `"assign_mission"`, `"mission_success"`, `"mission_failure"`, `"clear_mission"`, `"mission_reward"`, `"start_trade"`, `"reveal_stats"`, `"end_conversation"`, `"open_dialogue"`, `"u_wants_to_talk"`, `"npc_wants_to_talk"`, `"morale_chat_activity"`
- **Guard, follow & conflict (25)**: `"assign_guard"`, `"stop_guard"`, `"insult_combat"`, `"hostile"`, `"flee"`, `"leave"`, `"follow"`, `"follow_only"`, `"deny_follow"`, `"deny_lead"`, `"deny_equipment"`, `"deny_train"`, `"deny_personal_info"`, `"stop_following"`, `"goto_location"`, `"stranger_neutral"`, `"start_mugging"`, `"player_leaving"`, `"lead_to_safety"`, `"npc_rules_menu"`, `"clear_overrides"`, `"npc_thankful"`, `"copy_npc_rules"`, `"set_npc_pickup"`, `"nothing"`
- **Weapons, stolen goods & bulk trade (13)**: `"drop_weapon"`, `"drop_stolen_item"`, `"remove_stolen_status"`, `"player_weapon_away"`, `"player_weapon_drop"`, `"drop_items_in_place"`, `"sort_loot"`, `"npc_gets_item"`, `"npc_gets_item_to_use"`, `"u_bulk_trade_accept"`, `"npc_bulk_trade_accept"`, `"u_bulk_donate"`, `"npc_bulk_donate"`
- **Medical, bionics & character state (32)**: `"give_equipment"`, `"give_aid"`, `"give_all_aid"`, `"lesser_give_aid"`, `"lesser_give_all_aid"`, `"bionic_install"`, `"bionic_remove"`, `"repair_bionic_limbs"`, `"bionic_install_allies"`, `"bionic_remove_allies"`, `"wake_up"`, `"npc_die"`, `"u_die"`, `"u_prevent_death"`, `"npc_prevent_death"`, `"u_vomit"`, `"npc_vomit"`, `"u_marlossify"`, `"npc_marlossify"`, `"u_cancel_activity"`, `"npc_cancel_activity"`, `"u_ranged_attack"`, `"npc_ranged_attack"`, `"barber_beard"`, `"barber_hair"`, `"buy_haircut"`, `"buy_shave"`, `"pick_style"`, `"take_control"`, `"take_control_menu"`, `"u_make_radio_representative"`, `"npc_make_radio_representative"`
- **Training, mounts, vehicles & camp chores (34)**: `"start_training"`, `"start_training_npc"`, `"start_training_seminar"`, `"dismount"`, `"find_mount"`, `"buy_cow"`, `"buy_chicken"`, `"buy_horse"`, `"start_camp"`, `"basecamp_mission"`, `"return_to_camp_duties"`, `"assign_camp"`, `"abandon_camp"`, `"distribute_food_auto"`, `"do_chop_plank"`, `"do_vehicle_deconstruct"`, `"do_vehicle_repair"`, `"select_vehicle_part_service"`, `"quote_vehicle_full_repair"`, `"start_vehicle_full_repair"`, `"do_chop_trees"`, `"do_fishing"`, `"do_construction"`, `"do_mining"`, `"do_mopping"`, `"do_read"`, `"do_eread"`, `"do_read_repeatedly"`, `"do_study"`, `"do_craft"`, `"do_butcher"`, `"do_farming"`, `"do_disassembly"`, `"revert_activity"`
- **Weather & environment (2)**: `"lightning"`, `"next_weather"`

### Mission Item Reward Tables

Inside `ccb.content.define_mission` phases (`start`, `finish`, or `failure` `item_rewards` / `actions`), `StaticMissionItemReward` tables deliver deterministic items or loot groups and populate the native mission reward preview:

```lua
local ccb = require("ccb")

ccb.content.define_mission {
    id = "MISSION_MY_CLEANWATER_RUN",
    name = ccb.content.text("Deliver Cleanwater Samples"),
    goal = "MGOAL_CONDITION",
    difficulty = 2,
    value = 1500, -- Mission reward valuation in cents ($15.00)
    complete_when = "my_check_sample_delivered", -- Read-only completion predicate registered in main.lua
    finish = {
        item_rewards = {
            -- item and group are mutually exclusive: deliver 4 clean water charges inside a plastic jug (preview defaults to true)
            { item = "water_clean", count = 4, container = "jug_plastic", preview = true },
            -- Also roll 1 reward draw from the native "farming_seeds" item_group
            { group = "farming_seeds", count = 1, preview = true },
        },
    },
}
```

- **Field rules**: Provide **either** `item` (item ID) **or** `group` (native `item_group` ID); `count` sets quantity or charges (default `1`); `container` wraps `item` rewards only (default `""`); `preview` controls UI reward preview generation (default `true`).

---

## Sidebar Widget Conditions

Inside `ccb.content.define_widget(options)`, clause `when` predicates combine `ccb.content.widget_conditions` with `dialogue_predicates` (where `"speaker"` refers to the displayed player avatar).

### Numeric Comparisons and Tests

```lua
local ccb = require("ccb")
local p = ccb.content.dialogue_predicates
local wc = ccb.content.widget_conditions

-- Define a native C++ sidebar text widget evaluated each HUD refresh with zero Lua boundary cost
ccb.content.define_widget {
    id = "my_combat_alert_widget",
    style = "text",
    label = ccb.content.text("ALERT"),
    clauses = {
        {
            id = "danger_north",
            text = ccb.content.text("Hostiles North + Bleeding"),
            color = "red",
            -- Activate this clause only when monsters are visible north, pain >= 30, and bleed intensity > 0
            when = p.all {
                wc.test("visible_monsters", "N"),
                wc.compare("pain", ">=", 30),
                wc.compare("effect_intensity", ">", 0, "bleed"),
            },
        },
    },
}
```

#### `widget_conditions.compare(reading, operator, threshold, argument)`

Compares a live character or environment `reading` against numeric `threshold` using `"=="`, `"!="`, `">"`, `">="`, `"<"`, or `"<="`:

- **15 `WidgetReading` names without `argument`**: `"activity_level"`, `"bmi_permil"`, `"body_temp"`, `"body_temp_delta"`, `"bodypart_health"` (uses the widget's displayed body part), `"fine_detail_vision_mod"`, `"health"`, `"instant_thirst"`, `"thirst"`, `"mana_max"`, `"moon_phase"`, `"pain"`, `"power_max"`, `"power_percentage"`, `"sleepiness"`.
- **7 `WidgetReading` names requiring `argument`**: `"bodypart_effect_intensity"` (effect ID on the widget's body part; `-1` when absent), `"effect_intensity"` (whole-body effect ID), `"item_radiation"` (item flag ID), `"spell_level"` (spell ID), `"vitamin"` (vitamin ID), `"character_variable"` (numeric actor variable key), `"global_variable"` (numeric global variable key).

#### `widget_conditions.test(state, argument)`

Boolean state helper (equivalent to `compare(state, "!=", 0, argument)`):

- **3 `WidgetState` names without `argument`**: `"controlling_vehicle"`, `"has_bionics"`, `"oxygen_not_full"`.
- **6 `WidgetState` names requiring `argument`**: `"movement_mode"` (mode ID such as `"run"` or `"crouch"`), `"safe_mode_trigger"`, `"terrain_type"` (terrain ID underfoot), `"visible_monsters"` (compass direction such as `"N"`, `"NE"`, `"SELF"`), `"wielded_flag"` (flag ID on wielded item), `"worn_flag"` (flag ID on worn gear).

### Custom Meters and Safety

```lua
local ccb = require("ccb")

-- Register a read-only custom numeric readout handler in main.lua (never mutate game state here):
ccb.runtime.handler("my_resonance_meter", function(payload)
    -- Read the active character's persisted resonance load, falling back to 0 when unset
    local val = ccb.state.character.get("resonance_load", 0)
    return {
        value = val,
        minimum = 0,
        normal_minimum = 0,  -- Lower healthy bound (use -2147483648 paired with 2147483647 if no normal band applies)
        normal_maximum = 60, -- Values above 60 highlight as out-of-range in the HUD graph
        maximum = 100,
    }
end)

-- Reference in *.data.lua:
-- ccb.content.define_widget { id = "my_res_bar", style = "graph", variable = "custom", custom_handler = "my_resonance_meter" }
```

- **Custom readout return table**: When `variable = "custom"` and `custom_handler = handler_id`, the callback receives `{ avatar = GameHandle, widget = string }` and returns `{ value, minimum?, normal_minimum?, normal_maximum?, maximum? }`. Pass `-2147483648` (`INT_MIN`) and `2147483647` (`INT_MAX`) together for `normal_minimum` and `normal_maximum` when no normal band applies.
- **Read-only vs writable callback boundary**:
    - `dialogue_predicates.handler(id)`, line `{ handler = id }`, mission `complete_when`, and widget condition callbacks receive **read-only contexts**—never mutate state, grant items, or post messages inside them.
    - Only `dialogue_actions.handler(id)` (and dynamic dialogue `on_action` / `on_enter`) receives a writable `PlatformDialogueContext` permitting `ctx:set_speaker_variable_string(k, v)`, `ctx:set_interlocutor_variable_string(k, v)` (across NPCs, monsters, and computer terminals), or `ctx:grant_item_to_speaker(item_id)`. When `ctx:has_interlocutor() == false`, reading interlocutor variables safely returns `nil`. See [Return Values & Pitfalls](services-contracts.md) for opening conversations via `services.npcs.open_dialogue`.
