---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.runtime-and-events
title: Lua Platform v1：运行时与事件钩子 (ccb.runtime)
language: zh_CN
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
source_fingerprint: 5431f92a62349bb844d15445bdb10d5ab18e80b570df834453be7fabe0f6889e
authority: api-contract
verified_commit: 0633f611845a8675eac2cc7725a237a14c2f676f
verified_at: '2026-12-11'
generated: true
generated_by: scripts/generate_lua_platform_v1_reference.py
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 22e75eef9796d0d07a920b01db23e080b1609a3dffa7573d80926da95d89b5c6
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/runtime-and-events/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/runtime-and-events/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/0633f611845a8675eac2cc7725a237a14c2f676f
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.runtime-and-events%29%3A+&body=Document+ID%3A+api.lua.v1.reference.runtime-and-events%0ALanguage%3A+zh_CN%0AVerified+commit%3A+0633f611845a8675eac2cc7725a237a14c2f676f%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Lua Platform v1：运行时与事件钩子 (ccb.runtime)

> 本页由 CCB Lua Platform v1 契约清单与 LuaLS 声明自动生成，请勿手工编辑。
> 验证提交: `0633f611845a8675eac2cc7725a237a14c2f676f` · [Lua Platform v1 总览](../overview.md) · [完整类与函数索引](class-index.md)

<!-- ccb-lua-api-v1-summary: total_classes=1408 total_functions=1813 volume_classes=63 volume_functions=19 -->
**机器来源:** `data/lua/reference/ccb_platform_api_v1.json`, `data/lua/types/ccb_platform_v1.d.lua`

**契约总览:** 全量 1408 个类、1813 个函数、53 个类型别名、184 个原生导出根（391 个注册源文件）；本卷收录 63 个类、19 个函数。

**参考分卷导航:** [Lua Platform v1：入口与核心类型](entrypoint-and-core.md) · [Lua Platform v1：内容定义与构建器 (ccb.content)](content.md) · **Lua Platform v1：运行时与事件钩子 (ccb.runtime)** · [Lua Platform v1：领域服务接口 (ccb.services)](services.md) · [Lua Platform v1：NPC 对话系统 (ccb.dialogue)](dialogue.md) · [Lua Platform v1：状态、任务与界面表现](state-tasks-presentation.md) · [Lua Platform v1：完整类与函数索引](class-index.md)

`ccb.runtime` 管理命名回调注册（`handler`）、生命周期事件（`on`）、同步钩子（`hook`）、跨 Mod 行为调用（`call_*`）以及各类策略/上下文载荷。

## 类型与接口参考

### CcbPlatformRuntime

<!-- ccb-lua-class:CcbPlatformRuntime -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12243)

**方法与函数 (10):**

| 函数签名 | 参数 | 返回值 | 说明 |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformRuntime.call_character --><code>CcbPlatformRuntime.call_character(id, character)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler; receives one GameHandle.<br><code>character</code>: <code>GameHandle</code> — Exact live avatar or NPC owned by the calling runtime. | <code>nil</code> — Handler results are ignored. | Call the last active Mod's named behavior with the exact live Character. The Character is rebound to the provider's runtime; no Lua userdata is shared between states. Provider lookup follows active Mod order and hot reload on every call. Handler errors propagate. Requires a live runtime callback; missing, stale or non-Character targets fail without selecting another actor. |
| <!-- ccb-lua-function:CcbPlatformRuntime.call_creature --><code>CcbPlatformRuntime.call_creature(id, creature)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler; receives one GameHandle or nil.<br><code>creature?</code>: <code>GameHandle</code> — Exact live avatar, NPC or monster; nil preserves an absent actor. | <code>nil</code> — Handler results are ignored. | Call the last active Mod's named behavior with an exact live Creature, or an explicit absent actor. Handles are rebound to the provider; missing, stale or non-Creature handles fail without selecting another actor. Nil clears the provider's implicit actor for this callback. Character-only services reject monster actors. Provider lookup follows active Mod order and hot reload. Requires a live runtime callback; errors propagate. |
| <!-- ccb-lua-function:CcbPlatformRuntime.call_eoc --><code>CcbPlatformRuntime.call_eoc(id, options)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler.<br><code>options?</code>: <code>PlatformCallEocOptions</code> | <code>boolean</code> | Call the last active Mod's named behavior with { u, npc, vars } and return its boolean outcome (nil counts as true). |
| <!-- ccb-lua-function:CcbPlatformRuntime.call_number --><code>CcbPlatformRuntime.call_number(id, ...)</code> | <code>id</code>: <code>string</code> — Handler registered with runtime.handler.<br><code>...</code>: <code>number</code> — Finite numeric arguments. | <code>number</code> — value Exactly one finite numeric result. | Calls the last active Mod's named handler with copied numeric arguments. Available inside runtime callbacks, including detached save reconstruction. Provider lookup follows active Mod order on every call and follows hot reload. Errors, missing handlers and nonnumeric or nonfinite results raise an error. |
| <!-- ccb-lua-function:CcbPlatformRuntime.character_recurring --><code>CcbPlatformRuntime.character_recurring(effect_handler, interval_handler)</code> | <code>effect_handler</code>: <code>string</code> — Registered handler receiving PlatformCharacterRecurringPayload.<br><code>interval_handler</code>: <code>string</code> — Registered handler receiving PlatformCharacterRecurringPayload and returning integer turns. | <code>nil</code> | Register one per-Character recurring policy. The effect handler runs only when the Character-local due turn is reached; the interval handler runs on initial enrollment and after every due effect and must return 1..31536000 integral turns. Due state is stored on each Character and survives save/load. |
| <!-- ccb-lua-function:CcbPlatformRuntime.dialogue_topic --><code>CcbPlatformRuntime.dialogue_topic(topic_id, handler_id)</code> | <code>topic_id</code>: <code>string</code> — Native dialogue topic id.<br><code>handler_id</code>: <code>string</code> — Named Platform handler returning a line or response array. | <code>nil</code> | Render a low-level Lua-owned topic inside the native NPC dialogue window. The named handler receives CcbPlatformDialogueRenderHook for both phases. A topic id cannot also be registered with ccb.dialogue.register_topic. |
| <!-- ccb-lua-function:CcbPlatformRuntime.handler --><code>CcbPlatformRuntime.handler(id, callback, payload_version)</code> | <code>id</code>: <code>string</code><br><code>callback</code>: <code>fun(...: any): any</code><br><code>payload_version?</code>: <code>integer</code> | <code>nil</code> | 无 |
| <!-- ccb-lua-function:CcbPlatformRuntime.hook --><code>CcbPlatformRuntime.hook(hook_name, handler_id, options)</code> | <code>hook_name</code>: <code>string</code> — Native synchronous hook name from the checked hook catalog.<br><code>handler_id</code>: <code>string</code> — Named Platform handler.<br><code>options?</code>: <code>CcbNativeHookOptions</code> — Optional ordering within this hook; handler payload versions are independent. | <code>nil</code> | Each dispatch snapshots its subscriber order; registrations made by callbacks begin on later dispatches. |
| <!-- ccb-lua-function:CcbPlatformRuntime.migrate_task_payload --><code>CcbPlatformRuntime.migrate_task_payload(handler_id, from_version, to_version, callback)</code> | <code>handler_id</code>: <code>string</code><br><code>from_version</code>: <code>integer</code><br><code>to_version</code>: <code>integer</code><br><code>callback</code>: <code>fun(payload: table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;, migration: PlatformTaskMigration): table&lt;string, boolean&#124;integer&#124;number&#124;string&#124;NullValue&#124;TripointCoord&#124;any[]&gt;</code> | <code>nil</code> | Supply migrations before tasks with different payload versions are processed. Missing handlers or failed payload migrations discard the affected persistent tasks, including on script reload. Detailed reasons go to debug.log; the message log summarizes discarded task counts. |
| <!-- ccb-lua-function:CcbPlatformRuntime.on --><code>CcbPlatformRuntime.on(event_name, handler_id)</code> | <code>event_name</code>: <code>string</code> — `world_ready`, `before_save`, `after_save`, `shutdown`, `character_ready`, `character_conditions_changed`, `avatar_death`, `game:befor_installs_cbm`, `game:character_gender_changed`, or `game:<event>`.<br><code>handler_id</code>: <code>string</code> | <code>nil</code> | Character lifecycle events supply the live actor in `payload.actors.character`. `character_ready` also sets `payload.new_character` and runs once per native initialization or load. Early load notifications are delivered at world readiness. `character_conditions_changed` runs after native trait or bionic changes. `avatar_death` receives PlatformAvatarDeathPayload after rescue hooks, before messages are disabled. It runs once before the death camera, with no live actor handle. `game:befor_installs_cbm` receives CcbPlatformBeforInstallsCbmEvent before installation costs or surgery. Returning false cancels the attempt; true, nil, or no return allows native checks to continue. The first false stops dispatch. Errors and invalid return types are logged and ignored. Other event returns are ignored. The permission is not rechecked during an ongoing operation. `game:character_gender_changed` receives CcbPlatformCharacterGenderChangedEvent synchronously after a net gender change. Handler returns cannot cancel the change or stop other observers. Construction, loading, character creation, and initial multiplayer snapshots do not notify. Later local replica changes notify locally; this subscription does not itself transmit network events. |

