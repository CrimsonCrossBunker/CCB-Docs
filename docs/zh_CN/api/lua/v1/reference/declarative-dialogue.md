---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.declarative-dialogue
title: 声明式对话、任务与 Widget 谓词动作参考
language: zh_CN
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
translation_source_fingerprint: 05db71287851f6d67ce7f00c78098a0f03ea6b22e5ce4651f0dba3aded263bc7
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/declarative-dialogue/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.declarative-dialogue%29%3A+&body=Document+ID%3A+api.lua.v1.reference.declarative-dialogue%0ALanguage%3A+zh_CN%0AVerified+commit%3A+6fcb4dc9389451a22f23a1322134ce9b4a416300%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 声明式对话与 Widget 规则参考

Platform v1 已彻底移除对话、任务阶段与侧边栏 Widget 对旧版 EOC 解释器（`effect_on_condition`）及字符串 `math_parser` 表达式的运行时依赖。在有序数据文件（`*.data.lua`）中，通过 `ccb.content` 直接声明强类型话题、谓词、动作、物品奖励与 Widget 条件：

- `ccb.content.define_dialogue_topic(options)` 与 `ccb.content.gendered_line(text, participants)`
- `ccb.content.dialogue_predicates.*`（**18** 个强类型谓词构造器）
- `ccb.content.dialogue_actions.*`（**24** 个强类型动作构造器）+ **118** 个内置字符串对话动作
- `StaticMissionItemReward`（`item` / `group`、`count`、`container`、`preview`）
- `ccb.content.widget_conditions.{compare, test}`（以及自定义数值 Widget 处理器 `custom_handler`）

> **有序声明式（`define_dialogue_topic`）vs 运行时回调对话（`ccb.dialogue`）**：
> 在 `*.data.lua` 中按 Mod 数据顺序叠加热门或扩展原生 `talk_topic` 时，使用 `ccb.content.define_dialogue_topic`；同一话题 ID 不能同时通过 `ccb.dialogue.register_topic` 注册。运行时 `ccb.dialogue.{register_topic, extend_topic}` 则通过纯 Lua 回调函数（`dynamic_line`、`condition`、`text_condition`、`on_action`、`on_select`、`on_enter` / `speaker_effects`、`responses`）实现完全动态交互。

## 共享类型：参与方角色与对话变量

- **参与方角色（`StaticDialogueRole`）**：`"speaker"`（原生 `u`）或 `"interlocutor"`（原生 `npc`）。
- **类型化对话变量引用（`StaticDialogueVariable`）**：
  在支持 `string | StaticDialogueVariable` 的谓词或动作中传入变量表即可直接读取原生 `var_info`，无需拼接字符串表达式：
  ```lua
  {
      scope = "speaker" | "interlocutor" | "global" | "conversation" | "indirect",
      key = "var_name",
      fallback = "optional_default", -- 字符串（set_translated_string 中可传 LocalizedText）
  }
  ```

## `ccb.content.define_dialogue_topic(options)`

按 Mod 有序加载位置定义或扩展对话话题（`StaticDialogueTopicOptions`）：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | `string \| string[]` | 单个话题 ID 或非空话题 ID 列表。 |
| `line` | `StaticDialogueLine?` | NPC 对话台词。 |
| `replies` | `StaticDialogueReply[]?` | 有序玩家回应选项列表。 |
| `repeat_replies` | `StaticDialogueRepeatReply[]?` | 按物品或物品分类展开的重复回应模板。 |
| `on_enter` | `StaticDialogueEntryRule[]?` | 话题进入规则列表（`when?`、`once?`、`actions?`/`native_actions?`、`opinion?`、`mission_opinion?`）。 |
| `insert_before_standard_exits` | `boolean?` | 将新增回应插入原生退出选项之前。 |
| `replace_native_replies` | `boolean?` | 替换低优先级的原生内置回应（`replace_built_in_responses`）。 |

### `StaticDialogueLine` 形态

