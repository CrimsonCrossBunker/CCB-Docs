---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.dialogue
title: NPC Dialogue System (ccb.dialogue)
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
translation_source_fingerprint: 0582c72dc8d2d27aef1775e6b72c9a1b2420b0d0545fb11e57960bee0d49fca1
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

# NPC Dialogue System (ccb.dialogue)

> Generated from CCB Lua Platform v1 contracts and LuaLS declarations; do not edit by hand.
> Verified commit: `190733344837853438b0954ab27d54926f060802` · [Mod API Dictionary](../index.md) · [Cheatsheet](../cheatsheet.md) · [Hooks & Events Dictionary](../hooks-reference.md) · [Platform Overview](../overview.md) · [Complete Class, Function & A–Z Index](class-index.md)
> **Companion tutorials:** [Dialogue & Mapgen](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=41 volume_functions=85 -->
**Machine source:** `data/lua/reference/ccb_platform_api_v1.json`, `data/lua/types/ccb_platform_v1.d.lua`

**Contract summary:** 1494 classes, 2098 functions, 55 type aliases, 183 native export roots (411 registration files); this volume covers 41 classes and 85 functions.

**Dictionary Volumes:** [Entrypoint and Core Types](entrypoint-and-core.md) · [Content Definitions and Builders (ccb.content)](content.md) · [Runtime and Event Payloads (ccb.runtime)](runtime-and-events.md) · [Domain Services (ccb.services)](services.md) · **NPC Dialogue System (ccb.dialogue)** · [State, Tasks, and Presentation](state-tasks-presentation.md) · [Complete Class, Function & A–Z Index](class-index.md)

`ccb.dialogue` provides typed NPC dialogue topic registration (`register_topic`), topic extensions (`extend_topic`), `PlatformDialogueContext`, and static dialogue actions/predicates.

> For declarative dialogue (`ccb.content.define_dialogue_topic`), 18 predicates, 24 actions, 118 built-in string actions, and widget conditions, see [Declarative Dialogue & Widget Reference](declarative-dialogue.md).

## Dialogue Core Entrypoints at a Glance

| Service | Type | Functions |
| --- | --- | --- |
| <code>ccb.dialogue</code> | [<code>CcbPlatformDialogueApi</code>](#ccbplatformdialogueapi) | 3 |
| <code>ccb.content.dialogue_predicates</code> | [<code>StaticDialoguePredicates</code>](#staticdialoguepredicates) | 18 |
| <code>ccb.content.dialogue_actions</code> | [<code>StaticDialogueActions</code>](#staticdialogueactions) | 24 |
| <code>PlatformDialogueContext</code> | [<code>PlatformDialogueContext</code>](#platformdialoguecontext) | 38 |

## Types and API Reference

### CcbPlatformDialogueApi

<!-- ccb-lua-class:CcbPlatformDialogueApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13060</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13060)

**Methods and Functions (3):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformDialogueApi.extend_topic --><code>CcbPlatformDialogueApi.extend_topic(descriptor)</code> | <code>descriptor</code>: <code>CcbPlatformDialogueExtensionDescriptor</code> | <code>integer</code> — registration_id | none |
| <!-- ccb-lua-function:CcbPlatformDialogueApi.limits --><code>CcbPlatformDialogueApi.limits()</code> | none | <code>CcbPlatformDialogueLimits</code> | none |
| <!-- ccb-lua-function:CcbPlatformDialogueApi.register_topic --><code>CcbPlatformDialogueApi.register_topic(descriptor)</code> | <code>descriptor</code>: <code>CcbPlatformDialogueTopicDescriptor</code> | <code>integer</code> — registration_id | none |

### PlatformDialogueContext

<!-- ccb-lua-class:PlatformDialogueContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12816</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12816)

**Methods and Functions (38):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:PlatformDialogueContext.assigned_mission_count --><code>PlatformDialogueContext:assigned_mission_count()</code> | none | <code>integer</code> | Return the native dialogue's assigned-mission list size, filtered for its alpha owner. This reads the live dialogue list and is available only during its callback session. |
| <!-- ccb-lua-function:PlatformDialogueContext.by_radio --><code>PlatformDialogueContext:by_radio()</code> | none | <code>boolean</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.clear_selected_mission --><code>PlatformDialogueContext:clear_selected_mission()</code> | none | <code>nil</code> | Clear the current native NPC interlocutor's selected mission using the native TALK `clear_mission` behavior, including its follow-up and selection ordering. Only available during a writable `on_action` callback; non-NPC interlocutors and missing/unassigned selections keep the native no-op behavior. |
| <!-- ccb-lua-function:PlatformDialogueContext.end_interlocutor_conversation --><code>PlatformDialogueContext:end_interlocutor_conversation()</code> | none | <code>nil</code> | Apply the native TALK end-conversation operation to the current NPC interlocutor, including its message and `TALK_DONE` first topic. Only available during a writable `on_action` callback; non-NPC interlocutors keep the native no-op behavior. |
| <!-- ccb-lua-function:PlatformDialogueContext.evaluate_conditional --><code>PlatformDialogueContext:evaluate_conditional(key)</code> | <code>key</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.expand_text --><code>PlatformDialogueContext:expand_text(text, item_id)</code> | <code>text</code>: <code>string</code> — Raw native text; empty, long and embedded-NUL bytes are passed to the native parser without an extra byte limit.<br><code>item_id?</code>: <code>string</code> — Raw native item ID; omitted or empty means the native null ID. Native registration and diagnostic behavior is retained. | <code>string</code> | Expands snippets and tags once against this live dialogue, including its context variables, using the shared native RNG. Requires a valid context; does not write dialogue variables. |
| <!-- ccb-lua-function:PlatformDialogueContext.fail_selected_mission --><code>PlatformDialogueContext:fail_selected_mission()</code> | none | <code>nil</code> | Apply the native TALK mission-failure operation to the current NPC interlocutor's selected mission. This preserves its opinion penalty and native mission failure processing. Only available during a writable `on_action` callback; a non-NPC interlocutor or missing selection keeps the native no-op behavior. |
| <!-- ccb-lua-function:PlatformDialogueContext.gendered_text --><code>PlatformDialogueContext:gendered_text(text, participants)</code> | <code>text</code>: <code>string</code> — Source text, including empty or embedded-NUL text.<br><code>participants</code>: <code>(&#x27;speaker&#x27;&#124;&#x27;interlocutor&#x27;)[]</code> — Participants whose genders affect the translation. | <code>string</code> | Translate a line with the live native participants' grammatical genders. Retains native dialogue catalog contexts; does not expand snippets or dialogue tags. |
| <!-- ccb-lua-function:PlatformDialogueContext.generation --><code>PlatformDialogueContext:generation()</code> | none | <code>integer</code> — Current dialogue session generation; stale contexts cannot be reused. | none |
| <!-- ccb-lua-function:PlatformDialogueContext.get --><code>PlatformDialogueContext:get(key)</code> | <code>key</code>: <code>string</code> | <code>boolean&#124;number&#124;string&#124;NullValue&#124;nil</code> — value | none |
| <!-- ccb-lua-function:PlatformDialogueContext.get_number --><code>PlatformDialogueContext:get_number(key)</code> | <code>key</code>: <code>string</code> | <code>number&#124;nil</code> — value | none |
| <!-- ccb-lua-function:PlatformDialogueContext.get_string --><code>PlatformDialogueContext:get_string(key)</code> | <code>key</code>: <code>string</code> — Raw native variable key, including empty, NUL-containing and long text. | <code>string&#124;nil</code> — value | Read this live frame's native string slot; missing is nil, present Null/type mismatch is empty. Preserves native type diagnostics without serializing arrays; usable only while this context is valid. |
| <!-- ccb-lua-function:PlatformDialogueContext.grant_item_to_speaker --><code>PlatformDialogueContext:grant_item_to_speaker(item_type)</code> | <code>item_type</code>: <code>GameId</code> — GameId&lt;item&gt; | <code>nil</code> | Grant one native-default item to the current native dialogue alpha. Only available in a writable `on_action` callback. Preserves native i_add_or_drop behavior, default ammunition, one charge for charge-counted items, PRESERVE_SPAWN_LOC, and the beta-dependent native popup. This API accepts only a typed item ID; it does not model item groups or EOC selectors. |
| <!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor --><code>PlatformDialogueContext:has_interlocutor()</code> | none | <code>boolean</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor_effect --><code>PlatformDialogueContext:has_interlocutor_effect(effect_type)</code> | <code>effect_type</code>: <code>GameId</code> — GameId&lt;effect&gt; | <code>boolean</code> | Query the current native dialogue interlocutor for an effect. With no explicit body-part parameter, this preserves TALK's implicit lookup using the current dialogue reason when it names a valid body part. |
| <!-- ccb-lua-function:PlatformDialogueContext.has_reason --><code>PlatformDialogueContext:has_reason()</code> | none | <code>boolean</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.has_speaker --><code>PlatformDialogueContext:has_speaker()</code> | none | <code>boolean</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.interlocutor --><code>PlatformDialogueContext:interlocutor()</code> | none | <code>CcbDialogueParticipant&#124;nil</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.interlocutor_at_safe_space --><code>PlatformDialogueContext:interlocutor_at_safe_space()</code> | none | <code>boolean</code> | Query the current native beta talker using the native safe-space check. Available only during the callback; returns false without beta and retains no actor reference. |
| <!-- ccb-lua-function:PlatformDialogueContext.interlocutor_variable_string --><code>PlatformDialogueContext:interlocutor_variable_string(key)</code> | <code>key</code>: <code>string</code> — Raw native variable key, including empty, NUL-containing and long text. | <code>string&#124;nil</code> — value | Read the live native interlocutor's variable string slot, independently of its converted handle kind. Missing is nil; present Null is empty, and other type mismatches preserve native diagnostics. |
| <!-- ccb-lua-function:PlatformDialogueContext.offer_item_to_interlocutor --><code>PlatformDialogueContext:offer_item_to_interlocutor(use_item)</code> | <code>use_item</code>: <code>boolean</code> — True asks the interlocutor to use, consume, or equip the offered item; false asks it to carry the item. | <code>string</code> — native_reason | Offer a carried item to the current interlocutor from a writable `on_action` callback. Local offers return the native result immediately. A remote NPC offer queues selection and returns an empty string while pending. The final result is stored in the dialogue reason before the next topic. Non-NPC talkers use their native override; the base talker returns "Nope.". |
| <!-- ccb-lua-function:PlatformDialogueContext.purchase_pet --><code>PlatformDialogueContext:purchase_pet(monster_type, options)</code> | <code>monster_type</code>: <code>GameId</code> — GameId&lt;monster&gt;<br><code>options?</code>: <code>PlatformPurchasePetOptions</code> | <code>boolean</code> — native_result | Buy a pet through the native dialogue alpha and beta talkers. Native payment, placement, pet/pacified state, naming, and feedback are preserved. A false result means the native buyer rejected the purchase; partial placement still uses the native success result. Only available in writable `on_action`. |
| <!-- ccb-lua-function:PlatformDialogueContext.reason --><code>PlatformDialogueContext:reason()</code> | none | <code>string</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.remove --><code>PlatformDialogueContext:remove(key)</code> | <code>key</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.roll_trial --><code>PlatformDialogueContext:roll_trial(kind, difficulty, skill)</code> | <code>kind</code>: <code>string</code><br><code>difficulty</code>: <code>integer</code><br><code>skill?</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.sample_technique --><code>PlatformDialogueContext:sample_technique(critical, dodge_counter, block_counter, blacklist)</code> | <code>critical</code>: <code>boolean</code><br><code>dodge_counter</code>: <code>boolean</code><br><code>block_counter</code>: <code>boolean</code><br><code>blacklist?</code>: <code>(string&#124;GameId)[]</code> — Raw technique IDs; duplicates/order preserved, typed entries use martial_art_technique kind. | <code>string</code> — technique Native ID text, including the no-selection fallback. | Sample a native technique for the live speaker against its Creature interlocutor. Available in read callbacks. Advances the shared native RNG without executing an attack; retains native tec_none/empty fallback text and requires this context to remain valid. |
| <!-- ccb-lua-function:PlatformDialogueContext.set --><code>PlatformDialogueContext:set(key, value)</code> | <code>key</code>: <code>string</code><br><code>value</code>: <code>boolean&#124;number&#124;string&#124;NullValue&#124;nil</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.set_conditional --><code>PlatformDialogueContext:set_conditional(key, value)</code> | <code>key</code>: <code>string</code><br><code>value</code>: <code>boolean</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.set_interlocutor_variable_string --><code>PlatformDialogueContext:set_interlocutor_variable_string(key, value)</code> | <code>key</code>: <code>string</code> — Native key, with no added prefix.<br><code>value</code>: <code>string</code> — Saved native value. | <code>nil</code> | Write the live interlocutor's native string variable (including NPCs, monsters, and talker_furniture computers) when an interlocutor is present. Only available during a writable response action. |
| <!-- ccb-lua-function:PlatformDialogueContext.set_speaker_variable_string --><code>PlatformDialogueContext:set_speaker_variable_string(key, value)</code> | <code>key</code>: <code>string</code> — Native key, with no added prefix.<br><code>value</code>: <code>string</code> — Saved native value. | <code>nil</code> | Write the live speaker's native string variable and emit the native variable-changed event. Only available during a writable response action. |
| <!-- ccb-lua-function:PlatformDialogueContext.speaker --><code>PlatformDialogueContext:speaker()</code> | none | <code>CcbDialogueParticipant&#124;nil</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.speaker_variable_string --><code>PlatformDialogueContext:speaker_variable_string(key)</code> | <code>key</code>: <code>string</code> — Raw native variable key, including empty, NUL-containing and long text. | <code>string&#124;nil</code> — value | Read the live native speaker's variable string slot, independently of its converted handle kind. Missing is nil; present Null is empty, and other type mismatches preserve native diagnostics. |
| <!-- ccb-lua-function:PlatformDialogueContext.start_trade --><code>PlatformDialogueContext:start_trade()</code> | none | <code>nil</code> | Open the native trade window or queue it for the remote player. Only available during a writable response action. |
| <!-- ccb-lua-function:PlatformDialogueContext.succeed_selected_mission --><code>PlatformDialogueContext:succeed_selected_mission()</code> | none | <code>nil</code> | Apply the native TALK mission-success operation to the current NPC interlocutor's selected mission. This preserves native mission wrap-up, NPC opinion, and faction reputation changes. Only available during a writable `on_action` callback; a non-NPC interlocutor or missing selection keeps the native no-op behavior. |
| <!-- ccb-lua-function:PlatformDialogueContext.topic --><code>PlatformDialogueContext:topic()</code> | none | <code>string</code> — Native dialogue topic currently being rendered or selected. | none |
| <!-- ccb-lua-function:PlatformDialogueContext.topic_item --><code>PlatformDialogueContext:topic_item()</code> | none | <code>string</code> | Read raw current-item ID text from this live dialogue frame, without ID validation. An activated EOC uses its own copied frame and does not inherit the source frame's current item. |
| <!-- ccb-lua-function:PlatformDialogueContext.trial_chance --><code>PlatformDialogueContext:trial_chance(kind, difficulty, skill)</code> | <code>kind</code>: <code>string</code><br><code>difficulty</code>: <code>integer</code><br><code>skill?</code>: <code>string</code> | <code>integer</code> | none |
| <!-- ccb-lua-function:PlatformDialogueContext.valid --><code>PlatformDialogueContext:valid()</code> | none | <code>boolean</code> — Whether this callback-scoped context can still be used. | none |

### StaticDialogueActions

<!-- ccb-lua-class:StaticDialogueActions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10332)

**Methods and Functions (24):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:StaticDialogueActions.add_effect --><code>StaticDialogueActions.add_effect(role, id, options)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code><br><code>options</code>: <code>StaticDialogueEffectOptions</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.adjust_faction_trust --><code>StaticDialogueActions.adjust_faction_trust(amount)</code> | <code>amount</code>: <code>number</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.assign_mission --><code>StaticDialogueActions.assign_mission(id, deadline)</code> | <code>id</code>: <code>StaticDialogueStringValue</code><br><code>deadline?</code>: <code>number</code> — Absolute turn measured from turn zero. Zero uses the mission's own deadline. | <code>StaticDialogueAction</code> | Assign a new mission of the specified type to the speaker. |
| <!-- ccb-lua-function:StaticDialogueActions.clear_actor_value --><code>StaticDialogueActions.clear_actor_value(role, key)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>key</code>: <code>string</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.conditional --><code>StaticDialogueActions.conditional(when, then_actions, else_actions)</code> | <code>when</code>: <code>StaticDialoguePredicate</code><br><code>then_actions</code>: <code>StaticDialogueAction&#124;StaticDialogueAction[]</code><br><code>else_actions?</code>: <code>StaticDialogueAction&#124;StaticDialogueAction[]</code> | <code>StaticDialogueAction</code> | Run an action or list of actions conditionally based on a dialogue predicate. |
| <!-- ccb-lua-function:StaticDialogueActions.finish_mission --><code>StaticDialogueActions.finish_mission(id, result)</code> | <code>id</code>: <code>StaticDialogueStringValue</code><br><code>result</code>: <code>StaticDialogueMissionResult</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.give_equipment --><code>StaticDialogueActions.give_equipment(allowance)</code> | <code>allowance</code>: <code>integer&#124;StaticDialogueTrialModifier[]</code> | <code>StaticDialogueAction</code> | Offer free equipment from the interlocutor up to a fixed or modifier-computed allowance. |
| <!-- ccb-lua-function:StaticDialogueActions.handler --><code>StaticDialogueActions.handler(id)</code> | <code>id</code>: <code>string</code> | <code>StaticDialogueAction</code> | Run a registered runtime handler receiving a writable dialogue context. |
| <!-- ccb-lua-function:StaticDialogueActions.notify_player --><code>StaticDialogueActions.notify_player(message, severity)</code> | <code>message</code>: <code>string&#124;LocalizedText&#124;StaticDialogueLocalizedVariable</code><br><code>severity?</code>: <code>string</code> — Native message type, default neutral. | <code>StaticDialogueAction</code> | Show a translated popup to the player speaker, offer activity interruption, and log the message. |
| <!-- ccb-lua-function:StaticDialogueActions.offer_mission --><code>StaticDialogueActions.offer_mission(id)</code> | <code>id</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.open_conversation --><code>StaticDialogueActions.open_conversation(topic)</code> | <code>topic</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialogueAction</code> | Open a topic for the avatar speaker. An empty topic uses the current interlocutor. |
| <!-- ccb-lua-function:StaticDialogueActions.purchase_pet --><code>StaticDialogueActions.purchase_pet(id, options)</code> | <code>id</code>: <code>StaticDialogueStringValue</code><br><code>options</code>: <code>StaticDialoguePetOptions</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.record_time --><code>StaticDialogueActions.record_time(target)</code> | <code>target</code>: <code>StaticDialogueVariable</code> | <code>StaticDialogueAction</code> | Write the current game turn as a number in the selected variable. |
| <!-- ccb-lua-function:StaticDialogueActions.record_turn --><code>StaticDialogueActions.record_turn(role, key)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>key</code>: <code>string</code> | <code>StaticDialogueAction</code> | Write the current turn as a string in the actor variable. |
| <!-- ccb-lua-function:StaticDialogueActions.remove_effects --><code>StaticDialogueActions.remove_effects(role, ids, body_part)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>ids</code>: <code>StaticDialogueStringValue[]</code><br><code>body_part?</code>: <code>StaticDialogueStringValue</code> — A specific part, bp_null (default), or ALL. | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.remove_items --><code>StaticDialogueActions.remove_items(role, id)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialogueAction</code> | Remove all matching items from this participant's inventory. |
| <!-- ccb-lua-function:StaticDialogueActions.replace_mutation --><code>StaticDialogueActions.replace_mutation(role, id, variant)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code><br><code>variant?</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.set_actor_value --><code>StaticDialogueActions.set_actor_value(role, key, value)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>key</code>: <code>string</code><br><code>value</code>: <code>string&#124;string[]</code> | <code>StaticDialogueAction</code> | Set an actor variable and emit the native variable-change event. An array selects a value at random. |
| <!-- ccb-lua-function:StaticDialogueActions.set_ally_rule --><code>StaticDialogueActions.set_ally_rule(rule, enabled)</code> | <code>rule</code>: <code>StaticDialogueStringValue</code><br><code>enabled</code>: <code>boolean</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.set_first_topic --><code>StaticDialogueActions.set_first_topic(topic)</code> | <code>topic</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialogueAction</code> | Change the interlocutor's opening topic for later conversations. |
| <!-- ccb-lua-function:StaticDialogueActions.set_string --><code>StaticDialogueActions.set_string(target, values, expand_tags)</code> | <code>target</code>: <code>StaticDialogueVariable</code><br><code>values</code>: <code>StaticDialogueStringValue[]</code><br><code>expand_tags?</code>: <code>boolean</code> | <code>StaticDialogueAction</code> | Choose a value, resolve it at the time of the action, and write to the target variable. |
| <!-- ccb-lua-function:StaticDialogueActions.set_translated_string --><code>StaticDialogueActions.set_translated_string(target, values, expand_tags)</code> | <code>target</code>: <code>StaticDialogueVariable</code><br><code>values</code>: <code>(string&#124;LocalizedText&#124;StaticDialogueLocalizedVariable)[]</code><br><code>expand_tags?</code>: <code>boolean</code> | <code>StaticDialogueAction</code> | none |
| <!-- ccb-lua-function:StaticDialogueActions.transfer_items --><code>StaticDialogueActions.transfer_items(id, count, debt)</code> | <code>id</code>: <code>StaticDialogueStringValue</code><br><code>count?</code>: <code>integer</code> — Default one.<br><code>debt?</code>: <code>integer</code> — Add this amount to the interlocutor's debt on success. | <code>StaticDialogueAction</code> | Transfer items or charges from the speaker to the interlocutor, including ownership and feedback. |
| <!-- ccb-lua-function:StaticDialogueActions.update_map --><code>StaticDialogueActions.update_map(id, terrain)</code> | <code>id</code>: <code>StaticDialogueStringValue</code><br><code>terrain?</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialogueAction</code> | Run a named native mapgen update at the speaker's terrain or the nearest matching terrain. Uses the participants' selected mission and refreshes the affected map cache. |

### StaticDialoguePredicates

<!-- ccb-lua-class:StaticDialoguePredicates -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10160</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10160)

**Methods and Functions (18):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:StaticDialoguePredicates.actor_state --><code>StaticDialoguePredicates.actor_state(role, state)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>state</code>: <code>StaticDialogueActorState</code> | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.all --><code>StaticDialoguePredicates.all(conditions)</code> | <code>conditions</code>: <code>StaticDialoguePredicate[]</code> | <code>StaticDialoguePredicate</code> | Evaluate these predicates in order until one fails. |
| <!-- ccb-lua-function:StaticDialoguePredicates.any --><code>StaticDialoguePredicates.any(conditions)</code> | <code>conditions</code>: <code>StaticDialoguePredicate[]</code> | <code>StaticDialoguePredicate</code> | Evaluate these predicates in order until one succeeds. |
| <!-- ccb-lua-function:StaticDialoguePredicates.any_equal --><code>StaticDialoguePredicates.any_equal(values)</code> | <code>values</code>: <code>StaticDialogueStringValue[]</code> | <code>StaticDialoguePredicate</code> | True when at least two evaluated strings match. |
| <!-- ccb-lua-function:StaticDialoguePredicates.assigned_missions --><code>StaticDialoguePredicates.assigned_missions(minimum, maximum)</code> | <code>minimum</code>: <code>integer</code><br><code>maximum?</code>: <code>integer</code> | <code>StaticDialoguePredicate</code> | Compare the number of assigned missions in the current conversation. |
| <!-- ccb-lua-function:StaticDialoguePredicates.available_missions --><code>StaticDialoguePredicates.available_missions(role, minimum, maximum)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>minimum</code>: <code>integer</code><br><code>maximum?</code>: <code>integer</code> | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.conversation_state --><code>StaticDialoguePredicates.conversation_state(state)</code> | <code>state</code>: <code>&#x27;daylight&#x27;&#124;&#x27;has_speaker&#x27;&#124;&#x27;radio&#x27;&#124;&#x27;has_reason&#x27;&#124;&#x27;mission_offers_generic_rewards&#x27;</code> | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.handler --><code>StaticDialoguePredicates.handler(id)</code> | <code>id</code>: <code>string</code> | <code>StaticDialoguePredicate</code> | Evaluate a registered runtime predicate handler receiving a read-only dialogue context. |
| <!-- ccb-lua-function:StaticDialoguePredicates.has_any_trait --><code>StaticDialoguePredicates.has_any_trait(role, ids)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>ids</code>: <code>StaticDialogueStringValue[]</code> | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.has_effect --><code>StaticDialoguePredicates.has_effect(role, id, intensity, body_part)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code><br><code>intensity?</code>: <code>number</code> — Minimum intensity, if supplied.<br><code>body_part?</code>: <code>StaticDialogueStringValue</code> — Defaults to the body part supplied by the conversation, if any. | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.has_flag --><code>StaticDialoguePredicates.has_flag(role, id)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.has_inventory --><code>StaticDialoguePredicates.has_inventory(role, id, count, charges)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code><br><code>count?</code>: <code>number</code><br><code>charges?</code>: <code>number</code> | <code>StaticDialoguePredicate</code> | Charges and amounts use the native inventory rules for charge-counted items. |
| <!-- ccb-lua-function:StaticDialoguePredicates.has_item --><code>StaticDialoguePredicates.has_item(role, id)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialoguePredicate</code> | True when the participant has at least one item or one charge. |
| <!-- ccb-lua-function:StaticDialoguePredicates.has_mission --><code>StaticDialoguePredicates.has_mission(id)</code> | <code>id</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialoguePredicate</code> | True when the speaker owns an active mission of this type. |
| <!-- ccb-lua-function:StaticDialoguePredicates.has_trait --><code>StaticDialoguePredicates.has_trait(role, id)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.minimum_attribute --><code>StaticDialoguePredicates.minimum_attribute(role, attribute, minimum)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>attribute</code>: <code>&#x27;strength&#x27;&#124;&#x27;dexterity&#x27;&#124;&#x27;intelligence&#x27;&#124;&#x27;perception&#x27;</code><br><code>minimum</code>: <code>number</code> | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.negate --><code>StaticDialoguePredicates.negate(condition)</code> | <code>condition</code>: <code>StaticDialoguePredicate</code> | <code>StaticDialoguePredicate</code> | none |
| <!-- ccb-lua-function:StaticDialoguePredicates.wears --><code>StaticDialoguePredicates.wears(role, id)</code> | <code>role</code>: <code>StaticDialogueParticipant</code><br><code>id</code>: <code>StaticDialogueStringValue</code> | <code>StaticDialoguePredicate</code> | none |

### CcbDetachedDialogueParticipant

<!-- ccb-lua-class:CcbDetachedDialogueParticipant -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12655</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12655)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;computer&#x27;&#124;&#x27;zone&#x27;&#124;&#x27;topic&#x27;&#124;&#x27;talker&#x27;&#124;&#x27;item&#x27;</code> | Detached participant kind. |
| <code>name</code> | <code>string</code> | Bounded display name snapshot. |
| <code>position</code> | <code>TripointCoord</code> | Bounded absolute map-square position snapshot. |

### CcbInventoryConsumeDialogueSumValue

<!-- ccb-lua-class:CcbInventoryConsumeDialogueSumValue -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17554</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17554)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>coverage</code> | <code>number</code> | Shared native weighted coverage; it may exceed 1 after the final row. |
| <code>fulfilled</code> | <code>boolean</code> | Whether shared coverage reached at least 1. |
| <code>changed</code> | <code>boolean</code> | Whether any item or charge stack changed. |
| <code>removed_items</code> | <code>integer</code> | Number of whole item locations removed. |
| <code>modified_charge_stacks</code> | <code>integer</code> | Number of charge stacks partially modified. |

### CcbNpcDialogueActionsApi

<!-- ccb-lua-class:CcbNpcDialogueActionsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18167)

**Methods and Functions (2):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbNpcDialogueActionsApi.finish --><code>CcbNpcDialogueActionsApi.finish(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |
| <!-- ccb-lua-function:CcbNpcDialogueActionsApi.provoke_combat --><code>CcbNpcDialogueActionsApi.provoke_combat(handle)</code> | <code>handle</code>: <code>GameHandle</code> — Exact NPC handle. | <code>CcbResult</code> | none |

### CcbNpcDialogueMissions

<!-- ccb-lua-class:CcbNpcDialogueMissions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:17925</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17925)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>available_count</code> | <code>integer</code> | none |
| <code>assigned_count</code> | <code>integer</code> | none |
| <code>selected?</code> | <code>CcbNpcSelectedMissionSnapshot</code> | none |
| <code>selected_stale</code> | <code>boolean</code> | none |

### CcbNpcDialogueResult

<!-- ccb-lua-class:CcbNpcDialogueResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18178</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18178)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>CcbNpcDialogueStatus</code> | Native synchronous start/completion outcome. |
| <code>started</code> | <code>boolean</code> | True only when the native dialogue UI started. |
| <code>completed</code> | <code>boolean</code> | True only after a started dialogue synchronously ended. |

