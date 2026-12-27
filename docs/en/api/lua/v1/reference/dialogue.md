---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.dialogue
title: NPC Dialogue API
language: en
status: active
doc_type: generated-api
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/reference/ccb_platform_api_v1.json
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- CcbPlatformV1
- ModDefinition
source_queries: []
source_fingerprint: 319bc9dc97be7e8e8782cebe3c1fbfb2a47a80571a14c49d66fe0f2ddc92a81f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 710b8fc46b43907cc7b2b8d65a035bd157f818c2237c5a9484d3108e14996a0f
prerequisites:
- api.lua.v1.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: Generated from CCB Lua Platform v1 contracts; CCB contributors retain source attribution.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/dialogue/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/dialogue/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/dialogue/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/dialogue/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.dialogue%29%3A+&body=Document+ID%3A+api.lua.v1.reference.dialogue%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# NPC Dialogue API

Register or extend NPC dialogue topics in `main.lua`, plus built-in checks and actions for static dialogue files.

[Mod API Overview](../index.md) · [Quick Cheatsheet](../cheatsheet.md) · [Game Events & Hooks](../hooks-reference.md) · [A–Z Class & Function Index](class-index.md) · Tutorials: [Dialogue Trees, Lore & Missions](../../../../mods/dialogue-and-mapgen.md) · [NPCs, Followers, Factions & Camps](../../../../mods/npcs-factions-and-camps.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=41 volume_functions=85 -->

> For static `.data.lua` dialogue (`ccb.content.define_dialogue_topic`), built-in checks, actions, and widgets, see [Dialogue Conditions & Actions](declarative-dialogue.md).

## Main Dialogue Entrypoints

| Entrypoint | Type | Functions |
| --- | --- | --- |
| <code>ccb.dialogue</code> | [<code>CcbPlatformDialogueApi</code>](#ccbplatformdialogueapi) | 3 |
| <code>ccb.content.dialogue_predicates</code> | [<code>StaticDialoguePredicates</code>](#staticdialoguepredicates) | 18 |
| <code>ccb.content.dialogue_actions</code> | [<code>StaticDialogueActions</code>](#staticdialogueactions) | 24 |
| <code>PlatformDialogueContext</code> | [<code>PlatformDialogueContext</code>](#platformdialoguecontext) | 38 |

## Modules & Functions

### `ccb.dialogue` {#ccbplatformdialogueapi}

<!-- ccb-lua-class:CcbPlatformDialogueApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13060</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13060)

Data structure for ccb platform dialogue api.

**Functions & Methods (3):**

<!-- ccb-lua-function:CcbPlatformDialogueApi.extend_topic -->
#### `ccb.dialogue.extend_topic(descriptor)` {#ccbplatformdialogueapi-extend_topic}

Perform the extend topic operation on `CcbPlatformDialogueApi`.

- **Parameters**
    - `descriptor` ([<code>CcbPlatformDialogueExtensionDescriptor</code>](#ccbplatformdialogueextensiondescriptor)) — Value for descriptor.
- **Returns**
    - <code>integer</code> — registration_id
- **Example** (Add a reply option to an existing topic)

  ```lua
  local ccb = require("ccb")
  -- Append a reply option to an existing NPC topic without overwriting vanilla lines
  ccb.dialogue.extend_topic {
      id = "TALK_REFUGEE_CENTER_GUARD",
      responses = { { text = "About the water facility...", topic = "TALK_MY_GUIDE" } },
  }
  ```

<!-- ccb-lua-function:CcbPlatformDialogueApi.limits -->
#### `ccb.dialogue.limits()` {#ccbplatformdialogueapi-limits}

Perform the limits operation on `CcbPlatformDialogueApi`.

- **Parameters**
    - None
- **Returns**
    - [<code>CcbPlatformDialogueLimits</code>](#ccbplatformdialoguelimits)

<!-- ccb-lua-function:CcbPlatformDialogueApi.register_topic -->
#### `ccb.dialogue.register_topic(descriptor)` {#ccbplatformdialogueapi-register_topic}

Perform the register topic operation on `CcbPlatformDialogueApi`.

- **Parameters**
    - `descriptor` ([<code>CcbPlatformDialogueTopicDescriptor</code>](#ccbplatformdialoguetopicdescriptor)) — Value for descriptor.
- **Returns**
    - <code>integer</code> — registration_id
- **Example** (Register a dynamic NPC dialogue topic)

  ```lua
  local ccb = require("ccb")
  -- Register a dynamic dialogue topic whose NPC line computes the current turn
  ccb.dialogue.register_topic {
      id = "TALK_MY_DYNAMIC",
      dynamic_line = function(ctx)
          return "Current turn: " .. tostring(ccb.services.turn())
      end,
      responses = { { text = "Got it", topic = "TALK_DONE" } },
  }
  ```

### `PlatformDialogueContext` {#platformdialoguecontext}

<!-- ccb-lua-class:PlatformDialogueContext -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12816</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12816)

Data structure for platform dialogue context.

**Functions & Methods (38):**

<!-- ccb-lua-function:PlatformDialogueContext.assigned_mission_count -->
#### `PlatformDialogueContext:assigned_mission_count()` {#platformdialoguecontext-assigned_mission_count}

Return the native dialogue's assigned-mission list size, filtered for its alpha owner. This reads the live dialogue list and is available only during its callback session.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:PlatformDialogueContext.by_radio -->
#### `PlatformDialogueContext:by_radio()` {#platformdialoguecontext-by_radio}

Perform the by radio operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:PlatformDialogueContext.clear_selected_mission -->
#### `PlatformDialogueContext:clear_selected_mission()` {#platformdialoguecontext-clear_selected_mission}

Clear the current native NPC interlocutor's selected mission using the native TALK `clear_mission` behavior, including its follow-up and selection ordering. Only available during a writable `on_action` callback; non-NPC interlocutors and missing/unassigned selections keep the native no-op behavior.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.end_interlocutor_conversation -->
#### `PlatformDialogueContext:end_interlocutor_conversation()` {#platformdialoguecontext-end_interlocutor_conversation}

Apply the native TALK end-conversation operation to the current NPC interlocutor, including its message and `TALK_DONE` first topic. Only available during a writable `on_action` callback; non-NPC interlocutors keep the native no-op behavior.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.evaluate_conditional -->
#### `PlatformDialogueContext:evaluate_conditional(key)` {#platformdialoguecontext-evaluate_conditional}

Perform the evaluate conditional operation on `PlatformDialogueContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:PlatformDialogueContext.expand_text -->
#### `PlatformDialogueContext:expand_text(text, item_id)` {#platformdialoguecontext-expand_text}

Expands snippets and tags once against this live dialogue, including its context variables, using the shared native RNG. Requires a valid context; does not write dialogue variables.

- **Parameters**
    - `text` (<code>string</code>) — Raw native text; empty, long and embedded-NUL bytes are passed to the native parser without an extra byte limit.
    - `item_id` (<code>string</code>, optional) — Raw native item ID; omitted or empty means the native null ID. Native registration and diagnostic behavior is retained.
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:PlatformDialogueContext.fail_selected_mission -->
#### `PlatformDialogueContext:fail_selected_mission()` {#platformdialoguecontext-fail_selected_mission}

Apply the native TALK mission-failure operation to the current NPC interlocutor's selected mission. This preserves its opinion penalty and native mission failure processing. Only available during a writable `on_action` callback; a non-NPC interlocutor or missing selection keeps the native no-op behavior.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.gendered_text -->
#### `PlatformDialogueContext:gendered_text(text, participants)` {#platformdialoguecontext-gendered_text}

Translate a line with the live native participants' grammatical genders. Retains native dialogue catalog contexts; does not expand snippets or dialogue tags.

- **Parameters**
    - `text` (<code>string</code>) — Source text, including empty or embedded-NUL text.
    - `participants` (<code>(&#x27;speaker&#x27;|&#x27;interlocutor&#x27;)[]</code>) — Participants whose genders affect the translation.
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:PlatformDialogueContext.generation -->
#### `PlatformDialogueContext:generation()` {#platformdialoguecontext-generation}

Perform the generation operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>integer</code> — Current dialogue session generation; stale contexts cannot be reused.

<!-- ccb-lua-function:PlatformDialogueContext.get -->
#### `PlatformDialogueContext:get(key)` {#platformdialoguecontext-get}

Perform the get operation on `PlatformDialogueContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - <code>boolean|number|string|NullValue|nil</code> — value

<!-- ccb-lua-function:PlatformDialogueContext.get_number -->
#### `PlatformDialogueContext:get_number(key)` {#platformdialoguecontext-get_number}

Perform the get number operation on `PlatformDialogueContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - <code>number|nil</code> — value

<!-- ccb-lua-function:PlatformDialogueContext.get_string -->
#### `PlatformDialogueContext:get_string(key)` {#platformdialoguecontext-get_string}

Read this live frame's native string slot; missing is nil, present Null/type mismatch is empty. Preserves native type diagnostics without serializing arrays; usable only while this context is valid.

- **Parameters**
    - `key` (<code>string</code>) — Raw native variable key, including empty, NUL-containing and long text.
- **Returns**
    - <code>string|nil</code> — value

<!-- ccb-lua-function:PlatformDialogueContext.grant_item_to_speaker -->
#### `PlatformDialogueContext:grant_item_to_speaker(item_type)` {#platformdialoguecontext-grant_item_to_speaker}

Grant one native-default item to the current native dialogue alpha. Only available in a writable `on_action` callback. Preserves native i_add_or_drop behavior, default ammunition, one charge for charge-counted items, PRESERVE_SPAWN_LOC, and the beta-dependent native popup. This API accepts only a typed item ID; it does not model item groups or EOC selectors.

- **Parameters**
    - `item_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;item&gt;
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor -->
#### `PlatformDialogueContext:has_interlocutor()` {#platformdialoguecontext-has_interlocutor}

Perform the has interlocutor operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor_effect -->
#### `PlatformDialogueContext:has_interlocutor_effect(effect_type)` {#platformdialoguecontext-has_interlocutor_effect}

Query the current native dialogue interlocutor for an effect. With no explicit body-part parameter, this preserves TALK's implicit lookup using the current dialogue reason when it names a valid body part.

- **Parameters**
    - `effect_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;effect&gt;
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:PlatformDialogueContext.has_reason -->
#### `PlatformDialogueContext:has_reason()` {#platformdialoguecontext-has_reason}

Perform the has reason operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:PlatformDialogueContext.has_speaker -->
#### `PlatformDialogueContext:has_speaker()` {#platformdialoguecontext-has_speaker}

Perform the has speaker operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor -->
#### `PlatformDialogueContext:interlocutor()` {#platformdialoguecontext-interlocutor}

Perform the interlocutor operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>CcbDialogueParticipant|nil</code>

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor_at_safe_space -->
#### `PlatformDialogueContext:interlocutor_at_safe_space()` {#platformdialoguecontext-interlocutor_at_safe_space}

Query the current native beta talker using the native safe-space check. Available only during the callback; returns false without beta and retains no actor reference.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor_variable_string -->
#### `PlatformDialogueContext:interlocutor_variable_string(key)` {#platformdialoguecontext-interlocutor_variable_string}

Read the live native interlocutor's variable string slot, independently of its converted handle kind. Missing is nil; present Null is empty, and other type mismatches preserve native diagnostics.

- **Parameters**
    - `key` (<code>string</code>) — Raw native variable key, including empty, NUL-containing and long text.
- **Returns**
    - <code>string|nil</code> — value

<!-- ccb-lua-function:PlatformDialogueContext.offer_item_to_interlocutor -->
#### `PlatformDialogueContext:offer_item_to_interlocutor(use_item)` {#platformdialoguecontext-offer_item_to_interlocutor}

Offer a carried item to the current interlocutor from a writable `on_action` callback. Local offers return the native result immediately. A remote NPC offer queues selection and returns an empty string while pending. The final result is stored in the dialogue reason before the next topic. Non-NPC talkers use their native override; the base talker returns "Nope.".

- **Parameters**
    - `use_item` (<code>boolean</code>) — True asks the interlocutor to use, consume, or equip the offered item; false asks it to carry the item.
- **Returns**
    - <code>string</code> — native_reason

<!-- ccb-lua-function:PlatformDialogueContext.purchase_pet -->
#### `PlatformDialogueContext:purchase_pet(monster_type, options)` {#platformdialoguecontext-purchase_pet}

Buy a pet through the native dialogue alpha and beta talkers. Native payment, placement, pet/pacified state, naming, and feedback are preserved. A false result means the native buyer rejected the purchase; partial placement still uses the native success result. Only available in writable `on_action`.

- **Parameters**
    - `monster_type` ([<code>GameId</code>](entrypoint-and-core.md#gameid)) — GameId&lt;monster&gt;
    - `options` ([<code>PlatformPurchasePetOptions</code>](class-index.md#platformpurchasepetoptions), optional) — Value for options.
- **Returns**
    - <code>boolean</code> — native_result

<!-- ccb-lua-function:PlatformDialogueContext.reason -->
#### `PlatformDialogueContext:reason()` {#platformdialoguecontext-reason}

Perform the reason operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:PlatformDialogueContext.remove -->
#### `PlatformDialogueContext:remove(key)` {#platformdialoguecontext-remove}

Perform the remove operation on `PlatformDialogueContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.roll_trial -->
#### `PlatformDialogueContext:roll_trial(kind, difficulty, skill)` {#platformdialoguecontext-roll_trial}

Perform the roll trial operation on `PlatformDialogueContext`.

- **Parameters**
    - `kind` (<code>string</code>) — Value for kind.
    - `difficulty` (<code>integer</code>) — Value for difficulty.
    - `skill` (<code>string</code>, optional) — Value for skill.
- **Returns**
    - <code>boolean</code>

<!-- ccb-lua-function:PlatformDialogueContext.sample_technique -->
#### `PlatformDialogueContext:sample_technique(critical, dodge_counter, block_counter, blacklist)` {#platformdialoguecontext-sample_technique}

Sample a native technique for the live speaker against its Creature interlocutor. Available in read callbacks. Advances the shared native RNG without executing an attack; retains native tec_none/empty fallback text and requires this context to remain valid.

- **Parameters**
    - `critical` (<code>boolean</code>) — Value for critical.
    - `dodge_counter` (<code>boolean</code>) — Value for dodge counter.
    - `block_counter` (<code>boolean</code>) — Value for block counter.
    - `blacklist` (<code>(string|GameId)[]</code>, optional) — Raw technique IDs; duplicates/order preserved, typed entries use martial_art_technique kind.
- **Returns**
    - <code>string</code> — technique Native ID text, including the no-selection fallback.

<!-- ccb-lua-function:PlatformDialogueContext.set -->
#### `PlatformDialogueContext:set(key, value)` {#platformdialoguecontext-set}

Perform the set operation on `PlatformDialogueContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
    - `value` (<code>boolean|number|string|NullValue|nil</code>) — Value for value.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.set_conditional -->
#### `PlatformDialogueContext:set_conditional(key, value)` {#platformdialoguecontext-set_conditional}

Perform the set conditional operation on `PlatformDialogueContext`.

- **Parameters**
    - `key` (<code>string</code>) — Value for key.
    - `value` (<code>boolean</code>) — Value for value.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.set_interlocutor_variable_string -->
#### `PlatformDialogueContext:set_interlocutor_variable_string(key, value)` {#platformdialoguecontext-set_interlocutor_variable_string}

Write the live interlocutor's native string variable (including NPCs, monsters, and talker_furniture computers) when an interlocutor is present. Only available during a writable response action.

- **Parameters**
    - `key` (<code>string</code>) — Native key, with no added prefix.
    - `value` (<code>string</code>) — Saved native value.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.set_speaker_variable_string -->
#### `PlatformDialogueContext:set_speaker_variable_string(key, value)` {#platformdialoguecontext-set_speaker_variable_string}

Write the live speaker's native string variable and emit the native variable-changed event. Only available during a writable response action.

- **Parameters**
    - `key` (<code>string</code>) — Native key, with no added prefix.
    - `value` (<code>string</code>) — Saved native value.
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.speaker -->
#### `PlatformDialogueContext:speaker()` {#platformdialoguecontext-speaker}

Perform the speaker operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>CcbDialogueParticipant|nil</code>

<!-- ccb-lua-function:PlatformDialogueContext.speaker_variable_string -->
#### `PlatformDialogueContext:speaker_variable_string(key)` {#platformdialoguecontext-speaker_variable_string}

Read the live native speaker's variable string slot, independently of its converted handle kind. Missing is nil; present Null is empty, and other type mismatches preserve native diagnostics.

- **Parameters**
    - `key` (<code>string</code>) — Raw native variable key, including empty, NUL-containing and long text.
- **Returns**
    - <code>string|nil</code> — value

<!-- ccb-lua-function:PlatformDialogueContext.start_trade -->
#### `PlatformDialogueContext:start_trade()` {#platformdialoguecontext-start_trade}

Open the native trade window or queue it for the remote player. Only available during a writable response action.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.succeed_selected_mission -->
#### `PlatformDialogueContext:succeed_selected_mission()` {#platformdialoguecontext-succeed_selected_mission}

Apply the native TALK mission-success operation to the current NPC interlocutor's selected mission. This preserves native mission wrap-up, NPC opinion, and faction reputation changes. Only available during a writable `on_action` callback; a non-NPC interlocutor or missing selection keeps the native no-op behavior.

- **Parameters**
    - None
- **Returns**
    - Nothing (side-effect only)

<!-- ccb-lua-function:PlatformDialogueContext.topic -->
#### `PlatformDialogueContext:topic()` {#platformdialoguecontext-topic}

Perform the topic operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>string</code> — Native dialogue topic currently being rendered or selected.

<!-- ccb-lua-function:PlatformDialogueContext.topic_item -->
#### `PlatformDialogueContext:topic_item()` {#platformdialoguecontext-topic_item}

Read raw current-item ID text from this live dialogue frame, without ID validation. An activated EOC uses its own copied frame and does not inherit the source frame's current item.

- **Parameters**
    - None
- **Returns**
    - <code>string</code>

<!-- ccb-lua-function:PlatformDialogueContext.trial_chance -->
#### `PlatformDialogueContext:trial_chance(kind, difficulty, skill)` {#platformdialoguecontext-trial_chance}

Perform the trial chance operation on `PlatformDialogueContext`.

- **Parameters**
    - `kind` (<code>string</code>) — Value for kind.
    - `difficulty` (<code>integer</code>) — Value for difficulty.
    - `skill` (<code>string</code>, optional) — Value for skill.
- **Returns**
    - <code>integer</code>

<!-- ccb-lua-function:PlatformDialogueContext.valid -->
#### `PlatformDialogueContext:valid()` {#platformdialoguecontext-valid}

Perform the valid operation on `PlatformDialogueContext`.

- **Parameters**
    - None
- **Returns**
    - <code>boolean</code> — Whether this callback-scoped context can still be used.

### `StaticDialogueActions` {#staticdialogueactions}

<!-- ccb-lua-class:StaticDialogueActions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10332)

Data structure for static dialogue actions.

**Functions & Methods (24):**

<!-- ccb-lua-function:StaticDialogueActions.add_effect -->
#### `StaticDialogueActions.add_effect(role, id, options)` {#staticdialogueactions-add_effect}

Perform the add effect operation on `StaticDialogueActions`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `options` ([<code>StaticDialogueEffectOptions</code>](#staticdialogueeffectoptions)) — Value for options.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.adjust_faction_trust -->
#### `StaticDialogueActions.adjust_faction_trust(amount)` {#staticdialogueactions-adjust_faction_trust}

Perform the adjust faction trust operation on `StaticDialogueActions`.

- **Parameters**
    - `amount` (<code>number</code>) — Value for amount.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.assign_mission -->
#### `StaticDialogueActions.assign_mission(id, deadline)` {#staticdialogueactions-assign_mission}

Assign a new mission of the specified type to the speaker.

- **Parameters**
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `deadline` (<code>number</code>, optional) — Absolute turn measured from turn zero. Zero uses the mission's own deadline.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.clear_actor_value -->
#### `StaticDialogueActions.clear_actor_value(role, key)` {#staticdialogueactions-clear_actor_value}

Perform the clear actor value operation on `StaticDialogueActions`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.conditional -->
#### `StaticDialogueActions.conditional(when, then_actions, else_actions)` {#staticdialogueactions-conditional}

Run an action or list of actions conditionally based on a dialogue predicate.

- **Parameters**
    - `when` ([<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)) — Value for when.
    - `then_actions` (<code>StaticDialogueAction|StaticDialogueAction[]</code>) — Value for then actions.
    - `else_actions` (<code>StaticDialogueAction|StaticDialogueAction[]</code>, optional) — Value for else actions.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.finish_mission -->
#### `StaticDialogueActions.finish_mission(id, result)` {#staticdialogueactions-finish_mission}

Perform the finish mission operation on `StaticDialogueActions`.

- **Parameters**
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `result` ([<code>StaticDialogueMissionResult</code>](#staticdialoguemissionresult)) — Value for result.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.give_equipment -->
#### `StaticDialogueActions.give_equipment(allowance)` {#staticdialogueactions-give_equipment}

Offer free equipment from the interlocutor up to a fixed or modifier-computed allowance.

- **Parameters**
    - `allowance` (<code>integer|StaticDialogueTrialModifier[]</code>) — Value for allowance.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.handler -->
#### `StaticDialogueActions.handler(id)` {#staticdialogueactions-handler}

Run a registered runtime handler receiving a writable dialogue context.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.notify_player -->
#### `StaticDialogueActions.notify_player(message, severity)` {#staticdialogueactions-notify_player}

Show a translated popup to the player speaker, offer activity interruption, and log the message.

- **Parameters**
    - `message` (<code>string|LocalizedText|StaticDialogueLocalizedVariable</code>) — Value for message.
    - `severity` (<code>string</code>, optional) — Native message type, default neutral.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.offer_mission -->
#### `StaticDialogueActions.offer_mission(id)` {#staticdialogueactions-offer_mission}

Perform the offer mission operation on `StaticDialogueActions`.

- **Parameters**
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.open_conversation -->
#### `StaticDialogueActions.open_conversation(topic)` {#staticdialogueactions-open_conversation}

Open a topic for the avatar speaker. An empty topic uses the current interlocutor.

- **Parameters**
    - `topic` (<code>StaticDialogueStringValue</code>) — Value for topic.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.purchase_pet -->
#### `StaticDialogueActions.purchase_pet(id, options)` {#staticdialogueactions-purchase_pet}

Perform the purchase pet operation on `StaticDialogueActions`.

- **Parameters**
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `options` ([<code>StaticDialoguePetOptions</code>](#staticdialoguepetoptions)) — Value for options.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.record_time -->
#### `StaticDialogueActions.record_time(target)` {#staticdialogueactions-record_time}

Write the current game turn as a number in the selected variable.

- **Parameters**
    - `target` ([<code>StaticDialogueVariable</code>](#staticdialoguevariable)) — Value for target.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.record_turn -->
#### `StaticDialogueActions.record_turn(role, key)` {#staticdialogueactions-record_turn}

Write the current turn as a string in the actor variable.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `key` (<code>string</code>) — Value for key.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.remove_effects -->
#### `StaticDialogueActions.remove_effects(role, ids, body_part)` {#staticdialogueactions-remove_effects}

Perform the remove effects operation on `StaticDialogueActions`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `ids` (<code>StaticDialogueStringValue[]</code>) — Value for ids.
    - `body_part` (<code>StaticDialogueStringValue</code>, optional) — A specific part, bp_null (default), or ALL.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.remove_items -->
#### `StaticDialogueActions.remove_items(role, id)` {#staticdialogueactions-remove_items}

Remove all matching items from this participant's inventory.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.replace_mutation -->
#### `StaticDialogueActions.replace_mutation(role, id, variant)` {#staticdialogueactions-replace_mutation}

Perform the replace mutation operation on `StaticDialogueActions`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `variant` (<code>StaticDialogueStringValue</code>, optional) — Value for variant.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.set_actor_value -->
#### `StaticDialogueActions.set_actor_value(role, key, value)` {#staticdialogueactions-set_actor_value}

Set an actor variable and emit the native variable-change event. An array selects a value at random.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `key` (<code>string</code>) — Value for key.
    - `value` (<code>string|string[]</code>) — Value for value.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.set_ally_rule -->
#### `StaticDialogueActions.set_ally_rule(rule, enabled)` {#staticdialogueactions-set_ally_rule}

Perform the set ally rule operation on `StaticDialogueActions`.

- **Parameters**
    - `rule` (<code>StaticDialogueStringValue</code>) — Value for rule.
    - `enabled` (<code>boolean</code>) — Value for enabled.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.set_first_topic -->
#### `StaticDialogueActions.set_first_topic(topic)` {#staticdialogueactions-set_first_topic}

Change the interlocutor's opening topic for later conversations.

- **Parameters**
    - `topic` (<code>StaticDialogueStringValue</code>) — Value for topic.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.set_string -->
#### `StaticDialogueActions.set_string(target, values, expand_tags)` {#staticdialogueactions-set_string}

Choose a value, resolve it at the time of the action, and write to the target variable.

- **Parameters**
    - `target` ([<code>StaticDialogueVariable</code>](#staticdialoguevariable)) — Value for target.
    - `values` (<code>StaticDialogueStringValue[]</code>) — Value for values.
    - `expand_tags` (<code>boolean</code>, optional) — Value for expand tags.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.set_translated_string -->
#### `StaticDialogueActions.set_translated_string(target, values, expand_tags)` {#staticdialogueactions-set_translated_string}

Perform the set translated string operation on `StaticDialogueActions`.

- **Parameters**
    - `target` ([<code>StaticDialogueVariable</code>](#staticdialoguevariable)) — Value for target.
    - `values` (<code>(string|LocalizedText|StaticDialogueLocalizedVariable)[]</code>) — Value for values.
    - `expand_tags` (<code>boolean</code>, optional) — Value for expand tags.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.transfer_items -->
#### `StaticDialogueActions.transfer_items(id, count, debt)` {#staticdialogueactions-transfer_items}

Transfer items or charges from the speaker to the interlocutor, including ownership and feedback.

- **Parameters**
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `count` (<code>integer</code>, optional) — Default one.
    - `debt` (<code>integer</code>, optional) — Add this amount to the interlocutor's debt on success.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

<!-- ccb-lua-function:StaticDialogueActions.update_map -->
#### `StaticDialogueActions.update_map(id, terrain)` {#staticdialogueactions-update_map}

Run a named native mapgen update at the speaker's terrain or the nearest matching terrain. Uses the participants' selected mission and refreshes the affected map cache.

- **Parameters**
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `terrain` (<code>StaticDialogueStringValue</code>, optional) — Value for terrain.
- **Returns**
    - [<code>StaticDialogueAction</code>](#staticdialogueaction)

### `StaticDialoguePredicates` {#staticdialoguepredicates}

<!-- ccb-lua-class:StaticDialoguePredicates -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10160</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10160)

Data structure for static dialogue predicates.

**Functions & Methods (18):**

<!-- ccb-lua-function:StaticDialoguePredicates.actor_state -->
#### `StaticDialoguePredicates.actor_state(role, state)` {#staticdialoguepredicates-actor_state}

Perform the actor state operation on `StaticDialoguePredicates`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `state` (<code>StaticDialogueActorState</code>) — Value for state.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.all -->
#### `StaticDialoguePredicates.all(conditions)` {#staticdialoguepredicates-all}

Evaluate these predicates in order until one fails.

- **Parameters**
    - `conditions` (<code>StaticDialoguePredicate[]</code>) — Value for conditions.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.any -->
#### `StaticDialoguePredicates.any(conditions)` {#staticdialoguepredicates-any}

Evaluate these predicates in order until one succeeds.

- **Parameters**
    - `conditions` (<code>StaticDialoguePredicate[]</code>) — Value for conditions.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.any_equal -->
#### `StaticDialoguePredicates.any_equal(values)` {#staticdialoguepredicates-any_equal}

True when at least two evaluated strings match.

- **Parameters**
    - `values` (<code>StaticDialogueStringValue[]</code>) — Value for values.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.assigned_missions -->
#### `StaticDialoguePredicates.assigned_missions(minimum, maximum)` {#staticdialoguepredicates-assigned_missions}

Compare the number of assigned missions in the current conversation.

- **Parameters**
    - `minimum` (<code>integer</code>) — Value for minimum.
    - `maximum` (<code>integer</code>, optional) — Value for maximum.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.available_missions -->
#### `StaticDialoguePredicates.available_missions(role, minimum, maximum)` {#staticdialoguepredicates-available_missions}

Perform the available missions operation on `StaticDialoguePredicates`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `minimum` (<code>integer</code>) — Value for minimum.
    - `maximum` (<code>integer</code>, optional) — Value for maximum.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.conversation_state -->
#### `StaticDialoguePredicates.conversation_state(state)` {#staticdialoguepredicates-conversation_state}

Perform the conversation state operation on `StaticDialoguePredicates`.

- **Parameters**
    - `state` (<code>&#x27;daylight&#x27;|&#x27;has_speaker&#x27;|&#x27;radio&#x27;|&#x27;has_reason&#x27;|&#x27;mission_offers_generic_rewards&#x27;</code>) — Value for state.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.handler -->
#### `StaticDialoguePredicates.handler(id)` {#staticdialoguepredicates-handler}

Evaluate a registered runtime predicate handler receiving a read-only dialogue context.

- **Parameters**
    - `id` (<code>string</code>) — Value for id.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.has_any_trait -->
#### `StaticDialoguePredicates.has_any_trait(role, ids)` {#staticdialoguepredicates-has_any_trait}

Perform the has any trait operation on `StaticDialoguePredicates`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `ids` (<code>StaticDialogueStringValue[]</code>) — Value for ids.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.has_effect -->
#### `StaticDialoguePredicates.has_effect(role, id, intensity, body_part)` {#staticdialoguepredicates-has_effect}

Perform the has effect operation on `StaticDialoguePredicates`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `intensity` (<code>number</code>, optional) — Minimum intensity, if supplied.
    - `body_part` (<code>StaticDialogueStringValue</code>, optional) — Defaults to the body part supplied by the conversation, if any.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.has_flag -->
#### `StaticDialoguePredicates.has_flag(role, id)` {#staticdialoguepredicates-has_flag}

Perform the has flag operation on `StaticDialoguePredicates`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.has_inventory -->
#### `StaticDialoguePredicates.has_inventory(role, id, count, charges)` {#staticdialoguepredicates-has_inventory}

Charges and amounts use the native inventory rules for charge-counted items.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
    - `count` (<code>number</code>, optional) — Value for count.
    - `charges` (<code>number</code>, optional) — Value for charges.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.has_item -->
#### `StaticDialoguePredicates.has_item(role, id)` {#staticdialoguepredicates-has_item}

True when the participant has at least one item or one charge.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.has_mission -->
#### `StaticDialoguePredicates.has_mission(id)` {#staticdialoguepredicates-has_mission}

True when the speaker owns an active mission of this type.

- **Parameters**
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.has_trait -->
#### `StaticDialoguePredicates.has_trait(role, id)` {#staticdialoguepredicates-has_trait}

Perform the has trait operation on `StaticDialoguePredicates`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.minimum_attribute -->
#### `StaticDialoguePredicates.minimum_attribute(role, attribute, minimum)` {#staticdialoguepredicates-minimum_attribute}

Perform the minimum attribute operation on `StaticDialoguePredicates`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `attribute` (<code>&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;intelligence&#x27;|&#x27;perception&#x27;</code>) — Value for attribute.
    - `minimum` (<code>number</code>) — Value for minimum.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.negate -->
#### `StaticDialoguePredicates.negate(condition)` {#staticdialoguepredicates-negate}

Perform the negate operation on `StaticDialoguePredicates`.

- **Parameters**
    - `condition` ([<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)) — Value for condition.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

<!-- ccb-lua-function:StaticDialoguePredicates.wears -->
#### `StaticDialoguePredicates.wears(role, id)` {#staticdialoguepredicates-wears}

Perform the wears operation on `StaticDialoguePredicates`.

- **Parameters**
    - `role` (<code>StaticDialogueParticipant</code>) — Value for role.
    - `id` (<code>StaticDialogueStringValue</code>) — Value for id.
- **Returns**
    - [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)

### `CcbNpcDialogueActionsApi` {#ccbnpcdialogueactionsapi}

<!-- ccb-lua-class:CcbNpcDialogueActionsApi -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18167)

Data structure for ccb npc dialogue actions api.

**Functions & Methods (2):**

<!-- ccb-lua-function:CcbNpcDialogueActionsApi.finish -->
#### `CcbNpcDialogueActionsApi.finish(handle)` {#ccbnpcdialogueactionsapi-finish}

Perform the finish operation on `CcbNpcDialogueActionsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

<!-- ccb-lua-function:CcbNpcDialogueActionsApi.provoke_combat -->
#### `CcbNpcDialogueActionsApi.provoke_combat(handle)` {#ccbnpcdialogueactionsapi-provoke_combat}

Perform the provoke combat operation on `CcbNpcDialogueActionsApi`.

- **Parameters**
    - `handle` ([<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)) — Exact NPC handle.
- **Returns**
    - [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

## Option & Snapshot Tables (36)

#### `CcbDetachedDialogueParticipant` {#ccbdetacheddialogueparticipant}

<!-- ccb-lua-class:CcbDetachedDialogueParticipant -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12655</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12655)

Data structure for ccb detached dialogue participant.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;computer&#x27;&#124;&#x27;zone&#x27;&#124;&#x27;topic&#x27;&#124;&#x27;talker&#x27;&#124;&#x27;item&#x27;</code> | Detached participant kind. |
| <code>name</code> | <code>string</code> | Bounded display name snapshot. |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | Bounded absolute map-square position snapshot. |

#### `CcbInventoryConsumeDialogueSumValue` {#ccbinventoryconsumedialoguesumvalue}

<!-- ccb-lua-class:CcbInventoryConsumeDialogueSumValue -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17554</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17554)

Data structure for ccb inventory consume dialogue sum value.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>coverage</code> | <code>number</code> | Shared native weighted coverage; it may exceed 1 after the final row. |
| <code>fulfilled</code> | <code>boolean</code> | Whether shared coverage reached at least 1. |
| <code>changed</code> | <code>boolean</code> | Whether any item or charge stack changed. |
| <code>removed_items</code> | <code>integer</code> | Number of whole item locations removed. |
| <code>modified_charge_stacks</code> | <code>integer</code> | Number of charge stacks partially modified. |

#### `CcbNpcDialogueMissions` {#ccbnpcdialoguemissions}

<!-- ccb-lua-class:CcbNpcDialogueMissions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:17925</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17925)

Data structure for ccb npc dialogue missions.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>available_count</code> | <code>integer</code> | Integer value for available count. |
| <code>assigned_count</code> | <code>integer</code> | Integer value for assigned count. |
| <code>selected?</code> | [<code>CcbNpcSelectedMissionSnapshot</code>](services-npcs.md#ccbnpcselectedmissionsnapshot) | Configuration field for selected. |
| <code>selected_stale</code> | <code>boolean</code> | Boolean flag for selected stale. |

#### `CcbNpcDialogueResult` {#ccbnpcdialogueresult}

<!-- ccb-lua-class:CcbNpcDialogueResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:18178</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18178)

Data structure for ccb npc dialogue result.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>CcbNpcDialogueStatus</code> | Native synchronous start/completion outcome. |
| <code>started</code> | <code>boolean</code> | True only when the native dialogue UI started. |
| <code>completed</code> | <code>boolean</code> | True only after a started dialogue synchronously ended. |

#### `CcbPlatformDialogueDeferredTranslation` {#ccbplatformdialoguedeferredtranslation}

<!-- ccb-lua-class:CcbPlatformDialogueDeferredTranslation -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13018)

Data structure for ccb platform dialogue deferred translation.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>context?</code> | <code>string</code> | Optional GNU gettext context for the source text. |

#### `CcbPlatformDialogueEndHook` {#ccbplatformdialogueendhook}

<!-- ccb-lua-class:CcbPlatformDialogueEndHook -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12677</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12677)

Data structure for ccb platform dialogue end hook.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | Actual dialogue speaker; no positional avatar fallback. |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | The exact entity handle or detached non-entity snapshot. |
| <code>last_topic</code> | <code>string</code> | Last processed dialogue topic id. |
| <code>by_radio?</code> | <code>boolean</code> | Present and true only when the dialogue runs over radio contact. |
| <code>reason?</code> | <code>string</code> | Present only when the dialogue was opened with a reason string. |

#### `CcbPlatformDialogueExtensionDescriptor` {#ccbplatformdialogueextensiondescriptor}

<!-- ccb-lua-class:CcbPlatformDialogueExtensionDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13048)

Data structure for ccb platform dialogue extension descriptor.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native dialogue topic id to extend. |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | Insert responses before the native standard exits. |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | Configuration field for responses. |

#### `CcbPlatformDialogueLimits` {#ccbplatformdialoguelimits}

<!-- ccb-lua-class:CcbPlatformDialogueLimits -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13053</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13053)

Data structure for ccb platform dialogue limits.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>topics</code> | <code>integer</code> | Integer value for topics. |
| <code>extensions</code> | <code>integer</code> | Integer value for extensions. |
| <code>responses_per_topic</code> | <code>integer</code> | Integer value for responses per topic. |
| <code>id_bytes</code> | <code>integer</code> | Integer value for id bytes. |
| <code>text_bytes</code> | <code>integer</code> | Integer value for text bytes. |

#### `CcbPlatformDialogueOptionHook` {#ccbplatformdialogueoptionhook}

<!-- ccb-lua-class:CcbPlatformDialogueOptionHook -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12669)

Data structure for ccb platform dialogue option hook.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | Actual dialogue speaker; no positional avatar fallback. |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | The exact entity handle or detached non-entity snapshot. |
| <code>current_topic</code> | <code>string</code> | Topic being left. |
| <code>selected_topic</code> | <code>string</code> | Topic selected by the native dialogue response. |
| <code>by_radio?</code> | <code>boolean</code> | Present and true only when the dialogue runs over radio contact. |
| <code>reason?</code> | <code>string</code> | Present only when the dialogue was opened with a reason string. |

#### `CcbPlatformDialogueRenderHook` {#ccbplatformdialoguerenderhook}

<!-- ccb-lua-class:CcbPlatformDialogueRenderHook -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13074</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13074)