### CcbPlatformNativeEventsApi

<!-- ccb-lua-class:CcbPlatformNativeEventsApi -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:7252</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L7252)

**方法与函数 (1):**

| 函数签名 | 参数 | 返回值 | 说明 |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:CcbPlatformNativeEventsApi.emit --><code>CcbPlatformNativeEventsApi.emit(type_name, requested_args)</code> | <code>type_name</code>: <code>string</code> — Registered native event type name, 1..128 bytes.<br><code>requested_args?</code>: <code>any[]</code> — Dense 1-based values; at most 64 entries. Use services.types.null for an explicit empty value. | <code>boolean</code> — True after dispatch, false when the native event arity does not match. | Strings pass through byte-for-byte; other values use native diag_value serialization: finite numbers, booleans (1/0), absolute map-square TripointCoord, and dense arrays bounded to 512 nodes, 8 nested levels and 8192 bytes per nested string. The entry count must match the registered event's native field count. |

### ActivityPolicyPayload

<!-- ccb-lua-class:ActivityPolicyPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3716</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3716)

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activity_type_id</code> | <code>string</code> | 无 |
| <code>phase</code> | <code>&#x27;do_turn&#x27;&#124;&#x27;completion&#x27;</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | Generation-checked character handle. |
| <code>moves_total</code> | <code>integer</code> | 无 |
| <code>moves_left</code> | <code>integer</code> | 无 |
| <code>index</code> | <code>integer</code> | Deprecated native activity state exposed only as a bounded snapshot. |
| <code>position</code> | <code>integer</code> | Deprecated native activity state exposed only as a bounded snapshot. |
| <code>name</code> | <code>string</code> | Deprecated native activity state exposed only as a bounded snapshot. |

### ActivityPolicyResult

<!-- ccb-lua-class:ActivityPolicyResult -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3726</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3726)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cancel?</code> | <code>boolean</code> | Cancel the current activity without entering native completion. |
| <code>moves_total?</code> | <code>integer</code> | Replace the non-negative total move budget. |
| <code>moves_left?</code> | <code>integer</code> | Replace the remaining move budget; a positive completion result extends the activity. |
| <code>index?</code> | <code>integer</code> | Replace the bounded legacy activity index. |
| <code>position?</code> | <code>integer</code> | Replace the bounded legacy activity position. |
| <code>name?</code> | <code>string</code> | Replace the bounded legacy activity name. |

### AddictionTickPolicyPayload

<!-- ccb-lua-class:AddictionTickPolicyPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3404</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3404)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>addiction_type_id</code> | <code>string</code> | 无 |
| <code>intensity</code> | <code>integer</code> | 无 |
| <code>sated_turns</code> | <code>integer</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | Generation-checked addicted character. |

### AmmoImpactPolicyPayload

<!-- ccb-lua-class:AmmoImpactPolicyPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3337</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3337)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ammo_effect_id</code> | <code>string</code> | 无 |
| <code>dealt_damage</code> | <code>integer</code> | 无 |
| <code>source</code> | <code>GameHandle&#124;nil</code> | Generation-checked source creature when present. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-checked target creature when present. |
| <code>position</code> | <code>CcbPlatformBubbleMapSquarePayload</code> | Detached impact position. |
| <code>absolute_position</code> | <code>TripointCoord</code> | Impact position as an absolute map-square coordinate. |

