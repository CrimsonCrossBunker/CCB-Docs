---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.runtime-and-events
title: 'Lua Platform v1: Runtime and Event Hooks (ccb.runtime)'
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
source_fingerprint: 649879b38f2774c04b752b486cc4f5ddb677df047cd850196e860bff079470e3
authority: api-contract
verified_commit: 6d28660a8c9c8333dfbbaf54271838f71013bf47
verified_at: '2026-12-11'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 50a4a0b817b61fbc8ce01acbf899000862ed5c91c33c9c89cac96ee4dede091f
prerequisites:
- api.lua.platform-v1.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/runtime-and-events/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/runtime-and-events/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/6d28660a8c9c8333dfbbaf54271838f71013bf47
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.runtime-and-events%29%3A+&body=Document+ID%3A+api.lua.v1.reference.runtime-and-events%0ALanguage%3A+en%0AVerified+commit%3A+6d28660a8c9c8333dfbbaf54271838f71013bf47%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Lua Platform v1: Runtime and Event Hooks (ccb.runtime)

> Generated from CCB Lua Platform v1 contracts and LuaLS declarations; do not edit by hand.
> Verified commit: `6d28660a8c9c8333dfbbaf54271838f71013bf47` · [Lua Platform v1 Overview](../overview.md) · [Complete Class & Function Index](class-index.md)

<!-- ccb-lua-api-v1-summary: total_classes=1408 total_functions=1813 volume_classes=63 volume_functions=19 -->
**Machine source:** `data/lua/reference/ccb_platform_api_v1.json`, `data/lua/types/ccb_platform_v1.d.lua`

**Contract summary:** 1408 classes, 1813 functions, 53 type aliases, 184 native export roots (391 registration files); this volume covers 63 classes and 19 functions.

**Reference Volumes:** [Lua Platform v1: Entrypoint and Core Types](entrypoint-and-core.md) · [Lua Platform v1: Content Definitions and Builders (ccb.content)](content.md) · **Lua Platform v1: Runtime and Event Hooks (ccb.runtime)** · [Lua Platform v1: Domain Services (ccb.services)](services.md) · [Lua Platform v1: NPC Dialogue System (ccb.dialogue)](dialogue.md) · [Lua Platform v1: State, Tasks, and Presentation](state-tasks-presentation.md) · [Lua Platform v1: Complete Class and Function Index](class-index.md)

`ccb.runtime` manages named handler registration (`handler`), lifecycle events (`on`), synchronous hooks (`hook`), cross-Mod dispatch (`call_*`), and policy/event payload contracts.

## Types and API Reference

### CcbPlatformRuntime

<!-- ccb-lua-class:CcbPlatformRuntime -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12240</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12240)

**Methods and Functions (10):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformRuntime.call_character --><code>CcbPlatformRuntime.call_character(id, character)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler; receives one GameHandle.<br><code>character</code>: <code>GameHandle</code> — Exact live avatar or NPC owned by the calling runtime. | <code>nil</code> — Handler results are ignored. | Call the last active Mod's named behavior with the exact live Character. The Character is rebound to the provider's runtime; no Lua userdata is shared between states. Provider lookup follows active Mod order and hot reload on every call. Handler errors propagate. Requires a live runtime callback; missing, stale or non-Character targets fail without selecting another actor. |
| <!-- ccb-lua-function:CcbPlatformRuntime.call_creature --><code>CcbPlatformRuntime.call_creature(id, creature)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler; receives one GameHandle or nil.<br><code>creature?</code>: <code>GameHandle</code> — Exact live avatar, NPC or monster; nil preserves an absent actor. | <code>nil</code> — Handler results are ignored. | Call the last active Mod's named behavior with an exact live Creature, or an explicit absent actor. Handles are rebound to the provider; missing, stale or non-Creature handles fail without selecting another actor. Nil clears the provider's implicit actor for this callback. Character-only services reject monster actors. Provider lookup follows active Mod order and hot reload. Requires a live runtime callback; errors propagate. |
| <!-- ccb-lua-function:CcbPlatformRuntime.call_eoc --><code>CcbPlatformRuntime.call_eoc(id, options)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler.<br><code>options?</code>: <code>PlatformCallEocOptions</code> | <code>boolean</code> | Call the last active Mod's named behavior with { u, npc, vars } and return its boolean outcome (nil counts as true). |
| <!-- ccb-lua-function:CcbPlatformRuntime.call_number --><code>CcbPlatformRuntime.call_number(id, ...)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler.<br><code>...</code>: <code>number</code> — Finite numeric arguments. | <code>number</code> — value Exactly one finite numeric result. | Calls the last active Mod's named handler with copied numeric arguments. Available inside runtime callbacks, including detached save reconstruction. Provider lookup follows active Mod order on every call and follows hot reload. Errors, missing handlers and nonnumeric or nonfinite results raise an error. |
| <!-- ccb-lua-function:CcbPlatformRuntime.character_recurring --><code>CcbPlatformRuntime.character_recurring(effect_handler, interval_handler)</code> | <code>effect_handler</code>: <code>string</code> — Registered handler receiving PlatformCharacterRecurringPayload.<br><code>interval_handler</code>: <code>string</code> — Registered handler receiving PlatformCharacterRecurringPayload and returning integer turns. | <code>nil</code> | Register one per-Character recurring policy. The effect handler runs only when the Character-local due turn is reached; the interval handler runs on initial enrollment and after every due effect and must return 1..31536000 integral turns. Due state is stored on each Character and survives save/load. |
| <!-- ccb-lua-function:CcbPlatformRuntime.dialogue_topic --><code>CcbPlatformRuntime.dialogue_topic(topic_id, handler_id)</code> | <code>topic_id</code>: <code>string</code> — Native dialogue topic id.<br><code>handler_id</code>: <code>string</code> — Named Platform handler returning a line or response array. | <code>nil</code> | Render a low-level Lua-owned topic inside the native NPC dialogue window. The named handler receives CcbPlatformDialogueRenderHook for both phases. A topic id cannot also be registered with ccb.dialogue.register_topic. |
| <!-- ccb-lua-function:CcbPlatformRuntime.handler --><code>CcbPlatformRuntime.handler(id, callback, payload_version)</code> | <code>id</code>: <code>string</code><br><code>callback</code>: <code>fun(...: any): any</code><br><code>payload_version?</code>: <code>integer</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:CcbPlatformRuntime.hook --><code>CcbPlatformRuntime.hook(hook_name, handler_id, options)</code> | <code>hook_name</code>: <code>string</code> — Native synchronous hook name from the checked hook catalog.<br><code>handler_id</code>: <code>string</code> — Named Platform handler.<br><code>options?</code>: <code>CcbNativeHookOptions</code> — Optional ordering within this hook; handler payload versions are independent. | <code>nil</code> | Each dispatch snapshots its subscriber order; registrations made by callbacks begin on later dispatches. |
| <!-- ccb-lua-function:CcbPlatformRuntime.migrate_task_payload --><code>CcbPlatformRuntime.migrate_task_payload(handler_id, from_version, to_version, callback)</code> | <code>handler_id</code>: <code>string</code><br><code>from_version</code>: <code>integer</code><br><code>to_version</code>: <code>integer</code><br><code>callback</code>: <code>fun(payload: table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;, migration: PlatformTaskMigration): table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> | <code>nil</code> | Supply migrations before tasks with different payload versions are processed. Missing handlers or failed payload migrations discard the affected persistent tasks, including on script reload. Detailed reasons go to debug.log; the message log summarizes discarded task counts. |
| <!-- ccb-lua-function:CcbPlatformRuntime.on --><code>CcbPlatformRuntime.on(event_name, handler_id)</code> | <code>event_name</code>: <code>string</code> — `world_ready`, `before_save`, `after_save`, `shutdown`, `character_ready`, `character_conditions_changed`, `avatar_death`, `game:befor_installs_cbm`, `game:character_gender_changed`, or `game:<event>`.<br><code>handler_id</code>: <code>string</code> | <code>nil</code> | Character lifecycle events supply the live actor in `payload.actors.character`. `character_ready` also sets `payload.new_character` and runs once per native initialization or load. Early load notifications are delivered at world readiness. `character_conditions_changed` runs after native trait or bionic changes. `avatar_death` receives PlatformAvatarDeathPayload after rescue hooks, before messages are disabled. It runs once before the death camera, with no live actor handle. `game:befor_installs_cbm` receives CcbPlatformBeforInstallsCbmEvent before installation costs or surgery. Returning false cancels the attempt; true, nil, or no return allows native checks to continue. The first false stops dispatch. Errors and invalid return types are logged and ignored. Other event returns are ignored. The permission is not rechecked during an ongoing operation. `game:character_gender_changed` receives CcbPlatformCharacterGenderChangedEvent synchronously after a net gender change. Handler returns cannot cancel the change or stop other observers. Construction, loading, character creation, and initial multiplayer snapshots do not notify. Later local replica changes notify locally; this subscription does not itself transmit network events. |