Data structure for ccb platform dialogue render hook.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | Actual dialogue speaker; no positional avatar fallback. |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | The exact entity handle or detached snapshot. |
| <code>has_speaker</code> | <code>boolean</code> | Whether the native speaker exists. |
| <code>has_interlocutor</code> | <code>boolean</code> | Whether the native interlocutor exists. |
| <code>by_radio</code> | <code>boolean</code> | Whether the dialogue is using radio contact. |
| <code>reason</code> | <code>string</code> | Dialogue reason, possibly empty. |
| <code>topic</code> | <code>string</code> | Topic currently being rendered. |
| <code>phase</code> | <code>&#x27;line&#x27;&#124;&#x27;responses&#x27;</code> | Return a string for `line`, or CcbPlatformDialogueResponse[] for `responses`. |

#### `CcbPlatformDialogueResponse` {#ccbplatformdialogueresponse}

<!-- ccb-lua-class:CcbPlatformDialogueResponse -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12812)

Data structure for ccb platform dialogue response.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | Player response displayed by the native dialogue window. |
| <code>topic?</code> | <code>string</code> | Next native or Lua-owned topic; defaults to `TALK_NONE`. |

#### `CcbPlatformDialogueResponseDescriptor` {#ccbplatformdialogueresponsedescriptor}