### BehaviorPolicyPayload

<!-- ccb-lua-class:BehaviorPolicyPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:2011</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L2011)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>behavior_id</code> | <code>string</code> | Behavior node currently being evaluated. |
| <code>argument</code> | <code>string</code> | Author-supplied policy argument. |
| <code>subject_kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;&#124;&#x27;none&#x27;</code> | 无 |
| <code>subject</code> | <code>GameHandle&#124;nil</code> | Generation-safe handle for the native AI subject. |

### CcbEnchantmentCalorieQuery

<!-- ccb-lua-class:CcbEnchantmentCalorieQuery -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6804)

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>day?</code> | <code>integer</code> | Nonnegative days ago; defaults to zero (today). |
| <code>kind?</code> | <code>&quot;total&quot;&#124;&quot;spent&quot;&#124;&quot;gained&quot;&#124;&quot;ingested&quot;</code> | Defaults to total. |

### CcbEnchantmentCharacterContext

<!-- ccb-lua-class:CcbEnchantmentCharacterContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6927)

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_inputs?</code> | <code>CcbEnchantmentCharacterSnapshot</code> | Detached inputs requested by the definition. |
| <code>speaker?</code> | <code>GameHandle</code> | Available only after world_ready. |

### CcbEnchantmentCharacterCountQuery

<!-- ccb-lua-class:CcbEnchantmentCharacterCountQuery -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6799</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6799)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Native signed maximum distance from a character speaker in map tiles; defaults to 1000. |
| <code>attitude?</code> | <code>&quot;any&quot;&#124;&quot;allies&quot;&#124;&quot;not_allies&quot;&#124;&quot;hostile&quot;</code> | Defaults to any. The speaker is excluded by character ID. |
| <code>allow_hallucinations?</code> | <code>boolean</code> | Defaults to false. A non-character speaker only applies this filter. |

### CcbEnchantmentCharacterInputs

<!-- ccb-lua-class:CcbEnchantmentCharacterInputs -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6808</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6808)

**字段 (54):**

| 字段 | 类型 | 说明 |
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
| <code>environment?</code> | <code>CcbEnchantmentEnvironmentInputs</code> | 无 |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | Body part IDs mapped to the effect IDs to test on each part. |
| <code>spell_school_counts?</code> | <code>string[]</code> | School IDs whose number of known spells is requested. |
| <code>nearby_monsters?</code> | <code>table&lt;string, CcbEnchantmentMonsterCountQuery&gt;</code> | Counts keyed by name. |

### CcbEnchantmentCharacterSnapshot

<!-- ccb-lua-class:CcbEnchantmentCharacterSnapshot -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6864</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6864)

**字段 (53):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_strings?</code> | <code>table&lt;string, string&gt;</code> | Missing keys read as empty strings. Legacy conversions and type errors surface on access. |
| <code>mana?</code> | <code>integer</code> | 无 |
| <code>active_traits?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>wielded_damage?</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>body_part_armor?</code> | <code>table&lt;string, table&lt;string, number&gt;&gt;</code> | 无 |
| <code>attack_speed?</code> | <code>integer</code> | Native move points. |
| <code>calorie_history?</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>wielded_skills?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>wielded_categories?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>wielded_ammunition?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>encumbrance?</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>identity?</code> | <code>{ avatar: boolean, npc: boolean, character: boolean, monster: boolean }</code> | 无 |
| <code>stat_bonuses?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 无 |
| <code>artifact_resonance?</code> | <code>integer</code> | 无 |
| <code>body_part_effect_intensities?</code> | <code>table&lt;string, table&lt;string, integer&gt;&gt;</code> | Missing effects have intensity -1. |
| <code>nearby_characters?</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>hit_points?</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>max_hit_points?</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>known_proficiencies?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>calorie_reserves?</code> | <code>{ stored: integer, healthy: integer }</code> | Values in kcal, before percentage conversion. |
| <code>base_stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 无 |
| <code>climate_heat?</code> | <code>integer</code> | 无 |
| <code>category_counts?</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>physiology?</code> | <code>CcbEnchantmentPhysiologySnapshot</code> | 无 |
| <code>fine_detail_vision?</code> | <code>integer</code> | 无 |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | 无 |
| <code>vitamins?</code> | <code>table&lt;string, integer&gt;</code> | Requested vitamin amounts. Reading an unsupported speaker raises an error. |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>worn_items</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>worn_flags</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>wielded_flags</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>effect_intensities</code> | <code>table&lt;string, integer&gt;</code> | Missing effects have intensity -1. |
| <code>character_variables</code> | <code>table&lt;string, number&gt;</code> | Requested missing keys read as zero. Type errors surface on access. |
| <code>global_variables</code> | <code>table&lt;string, number&gt;</code> | Requested missing keys read as zero. Type errors surface on access. |
| <code>character_flags</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>proficiency_percentages</code> | <code>table&lt;string, number&gt;</code> | Practice percentages are on the 0–100 scale. |
| <code>spell_levels</code> | <code>table&lt;string, integer&gt;</code> | Unknown spells have level -1. |
| <code>spell_school_levels</code> | <code>table&lt;string, integer&gt;</code> | Level -1 when the speaker lacks the school trait or knows no spells in it. |
| <code>spell_school_level_sums</code> | <code>table&lt;string, integer&gt;</code> | Schools with no known spells have sum 0. |
| <code>move_mode?</code> | <code>string</code> | 无 |
| <code>armed?</code> | <code>boolean</code> | 无 |
| <code>pain?</code> | <code>integer</code> | 无 |
| <code>morale?</code> | <code>integer</code> | 无 |
| <code>max_mana?</code> | <code>integer</code> | 无 |
| <code>radiation?</code> | <code>integer</code> | 无 |
| <code>kill_xp?</code> | <code>integer</code> | 无 |
| <code>environment?</code> | <code>CcbEnchantmentEnvironmentSnapshot</code> | 无 |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | 无 |
| <code>spell_school_counts</code> | <code>table&lt;string, integer&gt;</code> | 无 |
| <code>nearby_monsters?</code> | <code>table&lt;string, integer&gt;</code> | 无 |