### CcbPlatformNativeEventsApi

<!-- ccb-lua-class:CcbPlatformNativeEventsApi -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7242</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L7242)

**Methods and Functions (1):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformNativeEventsApi.emit --><code>CcbPlatformNativeEventsApi.emit(type_name, requested_args)</code> | <code>type_name</code>: <code>string</code> — Registered native event type name, 1..128 bytes.<br><code>requested_args?</code>: <code>any[]</code> — Dense 1-based values; at most 64 entries. Use services.types.null for an explicit empty value. | <code>boolean</code> — True after dispatch, false when the native event arity does not match. | Strings pass through byte-for-byte; other values use native diag_value serialization: finite numbers, booleans (1/0), absolute map-square TripointCoord, and dense arrays bounded to 512 nodes, 8 nested levels and 8192 bytes per nested string. The entry count must match the registered event's native field count. |

### ActivityPolicyPayload

<!-- ccb-lua-class:ActivityPolicyPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3715</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3715)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>activity_type_id</code> | <code>string</code> | none |
| <code>phase</code> | <code>&#x27;do_turn&#x27;&#124;&#x27;completion&#x27;</code> | none |
| <code>character</code> | <code>GameHandle</code> | Generation-checked character handle. |
| <code>moves_total</code> | <code>integer</code> | none |
| <code>moves_left</code> | <code>integer</code> | none |
| <code>index</code> | <code>integer</code> | Deprecated native activity state exposed only as a bounded snapshot. |
| <code>position</code> | <code>integer</code> | Deprecated native activity state exposed only as a bounded snapshot. |
| <code>name</code> | <code>string</code> | Deprecated native activity state exposed only as a bounded snapshot. |

### ActivityPolicyResult

<!-- ccb-lua-class:ActivityPolicyResult -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3725</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3725)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>cancel?</code> | <code>boolean</code> | Cancel the current activity without entering native completion. |
| <code>moves_total?</code> | <code>integer</code> | Replace the non-negative total move budget. |
| <code>moves_left?</code> | <code>integer</code> | Replace the remaining move budget; a positive completion result extends the activity. |
| <code>index?</code> | <code>integer</code> | Replace the bounded legacy activity index. |
| <code>position?</code> | <code>integer</code> | Replace the bounded legacy activity position. |
| <code>name?</code> | <code>string</code> | Replace the bounded legacy activity name. |

### AddictionTickPolicyPayload

<!-- ccb-lua-class:AddictionTickPolicyPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3406)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>addiction_type_id</code> | <code>string</code> | none |
| <code>intensity</code> | <code>integer</code> | none |
| <code>sated_turns</code> | <code>integer</code> | none |
| <code>character</code> | <code>GameHandle</code> | Generation-checked addicted character. |

### AmmoImpactPolicyPayload

<!-- ccb-lua-class:AmmoImpactPolicyPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3339</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3339)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>ammo_effect_id</code> | <code>string</code> | none |
| <code>dealt_damage</code> | <code>integer</code> | none |
| <code>source</code> | <code>GameHandle&#124;nil</code> | Generation-checked source creature when present. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-checked target creature when present. |
| <code>position</code> | <code>CcbPlatformBubbleMapSquarePayload</code> | Detached impact position. |
| <code>absolute_position</code> | <code>TripointCoord</code> | Impact position as an absolute map-square coordinate. |

### BehaviorPolicyPayload

<!-- ccb-lua-class:BehaviorPolicyPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2011</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L2011)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>behavior_id</code> | <code>string</code> | Behavior node currently being evaluated. |
| <code>argument</code> | <code>string</code> | Author-supplied policy argument. |
| <code>subject_kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;&#124;&#x27;none&#x27;</code> | none |
| <code>subject</code> | <code>GameHandle&#124;nil</code> | Generation-safe handle for the native AI subject. |

### CcbEnchantmentCalorieQuery

<!-- ccb-lua-class:CcbEnchantmentCalorieQuery -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6798</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6798)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>day?</code> | <code>integer</code> | Nonnegative days ago; defaults to zero (today). |
| <code>kind?</code> | <code>&quot;total&quot;&#124;&quot;spent&quot;&#124;&quot;gained&quot;&#124;&quot;ingested&quot;</code> | Defaults to total. |

### CcbEnchantmentCharacterContext

<!-- ccb-lua-class:CcbEnchantmentCharacterContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6921)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character_inputs?</code> | <code>CcbEnchantmentCharacterSnapshot</code> | Detached inputs requested by the definition. |
| <code>speaker?</code> | <code>GameHandle</code> | Available only after world_ready. |

### CcbEnchantmentCharacterCountQuery

<!-- ccb-lua-class:CcbEnchantmentCharacterCountQuery -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6793</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6793)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native signed maximum distance from a character speaker in map tiles; defaults to 1000. |
| <code>attitude?</code> | <code>&quot;any&quot;&#124;&quot;allies&quot;&#124;&quot;not_allies&quot;&#124;&quot;hostile&quot;</code> | Defaults to any. The speaker is excluded by character ID. |
| <code>allow_hallucinations?</code> | <code>boolean</code> | Defaults to false. A non-character speaker only applies this filter. |

### CcbEnchantmentCharacterInputs

<!-- ccb-lua-class:CcbEnchantmentCharacterInputs -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6802</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6802)