- `string | LocalizedText`
- `{ choices = StaticDialogueLine[] }`（随机抽取一行）
- `{ joined = StaticDialogueLine[] }`（按序拼接）
- `{ when = StaticDialoguePredicate, yes = StaticDialogueLine, no = StaticDialogueLine }`
- `{ handler = string }`（调用返回 `string` 的 `ccb.runtime.handler`）
- `{ special = "hint" | "consume_reason" | "list_faction_camp_sites" }`
- `ccb.content.gendered_line(text, participants)`（`participants` 最多包含 2 个 `"speaker" | "interlocutor"` 角色）

### `StaticDialogueReply` 与 `StaticDialogueRepeatReply`

`StaticDialogueReply` 字段：
- `text`：`string | LocalizedText`
- `when`：`StaticDialoguePredicate?`（控制选项条件/显示）
- `show_when?`：`StaticDialoguePredicate?`（不可与 `show_always = true` 同时使用）
- `show_always?`：`boolean`
- `show_reason?`：`string`
- `text_when?` 与 `false_text?`：`StaticDialoguePredicate` + `string | LocalizedText`（必须成对提供）
- `switch?`：`boolean`，`default?`：`boolean`
- `failure_topic?`：`string`，`failure_explanation?`：`string | LocalizedText`
- `trial?`：`{ kind = "none"|"lie"|"persuade"|"intimidate"|"skill_check"|"condition", difficulty?: integer, skill?: string, modifiers?: { { score = string, scale = integer } }[], when?: StaticDialoguePredicate }`
- `next_topic?`：`string`（`topic`）
- `actions?` / `native_actions?`、`opinion?` / `mission_opinion?`（`{ trust?, fear?, value?, anger?, owed?, sold? }`）——若在 reply 顶层写 `actions`，则不可同时存在 `success` 且必须指定 `next_topic`
- `success?` / `failure?`：`StaticDialogueOutcome`（`next_topic?`、`actions?` 或 `native_actions?`、`opinion?`、`mission_opinion?`）

`StaticDialogueRepeatReply` 字段：`{ items?: string[], categories?: string[], interlocutor_inventory?: boolean, include_containers?: boolean, reply: StaticDialogueReply }`。

## `ccb.content.dialogue_predicates.*`（18 个构造器）

所有构造器均返回原生 `StaticDialoguePredicate`，在 C++ 中直接求值，完全脱离 JSON EOC 条件解析：

| 构造器 | 参数与语义 |
| --- | --- |
| `handler(id)` | 调用命名 `ccb.runtime.handler` 只读谓词（`function(ctx) -> boolean`）。 |
| `all(conditions)` | 对 `StaticDialoguePredicate[]` 执行逻辑与（AND）。 |
| `any(conditions)` | 对 `StaticDialoguePredicate[]` 执行逻辑或（OR）。 |
| `negate(condition)` | 对单个 `StaticDialoguePredicate` 取反（NOT）。 |
| `any_equal(values)` | 若 `(string \| StaticDialogueVariable)[]` 中存在任意两个求值相等的项则返回 `true`。 |
| `has_trait(role, id)` | 检查参与方 `role` 是否拥有特性/变异 `id`。 |
| `has_any_trait(role, ids)` | 检查参与方 `role` 是否拥有列表 `ids` 中的任一特性。 |
| `has_flag(role, id)` | 检查参与方 `role` 是否具备角色标志 `id`。 |
| `wears(role, id)` | 检查参与方 `role` 是否穿戴物品 `id`。 |
| `has_item(role, id)` | 检查参与方 `role` 是否持有至少 1 件物品 `id`。 |
| `has_inventory(role, id, count?, charges?)` | 检查背包物品数量或充能数（`count` 与 `charges` 至少提供其一）。 |
| `has_effect(role, id, intensity?, body_part?)` | 检查效果 `id`（可选最小强度 `intensity`，默认 `-1`；可选 `body_part`，在 Widget/对话中省略时使用 `d.reason`）。 |
| `has_mission(id)` | 检查任务 `id` 是否已被接取。 |
| `actor_state(role, state)` | 参与方布尔状态：`"male"`、`"female"`、`"available"`、`"following"`、`"friendly"`、`"hostile"`、`"offers_skill_training"`、`"offers_style_training"`、`"offers_spell_training"`、`"mission_complete"`、`"mission_incomplete"`、`"mission_failed"`、`"has_activity"`、`"has_weapon"`、`"outside"`、`"is_avatar"`、`"is_character"`、`"is_npc"`、`"can_see"`、`"deaf"`。 |
| `conversation_state(state)` | 对话全局状态：`"daylight"`、`"has_speaker"`、`"radio"`、`"has_reason"`、`"mission_offers_generic_rewards"`。 |
| `minimum_attribute(role, attribute, minimum)` | `attribute` 取 `"strength" \| "dexterity" \| "intelligence" \| "perception"`，要求属性不低于 `minimum`。 |
| `assigned_missions(minimum, maximum?)` | 当前玩家已接取任务数处于 `[minimum, maximum?]` 闭区间。 |
| `available_missions(role, minimum, maximum?)` | `role` 可提供的任务数量处于 `[minimum, maximum?]` 闭区间。 |