### CcbEnchantmentEnvironmentInputs

<!-- ccb-lua-class:CcbEnchantmentEnvironmentInputs -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6753</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6753)

**字段 (18):**

| 字段 | 类型 | 说明 |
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
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6773</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6773)

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>furniture?</code> | <code>string</code> | 无 |
| <code>faction_camp?</code> | <code>boolean</code> | Queried lazily at the actor's captured overmap position. |
| <code>moon_phase?</code> | <code>integer</code> | Native lunar phase from 0 (new moon) through 7 (waning crescent). |
| <code>turns_since_midnight?</code> | <code>integer</code> | 无 |
| <code>temperature_fahrenheit?</code> | <code>number</code> | 无 |
| <code>season?</code> | <code>&quot;spring&quot;&#124;&quot;summer&quot;&#124;&quot;autumn&quot;&#124;&quot;winter&quot;</code> | 无 |
| <code>weather?</code> | <code>string</code> | 无 |
| <code>dimension?</code> | <code>string</code> | 无 |
| <code>position_z?</code> | <code>integer</code> | 无 |
| <code>daylight?</code> | <code>boolean</code> | 无 |
| <code>outside?</code> | <code>boolean</code> | 无 |
| <code>terrain?</code> | <code>string</code> | 无 |
| <code>terrain_flags?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>fields?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>divable?</code> | <code>boolean</code> | 无 |
| <code>overmap_terrain?</code> | <code>string</code> | Read from the actor's captured overmap position on access. |
| <code>nearby_overmap_terrain?</code> | <code>table&lt;string, boolean&gt;</code> | Each requested search runs on access, including the actor's tile. |
| <code>temperature_kelvin?</code> | <code>number</code> | 无 |

### CcbEnchantmentMonsterCountQuery

<!-- ccb-lua-class:CcbEnchantmentMonsterCountQuery -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6793</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6793)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | Maximum distance from the actor in map tiles. Defaults to 1000. |
| <code>attitude?</code> | <code>&quot;hostile&quot;&#124;&quot;friendly&quot;&#124;&quot;both&quot;</code> | Defaults to native non-friendly monsters. |
| <code>species?</code> | <code>string[]</code> | Restrict the count to monsters in any listed species. |
| <code>types?</code> | <code>string[]</code> | Restrict the count to any listed monster type ID; intersects the species selection. |

### CcbEnchantmentNumericInputs

<!-- ccb-lua-class:CcbEnchantmentNumericInputs -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6507</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6507) · **继承:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>stats?</code> | <code>{ strength: integer, dexterity: integer, intelligence: integer, perception: integer }</code> | Detached current stats of the native speaker, when present. |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | Detached effective skill levels requested via load_skills, truncated as in native dialogue. |
| <code>spell_levels?</code> | <code>table&lt;string, integer&gt;</code> | Detached effective levels requested via load_spell_levels, with -1 for an unknown spell. |

### CcbEnchantmentPhysiologySnapshot

<!-- ccb-lua-class:CcbEnchantmentPhysiologySnapshot -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6919</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6919)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hunger</code> | <code>integer</code> | 无 |
| <code>thirst</code> | <code>integer</code> | 无 |
| <code>sleepiness</code> | <code>integer</code> | 无 |
| <code>focus</code> | <code>integer</code> | 无 |
| <code>perceived_pain</code> | <code>integer</code> | Pain after painkiller reduction. |
| <code>body_size</code> | <code>integer</code> | Native creature size value. |

### CcbEnchantmentValueModifierOptions

<!-- ccb-lua-class:CcbEnchantmentValueModifierOptions -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6512</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6512)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>add?</code> | <code>number</code> | 无 |
| <code>multiply?</code> | <code>number</code> | 无 |
| <code>add_handler?</code> | <code>string</code> | Named callback returning a finite additive modifier. |
| <code>multiply_handler?</code> | <code>string</code> | Named callback returning a finite multiplicative modifier. |
| <code>load_skills?</code> | <code>string[]</code> | Enables numeric evaluation during save reconstruction. Use an empty array for stats only. Before world_ready the callback uses detached stats and skills and world services are unavailable. |
| <code>load_spell_levels?</code> | <code>string[]</code> | Enables numeric evaluation during save reconstruction with detached stats and the requested spell levels. |

### CcbEnchantmentVisionContext

<!-- ccb-lua-class:CcbEnchantmentVisionContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6984</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6984) · **继承:** [<code>CcbEnchantmentCharacterContext</code>](#ccbenchantmentcharactercontext)

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetSnapshot</code> | Requested facts for the detection and description handlers. |
| <code>interlocutor?</code> | <code>GameHandle</code> | Available only after world_ready. |

### CcbEnchantmentVisionDescription

<!-- ccb-lua-class:CcbEnchantmentVisionDescription -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6940)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string&#124;LocalizedText</code> | 无 |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetInputs</code> | Optional inputs specific to this description. |
| <code>[string]</code> | <code>any</code> | 无 |

### CcbEnchantmentVisionOptions

<!-- ccb-lua-class:CcbEnchantmentVisionOptions -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6988</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6988)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>distance?</code> | <code>number</code> | Detection range in map tiles. |
| <code>distance_handler?</code> | <code>string</code> | Registered handler whose numeric result sets the range. |
| <code>condition_handler?</code> | <code>string</code> | Registered handler deciding whether the vision detects the target. |
| <code>target_inputs?</code> | <code>CcbEnchantmentVisionTargetInputs</code> | Inputs for the condition and description handlers. |
| <code>descriptions?</code> | <code>CcbEnchantmentVisionDescription[]</code> | 无 |
| <code>[string]</code> | <code>any</code> | 无 |

### CcbEnchantmentVisionTargetInputs