<!-- ccb-lua-class:CcbPlatformDialogueResponseDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13021)

Data structure for ccb platform dialogue response descriptor.

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | Player response displayed by the native dialogue window. |
| <code>text_translation?</code> | [<code>CcbPlatformDialogueDeferredTranslation</code>](#ccbplatformdialoguedeferredtranslation) | Explicitly defer translation of `text`; an empty table means no context. Without this field, `text` stays literal. |
| <code>topic?</code> | <code>string</code> | Next native or Lua-owned topic; defaults to `TALK_NONE`. |
| <code>condition?</code> | <code>boolean&#124;fun(context: PlatformDialogueContext): boolean</code> | Evaluated while generating the response; false hides it unless failure UI is configured. |
| <code>text_condition?</code> | <code>boolean&#124;fun(context: PlatformDialogueContext): boolean</code> | Evaluated during option-line creation after |
| <code>false_text?</code> | <code>string</code> | response generation and speaker effects; false displays `false_text`. Alternate response text; requires `text_condition` and stays literal unless `false_text_translation` is provided. |
| <code>false_text_translation?</code> | [<code>CcbPlatformDialogueDeferredTranslation</code>](#ccbplatformdialoguedeferredtranslation) | Explicitly defer translation of `false_text`; requires `false_text` and `text_condition`. |
| <code>success_consequence?</code> | <code>&#x27;none&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;helpless&#x27;&#124;&#x27;action&#x27;</code> | Native success consequence applied by the response effect. |
| <code>switch?</code> | <code>boolean</code> | Stop later switch responses after this response matches. |
| <code>default?</code> | <code>boolean</code> | This switch response is the fallback when no earlier switch response matched. |
| <code>on_action?</code> | <code>fun(context: PlatformDialogueContext, trial_success: boolean): nil</code> | Runs in the selected native success/failure effect stage before opinion and hostility checks; return values are ignored. |
| <code>success_opinion?</code> | <code>table&lt;string, integer&gt;</code> | Native success opinion deltas (`trust`, `fear`, `value`, `anger`, `owed`, `sold`), applied after `on_action`. |
| <code>on_select?</code> | <code>fun(context: PlatformDialogueContext): string&#124;{ topic?: string }&#124;nil</code> | Runs after the native response effect and may override its next topic. |

#### `CcbPlatformDialogueStartHook` {#ccbplatformdialoguestarthook}

<!-- ccb-lua-class:CcbPlatformDialogueStartHook -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:12662</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12662)

Data structure for ccb platform dialogue start hook.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | Actual dialogue speaker; no positional avatar fallback. |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | The exact entity handle or detached non-entity snapshot. |
| <code>initial_topic</code> | <code>string</code> | Initial dialogue topic id. |
| <code>by_radio?</code> | <code>boolean</code> | Present and true only when the dialogue runs over radio contact. |
| <code>reason?</code> | <code>string</code> | Present only when the dialogue was opened with a reason string. |

#### `CcbPlatformDialogueTopicDescriptor` {#ccbplatformdialoguetopicdescriptor}

<!-- ccb-lua-class:CcbPlatformDialogueTopicDescriptor -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:13039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13039)