### CcbPlatformDialogueDeferredTranslation

<!-- ccb-lua-class:CcbPlatformDialogueDeferredTranslation -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13018)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>context?</code> | <code>string</code> | Optional GNU gettext context for the source text. |

### CcbPlatformDialogueEndHook

<!-- ccb-lua-class:CcbPlatformDialogueEndHook -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12677</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12677)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | Actual dialogue speaker; no positional avatar fallback. |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | The exact entity handle or detached non-entity snapshot. |
| <code>last_topic</code> | <code>string</code> | Last processed dialogue topic id. |
| <code>by_radio?</code> | <code>boolean</code> | Present and true only when the dialogue runs over radio contact. |
| <code>reason?</code> | <code>string</code> | Present only when the dialogue was opened with a reason string. |

### CcbPlatformDialogueExtensionDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueExtensionDescriptor -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13048)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native dialogue topic id to extend. |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | Insert responses before the native standard exits. |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | none |

### CcbPlatformDialogueLimits

<!-- ccb-lua-class:CcbPlatformDialogueLimits -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13053</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13053)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>topics</code> | <code>integer</code> | none |
| <code>extensions</code> | <code>integer</code> | none |
| <code>responses_per_topic</code> | <code>integer</code> | none |
| <code>id_bytes</code> | <code>integer</code> | none |
| <code>text_bytes</code> | <code>integer</code> | none |