**Fields (54):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character_strings?</code> | <code>string[]</code> | String variables saved on the speaker, using keys without a scope prefix. |
| <code>mana?</code> | <code>boolean</code> | Request current native mana. |
| <code>active_traits?</code> | <code>string[]</code> | Traits whose powered mutation state is requested; false on non-character speakers. |
| <code>wielded_damage?</code> | <code>string[]</code> | Damage type IDs whose native wielded-item melee damage is requested; zero without a weapon. |
| <code>body_part_armor?</code> | <code>table&lt;string, string[]&gt;</code> | Body part IDs mapped to damage types whose native worn armor resistance is requested. |
| <code>attack_speed?</code> | <code>boolean</code> | Request the native attack cost for the character's currently used weapon. |
| <code>global_variable_defaults?</code> | <code>table&lt;string, number&gt;</code> | Finite fallbacks for absent world variables. Present values, including zero, retain their value. |
| <code>calorie_history?</code> | <code>table&lt;string, CcbEnchantmentCalorieQuery&gt;</code> | Native calorie diary reads keyed by name. Non-avatar speakers return zero. |
| <code>species?</code> | <code>string[]</code> | Native species membership to query on the speaker. |
| <code>wielded_skills?</code> | <code>string[]</code> | Skills tested against the speaker's wielded weapon. |
| <code>wielded_categories?</code> | <code>string[]</code> | Weapon categories tested against the speaker's wielded weapon. |
| <code>wielded_ammunition?</code> | <code>string[]</code> | Ammunition types tested against the speaker's wielded weapon. |
| <code>encumbrance?</code> | <code>string[]</code> | Body part IDs whose native encumbrance is requested. |
| <code>identity?</code> | <code>boolean</code> | Request whether the speaker is an avatar, NPC, character or monster. |
| <code>stat_bonuses?</code> | <code>boolean</code> | Request native strength, dexterity, intelligence and perception bonuses. |
| <code>artifact_resonance?</code> | <code>boolean</code> | Request the speaker's native artifact resonance. |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, string[]&gt;</code> | Body parts mapped to effects whose intensity is requested. |
| <code>nearby_characters?</code> | <code>table&lt;string, CcbEnchantmentCharacterCountQuery&gt;</code> | Counts keyed by name. |
| <code>hit_points?</code> | <code>string[]</code> | Body part IDs, or ALL, ALL_MAJOR and ALL_MINOR for native current-HP totals. |
| <code>max_hit_points?</code> | <code>string[]</code> | Body part IDs whose maximum HP is requested. |
| <code>known_proficiencies?</code> | <code>string[]</code> | Proficiencies whose learned state is requested. |
| <code>calorie_reserves?</code> | <code>boolean</code> | Request a character's stored and healthy calories. Unsupported speakers raise an error on access. |
| <code>base_stats?</code> | <code>boolean</code> | Request native maximum strength, dexterity, intelligence and perception. |
| <code>climate_heat?</code> | <code>boolean</code> | Request native warmth compensation used by thermal speed calculations. |
| <code>category_counts?</code> | <code>string[]</code> | Mutation categories whose currently held traits are counted with native ALL semantics. |
| <code>skills?</code> | <code>string[]</code> | Current native skill levels requested for any enchantment callback. |
| <code>physiology?</code> | <code>boolean</code> | Request hunger, thirst, sleepiness, focus, perceived pain and body size. |
| <code>fine_detail_vision?</code> | <code>boolean</code> | Request the native integer fine-detail vision modifier. |
| <code>stats?</code> | <code>boolean</code> | Request the speaker's current strength, dexterity, intelligence and perception. |
| <code>vitamins?</code> | <code>string[]</code> | Stored vitamin levels on a character, or effective vitamin amounts on a food item. |
| <code>effects?</code> | <code>string[]</code> | Whole-body effect IDs queried on the condition's speaker. |
| <code>traits?</code> | <code>string[]</code> | Trait IDs queried on the condition's speaker. |
| <code>worn_items?</code> | <code>string[]</code> | Worn item type IDs queried on the condition's speaker. |
| <code>worn_flags?</code> | <code>string[]</code> | Flags queried on the condition's worn items. |
| <code>wielded_flags?</code> | <code>string[]</code> | Flags queried on the speaker's wielded item. |
| <code>effect_intensities?</code> | <code>string[]</code> | Whole-body effects whose intensity is requested. |
| <code>character_variables?</code> | <code>string[]</code> | Numeric variables saved on the speaker, using keys without a scope prefix. |
| <code>global_variables?</code> | <code>string[]</code> | Numeric variables saved in the world. |
| <code>character_flags?</code> | <code>string[]</code> | Character flags queried on the speaker. |
| <code>proficiency_percentages?</code> | <code>string[]</code> | Proficiency IDs whose practice percentage is requested. |
| <code>spell_levels?</code> | <code>string[]</code> | Spell IDs whose current effective level is requested. |
| <code>spell_school_levels?</code> | <code>string[]</code> | School IDs whose highest effective spell level is requested. |
| <code>spell_school_level_sums?</code> | <code>string[]</code> | School IDs whose nonnegative effective spell levels are summed. |
| <code>move_mode?</code> | <code>boolean</code> | Request the speaker's movement mode ID. |
| <code>armed?</code> | <code>boolean</code> | Request whether the speaker has a weapon. |
| <code>pain?</code> | <code>boolean</code> | Request raw pain before painkiller reduction. |
| <code>morale?</code> | <code>boolean</code> | Request current morale. |
| <code>max_mana?</code> | <code>boolean</code> | Request current maximum mana. |
| <code>radiation?</code> | <code>boolean</code> | Request current radiation. |
| <code>kill_xp?</code> | <code>boolean</code> | Request current experience from kills. |
| <code>environment?</code> | <code>CcbEnchantmentEnvironmentInputs</code> | none |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | Body part IDs mapped to the effect IDs to test on each part. |
| <code>spell_school_counts?</code> | <code>string[]</code> | School IDs whose number of known spells is requested. |
| <code>nearby_monsters?</code> | <code>table&lt;string, CcbEnchantmentMonsterCountQuery&gt;</code> | Counts keyed by name. |

### CcbEnchantmentCharacterSnapshot

<!-- ccb-lua-class:CcbEnchantmentCharacterSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6858)

**Fields (53):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character_strings?</code> | <code>table&lt;string, string&gt;</code> | Missing keys read as empty strings. Legacy conversions and type errors surface on access. |
| <code>mana?</code> | <code>integer</code> | none |
| <code>active_traits?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>wielded_damage?</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>body_part_armor?</code> | <code>table&lt;string, table&lt;string, number&gt;&gt;</code> | none |
| <code>attack_speed?</code> | <code>integer</code> | Native move points. |
| <code>calorie_history?</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>wielded_skills?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>wielded_categories?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>wielded_ammunition?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>encumbrance?</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>identity?</code> | <code>{ avatar: boolean, npc: boolean, character: boolean, monster: boolean }</code> | none |
| <code>stat_bonuses?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | none |
| <code>artifact_resonance?</code> | <code>integer</code> | none |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, table&lt;string, integer&gt;&gt;</code> | Missing effects have intensity -1. |
| <code>nearby_characters?</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>hit_points?</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>max_hit_points?</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>known_proficiencies?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>calorie_reserves?</code> | <code>{ stored: integer, healthy: integer }</code> | Values in kcal, before percentage conversion. |
| <code>base_stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | none |
| <code>climate_heat?</code> | <code>integer</code> | none |
| <code>category_counts?</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>physiology?</code> | <code>CcbEnchantmentPhysiologySnapshot</code> | none |
| <code>fine_detail_vision?</code> | <code>integer</code> | none |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | none |
| <code>vitamins?</code> | <code>table&lt;string, integer&gt;</code> | Requested vitamin amounts. Reading an unsupported speaker raises an error. |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>worn_items</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>worn_flags</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>wielded_flags</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>effect_intensities</code> | <code>table&lt;string, integer&gt;</code> | Missing effects have intensity -1. |
| <code>character_variables</code> | <code>table&lt;string, number&gt;</code> | Requested missing keys read as zero. Type errors surface on access. |
| <code>global_variables</code> | <code>table&lt;string, number&gt;</code> | Requested missing keys read as zero. Type errors surface on access. |
| <code>character_flags</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>proficiency_percentages</code> | <code>table&lt;string, number&gt;</code> | Practice percentages are on the 0–100 scale. |
| <code>spell_levels</code> | <code>table&lt;string, integer&gt;</code> | Unknown spells have level -1. |
| <code>spell_school_levels</code> | <code>table&lt;string, integer&gt;</code> | Level -1 when the speaker lacks the school trait or knows no spells in it. |
| <code>spell_school_level_sums</code> | <code>table&lt;string, integer&gt;</code> | Schools with no known spells have sum 0. |
| <code>move_mode?</code> | <code>string</code> | none |
| <code>armed?</code> | <code>boolean</code> | none |
| <code>pain?</code> | <code>integer</code> | none |
| <code>morale?</code> | <code>integer</code> | none |
| <code>max_mana?</code> | <code>integer</code> | none |
| <code>radiation?</code> | <code>integer</code> | none |
| <code>kill_xp?</code> | <code>integer</code> | none |
| <code>environment?</code> | <code>CcbEnchantmentEnvironmentSnapshot</code> | none |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | none |
| <code>spell_school_counts</code> | <code>table&lt;string, integer&gt;</code> | none |
| <code>nearby_monsters?</code> | <code>table&lt;string, integer&gt;</code> | none |