Data structure for ccb platform dialogue topic descriptor.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native dialogue topic id. |
| <code>dynamic_line</code> | <code>string&#124;fun(context: PlatformDialogueContext): string</code> | The callback runs when the line is generated. Translate each source fragment with `ccb.services.translate` inside it, then compose the returned strings with Lua's `..` operator to preserve separate gettext keys and contexts. |
| <code>dynamic_line_translation?</code> | [<code>CcbPlatformDialogueDeferredTranslation</code>](#ccbplatformdialoguedeferredtranslation) | Explicitly defer translation of a static `dynamic_line`; without this field, static lines and callback results stay literal. |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | Configuration field for responses. |
| <code>on_enter?</code> | <code>fun(context: PlatformDialogueContext): nil</code> | Writable callback run in the native speaker-effect stage after response generation. Store any once-only marker explicitly on the intended actor. |
| <code>speaker_effects?</code> | <code>(fun(context: PlatformDialogueContext): nil)&#124;(fun(context: PlatformDialogueContext): nil)[]</code> | Alternative function or ordered callback array for the same stage; takes precedence over on_enter. |

#### `StaticDialogueAction` {#staticdialogueaction}

<!-- ccb-lua-class:StaticDialogueAction -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10319)

A native effect usable in an ordered dialogue definition.

