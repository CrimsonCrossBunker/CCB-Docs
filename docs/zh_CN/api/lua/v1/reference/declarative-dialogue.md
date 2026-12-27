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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/declarative-dialogue/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.declarative-dialogue%29%3A+&body=Document+ID%3A+api.lua.v1.reference.declarative-dialogue%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 声明式对话、任务奖励与侧边栏条件

想在 `*.data.lua` 里按 Mod 加载顺序给 NPC 加几句台词、带条件选项或侧边栏显示规则？直接用 `ccb.content.define_dialogue_topic` 和 `ccb.content.widget_conditions` 就行，无需自己拼接字符串表达式。

> **什么时候选 `define_dialogue_topic`，什么时候选 `ccb.dialogue`？**
> - **`*.data.lua` 里的 `define_dialogue_topic`**：适合按数据顺序扩写已有原版对话（例如往某个 NPC 的聊天菜单里加一个按钮）。
> - **`main.lua` 里的 `ccb.dialogue.register_topic` / `extend_topic`**：适合写完全动态的 Lua 回调函数。**同一个话题 ID 不要两边同时注册。**

---

## 1. 三个最短上手例子

### 1.1 给静态对话加一个条件选项

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

ccb.content.define_dialogue_topic {
    id = "TALK_DONE",
    replies = {
        {
            text = "我带着净水片呢。",
            when = pred.has_item("speaker", "water_purifier"),
            next_topic = "TALK_DONE",
        },
    },
}
```

### 1.2 选了按钮后扣物品并提示玩家

```lua
local ccb = require("ccb")
local act = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_TRADER",
    line = "要换点物资吗？",
    replies = {
        {
            text = "给你一瓶水。",
            next_topic = "TALK_DONE",
            actions = { act.remove_items("speaker", "water_clean"), act.notify_player("交易完成！", "good") },
        },
    },
}
```

### 1.3 给侧边栏 Widget 加一条显示条件

```lua
local ccb = require("ccb")
local wc = ccb.content.widget_conditions