### CcbPlatformDialogueOptionHook

<!-- ccb-lua-class:CcbPlatformDialogueOptionHook -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12669)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | Actual dialogue speaker; no positional avatar fallback. |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | The exact entity handle or detached non-entity snapshot. |
| <code>current_topic</code> | <code>string</code> | Topic being left. |
| <code>selected_topic</code> | <code>string</code> | Topic selected by the native dialogue response. |
| <code>by_radio?</code> | <code>boolean</code> | Present and true only when the dialogue runs over radio contact. |
| <code>reason?</code> | <code>string</code> | Present only when the dialogue was opened with a reason string. |

### CcbPlatformDialogueRenderHook

<!-- ccb-lua-class:CcbPlatformDialogueRenderHook -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13074</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13074)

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

### CcbPlatformDialogueResponse

<!-- ccb-lua-class:CcbPlatformDialogueResponse -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12812)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | Player response displayed by the native dialogue window. |
| <code>topic?</code> | <code>string</code> | Next native or Lua-owned topic; defaults to `TALK_NONE`. |

### CcbPlatformDialogueResponseDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueResponseDescriptor -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13021)

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | Player response displayed by the native dialogue window. |
| <code>text_translation?</code> | <code>CcbPlatformDialogueDeferredTranslation</code> | Explicitly defer translation of `text`; an empty table means no context. Without this field, `text` stays literal. |
| <code>topic?</code> | <code>string</code> | Next native or Lua-owned topic; defaults to `TALK_NONE`. |
| <code>condition?</code> | <code>boolean&#124;fun(context: PlatformDialogueContext): boolean</code> | Evaluated while generating the response; false hides it unless failure UI is configured. |
| <code>text_condition?</code> | <code>boolean&#124;fun(context: PlatformDialogueContext): boolean</code> | Evaluated during option-line creation after |
| <code>false_text?</code> | <code>string</code> | response generation and speaker effects; false displays `false_text`. Alternate response text; requires `text_condition` and stays literal unless `false_text_translation` is provided. |
| <code>false_text_translation?</code> | <code>CcbPlatformDialogueDeferredTranslation</code> | Explicitly defer translation of `false_text`; requires `false_text` and `text_condition`. |
| <code>success_consequence?</code> | <code>&#x27;none&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;helpless&#x27;&#124;&#x27;action&#x27;</code> | Native success consequence applied by the response effect. |
| <code>switch?</code> | <code>boolean</code> | Stop later switch responses after this response matches. |
| <code>default?</code> | <code>boolean</code> | This switch response is the fallback when no earlier switch response matched. |
| <code>on_action?</code> | <code>fun(context: PlatformDialogueContext, trial_success: boolean): nil</code> | Runs in the selected native success/failure effect stage before opinion and hostility checks; return values are ignored. |
| <code>success_opinion?</code> | <code>table&lt;string, integer&gt;</code> | Native success opinion deltas (`trust`, `fear`, `value`, `anger`, `owed`, `sold`), applied after `on_action`. |
| <code>on_select?</code> | <code>fun(context: PlatformDialogueContext): string&#124;{ topic?: string }&#124;nil</code> | Runs after the native response effect and may override its next topic. |