#### `StaticDialogueConditionalLine` {#staticdialogueconditionalline}

<!-- ccb-lua-class:StaticDialogueConditionalLine -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10270</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10270)

Data structure for static dialogue conditional line.

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>when</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | Configuration field for when. |
| <code>yes?</code> | <code>StaticDialogueLine</code> | Configuration field for yes. |
| <code>no?</code> | <code>StaticDialogueLine</code> | Configuration field for no. |

#### `StaticDialogueEffectOptions` {#staticdialogueeffectoptions}

<!-- ccb-lua-class:StaticDialogueEffectOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10321</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10321)

Data structure for static dialogue effect options.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>turns?</code> | <code>integer</code> | Duration in turns. Required if the effect is temporary. |
| <code>permanent?</code> | <code>boolean</code> | Apply a permanent effect. |
| <code>body_part?</code> | <code>StaticDialogueStringValue</code> | Defaults to the whole body. |
| <code>force?</code> | <code>boolean</code> | Apply despite ordinary immunity rules. |
| <code>intensity?</code> | <code>number</code> | Defaults to the native initial intensity. |

#### `StaticDialogueEntryRule` {#staticdialogueentryrule}

<!-- ccb-lua-class:StaticDialogueEntryRule -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10526)

Data structure for static dialogue entry rule.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | Checked after reply generation. |
| <code>once?</code> | <code>string</code> | Persist a once-per-speaker marker under the primary topic id. |
| <code>actions?</code> | <code>(StaticDialogueNativeAction&#124;StaticDialogueAction)[]</code> | Executed in order when the rule applies. |
| <code>opinion?</code> | [<code>StaticDialogueOpinion</code>](#staticdialogueopinion) | Configuration field for opinion. |
| <code>mission_opinion?</code> | [<code>StaticDialogueOpinion</code>](#staticdialogueopinion) | Configuration field for mission opinion. |

#### `StaticDialogueGenderedLine` {#staticdialoguegenderedline}

<!-- ccb-lua-class:StaticDialogueGenderedLine -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10260</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10260)

Data structure for static dialogue gendered line.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>gendered</code> | <code>string</code> | String or ID for gendered. |
| <code>participants</code> | <code>StaticDialogueParticipant[]</code> | Array list for participants. |

#### `StaticDialogueHandlerLine` {#staticdialoguehandlerline}

<!-- ccb-lua-class:StaticDialogueHandlerLine -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10278)

Data structure for static dialogue handler line.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | Registered handler id returning a dialogue string. |

#### `StaticDialogueJoinedLine` {#staticdialoguejoinedline}

<!-- ccb-lua-class:StaticDialogueJoinedLine -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10267)