## `ccb.content.dialogue_actions.*`（24 个构造器）

可直接写入 `actions` 数组（与内置字符串动作及任务物品奖励表自由混排）：

| 构造器 | 参数与语义 |
| --- | --- |
| `handler(id)` | 调用命名 `ccb.runtime.handler`，传入可写 `PlatformDialogueContext`。 |
| `update_map(id, terrain?)` | 在可选地形 `terrain` 上执行 `mapgen_update_id` `id`。 |
| `notify_player(message, severity?)` | 发送翻译后的游戏消息（`game_message_type`，默认 `"neutral"`）。 |
| `open_conversation(topic)` | 跳转对话至指定 `topic`。 |
| `record_time(target)` | 将当前回合时间写入 `StaticDialogueVariable` `target`。 |
| `set_actor_value(role, key, value)` | 在 `role` 上将变量 `key` 设为固定字符串或从 `string[]` 中随机选取的值。 |
| `record_turn(role, key)` | 在 `role` 上记录当前回合至变量 `key`。 |
| `clear_actor_value(role, key)` | 清除 `role` 上的变量 `key`。 |
| `set_string(target, values, expand_tags?)` | 向变量 `target` 写入字符串或从列表中随机写入（可选 `expand_tags`，默认 `false`）。 |
| `set_translated_string(target, values, expand_tags?)` | 同 `set_string`，支持 `LocalizedText` 候选表。 |
| `assign_mission(id, deadline?)` | 分配任务 `id` 并设置可选期限回合偏移 `deadline`。 |
| `offer_mission(id)` | 在对话中标记提供任务 `id`。 |
| `finish_mission(id, result)` | 完成/推进任务 `id`：传入 `{ success = boolean }` 或 `{ step = integer }` 二选一。 |
| `set_first_topic(topic)` | 修改对话对象的开场话题 `first_topic`。 |
| `adjust_faction_trust(amount)` | 按数值 `amount` 增减 NPC 阵营信任度。 |
| `conditional(when, then_actions, else_actions?)` | 根据 `StaticDialoguePredicate` `when` 条件执行单个或数组形式 `StaticDialogueAction`。 |
| `add_effect(role, id, options)` | 为 `role` 添加效果 `id`（`options` 须二选一指定 `permanent = true` 或 `turns = integer`，可选 `body_part`、`force`、`intensity`）。 |
| `remove_effects(role, ids, body_part?)` | 移除 `role` 身上的效果列表 `ids`（可选 `body_part`）。 |
| `replace_mutation(role, id, variant?)` | 为 `role` 添加/替换变异 `id`（可选 `variant`）。 |
| `remove_items(role, id)` | 从 `role` 移除物品 `id`。 |
| `set_ally_rule(rule, enabled)` | 设置队友 AI 规则覆写 `rule` 开关 `enabled`（`boolean`）。 |
| `purchase_pet(id, options)` | 购买宠物/怪物 `id`（`options`：`{ cost?, count?, pacified?, name? }`）。 |
| `transfer_items(id, count?, debt?)` | 转移 `count`（默认 `1`）件物品 `id`，可选调整债务 `debt`（默认 `0`）。 |
| `give_equipment(allowance)` | 在整数额度 `allowance` 或 `{ { score = string, scale = integer } ... }[]` 范围内向 NPC 发放装备。 |

## 内置字符串对话动作（118 个可用名称）

以下 118 个已校验的内置无参动作字符串可直接放入 `actions` 或 `native_actions`（`string[]`）：