### CcbEnchantmentEnvironmentInputs

<!-- ccb-lua-class:CcbEnchantmentEnvironmentInputs -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6747</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6747)

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>furniture?</code> | <code>boolean</code> | Request the actor's local furniture ID. |
| <code>faction_camp?</code> | <code>boolean</code> | Test for a native camp at the actor's overmap XY position, including legacy camp terrain. |
| <code>moon_phase?</code> | <code>boolean</code> | Request the native lunar phase. |
| <code>turns_since_midnight?</code> | <code>boolean</code> | Request elapsed native turns since midnight. |
| <code>temperature_fahrenheit?</code> | <code>boolean</code> | Request weather temperature converted through the native Kelvin-to-Fahrenheit path. |
| <code>season?</code> | <code>boolean</code> | Request the current season ID. |
| <code>weather?</code> | <code>boolean</code> | Request the current weather type ID. |
| <code>dimension?</code> | <code>boolean</code> | Request the current world dimension ID. |
| <code>position_z?</code> | <code>boolean</code> | Request the actor's world z level. |
| <code>daylight?</code> | <code>boolean</code> | Request whether the current game time is outside night hours. |
| <code>outside?</code> | <code>boolean</code> | Request whether the actor is outdoors. |
| <code>terrain?</code> | <code>boolean</code> | Request the actor's local terrain ID. |
| <code>terrain_flags?</code> | <code>string[]</code> | Flags to test on the actor's local terrain only. |
| <code>fields?</code> | <code>string[]</code> | Field IDs to test on the actor's tile. |
| <code>divable?</code> | <code>boolean</code> | Request whether the actor's tile has swimmable deep water. |
| <code>overmap_terrain?</code> | <code>boolean</code> | Request the actor's overmap terrain ID without direction or connections. |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, integer&gt;</code> | Overmap terrain IDs without direction or connections, mapped to a nonnegative radius in overmap tiles. |
| <code>temperature_kelvin?</code> | <code>boolean</code> | Request current global weather temperature, in kelvin. |

### CcbEnchantmentEnvironmentSnapshot

<!-- ccb-lua-class:CcbEnchantmentEnvironmentSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6767</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6767)

**Fields (18):**

| Field | Type | Description |
| --- | --- | --- |
| <code>furniture?</code> | <code>string</code> | none |
| <code>faction_camp?</code> | <code>boolean</code> | Queried lazily at the actor's captured overmap position. |
| <code>moon_phase?</code> | <code>integer</code> | Native lunar phase from 0 (new moon) through 7 (waning crescent). |
| <code>turns_since_midnight?</code> | <code>integer</code> | none |
| <code>temperature_fahrenheit?</code> | <code>number</code> | none |
| <code>season?</code> | <code>&quot;spring&quot;&#124;&quot;summer&quot;&#124;&quot;autumn&quot;&#124;&quot;winter&quot;</code> | none |
| <code>weather?</code> | <code>string</code> | none |
| <code>dimension?</code> | <code>string</code> | none |
| <code>position_z?</code> | <code>integer</code> | none |
| <code>daylight?</code> | <code>boolean</code> | none |
| <code>outside?</code> | <code>boolean</code> | none |
| <code>terrain?</code> | <code>string</code> | none |
| <code>terrain_flags?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>fields?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>divable?</code> | <code>boolean</code> | none |
| <code>overmap_terrain?</code> | <code>string</code> | Read from the actor's captured overmap position on access. |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, boolean&gt;</code> | Each requested search runs on access, including the actor's tile. |
| <code>temperature_kelvin?</code> | <code>number</code> | none |

### CcbEnchantmentMonsterCountQuery

<!-- ccb-lua-class:CcbEnchantmentMonsterCountQuery -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6787)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Maximum distance from the actor in map tiles. Defaults to 1000. |
| <code>attitude?</code> | <code>&quot;hostile&quot;&#124;&quot;friendly&quot;&#124;&quot;both&quot;</code> | Defaults to native non-friendly monsters. |
| <code>species?</code> | <code>string[]</code> | Restrict the count to monsters in any listed species. |
| <code>types?</code> | <code>string[]</code> | Restrict the count to any listed monster type ID; intersects the species selection. |

### CcbEnchantmentNumericInputs

<!-- ccb-lua-class:CcbEnchantmentNumericInputs -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6509) · **Inherits:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | Detached current stats of the native speaker, when present. |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | Detached effective skill levels requested via load_skills, truncated as in native dialogue. |
| <code>spell_levels?</code> | <code>table&lt;string, integer&gt;</code> | Detached effective levels requested via load_spell_levels, with -1 for an unknown spell. |

### CcbEnchantmentPhysiologySnapshot

<!-- ccb-lua-class:CcbEnchantmentPhysiologySnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6913</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6913)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hunger</code> | <code>integer</code> | none |
| <code>thirst</code> | <code>integer</code> | none |
| <code>sleepiness</code> | <code>integer</code> | none |
| <code>focus</code> | <code>integer</code> | none |
| <code>perceived_pain</code> | <code>integer</code> | Pain after painkiller reduction. |
| <code>body_size</code> | <code>integer</code> | Native creature size value. |

### CcbEnchantmentValueModifierOptions

<!-- ccb-lua-class:CcbEnchantmentValueModifierOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6514</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6514)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>add?</code> | <code>number</code> | none |
| <code>multiply?</code> | <code>number</code> | none |
| <code>add_handler?</code> | <code>string</code> | Named callback returning a finite additive modifier. |
| <code>multiply_handler?</code> | <code>string</code> | Named callback returning a finite multiplicative modifier. |
| <code>load_skills?</code> | <code>string[]</code> | Enables numeric evaluation during save reconstruction. Use an empty array for stats only. Before world_ready the callback uses detached stats and skills and world services are unavailable. |
| <code>load_spell_levels?</code> | <code>string[]</code> | Enables numeric evaluation during save reconstruction with detached stats and the requested spell levels. |

### CcbEnchantmentVisionContext

<!-- ccb-lua-class:CcbEnchantmentVisionContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6978</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6978) · **Inherits:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetSnapshot</code> | Requested facts for the detection and description handlers. |
| <code>interlocutor?</code> | <code>GameHandle</code> | Available only after world_ready. |

### CcbEnchantmentVisionDescription

<!-- ccb-lua-class:CcbEnchantmentVisionDescription -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6934</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6934)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>text</code> | <code>string&#124;LocalizedText</code> | none |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetInputs</code> | Optional inputs specific to this description. |
| <code>[string]</code> | <code>any</code> | none |

### CcbEnchantmentVisionOptions

<!-- ccb-lua-class:CcbEnchantmentVisionOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6982</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6982)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>distance?</code> | <code>number</code> | Detection range in map tiles. |
| <code>distance_handler?</code> | <code>string</code> | Registered handler whose numeric result sets the range. |
| <code>condition_handler?</code> | <code>string</code> | Registered handler deciding whether the vision detects the target. |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetInputs</code> | Inputs for the condition and description handlers. |
| <code>descriptions?</code> | <code>CcbEnchantmentVisionDescription[]</code> | none |
| <code>[string]</code> | <code>any</code> | none |

### CcbEnchantmentVisionTargetInputs