Data structure for static dialogue joined line.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>joined</code> | <code>StaticDialogueLine[]</code> | Concatenate each line in order. |

#### `StaticDialogueLocalizedVariable` {#staticdialoguelocalizedvariable}

<!-- ccb-lua-class:StaticDialogueLocalizedVariable -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10151</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10151) · **Inherits:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

Data structure for static dialogue localized variable.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>fallback?</code> | <code>string&#124;LocalizedText</code> | Text to translate when the variable is missing. |

#### `StaticDialogueMissionResult` {#staticdialoguemissionresult}

<!-- ccb-lua-class:StaticDialogueMissionResult -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10328)

Data structure for static dialogue mission result.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>success?</code> | <code>boolean</code> | Conclude the mission. |
| <code>step?</code> | <code>integer</code> | Advance the mission to this step. Supply either step or success. |

#### `StaticDialogueOpinion` {#staticdialogueopinion}

<!-- ccb-lua-class:StaticDialogueOpinion -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10477)

Data structure for static dialogue opinion.

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>trust?</code> | <code>integer</code> | Integer value for trust. |
| <code>fear?</code> | <code>integer</code> | Integer value for fear. |
| <code>value?</code> | <code>integer</code> | Integer value for value. |
| <code>anger?</code> | <code>integer</code> | Integer value for anger. |
| <code>owed?</code> | <code>integer</code> | Integer value for owed. |
| <code>sold?</code> | <code>integer</code> | Integer value for sold. |