### CcbPlatformDialogueStartHook

<!-- ccb-lua-class:CcbPlatformDialogueStartHook -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12662</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12662)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | Actual dialogue speaker; no positional avatar fallback. |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | The exact entity handle or detached non-entity snapshot. |
| <code>initial_topic</code> | <code>string</code> | Initial dialogue topic id. |
| <code>by_radio?</code> | <code>boolean</code> | Present and true only when the dialogue runs over radio contact. |
| <code>reason?</code> | <code>string</code> | Present only when the dialogue was opened with a reason string. |

### CcbPlatformDialogueTopicDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueTopicDescriptor -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:13039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13039)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | Native dialogue topic id. |
| <code>dynamic_line</code> | <code>string&#124;fun(context: PlatformDialogueContext): string</code> | The callback runs when the line is generated. Translate each source fragment with `ccb.services.translate` inside it, then compose the returned strings with Lua's `..` operator to preserve separate gettext keys and contexts. |
| <code>dynamic_line_translation?</code> | <code>CcbPlatformDialogueDeferredTranslation</code> | Explicitly defer translation of a static `dynamic_line`; without this field, static lines and callback results stay literal. |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | none |
| <code>on_enter?</code> | <code>fun(context: PlatformDialogueContext): nil</code> | Writable callback run in the native speaker-effect stage after response generation. Store any once-only marker explicitly on the intended actor. |
| <code>speaker_effects?</code> | <code>(fun(context: PlatformDialogueContext): nil)&#124;(fun(context: PlatformDialogueContext): nil)[]</code> | Alternative function or ordered callback array for the same stage; takes precedence over on_enter. |