<!-- ccb-lua-class:CcbEnchantmentVisionTargetInputs -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6946</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6946)

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | Test whether the target's tile has swimmable deep water, using native map semantics. |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | Body part IDs mapped to effect IDs to test on the target. |
| <code>species?</code> | <code>string[]</code> | none |
| <code>flags?</code> | <code>string[]</code> | Target creature or character flags to test. |
| <code>traits?</code> | <code>string[]</code> | none |
| <code>effects?</code> | <code>string[]</code> | Whole-body effects to test. |
| <code>line_of_sight?</code> | <code>boolean</code> | Request map line of sight from the observer, independent of light. |
| <code>warm?</code> | <code>boolean</code> | Request whether the target radiates heat. |
| <code>size?</code> | <code>boolean</code> | Request native size from 1 (tiny) to 5 (huge). |
| <code>npc?</code> | <code>boolean</code> | Request whether the target is an NPC. |
| <code>character?</code> | <code>boolean</code> | Request whether the target is a character. |
| <code>hostile?</code> | <code>boolean</code> | Request whether the target considers the player an enemy. |
| <code>anger?</code> | <code>boolean</code> | Request target anger. |
| <code>spell_count?</code> | <code>boolean</code> | Request the target's count of known spells. |

### CcbEnchantmentVisionTargetSnapshot

<!-- ccb-lua-class:CcbEnchantmentVisionTargetSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6962</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6962)

**Fields (14):**

| Field | Type | Description |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | none |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | none |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>flags?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>traits?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>effects?</code> | <code>table&lt;string, boolean&gt;</code> | none |
| <code>line_of_sight?</code> | <code>boolean</code> | none |
| <code>warm?</code> | <code>boolean</code> | none |
| <code>size?</code> | <code>integer</code> | none |
| <code>npc?</code> | <code>boolean</code> | none |
| <code>character?</code> | <code>boolean</code> | none |
| <code>hostile?</code> | <code>boolean</code> | none |
| <code>anger?</code> | <code>integer</code> | none |
| <code>spell_count?</code> | <code>integer</code> | none |

### CcbMartialArtPhaseContext

<!-- ccb-lua-class:CcbMartialArtPhaseContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4097</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L4097)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>martial_art_id</code> | <code>string</code> | Stable style ID. |
| <code>phase</code> | <code>CcbMartialArtPhase</code> | none |
| <code>character</code> | <code>GameHandle</code> | Character performing the action. |

### CcbMonsterDefinitionDeathPayload

<!-- ccb-lua-class:CcbMonsterDefinitionDeathPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L19283)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | Native id of the dying monster. |
| <code>monster</code> | <code>GameHandle</code> | Identity of the dying monster. Live-creature services still reject it. |
| <code>killer?</code> | <code>GameHandle</code> | Native killer identity, when supplied. |
| <code>position</code> | <code>CcbPlatformAbsoluteMapSquarePayload</code> | Position of the dying monster. |
| <code>killer_position?</code> | <code>TripointCoord</code> | Killer's absolute map-square position, when supplied. |
| <code>get_number</code> | <code>fun(key: string): number?</code> | Read a number from the dying monster's native variables during this callback. A missing value returns nil. |

### CcbMountedChargeDamagePayload

<!-- ccb-lua-class:CcbMountedChargeDamagePayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3909</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3909)

**Fields (9):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | Stable native technique id. |
| <code>character</code> | <code>GameHandle</code> | Exact rider handle; no borrowed native pointers. |
| <code>weapon_id</code> | <code>string</code> | Wielded weapon type id. |
| <code>completed_steps</code> | <code>integer</code> | Completed charge movement steps before contact. |
| <code>mount_speed</code> | <code>number</code> | Current mount speed including animal walk/trot modifiers, not terrain or movement-cost penalties. |
| <code>running</code> | <code>boolean</code> | Whether the rider selected the running movement mode. |
| <code>damage_type</code> | <code>string</code> | Weapon charge damage type; only this component is scaled. |
| <code>multiplier_per_step</code> | <code>number</code> | Weapon charge bonus per reference-speed step. The core policy caps run-up at five steps and scales its bonus by mount_speed / 300. |
| <code>max_multiplier</code> | <code>number</code> | Weapon charge damage multiplier ceiling. |

### CcbNativeEventCreature

<!-- ccb-lua-class:CcbNativeEventCreature -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12190</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12190)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | none |
| <code>dead</code> | <code>boolean</code> | Native death state captured for this event. |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square position, including for a dead participant. |
| <code>species</code> | <code>string[]</code> | Species IDs for a monster participant. |

### CcbNativeHookOptions

<!-- ccb-lua-class:CcbNativeHookOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12338</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12338)

**Fields (1):**

| Field | Type | Description |
| --- | --- | --- |
| <code>priority?</code> | <code>integer</code> | Native signed-int execution priority; defaults to zero. Higher priorities run first across Mods. Equal priorities retain Mod-load and subscription order. |

### CcbNpcDeathContext

<!-- ccb-lua-class:CcbNpcDeathContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:9038</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L9038)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>npc_template_id</code> | <code>string</code> | none |
| <code>npc</code> | <code>GameHandle</code> | none |
| <code>killer?</code> | <code>GameHandle</code> | none |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | none |
| <code>prevent_death</code> | <code>fun()</code> | Restore vital HP through the native NPC death-prevention path. |
| <code>cast_spell</code> | <code>fun(spell:GameId)</code> | Cast a level-zero fake spell at the dying NPC's position. Pass a GameId&lt;spell&gt;. |

### CcbNpcShopConditionContext

<!-- ccb-lua-class:CcbNpcShopConditionContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:9085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L9085)

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>avatar</code> | <code>GameHandle</code> | The world's avatar. |
| <code>customer</code> | <code>GameHandle</code> | The actual trade counterparty. Restocking uses the avatar. |
| <code>shopkeeper</code> | <code>GameHandle</code> | The NPC whose policy is being evaluated. |
| <code>item?</code> | <code>GameHandle</code> | Candidate item for a price rule. |
| <code>owner_id</code> | <code>string</code> | NPC class or faction ID. |
| <code>policy_kind</code> | <code>&quot;npc_class_shop_group&quot;&#124;&quot;npc_class_price_rule&quot;&#124;&quot;faction_price_rule&quot;</code> | none |
| <code>selector_kind</code> | <code>&quot;item&quot;&#124;&quot;group&quot;&#124;&quot;category&quot;&#124;&quot;all&quot;</code> | none |
| <code>selector_id</code> | <code>string</code> | none |

### CcbPlatformAvatarFatalHook

<!-- ccb-lua-class:CcbPlatformAvatarFatalHook -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12225</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12225)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_avatar_fatal&#x27;</code> | none |
| <code>character</code> | <code>GameHandle</code> | Avatar at the synchronous fatal-damage boundary. |
| <code>killer?</code> | <code>GameHandle</code> | Creature credited with the fatal damage, when still available. |
| <code>cancellable</code> | <code>true</code> | Returning false prevents death by restoring each vital body part to at least one HP. |
| <code>results</code> | <code>table</code> | A surviving Avatar's fatal-damage killer credit is cleared after the hook dispatch. Aggregate results from earlier handlers; `allowed` is false after a veto. |

### CcbPlatformNativeEvent

<!-- ccb-lua-class:CcbPlatformNativeEvent -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12147</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12147)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Native event type without the `game:` prefix. |
| <code>turn</code> | <code>integer</code> | Absolute event turn. |
| <code>data</code> | <code>table&lt;string, boolean&#124;integer&#124;string&gt;</code> | none |
| <code>data_types</code> | <code>table&lt;string, string&gt;</code> | none |
| <code>actors</code> | <code>table&lt;string, CcbDialogueParticipant&#124;CcbDetachedDialogueParticipant&gt;</code> | Live handles keyed by semantic native event fields. Character-id fields use names such as `character`, `attacker`, `killer`, or `victim`. `item` exists only for character_wields_item, character_wears_item, character_takeoff_item, and character_armor_destroyed when the native event actually carries an item_location talker. Only semantic event-field names and detached snapshots are exposed; no positional/avatar fallback or compatibility aliases are added. |
| <code>participants</code> | <code>{ speaker?: CcbNativeEventCreature, interlocutor?: CcbNativeEventCreature }</code> | none |

### CcbPlatformNpcFatalHook