#### `StaticDialogueOutcome` {#staticdialogueoutcome}

<!-- ccb-lua-class:StaticDialogueOutcome -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10485)

Data structure for static dialogue outcome.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>next_topic?</code> | <code>string</code> | Native topic id. |
| <code>native_actions?</code> | <code>StaticDialogueNativeAction[]</code> | Built-in conversation operations in execution order. |
| <code>actions?</code> | <code>(StaticDialogueNativeAction&#124;StaticDialogueAction)[]</code> | Ordered actions. Supply either actions or native_actions. |
| <code>opinion?</code> | [<code>StaticDialogueOpinion</code>](#staticdialogueopinion) | Configuration field for opinion. |
| <code>mission_opinion?</code> | [<code>StaticDialogueOpinion</code>](#staticdialogueopinion) | Configuration field for mission opinion. |

#### `StaticDialoguePetOptions` {#staticdialoguepetoptions}

<!-- ccb-lua-class:StaticDialoguePetOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10447)

Data structure for static dialogue pet options.

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cost?</code> | <code>integer</code> | Integer value for cost. |
| <code>count?</code> | <code>integer</code> | Integer value for count. |
| <code>pacified?</code> | <code>boolean</code> | Boolean flag for pacified. |
| <code>name?</code> | <code>string&#124;LocalizedText&#124;StaticDialogueLocalizedVariable</code> | Translatable text for name. |

#### `StaticDialoguePredicate` {#staticdialoguepredicate}

<!-- ccb-lua-class:StaticDialoguePredicate -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10142)

A native predicate usable in ordered dialogue definitions.

#### `StaticDialogueRandomLine` {#staticdialoguerandomline}

<!-- ccb-lua-class:StaticDialogueRandomLine -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10264)