<!-- ccb-lua-class:CcbEnchantmentVisionTargetInputs -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6952</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6952)

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | Test whether the target's tile has swimmable deep water, using native map semantics. |
| <code>body_part_effects?</code> | <code>table&lt;string, string[]&gt;</code> | Body part IDs mapped to effect IDs to test on the target. |
| <code>species?</code> | <code>string[]</code> | 无 |
| <code>flags?</code> | <code>string[]</code> | Target creature or character flags to test. |
| <code>traits?</code> | <code>string[]</code> | 无 |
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
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6968)

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>divable?</code> | <code>boolean</code> | 无 |
| <code>body_part_effects?</code> | <code>table&lt;string, table&lt;string, boolean&gt;&gt;</code> | 无 |
| <code>species?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>flags?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>traits?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>effects?</code> | <code>table&lt;string, boolean&gt;</code> | 无 |
| <code>line_of_sight?</code> | <code>boolean</code> | 无 |
| <code>warm?</code> | <code>boolean</code> | 无 |
| <code>size?</code> | <code>integer</code> | 无 |
| <code>npc?</code> | <code>boolean</code> | 无 |
| <code>character?</code> | <code>boolean</code> | 无 |
| <code>hostile?</code> | <code>boolean</code> | 无 |
| <code>anger?</code> | <code>integer</code> | 无 |
| <code>spell_count?</code> | <code>integer</code> | 无 |

### CcbMartialArtPhaseContext

<!-- ccb-lua-class:CcbMartialArtPhaseContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:4096</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L4096)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>martial_art_id</code> | <code>string</code> | Stable style ID. |
| <code>phase</code> | <code>CcbMartialArtPhase</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | Character performing the action. |

### CcbMonsterDefinitionDeathPayload

<!-- ccb-lua-class:CcbMonsterDefinitionDeathPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:19283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L19283)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | Native id of the dying monster. |
| <code>monster</code> | <code>GameHandle</code> | Identity of the dying monster. Live-creature services still reject it. |
| <code>killer?</code> | <code>GameHandle</code> | Native killer identity, when supplied. |
| <code>position</code> | <code>CcbPlatformAbsoluteMapSquarePayload</code> | Position of the dying monster. |
| <code>killer_position?</code> | <code>TripointCoord</code> | Killer's absolute map-square position, when supplied. |
| <code>get_number</code> | <code>fun(key: string): number?</code> | Read a number from the dying monster's native variables during this callback. A missing value returns nil. |

### CcbMountedChargeDamagePayload

<!-- ccb-lua-class:CcbMountedChargeDamagePayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3908</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3908)

**字段 (9):**

| 字段 | 类型 | 说明 |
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
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12193</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12193)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 无 |
| <code>dead</code> | <code>boolean</code> | Native death state captured for this event. |
| <code>position</code> | <code>TripointCoord</code> | Absolute map-square position, including for a dead participant. |
| <code>species</code> | <code>string[]</code> | Species IDs for a monster participant. |

### CcbNativeHookOptions

<!-- ccb-lua-class:CcbNativeHookOptions -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12340</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12340)

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>priority?</code> | <code>integer</code> | Native signed-int execution priority; defaults to zero. Higher priorities run first across Mods. Equal priorities retain Mod-load and subscription order. |

### CcbNpcDeathContext

<!-- ccb-lua-class:CcbNpcDeathContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:9042</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L9042)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>npc_template_id</code> | <code>string</code> | 无 |
| <code>npc</code> | <code>GameHandle</code> | 无 |
| <code>killer?</code> | <code>GameHandle</code> | 无 |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | 无 |
| <code>prevent_death</code> | <code>fun()</code> | Restore vital HP through the native NPC death-prevention path. |
| <code>cast_spell</code> | <code>fun(spell:GameId)</code> | Cast a level-zero fake spell at the dying NPC's position. Pass a GameId&lt;spell&gt;. |

### CcbNpcShopConditionContext

<!-- ccb-lua-class:CcbNpcShopConditionContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:9089</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L9089)

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>avatar</code> | <code>GameHandle</code> | The world's avatar. |
| <code>customer</code> | <code>GameHandle</code> | The actual trade counterparty. Restocking uses the avatar. |
| <code>shopkeeper</code> | <code>GameHandle</code> | The NPC whose policy is being evaluated. |
| <code>item?</code> | <code>GameHandle</code> | Candidate item for a price rule. |
| <code>owner_id</code> | <code>string</code> | NPC class or faction ID. |
| <code>policy_kind</code> | <code>&quot;npc_class_shop_group&quot;&#124;&quot;npc_class_price_rule&quot;&#124;&quot;faction_price_rule&quot;</code> | 无 |
| <code>selector_kind</code> | <code>&quot;item&quot;&#124;&quot;group&quot;&#124;&quot;category&quot;&#124;&quot;all&quot;</code> | 无 |
| <code>selector_id</code> | <code>string</code> | 无 |

### CcbPlatformAvatarFatalHook

<!-- ccb-lua-class:CcbPlatformAvatarFatalHook -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12228</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12228)

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_avatar_fatal&#x27;</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | Avatar at the synchronous fatal-damage boundary. |
| <code>killer?</code> | <code>GameHandle</code> | Creature credited with the fatal damage, when still available. |
| <code>cancellable</code> | <code>true</code> | Returning false prevents death by restoring each vital body part to at least one HP. |
| <code>results</code> | <code>table</code> | A surviving Avatar's fatal-damage killer credit is cleared after the hook dispatch. Aggregate results from earlier handlers; `allowed` is false after a veto. |

### CcbPlatformNativeEvent

<!-- ccb-lua-class:CcbPlatformNativeEvent -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12150)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | Native event type without the `game:` prefix. |
| <code>turn</code> | <code>integer</code> | Absolute event turn. |
| <code>data</code> | <code>table&lt;string, boolean&#124;integer&#124;string&gt;</code> | 无 |
| <code>data_types</code> | <code>table&lt;string, string&gt;</code> | 无 |
| <code>actors</code> | <code>table&lt;string, CcbDialogueParticipant&#124;CcbDetachedDialogueParticipant&gt;</code> | Live handles keyed by semantic native event fields. Character-id fields use names such as `character`, `attacker`, `killer`, or `victim`. `item` exists only for character_wields_item, character_wears_item, character_takeoff_item, and character_armor_destroyed when the native event actually carries an item_location talker. Only semantic event-field names and detached snapshots are exposed; no positional/avatar fallback or compatibility aliases are added. |
| <code>participants</code> | <code>{ speaker?: CcbNativeEventCreature, interlocutor?: CcbNativeEventCreature }</code> | 无 |