<!-- ccb-lua-class:CcbPlatformNpcFatalHook -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12233</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12233)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_npc_fatal&#x27;</code> | none |
| <code>character</code> | <code>GameHandle</code> | NPC at the synchronous fatal-damage boundary. |
| <code>killer?</code> | <code>GameHandle</code> | Creature credited with the fatal damage, when available. |
| <code>cancellable</code> | <code>true</code> | Returning false prevents death by restoring each vital body part to at least one HP. |
| <code>results</code> | <code>table</code> | Aggregate results from earlier handlers; `allowed` is false after a veto. |

### CcbTechniqueApplicationContext

<!-- ccb-lua-class:CcbTechniqueApplicationContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L19458)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | none |
| <code>attacker</code> | <code>GameHandle</code> | Attacking Character. |
| <code>target</code> | <code>GameHandle</code> | Target Creature. |
| <code>repeat_index</code> | <code>integer</code> | One-based repetition currently being applied. |
| <code>repeat_count</code> | <code>integer</code> | Total repetitions. |
| <code>total_damage?</code> | <code>number</code> | Adjusted damage before applying it to the target. |
| <code>weapon_id?</code> | <code>string</code> | Current weapon type if present. |

### CcbTechniqueCombatContext

<!-- ccb-lua-class:CcbTechniqueCombatContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:19450</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L19450)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>attacker</code> | <code>GameHandle</code> | Attacking Character. |
| <code>target</code> | <code>GameHandle</code> | Target Creature. |
| <code>attacker_size</code> | <code>integer</code> | Native creature size ordinal. |
| <code>target_size</code> | <code>integer</code> | Native creature size ordinal. |
| <code>attacker_strength</code> | <code>integer</code> | Current attacker's strength. |
| <code>target_grab_strength</code> | <code>integer</code> | Monster grab strength, or zero for a Character. |

### CcbTechniqueConditionPayload

<!-- ccb-lua-class:CcbTechniqueConditionPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3959</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3959)

**Fields (22):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | Stable native technique id. |
| <code>phase</code> | <code>&#x27;menu&#x27;&#124;&#x27;start&#x27;&#124;&#x27;continue&#x27;&#124;&#x27;target&#x27;</code> | Native activation phase. Target eligibility is checked during manual selection/execution and automatic candidate evaluation. |
| <code>target?</code> | <code>CcbTechniqueTargetSnapshot</code> | Present only when a creature target is being checked. |
| <code>character</code> | <code>GameHandle</code> | Exact Character being evaluated. |
| <code>weapon_id</code> | <code>string</code> | Wielded item id, or an empty string when unarmed. |
| <code>moves</code> | <code>integer</code> | Current native move points. |
| <code>stamina</code> | <code>integer</code> | Current native stamina. |
| <code>mounted</code> | <code>boolean</code> | Whether the Character is mounted. |
| <code>mount_kind</code> | <code>&#x27;none&#x27;&#124;&#x27;animal&#x27;&#124;&#x27;mech&#x27;</code> | Native mount category. |
| <code>activity_active</code> | <code>boolean</code> | Whether a native activity is active. |
| <code>activity_id</code> | <code>string</code> | Current native activity id, or an empty string when inactive. |
| <code>grabbed</code> | <code>boolean</code> | Whether the avatar is grabbing terrain, furniture, or a vehicle. |
| <code>auto_moving</code> | <code>boolean</code> | Whether automatic movement is active. |
| <code>hauling</code> | <code>boolean</code> | Whether hauling is active. |
| <code>in_vehicle</code> | <code>boolean</code> | Native cached passenger state. |
| <code>controlling_vehicle</code> | <code>boolean</code> | Whether native vehicle control is active. |
| <code>crouching</code> | <code>boolean</code> | Whether the current movement mode is crouching. |
| <code>prone</code> | <code>boolean</code> | Whether the current movement mode is prone. |
| <code>in_shell</code> | <code>boolean</code> | Whether an active shell mutation encloses the Character. |
| <code>phase_movement</code> | <code>boolean</code> | Whether phase movement is active. |
| <code>can_attack</code> | <code>boolean</code> | False when a native CANNOT_ATTACK flag is present. |
| <code>can_move</code> | <code>boolean</code> | False when a native CANNOT_MOVE flag is present. |

### CcbTechniqueCooldownPayload

<!-- ccb-lua-class:CcbTechniqueCooldownPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:18459</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L18459)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | The handler returns exactly one finite number in 0..86400 game seconds, rounded up. Missing, erroring, or invalid handlers use the base cooldown. Duration handlers should be side-effect-free. |
| <code>character</code> | <code>GameHandle</code> | Typed character handle. |
| <code>weapon_id</code> | <code>string</code> | Empty when unarmed. |
| <code>base_cooldown_seconds</code> | <code>number</code> | none |

### CcbTechniqueGrapplePayload

<!-- ccb-lua-class:CcbTechniqueGrapplePayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3943</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3943)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | Stable technique id. |
| <code>strength</code> | <code>integer</code> | Current attacker strength. |
| <code>unarmed_skill</code> | <code>number</code> | Current attacker Unarmed Combat level. |
| <code>size_difference</code> | <code>integer</code> | Target size category minus attacker size category. |
| <code>target_weight_kg</code> | <code>number</code> | Current target weight in kilograms. |
| <code>power</code> | <code>integer</code> | Configured grappling leverage percentage. |
| <code>base_stamina</code> | <code>integer</code> | Configured base stamina requirement. |

### CcbTechniqueGrapplePlan

<!-- ccb-lua-class:CcbTechniqueGrapplePlan -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3952)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | False rejects the action; other fields are required only when true. |
| <code>stamina_cost?</code> | <code>integer</code> | Nonnegative total stamina cost, at most INT_MAX. |
| <code>move_cost?</code> | <code>integer</code> | Positive move cost, at most INT_MAX. |
| <code>duration_turns?</code> | <code>integer</code> | Positive hold or knockdown duration, at most INT_MAX. Dragging does not refresh the hold. |
| <code>damage?</code> | <code>number</code> | Finite nonnegative bash damage before native armor, at most FLT_MAX; only applied by throws. |

### CcbTechniquePositionPayload

<!-- ccb-lua-class:CcbTechniquePositionPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3920</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3920)

**Fields (15):**

| Field | Type | Description |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | Stable technique id. |
| <code>phase</code> | <code>&#x27;target&#x27;&#124;&#x27;execute&#x27;</code> | Selection preview or final execution; callbacks should be pure and must tolerate repeated previews. |
| <code>strength</code> | <code>integer</code> | Current attacker strength. |
| <code>melee_skill</code> | <code>number</code> | Current Melee level. |
| <code>unarmed_skill</code> | <code>number</code> | Current Unarmed Combat level. |
| <code>armed</code> | <code>boolean</code> | Whether a weapon is wielded. |
| <code>weapon_bash</code> | <code>number</code> | Wielded weapon bash damage, or zero. |
| <code>terrain</code> | <code>string</code> | Selected terrain id. |
| <code>furniture</code> | <code>string</code> | Selected furniture id. |
| <code>window</code> | <code>boolean</code> | Native window flag. |
| <code>door</code> | <code>boolean</code> | Native door flag. |
| <code>bashable</code> | <code>boolean</code> | Whether terrain or furniture is bashable. |
| <code>passable</code> | <code>boolean</code> | Whether the selected terrain/furniture tile is passable. |
| <code>bash_strength</code> | <code>integer</code> | Native bash strength threshold. |
| <code>bash_resistance</code> | <code>integer</code> | Native bash resistance. |

### CcbTechniquePositionPlan

<!-- ccb-lua-class:CcbTechniquePositionPlan -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3937</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3937)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | False rejects without native costs; remaining fields are required only when true. |
| <code>stamina_cost?</code> | <code>integer</code> | Total stamina cost in [0, 1000000]. |
| <code>move_cost?</code> | <code>integer</code> | Total move cost in [1, 1000000]. |
| <code>bash_power?</code> | <code>integer</code> | Normal terrain-bash power in [0, 1000000]; zero performs an empty-space action without damage or combat experience. Never forces terrain destruction. |