- **任务与对话流程**：`"assign_mission"`、`"mission_success"`、`"mission_failure"`、`"clear_mission"`、`"mission_reward"`、`"start_trade"`、`"reveal_stats"`、`"end_conversation"`、`"open_dialogue"`、`"u_wants_to_talk"`、`"npc_wants_to_talk"`、`"morale_chat_activity"`
- **守卫、跟随与冲突**：`"assign_guard"`、`"stop_guard"`、`"insult_combat"`、`"hostile"`、`"flee"`、`"leave"`、`"follow"`、`"follow_only"`、`"deny_follow"`、`"deny_lead"`、`"deny_equipment"`、`"deny_train"`、`"deny_personal_info"`、`"stop_following"`、`"goto_location"`、`"stranger_neutral"`、`"start_mugging"`、`"player_leaving"`、`"lead_to_safety"`、`"npc_rules_menu"`、`"clear_overrides"`、`"npc_thankful"`、`"copy_npc_rules"`、`"set_npc_pickup"`、`"nothing"`
- **武器、物品与批量交易**：`"drop_weapon"`、`"drop_stolen_item"`、`"remove_stolen_status"`、`"player_weapon_away"`、`"player_weapon_drop"`、`"drop_items_in_place"`、`"sort_loot"`、`"npc_gets_item"`、`"npc_gets_item_to_use"`、`"u_bulk_trade_accept"`、`"npc_bulk_trade_accept"`、`"u_bulk_donate"`、`"npc_bulk_donate"`
- **医疗、义体与角色状态**：`"give_equipment"`、`"give_aid"`、`"give_all_aid"`、`"lesser_give_aid"`、`"lesser_give_all_aid"`、`"bionic_install"`、`"bionic_remove"`、`"repair_bionic_limbs"`、`"bionic_install_allies"`、`"bionic_remove_allies"`、`"wake_up"`、`"npc_die"`、`"u_die"`、`"u_prevent_death"`、`"npc_prevent_death"`、`"u_vomit"`、`"npc_vomit"`、`"u_marlossify"`、`"npc_marlossify"`、`"u_cancel_activity"`、`"npc_cancel_activity"`、`"u_ranged_attack"`、`"npc_ranged_attack"`、`"barber_beard"`、`"barber_hair"`、`"buy_haircut"`、`"buy_shave"`、`"pick_style"`、`"take_control"`、`"take_control_menu"`、`"u_make_radio_representative"`、`"npc_make_radio_representative"`
- **训练、坐骑、载具与营地作业**：`"start_training"`、`"start_training_npc"`、`"start_training_seminar"`、`"dismount"`、`"find_mount"`、`"buy_cow"`、`"buy_chicken"`、`"buy_horse"`、`"start_camp"`、`"basecamp_mission"`、`"return_to_camp_duties"`、`"assign_camp"`、`"abandon_camp"`、`"distribute_food_auto"`、`"do_chop_plank"`、`"do_vehicle_deconstruct"`、`"do_vehicle_repair"`、`"select_vehicle_part_service"`、`"quote_vehicle_full_repair"`、`"start_vehicle_full_repair"`、`"do_chop_trees"`、`"do_fishing"`、`"do_construction"`、`"do_mining"`、`"do_mopping"`、`"do_read"`、`"do_eread"`、`"do_read_repeatedly"`、`"do_study"`、`"do_craft"`、`"do_butcher"`、`"do_farming"`、`"do_disassembly"`、`"revert_activity"`
- **环境**：`"lightning"`、`"next_weather"`

## `StaticMissionItemReward`（`mission_item_reward`）

在 `define_mission`（`start`/`finish`/`failure` 阶段的 `actions` 或 `item_rewards`）或对话 `actions` 中声明确定性物品或物品组奖励：

```lua
{
    item = "water_clean",        -- 与 `group` 互斥
    -- group = "some_item_group", -- 不可与 `container` 同时指定
    count = 2,                   -- 可选，默认 1
    container = "bottle_plastic", -- 仅在 `item` 时可选，默认 ""
    preview = true,              -- 可选，默认 true（生成 `likely_rewards` 预览）
}
```

## `ccb.content.widget_conditions.{compare, test}`