### StaticDialogueAction

<!-- ccb-lua-class:StaticDialogueAction -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10319)

A native effect usable in an ordered dialogue definition.

### StaticDialogueConditionalLine

<!-- ccb-lua-class:StaticDialogueConditionalLine -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10270</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10270)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>when</code> | <code>StaticDialoguePredicate</code> | none |
| <code>yes?</code> | <code>StaticDialogueLine</code> | none |
| <code>no?</code> | <code>StaticDialogueLine</code> | none |

### StaticDialogueEffectOptions

<!-- ccb-lua-class:StaticDialogueEffectOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10321</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10321)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>turns?</code> | <code>integer</code> | Duration in turns. Required if the effect is temporary. |
| <code>permanent?</code> | <code>boolean</code> | Apply a permanent effect. |
| <code>body_part?</code> | <code>StaticDialogueStringValue</code> | Defaults to the whole body. |
| <code>force?</code> | <code>boolean</code> | Apply despite ordinary immunity rules. |
| <code>intensity?</code> | <code>number</code> | Defaults to the native initial intensity. |

### StaticDialogueEntryRule

<!-- ccb-lua-class:StaticDialogueEntryRule -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10526)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>when?</code> | <code>StaticDialoguePredicate</code> | Checked after reply generation. |
| <code>once?</code> | <code>string</code> | Persist a once-per-speaker marker under the primary topic id. |
| <code>actions?</code> | <code>(StaticDialogueNativeAction&#124;StaticDialogueAction)[]</code> | Executed in order when the rule applies. |
| <code>opinion?</code> | <code>StaticDialogueOpinion</code> | none |
| <code>mission_opinion?</code> | <code>StaticDialogueOpinion</code> | none |

### StaticDialogueGenderedLine

<!-- ccb-lua-class:StaticDialogueGenderedLine -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10260</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10260)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>gendered</code> | <code>string</code> | none |
| <code>participants</code> | <code>StaticDialogueParticipant[]</code> | none |