### CcbTechniqueTargetSnapshot

<!-- ccb-lua-class:CcbTechniqueTargetSnapshot -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3982</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3982)

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>creature</code> | <code>GameHandle</code> | Exact selected creature, not a borrowed native pointer. |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | Native creature category. |
| <code>hostile</code> | <code>boolean</code> | Whether the target is hostile to the acting Character. This does not restrict manual targeting. |
| <code>alive</code> | <code>boolean</code> | Whether the selected creature is alive. |
| <code>downed</code> | <code>boolean</code> | Whether the selected creature is downed or on the ground. |
| <code>flying</code> | <code>boolean</code> | Whether the monster is currently flying. |
| <code>bodytype</code> | <code>string</code> | Monster body type, or human for Characters. |
| <code>armed</code> | <code>boolean</code> | Whether the creature currently has a weapon. |
| <code>adjacent</code> | <code>boolean</code> | Native adjacency on the same z-level. |
| <code>weight_kg</code> | <code>number</code> | Current target weight in kilograms. |
| <code>size_difference</code> | <code>integer</code> | Target size category minus actor size category. |
| <code>gripped</code> | <code>boolean</code> | Whether any martial grappling grip is present. |
| <code>own_grip</code> | <code>boolean</code> | Whether the acting Character owns the grip. |

### CcbTileExamineContext

<!-- ccb-lua-class:CcbTileExamineContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:8488</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L8488)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>target_kind</code> | <code>&quot;terrain&quot;&#124;&quot;furniture&quot;</code> | none |
| <code>target_id</code> | <code>string</code> | none |
| <code>terrain_id</code> | <code>string</code> | none |
| <code>furniture_id</code> | <code>string</code> | none |
| <code>character</code> | <code>GameHandle</code> | none |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | Absolute map-square position being examined. |

### CcbTrapTriggerContext

<!-- ccb-lua-class:CcbTrapTriggerContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4140</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L4140)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>trap_id</code> | <code>string</code> | Native triggered trap id. |
| <code>position</code> | <code>{coordinate_space:&#x27;abs_ms&#x27;,x:integer,y:integer,z:integer}</code> | Copied absolute map-square coordinates; use services.coords.tripoint_abs_ms to construct a coordinate value for world services. |
| <code>creature?</code> | <code>GameHandle</code> | Exact triggering creature; absent for item/environment triggers. |
| <code>trigger_kind</code> | <code>&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;environment&#x27;</code> | none |

### CharacterModifierPayload

<!-- ccb-lua-class:CharacterModifierPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3425)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>modifier_id</code> | <code>string</code> | none |
| <code>skill_id</code> | <code>string</code> | Empty when the consumer did not provide a skill. |
| <code>character</code> | <code>GameHandle</code> | Generation-checked character being evaluated. |

### ComputerAccessContext

<!-- ccb-lua-class:ComputerAccessContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6489)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>access_denied</code> | <code>string</code> | none |
| <code>alerts</code> | <code>integer</code> | none |
| <code>character</code> | <code>GameHandle</code> | Exact Character handle; concrete Avatar/NPC subtypes are preserved. |
| <code>mission_id</code> | <code>integer</code> | none |
| <code>name</code> | <code>string</code> | none |
| <code>position</code> | <code>TripointCoord</code> | none |
| <code>security</code> | <code>integer</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ComputerAccessContext.get_value --><code>ComputerAccessContext:get_value(key)</code> | <code>key</code>: <code>string</code> | <code>any</code> — Detached snapshot; nested empty slots use services.types.null; top-level empty or missing values return nil. | none |
| <!-- ccb-lua-function:ComputerAccessContext.message --><code>ComputerAccessContext:message(text)</code> | <code>text</code>: <code>string</code> | <code>nil</code> | none |
| <!-- ccb-lua-function:ComputerAccessContext.remove_value --><code>ComputerAccessContext:remove_value(key)</code> | <code>key</code>: <code>string</code> | <code>boolean</code> | none |
| <!-- ccb-lua-function:ComputerAccessContext.set_value --><code>ComputerAccessContext:set_value(key, value)</code> | <code>key</code>: <code>string</code><br><code>value</code>: <code>any</code> — Nil deletes the key; services.types.null stores an explicit empty value, including inside arrays. | <code>nil</code> | none |

### EmissionProfilePayload

<!-- ccb-lua-class:EmissionProfilePayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L2929)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>emission_id</code> | <code>string</code> | none |
| <code>position</code> | <code>CcbPlatformBubbleMapSquarePayload</code> | Detached bubble map-square position of this emission. |
| <code>fallback</code> | <code>EmissionProfile</code> | Immutable static fallback authored on the definition. |

### EndScreenConditionPayload

<!-- ccb-lua-class:EndScreenConditionPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3678</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3678)

**Fields (6):**

| Field | Type | Description |
| --- | --- | --- |
| <code>end_screen_id</code> | <code>string</code> | none |
| <code>character</code> | <code>GameHandle</code> | Generation-checked character handle. |
| <code>alive</code> | <code>boolean</code> | Whether the character is alive at end-screen evaluation. |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | Set of trait/mutation ids currently present on the character. |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | Set of active effect type ids currently present on the character. |
| <code>items</code> | <code>table&lt;string, boolean&gt;</code> | Set of carried item type ids with positive count/charges. |

### ItemUseContext

<!-- ccb-lua-class:ItemUseContext -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6083</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6083)

Non-copyable borrowed callback context. Every member becomes stale after the item-use handler returns or fails; saving the userdata does not extend its lease. The native bridge invokes the handler synchronously with the actual using Character when present, and with the exact item instance at its native location. If native code invokes the action without a Character and the native map context is available, the handler still runs with `character` and `player_name` set to nil; no avatar is substituted. Without that map context, the action fails closed before the Lua callback.

**Fields (8):**

| Field | Type | Description |
| --- | --- | --- |
| <code>player_name?</code> | <code>string</code> | Name of the actual using Character; nil when native code supplies no Character. |
| <code>item_id</code> | <code>string</code> | none |
| <code>character?</code> | <code>GameHandle</code> | Runtime-owner- and generation-safe handle for the actual using Character (alpha), or nil when native code supplies no Character; NPCs are preserved. |
| <code>item</code> | <code>GameHandle</code> | Runtime-owner- and generation-safe handle for this exact used item instance (beta), retaining its native location hint. |
| <code>position</code> | <code>TripointCoord</code> | Reality-bubble map-square (`bub`/`ms`) position of use. |
| <code>item_position</code> | <code>TripointCoord</code> | Current absolute map-square position of the exact item. |
| <code>damage_level</code> | <code>integer</code> | The used item's native discrete damage level. |
| <code>charges</code> | <code>integer</code> | none |

**Methods and Functions (4):**

| Signature | Parameters | Returns | Description |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ItemUseContext.expand_text --><code>ItemUseContext:expand_text(text)</code> | <code>text</code>: <code>string</code> — Native text to expand. | <code>string</code> | Expand native snippet and dialogue tags with the actual using Character, the item and an id context value. |
| <!-- ccb-lua-function:ItemUseContext.message --><code>ItemUseContext:message(text, type)</code> | <code>text</code>: <code>string</code><br><code>type?</code>: <code>CcbPlatformMessageType</code> — Optional native severity; defaults to neutral. | <code>nil</code> | The message uses the actual using Character's add_msg_if_player path; with no native Character, the call is a no-op before severity parsing. |
| <!-- ccb-lua-function:ItemUseContext.require_wielded --><code>ItemUseContext:require_wielded()</code> | none | <code>boolean</code> | Check whether the acting Character wields this exact item, showing the native activation message if needed. |
| <!-- ccb-lua-function:ItemUseContext.transform --><code>ItemUseContext:transform(target, active)</code> | <code>target</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>active?</code>: <code>boolean</code> — Defaults to false. Temperature-tracked items remain active. | <code>nil</code> | Convert the exact used item with its callback carrier and invalidate its prior item handles. |