### CcbPlatformNpcFatalHook

<!-- ccb-lua-class:CcbPlatformNpcFatalHook -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12236</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12236)

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hook</code> | <code>&#x27;on_npc_fatal&#x27;</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | NPC at the synchronous fatal-damage boundary. |
| <code>killer?</code> | <code>GameHandle</code> | Creature credited with the fatal damage, when available. |
| <code>cancellable</code> | <code>true</code> | Returning false prevents death by restoring each vital body part to at least one HP. |
| <code>results</code> | <code>table</code> | Aggregate results from earlier handlers; `allowed` is false after a veto. |

### CcbTechniqueApplicationContext

<!-- ccb-lua-class:CcbTechniqueApplicationContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:19458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L19458)

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | 无 |
| <code>attacker</code> | <code>GameHandle</code> | Attacking Character. |
| <code>target</code> | <code>GameHandle</code> | Target Creature. |
| <code>repeat_index</code> | <code>integer</code> | One-based repetition currently being applied. |
| <code>repeat_count</code> | <code>integer</code> | Total repetitions. |
| <code>total_damage?</code> | <code>number</code> | Adjusted damage before applying it to the target. |
| <code>weapon_id?</code> | <code>string</code> | Current weapon type if present. |

### CcbTechniqueCombatContext

<!-- ccb-lua-class:CcbTechniqueCombatContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:19450</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L19450)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>attacker</code> | <code>GameHandle</code> | Attacking Character. |
| <code>target</code> | <code>GameHandle</code> | Target Creature. |
| <code>attacker_size</code> | <code>integer</code> | Native creature size ordinal. |
| <code>target_size</code> | <code>integer</code> | Native creature size ordinal. |
| <code>attacker_strength</code> | <code>integer</code> | Current attacker's strength. |
| <code>target_grab_strength</code> | <code>integer</code> | Monster grab strength, or zero for a Character. |

### CcbTechniqueConditionPayload

<!-- ccb-lua-class:CcbTechniqueConditionPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3958</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3958)

**字段 (22):**

| 字段 | 类型 | 说明 |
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
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:18467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L18467)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>technique_id</code> | <code>string</code> | The handler returns exactly one finite number in 0..86400 game seconds, rounded up. Missing, erroring, or invalid handlers use the base cooldown. Duration handlers should be side-effect-free. |
| <code>character</code> | <code>GameHandle</code> | Typed character handle. |
| <code>weapon_id</code> | <code>string</code> | Empty when unarmed. |
| <code>base_cooldown_seconds</code> | <code>number</code> | 无 |

### CcbTechniqueGrapplePayload

<!-- ccb-lua-class:CcbTechniqueGrapplePayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3942</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3942)

**字段 (7):**

| 字段 | 类型 | 说明 |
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
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3951)

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | False rejects the action; other fields are required only when true. |
| <code>stamina_cost?</code> | <code>integer</code> | Nonnegative total stamina cost, at most INT_MAX. |
| <code>move_cost?</code> | <code>integer</code> | Positive move cost, at most INT_MAX. |
| <code>duration_turns?</code> | <code>integer</code> | Positive hold or knockdown duration, at most INT_MAX. Dragging does not refresh the hold. |
| <code>damage?</code> | <code>number</code> | Finite nonnegative bash damage before native armor, at most FLT_MAX; only applied by throws. |

### CcbTechniquePositionPayload

<!-- ccb-lua-class:CcbTechniquePositionPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3919</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3919)

**字段 (15):**

| 字段 | 类型 | 说明 |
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
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3936</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3936)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allowed</code> | <code>boolean</code> | False rejects without native costs; remaining fields are required only when true. |
| <code>stamina_cost?</code> | <code>integer</code> | Total stamina cost in [0, 1000000]. |
| <code>move_cost?</code> | <code>integer</code> | Total move cost in [1, 1000000]. |
| <code>bash_power?</code> | <code>integer</code> | Normal terrain-bash power in [0, 1000000]; zero performs an empty-space action without damage or combat experience. Never forces terrain destruction. |

### CcbTechniqueTargetSnapshot

<!-- ccb-lua-class:CcbTechniqueTargetSnapshot -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3981</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3981)

**字段 (13):**

| 字段 | 类型 | 说明 |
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
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:8492</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L8492)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target_kind</code> | <code>&quot;terrain&quot;&#124;&quot;furniture&quot;</code> | 无 |
| <code>target_id</code> | <code>string</code> | 无 |
| <code>terrain_id</code> | <code>string</code> | 无 |
| <code>furniture_id</code> | <code>string</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | 无 |
| <code>position</code> | <code>{coordinate_space:&quot;abs_ms&quot;,x:integer,y:integer,z:integer}</code> | Absolute map-square position being examined. |

### CcbTrapTriggerContext

<!-- ccb-lua-class:CcbTrapTriggerContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:4139</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L4139)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>trap_id</code> | <code>string</code> | Native triggered trap id. |
| <code>position</code> | <code>{coordinate_space:&#x27;abs_ms&#x27;,x:integer,y:integer,z:integer}</code> | Copied absolute map-square coordinates; use services.coords.tripoint_abs_ms to construct a coordinate value for world services. |
| <code>creature?</code> | <code>GameHandle</code> | Exact triggering creature; absent for item/environment triggers. |
| <code>trigger_kind</code> | <code>&#x27;creature&#x27;&#124;&#x27;item&#x27;&#124;&#x27;environment&#x27;</code> | 无 |

### CharacterModifierPayload

<!-- ccb-lua-class:CharacterModifierPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3423)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>modifier_id</code> | <code>string</code> | 无 |
| <code>skill_id</code> | <code>string</code> | Empty when the consumer did not provide a skill. |
| <code>character</code> | <code>GameHandle</code> | Generation-checked character being evaluated. |

### ComputerAccessContext

<!-- ccb-lua-class:ComputerAccessContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6487)

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>access_denied</code> | <code>string</code> | 无 |
| <code>alerts</code> | <code>integer</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | Exact Character handle; concrete Avatar/NPC subtypes are preserved. |
| <code>mission_id</code> | <code>integer</code> | 无 |
| <code>name</code> | <code>string</code> | 无 |
| <code>position</code> | <code>TripointCoord</code> | 无 |
| <code>security</code> | <code>integer</code> | 无 |