### StaticDialogueHandlerLine

<!-- ccb-lua-class:StaticDialogueHandlerLine -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10278)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | Registered handler id returning a dialogue string. |

### StaticDialogueJoinedLine

<!-- ccb-lua-class:StaticDialogueJoinedLine -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10267)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>joined</code> | <code>StaticDialogueLine[]</code> | Concatenate each line in order. |

### StaticDialogueLocalizedVariable

<!-- ccb-lua-class:StaticDialogueLocalizedVariable -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10151</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10151) · **Inherits:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>fallback?</code> | <code>string&#124;LocalizedText</code> | Text to translate when the variable is missing. |

### StaticDialogueMissionResult

<!-- ccb-lua-class:StaticDialogueMissionResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10328)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>success?</code> | <code>boolean</code> | Conclude the mission. |
| <code>step?</code> | <code>integer</code> | Advance the mission to this step. Supply either step or success. |

### StaticDialogueOpinion

<!-- ccb-lua-class:StaticDialogueOpinion -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10477)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>trust?</code> | <code>integer</code> | none |
| <code>fear?</code> | <code>integer</code> | none |
| <code>value?</code> | <code>integer</code> | none |
| <code>anger?</code> | <code>integer</code> | none |
| <code>owed?</code> | <code>integer</code> | none |
| <code>sold?</code> | <code>integer</code> | none |