Data structure for static dialogue random line.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>choices</code> | <code>StaticDialogueLine[]</code> | Choose one with the native dialogue RNG. |

#### `StaticDialogueRepeatReply` {#staticdialoguerepeatreply}

<!-- ccb-lua-class:StaticDialogueRepeatReply -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10519</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10519)

Data structure for static dialogue repeat reply.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>reply</code> | [<code>StaticDialogueReply</code>](#staticdialoguereply) | Configuration field for reply. |
| <code>items?</code> | <code>string[]</code> | Match items in inventory. |
| <code>categories?</code> | <code>string[]</code> | Match items by category. |
| <code>interlocutor_inventory?</code> | <code>boolean</code> | Use the interlocutor's inventory. |
| <code>include_containers?</code> | <code>boolean</code> | Compare category against a container's contents. |

#### `StaticDialogueReply` {#staticdialoguereply}

<!-- ccb-lua-class:StaticDialogueReply -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10503</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10503) · **Inherits:** [<code>StaticDialogueOutcome</code>](#staticdialogueoutcome)

Data structure for static dialogue reply.

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | Determine whether the reply is available. |
| <code>show_when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | Show the reply even if the availability rule fails. |
| <code>text?</code> | <code>string&#124;LocalizedText</code> | Translatable text for text. |
| <code>text_when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | Condition determining whether `text` or `false_text` is shown. |
| <code>false_text?</code> | <code>string&#124;LocalizedText</code> | Alternate text displayed when `text_when` evaluates to false. |
| <code>trial?</code> | [<code>StaticDialogueTrial</code>](#staticdialoguetrial) | Configuration field for trial. |
| <code>success?</code> | [<code>StaticDialogueOutcome</code>](#staticdialogueoutcome) | Configuration field for success. |
| <code>failure?</code> | [<code>StaticDialogueOutcome</code>](#staticdialogueoutcome) | Configuration field for failure. |
| <code>switch?</code> | <code>boolean</code> | Boolean flag for switch. |
| <code>default?</code> | <code>boolean</code> | Boolean flag for default. |
| <code>show_always?</code> | <code>boolean</code> | Boolean flag for show always. |
| <code>show_reason?</code> | <code>string</code> | String or ID for show reason. |
| <code>failure_topic?</code> | <code>string</code> | String or ID for failure topic. |
| <code>failure_explanation?</code> | <code>string&#124;LocalizedText</code> | Translatable text for failure explanation. |

#### `StaticDialogueSpecialLine` {#staticdialoguespecialline}

<!-- ccb-lua-class:StaticDialogueSpecialLine -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10275)

Data structure for static dialogue special line.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>special</code> | <code>&#x27;hint&#x27;&#124;&#x27;consume_reason&#x27;&#124;&#x27;list_faction_camp_sites&#x27;</code> | Configuration field for special. |

#### `StaticDialogueStringVariable` {#staticdialoguestringvariable}

<!-- ccb-lua-class:StaticDialogueStringVariable -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10148) · **Inherits:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

Data structure for static dialogue string variable.

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>fallback?</code> | <code>string</code> | String used when the variable is missing, defaulting to an empty string. |

#### `StaticDialogueTopicOptions` {#staticdialoguetopicoptions}

<!-- ccb-lua-class:StaticDialogueTopicOptions -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10533</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10533)

Data structure for static dialogue topic options.

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string&#124;string[]</code> | Topic id or aliases. |
| <code>line?</code> | <code>StaticDialogueLine</code> | Configuration field for line. |
| <code>replies?</code> | <code>StaticDialogueReply[]</code> | Array list for replies. |
| <code>repeat_replies?</code> | <code>StaticDialogueRepeatReply[]</code> | Array list for repeat replies. |
| <code>on_enter?</code> | <code>StaticDialogueEntryRule[]</code> | Topic entry rules executed in registration order. |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | Boolean flag for insert before standard exits. |
| <code>replace_native_replies?</code> | <code>boolean</code> | Boolean flag for replace native replies. |

#### `StaticDialogueTrial` {#staticdialoguetrial}

<!-- ccb-lua-class:StaticDialogueTrial -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10496</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10496)

Data structure for static dialogue trial.

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind?</code> | <code>&#x27;none&#x27;&#124;&#x27;lie&#x27;&#124;&#x27;persuade&#x27;&#124;&#x27;intimidate&#x27;&#124;&#x27;skill_check&#x27;&#124;&#x27;condition&#x27;</code> | Configuration field for kind. |
| <code>difficulty?</code> | <code>integer</code> | Required for an active trial. |
| <code>skill?</code> | <code>string</code> | Required for a skill check. |
| <code>when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | Required when kind is 'condition'. |
| <code>modifiers?</code> | <code>StaticDialogueTrialModifier[]</code> | Array list for modifiers. |

#### `StaticDialogueTrialModifier` {#staticdialoguetrialmodifier}

<!-- ccb-lua-class:StaticDialogueTrialModifier -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10492</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10492)

Data structure for static dialogue trial modifier.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>score</code> | <code>string</code> | Native dialogue trial score id. |
| <code>scale</code> | <code>integer</code> | Integer value for scale. |

#### `StaticDialogueVariable` {#staticdialoguevariable}

<!-- ccb-lua-class:StaticDialogueVariable -->
**Defined at:** [<code>data/lua/types/ccb_platform_v1.d.lua:10144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10144)

Data structure for static dialogue variable.

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scope</code> | <code>&#x27;speaker&#x27;&#124;&#x27;interlocutor&#x27;&#124;&#x27;global&#x27;&#124;&#x27;conversation&#x27;&#124;&#x27;indirect&#x27;</code> | Configuration field for scope. |
| <code>key</code> | <code>string</code> | Existing variable key, including when it was set by older content. |