**方法与函数 (4):**

| 函数签名 | 参数 | 返回值 | 说明 |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ComputerAccessContext.get_value --><code>ComputerAccessContext:get_value(key)</code> | <code>key</code>: <code>string</code> | <code>any</code> — Detached snapshot; nested empty slots use services.types.null; top-level empty or missing values return nil. | 无 |
| <!-- ccb-lua-function:ComputerAccessContext.message --><code>ComputerAccessContext:message(text)</code> | <code>text</code>: <code>string</code> | <code>nil</code> | 无 |
| <!-- ccb-lua-function:ComputerAccessContext.remove_value --><code>ComputerAccessContext:remove_value(key)</code> | <code>key</code>: <code>string</code> | <code>boolean</code> | 无 |
| <!-- ccb-lua-function:ComputerAccessContext.set_value --><code>ComputerAccessContext:set_value(key, value)</code> | <code>key</code>: <code>string</code><br><code>value</code>: <code>any</code> — Nil deletes the key; services.types.null stores an explicit empty value, including inside arrays. | <code>nil</code> | 无 |

### EmissionProfilePayload

<!-- ccb-lua-class:EmissionProfilePayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:2929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L2929)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>emission_id</code> | <code>string</code> | 无 |
| <code>position</code> | <code>CcbPlatformBubbleMapSquarePayload</code> | Detached bubble map-square position of this emission. |
| <code>fallback</code> | <code>EmissionProfile</code> | Immutable static fallback authored on the definition. |

### EndScreenConditionPayload

<!-- ccb-lua-class:EndScreenConditionPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3679</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3679)

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>end_screen_id</code> | <code>string</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | Generation-checked character handle. |
| <code>alive</code> | <code>boolean</code> | Whether the character is alive at end-screen evaluation. |
| <code>traits</code> | <code>table&lt;string, boolean&gt;</code> | Set of trait/mutation ids currently present on the character. |
| <code>effects</code> | <code>table&lt;string, boolean&gt;</code> | Set of active effect type ids currently present on the character. |
| <code>items</code> | <code>table&lt;string, boolean&gt;</code> | Set of carried item type ids with positive count/charges. |

### ItemUseContext

<!-- ccb-lua-class:ItemUseContext -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6080</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6080)

Non-copyable borrowed callback context. Every member becomes stale after the item-use handler returns or fails; saving the userdata does not extend its lease. The native bridge invokes the handler synchronously with the actual using Character when present, and with the exact item instance at its native location. If native code invokes the action without a Character and the native map context is available, the handler still runs with `character` and `player_name` set to nil; no avatar is substituted. Without that map context, the action fails closed before the Lua callback.

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>player_name?</code> | <code>string</code> | Name of the actual using Character; nil when native code supplies no Character. |
| <code>item_id</code> | <code>string</code> | 无 |
| <code>character?</code> | <code>GameHandle</code> | Runtime-owner- and generation-safe handle for the actual using Character (alpha), or nil when native code supplies no Character; NPCs are preserved. |
| <code>item</code> | <code>GameHandle</code> | Runtime-owner- and generation-safe handle for this exact used item instance (beta), retaining its native location hint. |
| <code>position</code> | <code>TripointCoord</code> | Reality-bubble map-square (`bub`/`ms`) position of use. |
| <code>item_position</code> | <code>TripointCoord</code> | Current absolute map-square position of the exact item. |
| <code>damage_level</code> | <code>integer</code> | The used item's native discrete damage level. |
| <code>charges</code> | <code>integer</code> | 无 |

**方法与函数 (4):**

| 函数签名 | 参数 | 返回值 | 说明 |
| --- | --- | --- | --- |
| <!-- ccb-lua-function:ItemUseContext.expand_text --><code>ItemUseContext:expand_text(text)</code> | <code>text</code>: <code>string</code> — Native text to expand. | <code>string</code> | Expand native snippet and dialogue tags with the actual using Character, the item and an id context value. |
| <!-- ccb-lua-function:ItemUseContext.message --><code>ItemUseContext:message(text, type)</code> | <code>text</code>: <code>string</code><br><code>type?</code>: <code>CcbPlatformMessageType</code> — Optional native severity; defaults to neutral. | <code>nil</code> | The message uses the actual using Character's add_msg_if_player path; with no native Character, the call is a no-op before severity parsing. |
| <!-- ccb-lua-function:ItemUseContext.require_wielded --><code>ItemUseContext:require_wielded()</code> | 无 | <code>boolean</code> | Check whether the acting Character wields this exact item, showing the native activation message if needed. |
| <!-- ccb-lua-function:ItemUseContext.transform --><code>ItemUseContext:transform(target, active)</code> | <code>target</code>: <code>GameId</code> — GameId&lt;item&gt;<br><code>active?</code>: <code>boolean</code> — Defaults to false. Temperature-tracked items remain active. | <code>nil</code> | Convert the exact used item with its callback carrier and invalidate its prior item handles. |

### MissionPhasePayload

<!-- ccb-lua-class:MissionPhasePayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:6560</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L6560)

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission</code> | <code>MissionToken</code> | Exact live mission instance. |
| <code>mission_type</code> | <code>GameId</code> | GameId&lt;mission_type&gt;. |
| <code>phase</code> | <code>&#x27;start&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | Exact Character supplied by the native mission phase. |
| <code>giver?</code> | <code>GameHandle</code> | NPC that issued this mission, when present at this phase. |

### MonsterAttackPolicyPayload

<!-- ccb-lua-class:MonsterAttackPolicyPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:2052</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L2052)

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>attack_id</code> | <code>string</code> | Native attack id being invoked. |
| <code>attacker</code> | <code>GameHandle</code> | Generation-safe attacking monster handle. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe current target when one exists. |
| <code>attacker_size</code> | <code>integer</code> | Native size category. |
| <code>target_size?</code> | <code>integer</code> | Native size category when a target is present. |

### MonsterAttackResultPayload

<!-- ccb-lua-class:MonsterAttackResultPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:2059</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L2059)

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>monster_type_id</code> | <code>string</code> | Native monster type id. |
| <code>attack_id</code> | <code>string</code> | Native attack id. |
| <code>attacker</code> | <code>GameHandle</code> | Generation-safe attacking monster. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe target. |
| <code>total_damage</code> | <code>integer</code> | Native damage after armor and blocks. |