用于 `ccb.content.define_widget` 中各 `clauses` 的 `when` 字段（`when` 同样支持 `dialogue_predicates.*` 或接收 `{ avatar, widget, clause, bodypart }` 的命名 `ccb.runtime.handler` 回调）：

- **`widget_conditions.compare(reading, operator, threshold, argument?)`**：
  - `operator`：`"==" | "!=" | ">" | ">=" | "<" | "<="`
  - `reading`（`WidgetReading`，全部由 C++ 原生读取，不经由 `math_parser`）：
    - 无 `argument`：`"activity_level"`、`"bmi_permil"`、`"body_temp"`、`"body_temp_delta"`、`"bodypart_health"`（使用 Widget 显示的 `bodypart`）、`"fine_detail_vision_mod"`、`"health"`、`"instant_thirst"`、`"thirst"`、`"mana_max"`、`"moon_phase"`、`"pain"`、`"power_max"`、`"power_percentage"`、`"sleepiness"`。
    - 须传 `argument`：`"bodypart_effect_intensity"`（效果 ID；不存在返回 `-1`）、`"effect_intensity"`（效果 ID）、`"item_radiation"`（物品 flag ID）、`"spell_level"`（法术 ID）、`"vitamin"`（维生素 ID）、`"character_variable"`（变量键）、`"global_variable"`（全局变量键）。
- **`widget_conditions.test(state, argument?)`**（等价于 `compare(state, "!=", 0, argument)`）：
  - 无 `argument`：`"controlling_vehicle"`、`"has_bionics"`、`"oxygen_not_full"`。
  - 须传 `argument`：`"movement_mode"`（移动模式 ID）、`"safe_mode_trigger"`（`cardinal_direction` 方位）、`"visible_monsters"`（`cardinal_direction` 方位）、`"terrain_type"`（地形 ID）、`"wielded_flag"`（flag ID）、`"worn_flag"`（flag ID；若 Widget 绑定了 `bodypart` 则按部位检查）。
- **自定义数值 Widget**：在 `define_widget` 上设置 `variable = "custom"` 与 `custom_handler = "<handler_id>"`。处理器接收 `{ avatar, widget }` 并返回整数表 `{ value, minimum?, normal_minimum?, normal_maximum?, maximum? }`（若无正常区间，将 `normal_minimum` / `normal_maximum` 分别设为 `INT_MIN` 与 `INT_MAX`）。

## 有序回调上下文（`handler(id)`）

- **`dialogue_predicates.handler(id)` 与任务 `complete_when`**：传入**只读**上下文对象（提供 `valid()`、`speaker()`、`interlocutor()`、`has_speaker()`、`has_interlocutor()`、`by_radio()`、`has_reason()`、`reason()`、`assigned_mission_count()`、`topic()`、`topic_item()`、`get(k)`、`get_string(k)`、`get_number(k)`、`evaluate_conditional(k)`、`speaker_variable_string(k)`、`interlocutor_variable_string(k)`）；谓词回调中禁止变更游戏状态。
- **`dialogue_actions.handler(id)` 与 `{ handler = id }` 台词回调**：传入 `PlatformDialogueContext` 实例（动作阶段允许写入，台词生成阶段仅读）。
- **对方参与方变量写入与无对方守卫**：可写 `on_action` 回调提供 `PlatformDialogueContext:set_interlocutor_variable_string(key, value)`（与 `set_speaker_variable_string` 对称，支持 NPC、怪物与 `talker_furniture` 计算机终端）。当对话不存在对方参与方（`has_interlocutor() == false`）时，`interlocutor_variable_string(key)` 安全返回 `nil`，不触发 `debugmsg` 也不误读发言方变量。
- **打开对话与计算机终端参与方**：`ccb.services.npcs.open_dialogue(target, speaker, topic?)` 接受 NPC `GameHandle`、可对话怪物 `GameHandle` 或计算机（`GameHandle` / `CcbDialogueParticipant`）作为目标，且 `topic` 可选（省略时打开目标默认 `chat_topics`）；`ccb.services.variables.*` 亦直接支持计算机参与方表。详见 [领域服务校准、返回值与 Stage E 说明](./services-contracts.md)。