### StaticDialogueOutcome

<!-- ccb-lua-class:StaticDialogueOutcome -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10485)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>next_topic?</code> | <code>string</code> | Native topic id. |
| <code>native_actions?</code> | <code>StaticDialogueNativeAction[]</code> | Built-in conversation operations in execution order. |
| <code>actions?</code> | <code>(StaticDialogueNativeAction&#124;StaticDialogueAction)[]</code> | Ordered actions. Supply either actions or native_actions. |
| <code>opinion?</code> | <code>StaticDialogueOpinion</code> | none |
| <code>mission_opinion?</code> | <code>StaticDialogueOpinion</code> | none |

### StaticDialoguePetOptions

<!-- ccb-lua-class:StaticDialoguePetOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10447)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cost?</code> | <code>integer</code> | none |
| <code>count?</code> | <code>integer</code> | none |
| <code>pacified?</code> | <code>boolean</code> | none |
| <code>name?</code> | <code>string&#124;LocalizedText&#124;StaticDialogueLocalizedVariable</code> | none |

### StaticDialoguePredicate

<!-- ccb-lua-class:StaticDialoguePredicate -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10142)

A native predicate usable in ordered dialogue definitions.

### StaticDialogueRandomLine

<!-- ccb-lua-class:StaticDialogueRandomLine -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10264)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>choices</code> | <code>StaticDialogueLine[]</code> | Choose one with the native dialogue RNG. |