### MutationActivationPayload

<!-- ccb-lua-class:MutationActivationPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:7029</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L7029)

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | Exact Character performing the mutation action. |
| <code>mutation</code> | <code>GameId</code> | Native mutation ID. |

### PlatformAvatarDeathPayload

<!-- ccb-lua-class:PlatformAvatarDeathPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12314</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12314)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character_id</code> | <code>integer</code> | Copied native avatar ID. |
| <code>position</code> | <code>TripointCoord</code> | Copied absolute map-square position at final death. |
| <code>dimension</code> | <code>string</code> | Copied dimension ID at final death. |
| <code>whole_body_effects</code> | <code>table&lt;string, integer&gt;</code> | Whole-body effect IDs and their copied intensities at final death. |

### PlatformCallEocOptions

<!-- ccb-lua-class:PlatformCallEocOptions -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12278)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>u?</code> | <code>GameHandle</code> | Primary actor passed as payload.u. |
| <code>npc?</code> | <code>GameHandle</code> | Secondary actor passed as payload.npc. |
| <code>vars?</code> | <code>table&lt;string, boolean&#124;number&#124;string&#124;TripointCoord&#124;table&gt;</code> | Flat variables shared across the call. |

### PlatformCharacterRecurringPayload

<!-- ccb-lua-class:PlatformCharacterRecurringPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12297</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12297)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>GameHandle</code> | Generation-safe Character handle. |
| <code>first_schedule</code> | <code>boolean</code> | True while initializing this Character's first due turn. |
| <code>due_turn?</code> | <code>integer</code> | Absolute due turn when an effect is running. |
| <code>overdue_turns</code> | <code>integer</code> | Non-negative lateness at invocation. |

### PlatformDamageTypePayload

<!-- ccb-lua-class:PlatformDamageTypePayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:5882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L5882)

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>damage_type_id</code> | <code>string</code> | 无 |
| <code>phase</code> | <code>&#x27;on_hit&#x27;&#124;&#x27;on_damage&#x27;</code> | 无 |
| <code>source</code> | <code>GameHandle&#124;nil</code> | Generation-safe source creature handle. |
| <code>target</code> | <code>GameHandle&#124;nil</code> | Generation-safe target creature handle. |
| <code>body_part</code> | <code>string</code> | Empty for `on_hit`. |
| <code>total_damage</code> | <code>number</code> | Premitigation damage for `on_damage`. |
| <code>damage_taken</code> | <code>number</code> | Applied damage for `on_damage`. |

### PlatformNativeEventParticipant

<!-- ccb-lua-class:PlatformNativeEventParticipant -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12303</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12303)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 无 |
| <code>dead</code> | <code>boolean</code> | Native death state at event dispatch, even when the live handle is already unusable. |
| <code>species</code> | <code>string[]</code> | Complete native monster species; empty for other Creature kinds. |

### PlatformNativeEventPayload

<!-- ccb-lua-class:PlatformNativeEventPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:12308</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L12308)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>data</code> | <code>table&lt;string,any&gt;</code> | Copied native event fields. |
| <code>data_types</code> | <code>table&lt;string,string&gt;</code> | Native type tags for data fields. |
| <code>actors</code> | <code>table&lt;string,any&gt;</code> | Live generation-bound handles and typed talkers; dead handles remain unusable. |
| <code>participants</code> | <code>table&lt;string,PlatformNativeEventParticipant&gt;</code> | Copied explicit Creature talkers under speaker/interlocutor; no inferred avatar participant. |

### ShopkeeperWhitelistPayload

<!-- ccb-lua-class:ShopkeeperWhitelistPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:4548</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L4548)

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | <code>table</code> | Detached item fields: id, category_id, comestible, food, medication, base_enjoyment, fresh, going_bad, and rotten. |
| <code>shopkeeper</code> | <code>table</code> | Detached NPC fields: name, class_id, and faction_id. |

### SnippetExaminePayload

<!-- ccb-lua-class:SnippetExaminePayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3773</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3773)

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>snippet_id</code> | <code>string</code> | 无 |
| <code>category_id</code> | <code>string</code> | 无 |
| <code>item_type_id</code> | <code>string</code> | Stable type id of the item whose description exposed the snippet. |
| <code>character</code> | <code>GameHandle</code> | Generation-checked character handle. |

### WeatherConditionPayload

<!-- ccb-lua-class:WeatherConditionPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3568</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3568)

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>daylight</code> | <code>boolean</code> | Current game daylight, including dawn and dusk; matches native is_day. |
| <code>dimension</code> | <code>string</code> | Current dimension id. |
| <code>climate_match?</code> | <code>boolean</code> | Native station precipitation selection for this type; present only during climate-controlled selection. |
| <code>weather_type_id</code> | <code>string</code> | 无 |
| <code>temperature_kelvin</code> | <code>number</code> | 无 |
| <code>temperature_celsius</code> | <code>number</code> | Native conversion of the sampled temperature, retaining native float rounding. |
| <code>humidity</code> | <code>number</code> | 无 |
| <code>pressure</code> | <code>number</code> | 无 |
| <code>windpower</code> | <code>number</code> | 无 |
| <code>wind_description</code> | <code>string</code> | 无 |
| <code>wind_direction</code> | <code>integer</code> | 无 |
| <code>turn</code> | <code>integer</code> | 无 |
| <code>location</code> | <code>CcbPlatformAbsoluteMapSquarePayload</code> | Detached absolute map-square sample location. |

### WeatherDebugActionPayload

<!-- ccb-lua-class:WeatherDebugActionPayload -->
**源码声明:** [<code>data/lua/types/ccb_platform_v1.d.lua:3587</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/0633f611845a8675eac2cc7725a237a14c2f676f/data/lua/types/ccb_platform_v1.d.lua#L3587)

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weather_type_id</code> | <code>string</code> | 无 |
| <code>phase</code> | <code>&#x27;enter&#x27;&#124;&#x27;leave&#x27;</code> | 无 |
| <code>character</code> | <code>GameHandle</code> | Character using the debug menu. |