### MissionPhasePayload

<!-- ccb-lua-class:MissionPhasePayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:6562</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L6562)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>mission</code> | <code>MissionToken</code> | Exact live mission instance. |
| <code>mission_type</code> | <code>GameId</code> | GameId&lt;mission_type&gt;. |
| <code>phase</code> | <code>&#x27;start&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | none |
| <code>character</code> | <code>GameHandle</code> | Exact Character supplied by the native mission phase. |
| <code>giver?</code> | <code>GameHandle</code> | NPC that issued this mission, when present at this phase. |

### MonsterAttackPolicyPayload

<!-- ccb-lua-class:MonsterAttackPolicyPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2052</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L2052)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>attack_id</code> | <code>string</code> | Native attack id being invoked. |
| <code>attacker</code> | <code>GameHandle</code> | Generation-safe attacking monster handle. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe current target when one exists. |
| <code>attacker_size</code> | <code>integer</code> | Native size category. |
| <code>target_size?</code> | <code>integer</code> | Native size category when a target is present. |

### MonsterAttackResultPayload

<!-- ccb-lua-class:MonsterAttackResultPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:2059</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L2059)

**Fields (5):**

| Field | Type | Description |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | Native monster type id. |
| <code>attack_id</code> | <code>string</code> | Native attack id. |
| <code>attacker</code> | <code>GameHandle</code> | Generation-safe attacking monster. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe target. |
| <code>total_damage</code> | <code>integer</code> | Native damage after armor and blocks. |

### MutationActivationPayload

<!-- ccb-lua-class:MutationActivationPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:7023</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L7023)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | Exact Character performing the mutation action. |
| <code>mutation</code> | <code>GameId</code> | Native mutation ID. |

### PlatformAvatarDeathPayload

<!-- ccb-lua-class:PlatformAvatarDeathPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12312</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12312)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character_id</code> | <code>integer</code> | Copied native avatar ID. |
| <code>position</code> | <code>TripointCoord</code> | Copied absolute map-square position at final death. |
| <code>dimension</code> | <code>string</code> | Copied dimension ID at final death. |
| <code>whole_body_effects</code> | <code>table&lt;string, integer&gt;</code> | Whole-body effect IDs and their copied intensities at final death. |

### PlatformCallEocOptions

<!-- ccb-lua-class:PlatformCallEocOptions -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12276</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12276)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>u?</code> | <code>GameHandle</code> | Primary actor passed as payload.u. |
| <code>npc?</code> | <code>GameHandle</code> | Secondary actor passed as payload.npc. |
| <code>vars?</code> | <code>table&lt;string, boolean&#124;number&#124;string&#124;TripointCoord&#124;table&gt;</code> | Flat variables shared across the call. |

### PlatformCharacterRecurringPayload

<!-- ccb-lua-class:PlatformCharacterRecurringPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12295</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12295)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | Generation-safe Character handle. |
| <code>first_schedule</code> | <code>boolean</code> | True while initializing this Character's first due turn. |
| <code>due_turn?</code> | <code>integer</code> | Absolute due turn when an effect is running. |
| <code>overdue_turns</code> | <code>integer</code> | Non-negative lateness at invocation. |

### PlatformDamageTypePayload

<!-- ccb-lua-class:PlatformDamageTypePayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:5885</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L5885)

**Fields (7):**

| Field | Type | Description |
| --- | --- | --- |
| <code>damage_type_id</code> | <code>string</code> | none |
| <code>phase</code> | <code>&#x27;on_hit&#x27;&#124;&#x27;on_damage&#x27;</code> | none |
| <code>source</code> | <code>GameHandle&#124;nil</code> | Generation-safe source creature handle. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe target creature handle. |
| <code>body_part</code> | <code>string</code> | Empty for `on_hit`. |
| <code>total_damage</code> | <code>number</code> | Premitigation damage for `on_damage`. |
| <code>damage_taken</code> | <code>number</code> | Applied damage for `on_damage`. |

### PlatformNativeEventParticipant

<!-- ccb-lua-class:PlatformNativeEventParticipant -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12301</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12301)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | none |
| <code>dead</code> | <code>boolean</code> | Native death state at event dispatch, even when the live handle is already unusable. |
| <code>species</code> | <code>string[]</code> | Complete native monster species; empty for other Creature kinds. |

### PlatformNativeEventPayload

<!-- ccb-lua-class:PlatformNativeEventPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:12306</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L12306)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>data</code> | <code>table&lt;string,any&gt;</code> | Copied native event fields. |
| <code>data_types</code> | <code>table&lt;string,string&gt;</code> | Native type tags for data fields. |
| <code>actors</code> | <code>table&lt;string,any&gt;</code> | Live generation-bound handles and typed talkers; dead handles remain unusable. |
| <code>participants</code> | <code>table&lt;string,PlatformNativeEventParticipant&gt;</code> | Copied explicit Creature talkers under speaker/interlocutor; no inferred avatar participant. |

### ShopkeeperWhitelistPayload

<!-- ccb-lua-class:ShopkeeperWhitelistPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:4551</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L4551)

**Fields (2):**

| Field | Type | Description |
| --- | --- | --- |
| <code>item</code> | <code>table</code> | Detached item fields: id, category_id, comestible, food, medication, base_enjoyment, fresh, going_bad, and rotten. |
| <code>shopkeeper</code> | <code>table</code> | Detached NPC fields: name, class_id, and faction_id. |

### SnippetExaminePayload

<!-- ccb-lua-class:SnippetExaminePayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3772</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3772)

**Fields (4):**

| Field | Type | Description |
| --- | --- | --- |
| <code>snippet_id</code> | <code>string</code> | none |
| <code>category_id</code> | <code>string</code> | none |
| <code>item_type_id</code> | <code>string</code> | Stable type id of the item whose description exposed the snippet. |
| <code>character</code> | <code>GameHandle</code> | Generation-checked character handle. |

### WeatherConditionPayload

<!-- ccb-lua-class:WeatherConditionPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3570</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3570)

**Fields (13):**

| Field | Type | Description |
| --- | --- | --- |
| <code>daylight</code> | <code>boolean</code> | Current game daylight, including dawn and dusk; matches native is_day. |
| <code>dimension</code> | <code>string</code> | Current dimension id. |
| <code>climate_match?</code> | <code>boolean</code> | Native station precipitation selection for this type; present only during climate-controlled selection. |
| <code>weather_type_id</code> | <code>string</code> | none |
| <code>temperature_kelvin</code> | <code>number</code> | none |
| <code>temperature_celsius</code> | <code>number</code> | Native conversion of the sampled temperature, retaining native float rounding. |
| <code>humidity</code> | <code>number</code> | none |
| <code>pressure</code> | <code>number</code> | none |
| <code>windpower</code> | <code>number</code> | none |
| <code>wind_description</code> | <code>string</code> | none |
| <code>wind_direction</code> | <code>integer</code> | none |
| <code>turn</code> | <code>integer</code> | none |
| <code>location</code> | <code>CcbPlatformAbsoluteMapSquarePayload</code> | Detached absolute map-square sample location. |

### WeatherDebugActionPayload

<!-- ccb-lua-class:WeatherDebugActionPayload -->
**Declaration:** [<code>data/lua/types/ccb_platform_v1.d.lua:3589</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6d28660a8c9c8333dfbbaf54271838f71013bf47/data/lua/types/ccb_platform_v1.d.lua#L3589)

**Fields (3):**

| Field | Type | Description |
| --- | --- | --- |
| <code>weather_type_id</code> | <code>string</code> | none |
| <code>phase</code> | <code>&#x27;enter&#x27;&#124;&#x27;leave&#x27;</code> | none |
| <code>character</code> | <code>GameHandle</code> | Character using the debug menu. |