### StaticDialogueRepeatReply

<!-- ccb-lua-class:StaticDialogueRepeatReply -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10519</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10519)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>reply</code> | <code>StaticDialogueReply</code> | none |
| <code>items?</code> | <code>string[]</code> | Match items in inventory. |
| <code>categories?</code> | <code>string[]</code> | Match items by category. |
| <code>interlocutor_inventory?</code> | <code>boolean</code> | Use the interlocutor's inventory. |
| <code>include_containers?</code> | <code>boolean</code> | Compare category against a container's contents. |

### StaticDialogueReply

<!-- ccb-lua-class:StaticDialogueReply -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10503</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10503) · **Inherits:** [<code>StaticDialogueOutcome</code>](#staticdialogueoutcome)

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>when?</code> | <code>StaticDialoguePredicate</code> | Determine whether the reply is available. |
| <code>show_when?</code> | <code>StaticDialoguePredicate</code> | Show the reply even if the availability rule fails. |
| <code>text?</code> | <code>string&#124;LocalizedText</code> | none |
| <code>text_when?</code> | <code>StaticDialoguePredicate</code> | Condition determining whether `text` or `false_text` is shown. |
| <code>false_text?</code> | <code>string&#124;LocalizedText</code> | Alternate text displayed when `text_when` evaluates to false. |
| <code>trial?</code> | <code>StaticDialogueTrial</code> | none |
| <code>success?</code> | <code>StaticDialogueOutcome</code> | none |
| <code>failure?</code> | <code>StaticDialogueOutcome</code> | none |
| <code>switch?</code> | <code>boolean</code> | none |
| <code>default?</code> | <code>boolean</code> | none |
| <code>show_always?</code> | <code>boolean</code> | none |
| <code>show_reason?</code> | <code>string</code> | none |
| <code>failure_topic?</code> | <code>string</code> | none |
| <code>failure_explanation?</code> | <code>string&#124;LocalizedText</code> | none |

### StaticDialogueSpecialLine

<!-- ccb-lua-class:StaticDialogueSpecialLine -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10275)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>special</code> | <code>&#x27;hint&#x27;&#124;&#x27;consume_reason&#x27;&#124;&#x27;list_faction_camp_sites&#x27;</code> | none |

### StaticDialogueStringVariable

<!-- ccb-lua-class:StaticDialogueStringVariable -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10148) · **Inherits:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>fallback?</code> | <code>string</code> | String used when the variable is missing, defaulting to an empty string. |

### StaticDialogueTopicOptions

<!-- ccb-lua-class:StaticDialogueTopicOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10533</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10533)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>id</code> | <code>string&#124;string[]</code> | Topic id or aliases. |
| <code>line?</code> | <code>StaticDialogueLine</code> | none |
| <code>replies?</code> | <code>StaticDialogueReply[]</code> | none |
| <code>repeat_replies?</code> | <code>StaticDialogueRepeatReply[]</code> | none |
| <code>on_enter?</code> | <code>StaticDialogueEntryRule[]</code> | Topic entry rules executed in registration order. |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | none |
| <code>replace_native_replies?</code> | <code>boolean</code> | none |

### StaticDialogueTrial

<!-- ccb-lua-class:StaticDialogueTrial -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10496</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10496)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind?</code> | <code>&#x27;none&#x27;&#124;&#x27;lie&#x27;&#124;&#x27;persuade&#x27;&#124;&#x27;intimidate&#x27;&#124;&#x27;skill_check&#x27;&#124;&#x27;condition&#x27;</code> | none |
| <code>difficulty?</code> | <code>integer</code> | Required for an active trial. |
| <code>skill?</code> | <code>string</code> | Required for a skill check. |
| <code>when?</code> | <code>StaticDialoguePredicate</code> | Required when kind is 'condition'. |
| <code>modifiers?</code> | <code>StaticDialogueTrialModifier[]</code> | none |

### StaticDialogueTrialModifier

<!-- ccb-lua-class:StaticDialogueTrialModifier -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10492</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10492)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>score</code> | <code>string</code> | Native dialogue trial score id. |
| <code>scale</code> | <code>integer</code> | none |

### StaticDialogueVariable

<!-- ccb-lua-class:StaticDialogueVariable -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:10144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10144)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>scope</code> | <code>&#x27;speaker&#x27;&#124;&#x27;interlocutor&#x27;&#124;&#x27;global&#x27;&#124;&#x27;conversation&#x27;&#124;&#x27;indirect&#x27;</code> | none |
| <code>key</code> | <code>string</code> | Existing variable key, including when it was set by older content. |