ccb.content.define_widget {
    id = "my_low_health_warn",
    when = wc.compare("health", "<", 0),
    clauses = {
        { id = "warn", text = "身体虚弱", when = wc.compare("pain", ">=", 20) },
    },
}
```

---

## 2. 两个最容易混的概念

- **谁是 `"speaker"`，谁是 `"interlocutor"`？**
  - `"speaker"` = **玩家**（C++ 原生里的 `u`）；
  - `"interlocutor"` = **正在对话的 NPC / 怪物 / 终端**（C++ 原生里的 `npc`）。
- **变量引用表（`StaticDialogueVariable`）**：在支持变量的谓词或动作里，直接传下面这张小表：

```lua
local flag = {
    scope = "speaker", -- "speaker"|"interlocutor"|"global"|"conversation"|"indirect"
    key = "met_trader",
    fallback = "0",    -- 可选默认值
}
```

---

## 3. `define_dialogue_topic(options)` 常用字段

| 字段 | 类型 | 作用与默认值 |
| --- | --- | --- |
| `id` | `string \| string[]` | 单个话题 ID 或非空话题 ID 列表（必填） |
| `line` | `StaticDialogueLine?` | NPC 台词（可传字符串、本地化文本、`{ choices = ... }` 随机句、`{ joined = ... }` 拼接、`{ when, yes, no }`、`{ handler = id }`、`{ special = ... }` 或 `gendered_line(text, participants)`） |
| `replies` | `StaticDialogueReply[]?` | 玩家回应按钮列表 |
| `repeat_replies` | `StaticDialogueRepeatReply[]?` | 按物品或分类自动展开的重复按钮（`{ items?, categories?, interlocutor_inventory?, include_containers?, reply }`） |
| `on_enter` | `StaticDialogueEntryRule[]?` | 刚进入话题时执行（`when?`、`once?`、`actions?`/`native_actions?`、`opinion?`、`mission_opinion?`） |
| `insert_before_standard_exits` | `boolean?` | 把新增选项插在标准“退出/再见”按钮前面 |
| `replace_native_replies` | `boolean?` | 替换低优先级的原版内置选项 |

每个 **`StaticDialogueReply`** 常见字段：
- `text`（必填）：按钮文字；`when?` 控制能否选中；`show_when?` 控制是否显示（不能和 `show_always = true` 同时写）；`text_when?` 与 `false_text?` 须成对提供。
- `trial?`：口才/技能检定（`kind` 为 `"none"|"lie"|"persuade"|"intimidate"|"skill_check"|"condition"`，可选 `difficulty`、`skill`、`modifiers`、`when`）。
- `next_topic?`、`actions?` / `native_actions?`、`opinion?` / `mission_opinion?`（若直接在按钮顶层写 `actions`，不要同时写 `success`，且必须填 `next_topic`）。
- `success?` / `failure?`：检定成功或失败后的跳转与动作。

---

## 4. 18 个条件判断（`ccb.content.dialogue_predicates.*`）

### 4.1 逻辑组合与自定义回调

| 构造器 | 用途 |
| --- | --- |
| `handler(id)` | 调只读 `ccb.runtime.handler(id, fn)`，返回 `boolean` |
| `all(conditions)` | 全部为真才算真（AND） |
| `any(conditions)` | 任意一个为真就算真（OR） |
| `negate(condition)` | 取反（NOT） |
| `any_equal(values)` | 列表里只要有任意两项相等就返回 `true` |

### 4.2 特性、物品与状态效果

| 构造器 | 用途与默认值 |
| --- | --- |
| `has_trait(role, id)` / `has_any_trait(role, ids)` | 是否有某特性/变异（或列表里任一） |
| `has_flag(role, id)` | 是否有指定角色标志 |
| `wears(role, id)` | 是否正穿着某物品 |
| `has_item(role, id)` | 是否至少持有 1 件某物品 |
| `has_inventory(role, id, count?, charges?)` | 检查数量或充能数（`count` 和 `charges` 至少填一个） |
| `has_effect(role, id, intensity?, body_part?)` | 是否有状态效果（最小强度 `intensity` 默认 `-1`；`body_part` 省略时按对话上下文部位） |

### 4.3 角色状态、属性与任务

| 构造器 | 用途 |
| --- | --- |
| `has_mission(id)` | 玩家是否已接取任务 `id` |
| `actor_state(role, state)` | 检查 `"male"`、`"female"`、`"available"`、`"following"`、`"friendly"`、`"hostile"`、`"offers_skill_training"`、`"offers_style_training"`、`"offers_spell_training"`、`"mission_complete"`、`"mission_incomplete"`、`"mission_failed"`、`"has_activity"`、`"has_weapon"`、`"outside"`、`"is_avatar"`、`"is_character"`、`"is_npc"`、`"can_see"`、`"deaf"` |
| `conversation_state(state)` | 检查全局对话状态：`"daylight"`、`"has_speaker"`、`"radio"`、`"has_reason"`、`"mission_offers_generic_rewards"` |
| `minimum_attribute(role, attribute, minimum)` | 检查 `"strength"\|"dexterity"\|"intelligence"\|"perception"` 是否达到 `minimum` |
| `assigned_missions(minimum, maximum?)` | 已接取任务数是否在 `[minimum, maximum?]` 范围内 |
| `available_missions(role, minimum, maximum?)` | `role` 可提供任务数是否在 `[minimum, maximum?]` 范围内 |

---

## 5. 24 个对话动作（`ccb.content.dialogue_actions.*`）

### 5.1 流程控制与提示

| 构造器 | 用途与默认值 |
| --- | --- |
| `handler(id)` | 调可写 `ccb.runtime.handler`，传入 `PlatformDialogueContext` |
| `conditional(when, then_actions, else_actions?)` | 条件分支，满足时执行 `then_actions`，否则执行 `else_actions` |
| `open_conversation(topic)` | 跳转到指定对话话题 |
| `notify_player(message, severity?)` | 弹出消息提示（`severity` 默认 `"neutral"`） |
| `update_map(id, terrain?)` | 在可选地形上执行地图更新补丁 `id` |

### 5.2 变量与时间记录

| 构造器 | 用途与默认值 |
| --- | --- |
| `record_time(target)` | 把当前回合时间写入变量表 `target` |
| `record_turn(role, key)` | 把当前回合写入 `role` 的变量 `key` |
| `set_actor_value(role, key, value)` | 给 `role` 写固定字符串，或从字符串数组里随机抽一个 |
| `clear_actor_value(role, key)` | 删除 `role` 上的变量 `key` |
| `set_string(target, values, expand_tags?)` | 写字符串（或随机挑一个），`expand_tags` 默认 `false` |
| `set_translated_string(target, values, expand_tags?)` | 同上，支持 `LocalizedText` 候选表 |

### 5.3 任务、阵营与话题切换

| 构造器 | 用途 |
| --- | --- |
| `assign_mission(id, deadline?)` | 分配任务 `id`（可设期限回合偏移 `deadline`） |
| `offer_mission(id)` | 标记在对话中提供任务 `id` |
| `finish_mission(id, result)` | 传 `{ success = boolean }` 或 `{ step = integer }`（二选一） |
| `set_first_topic(topic)` | 修改对方的开场话题 `first_topic` |
| `adjust_faction_trust(amount)` | 增减 NPC 阵营信任度 |

### 5.4 状态、变异、物品、宠物与队友

| 构造器 | 用途与默认值 |
| --- | --- |
| `add_effect(role, id, options)` | `options` 须二选一传 `permanent = true` 或 `turns = integer`，可选 `body_part`、`force`、`intensity` |
| `remove_effects(role, ids, body_part?)` | 移除指定效果列表 |
| `replace_mutation(role, id, variant?)` | 添加或替换变异 `id` |
| `remove_items(role, id)` | 从 `role` 移除物品 `id` |
| `transfer_items(id, count?, debt?)` | 转移物品（`count` 默认 `1`，`debt` 默认 `0`） |
| `purchase_pet(id, options)` | 购买宠物 `id`（`{ cost?, count?, pacified?, name? }`） |
| `set_ally_rule(rule, enabled)` | 开关队友 AI 规则覆写 |
| `give_equipment(allowance)` | 在给定预算整数或修正表范围内给 NPC 发装备 |

---

## 6. 118 个内置快捷动作名（直接写字符串即可）

这些无参动作名可以直接混放进 `actions` 或 `native_actions` 数组里：

- **任务与交易流程（12）**：`"assign_mission"`、`"mission_success"`、`"mission_failure"`、`"clear_mission"`、`"mission_reward"`、`"start_trade"`、`"reveal_stats"`、`"end_conversation"`、`"open_dialogue"`、`"u_wants_to_talk"`、`"npc_wants_to_talk"`、`"morale_chat_activity"`
- **守卫、跟随与冲突（25）**：`"assign_guard"`、`"stop_guard"`、`"insult_combat"`、`"hostile"`、`"flee"`、`"leave"`、`"follow"`、`"follow_only"`、`"deny_follow"`、`"deny_lead"`、`"deny_equipment"`、`"deny_train"`、`"deny_personal_info"`、`"stop_following"`、`"goto_location"`、`"stranger_neutral"`、`"start_mugging"`、`"player_leaving"`、`"lead_to_safety"`、`"npc_rules_menu"`、`"clear_overrides"`、`"npc_thankful"`、`"copy_npc_rules"`、`"set_npc_pickup"`、`"nothing"`
- **武器、物品与批量捐赠（13）**：`"drop_weapon"`、`"drop_stolen_item"`、`"remove_stolen_status"`、`"player_weapon_away"`、`"player_weapon_drop"`、`"drop_items_in_place"`、`"sort_loot"`、`"npc_gets_item"`、`"npc_gets_item_to_use"`、`"u_bulk_trade_accept"`、`"npc_bulk_trade_accept"`、`"u_bulk_donate"`、`"npc_bulk_donate"`
- **医疗、义体与角色状态（32）**：`"give_equipment"`、`"give_aid"`、`"give_all_aid"`、`"lesser_give_aid"`、`"lesser_give_all_aid"`、`"bionic_install"`、`"bionic_remove"`、`"repair_bionic_limbs"`、`"bionic_install_allies"`、`"bionic_remove_allies"`、`"wake_up"`、`"npc_die"`、`"u_die"`、`"u_prevent_death"`、`"npc_prevent_death"`、`"u_vomit"`、`"npc_vomit"`、`"u_marlossify"`、`"npc_marlossify"`、`"u_cancel_activity"`、`"npc_cancel_activity"`、`"u_ranged_attack"`、`"npc_ranged_attack"`、`"barber_beard"`、`"barber_hair"`、`"buy_haircut"`、`"buy_shave"`、`"pick_style"`、`"take_control"`、`"take_control_menu"`、`"u_make_radio_representative"`、`"npc_make_radio_representative"`
- **训练、坐骑、载具与营地作业（34）**：`"start_training"`、`"start_training_npc"`、`"start_training_seminar"`、`"dismount"`、`"find_mount"`、`"buy_cow"`、`"buy_chicken"`、`"buy_horse"`、`"start_camp"`、`"basecamp_mission"`、`"return_to_camp_duties"`、`"assign_camp"`、`"abandon_camp"`、`"distribute_food_auto"`、`"do_chop_plank"`、`"do_vehicle_deconstruct"`、`"do_vehicle_repair"`、`"select_vehicle_part_service"`、`"quote_vehicle_full_repair"`、`"start_vehicle_full_repair"`、`"do_chop_trees"`、`"do_fishing"`、`"do_construction"`、`"do_mining"`、`"do_mopping"`、`"do_read"`、`"do_eread"`、`"do_read_repeatedly"`、`"do_study"`、`"do_craft"`、`"do_butcher"`、`"do_farming"`、`"do_disassembly"`、`"revert_activity"`
- **环境（2）**：`"lightning"`、`"next_weather"`

*(注：以上分组合计 118 个唯一名称；实际校验列表见 `static_dialogue_rules.cpp:290`)*

---

## 7. 任务物品奖励表（`StaticMissionItemReward`）

用在 `define_mission` 或对话 `actions` 中，给玩家发放固定物品或掉落组奖励：

```lua
local reward = {
    item = "water_clean",        -- 与 group 二选一
    count = 2,                   -- 可选，默认 1
    container = "bottle_plastic", -- 仅 item 模式可用，默认 ""
    preview = true,              -- 可选，默认 true（自动生成奖励预览）
}
```

---

## 8. 侧边栏 Widget 条件（`widget_conditions`）与回调细节

- **`widget_conditions.compare(reading, operator, threshold, argument?)`**：`operator` 取 `"=="|"!="|">"|">="|"<"|"<="`。
  - 无需 `argument`：`"activity_level"`、`"bmi_permil"`、`"body_temp"`、`"body_temp_delta"`、`"bodypart_health"`、`"fine_detail_vision_mod"`、`"health"`、`"instant_thirst"`、`"thirst"`、`"mana_max"`、`"moon_phase"`、`"pain"`、`"power_max"`、`"power_percentage"`、`"sleepiness"`。
  - 必传 `argument`：`"bodypart_effect_intensity"`（不存在返回 `-1`）、`"effect_intensity"`、`"item_radiation"`、`"spell_level"`、`"vitamin"`、`"character_variable"`、`"global_variable"`。
- **`widget_conditions.test(state, argument?)`**：布尔开关检查（等价于 `compare(state, "!=", 0, argument)`）。
  - 无需 `argument`：`"controlling_vehicle"`、`"has_bionics"`、`"oxygen_not_full"`。
  - 必传 `argument`：`"movement_mode"`、`"safe_mode_trigger"`、`"visible_monsters"`、`"terrain_type"`、`"wielded_flag"`、`"worn_flag"`。
- **自定义数值 Widget**：设 `variable = "custom"` + `custom_handler = id`；回调收 `{ avatar, widget }`，返回 `{ value, minimum?, normal_minimum?, normal_maximum?, maximum? }`（无正常区间时传 `INT_MIN` / `INT_MAX`）。
- **回调安全提醒**：`dialogue_predicates.handler` 和任务 `complete_when` 传入只读上下文，禁止改游戏状态；可写 `on_action` 回调提供 `PlatformDialogueContext:set_interlocutor_variable_string(key, value)`（支持 NPC、怪物和计算机终端）。没有对方参与方（`has_interlocutor() == false`）时，读对方变量会安全返回 `nil`，不会报错。打开对话接口详见 [ccb.services 返回值与常见踩坑指南](./services-contracts.md)。
