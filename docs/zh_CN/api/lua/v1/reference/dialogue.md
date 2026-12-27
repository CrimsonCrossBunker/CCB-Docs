---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.dialogue
title: NPC 对话接口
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
translation_source_fingerprint: 29707f332098cb5b39049cbe3f2fdc1161d41b912172c00d1cbbd527e9ef3166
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/dialogue/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.dialogue%29%3A+&body=Document+ID%3A+api.lua.v1.reference.dialogue%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# NPC 对话接口

在 `main.lua` 中动态注册或扩展 NPC 对话主题，并查询静态对话自带的检查条件与动作。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [NPC 对话与地图生成](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=41 volume_functions=85 -->

> 用 `.data.lua` 写静态对话（`ccb.content.define_dialogue_topic`）、内置条件、动作和界面组件的完整列表，见 [对话条件与动作列表](declarative-dialogue.md)。

## 对话系统常用入口

| 入口 | 类型 | 函数数 |
| --- | --- | --- |
| <code>ccb.dialogue</code> | [<code>CcbPlatformDialogueApi</code>](#ccbplatformdialogueapi) | 3 |
| <code>ccb.content.dialogue_predicates</code> | [<code>StaticDialoguePredicates</code>](#staticdialoguepredicates) | 18 |
| <code>ccb.content.dialogue_actions</code> | [<code>StaticDialogueActions</code>](#staticdialogueactions) | 24 |
| <code>PlatformDialogueContext</code> | [<code>PlatformDialogueContext</code>](#platformdialoguecontext) | 38 |

## 类型与函数详情

### CcbPlatformDialogueApi

<!-- ccb-lua-class:CcbPlatformDialogueApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13060</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13060)

在 `main.lua` 中动态注册新对话主题、扩展原版对话回复选项，或查询对话数量上限。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbPlatformDialogueApi.extend_topic -->
#### `ccb.dialogue.extend_topic(descriptor)` {#ccbplatformdialogueapi-extend_topic}

给原版或其他 Mod 的 NPC 对话主题追加新的回复选项，不用覆盖整段对话。

- **参数**
    - `descriptor`（[<code>CcbPlatformDialogueExtensionDescriptor</code>](#ccbplatformdialogueextensiondescriptor)）— 对话扩展描述表（目标主题 ID 与要追加的回复）。
- **返回值**
    - 返回登记编号整数。
- **常见用法**（给已有 NPC 对话追加一个新选项）

  ```lua
  local ccb = require("ccb")
  ccb.dialogue.extend_topic {
      id = "TALK_REFUGEE_CENTER_GUARD",
      responses = { { text = "关于净水设施……", topic = "TALK_MY_GUIDE" } },
  }
  ```

<!-- ccb-lua-function:CcbPlatformDialogueApi.limits -->
#### `ccb.dialogue.limits()` {#ccbplatformdialogueapi-limits}

查询对话系统的数量、嵌套深度与文本长度上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbPlatformDialogueLimits` 表。

<!-- ccb-lua-function:CcbPlatformDialogueApi.register_topic -->
#### `ccb.dialogue.register_topic(descriptor)` {#ccbplatformdialogueapi-register_topic}

在 `main.lua` 中动态注册一个新的 NPC 对话主题（支持用 Lua 函数生成台词与选项）。

- **参数**
    - `descriptor`（[<code>CcbPlatformDialogueTopicDescriptor</code>](#ccbplatformdialoguetopicdescriptor)）— 对话主题描述表（`id`、`dynamic_line`、`responses` 等）。
- **返回值**
    - 返回登记编号整数。
- **常见用法**（注册一段动态生成台词的对话）

  ```lua
  local ccb = require("ccb")
  ccb.dialogue.register_topic {
      id = "TALK_MY_DYNAMIC",
      dynamic_line = function(ctx)
          return "现在是第 " .. tostring(ccb.services.turn()) .. " 回合。"
      end,
      responses = { { text = "知道了", topic = "TALK_DONE" } },
  }
  ```

### PlatformDialogueContext

<!-- ccb-lua-class:PlatformDialogueContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12816</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12816)

对话回调收到的上下文对象，可读写双方变量、判定检定、查任务、给予或交换物品以及结束对话。

**函数与方法 (38):**

<!-- ccb-lua-function:PlatformDialogueContext.assigned_mission_count -->
#### `PlatformDialogueContext:assigned_mission_count()` {#platformdialoguecontext-assigned_mission_count}

调用已分配任务数量。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:PlatformDialogueContext.by_radio -->
#### `PlatformDialogueContext:by_radio()` {#platformdialoguecontext-by_radio}

判断这段对话是不是通过无线电远程进行的。

- **参数**
    - 无需传参
- **返回值**
    - 无线电对话返回 `true`，当面交谈返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.clear_selected_mission -->
#### `PlatformDialogueContext:clear_selected_mission()` {#platformdialoguecontext-clear_selected_mission}

移除或清除选中的任务。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.end_interlocutor_conversation -->
#### `PlatformDialogueContext:end_interlocutor_conversation()` {#platformdialoguecontext-end_interlocutor_conversation}

立即结束当前 NPC 对话。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.evaluate_conditional -->
#### `PlatformDialogueContext:evaluate_conditional(key)` {#platformdialoguecontext-evaluate_conditional}

调用求值条件。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:PlatformDialogueContext.expand_text -->
#### `PlatformDialogueContext:expand_text(text, item_id)` {#platformdialoguecontext-expand_text}

调用展开文本。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
    - `item_id`（<code>string</code>，可选）— 物品 ID。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:PlatformDialogueContext.fail_selected_mission -->
#### `PlatformDialogueContext:fail_selected_mission()` {#platformdialoguecontext-fail_selected_mission}

调用失败选中的任务。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.gendered_text -->
#### `PlatformDialogueContext:gendered_text(text, participants)` {#platformdialoguecontext-gendered_text}

调用性别化文本。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
    - `participants`（<code>(&#x27;speaker&#x27;|&#x27;interlocutor&#x27;)[]</code>）— 参与对话的角色说明。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:PlatformDialogueContext.generation -->
#### `PlatformDialogueContext:generation()` {#platformdialoguecontext-generation}

调用世代。

- **参数**
    - 无需传参
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:PlatformDialogueContext.get -->
#### `PlatformDialogueContext:get(key)` {#platformdialoguecontext-get}

读取本次对话会话里的临时键值。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回保存的值或 `nil`。

<!-- ccb-lua-function:PlatformDialogueContext.get_number -->
#### `PlatformDialogueContext:get_number(key)` {#platformdialoguecontext-get_number}

读取数值。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:PlatformDialogueContext.get_string -->
#### `PlatformDialogueContext:get_string(key)` {#platformdialoguecontext-get_string}

读取字符串。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:PlatformDialogueContext.grant_item_to_speaker -->
#### `PlatformDialogueContext:grant_item_to_speaker(item_type)` {#platformdialoguecontext-grant_item_to_speaker}

调用授予物品到说话方。

- **参数**
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor -->
#### `PlatformDialogueContext:has_interlocutor()` {#platformdialoguecontext-has_interlocutor}

判断是否拥有对话 NPC。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor_effect -->
#### `PlatformDialogueContext:has_interlocutor_effect(effect_type)` {#platformdialoguecontext-has_interlocutor_effect}

判断是否拥有对话 NPC状态效果。

- **参数**
    - `effect_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 状态效果类型的游戏 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:PlatformDialogueContext.has_reason -->
#### `PlatformDialogueContext:has_reason()` {#platformdialoguecontext-has_reason}

判断是否拥有原因。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:PlatformDialogueContext.has_speaker -->
#### `PlatformDialogueContext:has_speaker()` {#platformdialoguecontext-has_speaker}

判断是否拥有说话方。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor -->
#### `PlatformDialogueContext:interlocutor()` {#platformdialoguecontext-interlocutor}

获取当前对话对象（通常是 NPC）的句柄。

- **参数**
    - 无需传参
- **返回值**
    - 返回对话对象句柄。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor_at_safe_space -->
#### `PlatformDialogueContext:interlocutor_at_safe_space()` {#platformdialoguecontext-interlocutor_at_safe_space}

调用对话 NPC位置安全空间。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor_variable_string -->
#### `PlatformDialogueContext:interlocutor_variable_string(key)` {#platformdialoguecontext-interlocutor_variable_string}

调用对话 NPC变量字符串。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:PlatformDialogueContext.offer_item_to_interlocutor -->
#### `PlatformDialogueContext:offer_item_to_interlocutor(use_item)` {#platformdialoguecontext-offer_item_to_interlocutor}

调用提供物品到对话 NPC。

- **参数**
    - `use_item`（<code>boolean</code>）— 是否开启使用物品。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:PlatformDialogueContext.purchase_pet -->
#### `PlatformDialogueContext:purchase_pet(monster_type, options)` {#platformdialoguecontext-purchase_pet}

调用购买宠物。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 怪物类型的游戏 ID。
    - `options`（[<code>PlatformPurchasePetOptions</code>](class-index.md#platformpurchasepetoptions)，可选）— 配置选项表。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:PlatformDialogueContext.reason -->
#### `PlatformDialogueContext:reason()` {#platformdialoguecontext-reason}

调用原因。

- **参数**
    - 无需传参
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:PlatformDialogueContext.remove -->
#### `PlatformDialogueContext:remove(key)` {#platformdialoguecontext-remove}

调用移除。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.roll_trial -->
#### `PlatformDialogueContext:roll_trial(kind, difficulty, skill)` {#platformdialoguecontext-roll_trial}

按口才、恐吓或欺骗等属性执行一次对话检定掷骰。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `difficulty`（<code>integer</code>）— 难度的数值。
    - `skill`（<code>string</code>，可选）— 技能 ID。
- **返回值**
    - 检定通过返回 `true`，失败返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.sample_technique -->
#### `PlatformDialogueContext:sample_technique(critical, dodge_counter, block_counter, blacklist)` {#platformdialoguecontext-sample_technique}

调用抽样招式。

- **参数**
    - `critical`（<code>boolean</code>）— 是否开启`critical`。
    - `dodge_counter`（<code>boolean</code>）— 是否开启闪避 counter。
    - `block_counter`（<code>boolean</code>）— 是否开启格挡 counter。
    - `blacklist`（<code>(string|GameId)[]</code>，可选）— 黑名单列表。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:PlatformDialogueContext.set -->
#### `PlatformDialogueContext:set(key, value)` {#platformdialoguecontext-set}

在本次对话会话里写入一个临时键值。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>boolean|number|string|NullValue|nil</code>）— 要写入的值。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.set_conditional -->
#### `PlatformDialogueContext:set_conditional(key, value)` {#platformdialoguecontext-set_conditional}

设置条件。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>boolean</code>）— 要写入的值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.set_interlocutor_variable_string -->
#### `PlatformDialogueContext:set_interlocutor_variable_string(key, value)` {#platformdialoguecontext-set_interlocutor_variable_string}

设置对话 NPC变量字符串。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.set_speaker_variable_string -->
#### `PlatformDialogueContext:set_speaker_variable_string(key, value)` {#platformdialoguecontext-set_speaker_variable_string}

设置说话方变量字符串。

- **参数**
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>string</code>）— 要写入的值。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.speaker -->
#### `PlatformDialogueContext:speaker()` {#platformdialoguecontext-speaker}

获取当前对话里的“说话发起方”（通常是玩家主角）句柄。

- **参数**
    - 无需传参
- **返回值**
    - 返回说话方句柄。

<!-- ccb-lua-function:PlatformDialogueContext.speaker_variable_string -->
#### `PlatformDialogueContext:speaker_variable_string(key)` {#platformdialoguecontext-speaker_variable_string}

调用说话方变量字符串。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:PlatformDialogueContext.start_trade -->
#### `PlatformDialogueContext:start_trade()` {#platformdialoguecontext-start_trade}

直接打开与当前 NPC 的交易界面。

- **参数**
    - 无需传参
- **返回值**
    - 返回是否成功开启交易的布尔值。

<!-- ccb-lua-function:PlatformDialogueContext.succeed_selected_mission -->
#### `PlatformDialogueContext:succeed_selected_mission()` {#platformdialoguecontext-succeed_selected_mission}

调用成功选中的任务。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.topic -->
#### `PlatformDialogueContext:topic()` {#platformdialoguecontext-topic}

读取当前正停留在哪一个对话主题 ID。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前主题 ID 字符串。

<!-- ccb-lua-function:PlatformDialogueContext.topic_item -->
#### `PlatformDialogueContext:topic_item()` {#platformdialoguecontext-topic_item}

调用对话主题物品。

- **参数**
    - 无需传参
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:PlatformDialogueContext.trial_chance -->
#### `PlatformDialogueContext:trial_chance(kind, difficulty, skill)` {#platformdialoguecontext-trial_chance}

调用trial 概率。

- **参数**
    - `kind`（<code>string</code>）— 类型的名称或 ID。
    - `difficulty`（<code>integer</code>）— 难度的数值。
    - `skill`（<code>string</code>，可选）— 技能 ID。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:PlatformDialogueContext.valid -->
#### `PlatformDialogueContext:valid()` {#platformdialoguecontext-valid}

调用是否有效。

- **参数**
    - 无需传参
- **返回值**
    - 返回布尔值（`true` / `false`）。

### StaticDialogueActions

<!-- ccb-lua-class:StaticDialogueActions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10332)

编写 `.data.lua` 静态对话时可用的内置动作工厂（如加状态效果、接交任务、改好感、发提示）。

**函数与方法 (24):**

<!-- ccb-lua-function:StaticDialogueActions.add_effect -->
#### `StaticDialogueActions.add_effect(role, id, options)` {#staticdialogueactions-add_effect}

添加状态效果。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `options`（[<code>StaticDialogueEffectOptions</code>](#staticdialogueeffectoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.adjust_faction_trust -->
#### `StaticDialogueActions.adjust_faction_trust(amount)` {#staticdialogueactions-adjust_faction_trust}

调整派系信任度。

- **参数**
    - `amount`（<code>number</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.assign_mission -->
#### `StaticDialogueActions.assign_mission(id, deadline)` {#staticdialogueactions-assign_mission}

调用分配任务。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `deadline`（<code>number</code>，可选）— 截止时间的数值。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.clear_actor_value -->
#### `StaticDialogueActions.clear_actor_value(role, key)` {#staticdialogueactions-clear_actor_value}

移除或清除角色值。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.conditional -->
#### `StaticDialogueActions.conditional(when, then_actions, else_actions)` {#staticdialogueactions-conditional}

调用条件。

- **参数**
    - `when`（[<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)）— 指定条件。
    - `then_actions`（<code>StaticDialogueAction|StaticDialogueAction[]</code>）— then 动作列表。
    - `else_actions`（<code>StaticDialogueAction|StaticDialogueAction[]</code>，可选）— else 动作列表。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.finish_mission -->
#### `StaticDialogueActions.finish_mission(id, result)` {#staticdialogueactions-finish_mission}

调用完成任务。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `result`（[<code>StaticDialogueMissionResult</code>](#staticdialoguemissionresult)）— 配方产出结果或返回值。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.give_equipment -->
#### `StaticDialogueActions.give_equipment(allowance)` {#staticdialogueactions-give_equipment}

调用给予装备。

- **参数**
    - `allowance`（<code>integer|StaticDialogueTrialModifier[]</code>）— `allowance`列表。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.handler -->
#### `StaticDialogueActions.handler(id)` {#staticdialogueactions-handler}

调用回调。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.notify_player -->
#### `StaticDialogueActions.notify_player(message, severity)` {#staticdialogueactions-notify_player}

调用通知玩家。

- **参数**
    - `message`（<code>string|LocalizedText|StaticDialogueLocalizedVariable</code>）— 提示文本。
    - `severity`（<code>string</code>，可选）— 严重级别的名称或 ID。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.offer_mission -->
#### `StaticDialogueActions.offer_mission(id)` {#staticdialogueactions-offer_mission}

调用提供任务。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.open_conversation -->
#### `StaticDialogueActions.open_conversation(topic)` {#staticdialogueactions-open_conversation}

调用打开对话。

- **参数**
    - `topic`（<code>StaticDialogueStringValue</code>）— 指定对话主题。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.purchase_pet -->
#### `StaticDialogueActions.purchase_pet(id, options)` {#staticdialogueactions-purchase_pet}

调用购买宠物。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `options`（[<code>StaticDialoguePetOptions</code>](#staticdialoguepetoptions)）— 配置选项表。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.record_time -->
#### `StaticDialogueActions.record_time(target)` {#staticdialogueactions-record_time}

调用记录时间。

- **参数**
    - `target`（[<code>StaticDialogueVariable</code>](#staticdialoguevariable)）— 目标对象或位置。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.record_turn -->
#### `StaticDialogueActions.record_turn(role, key)` {#staticdialogueactions-record_turn}

调用记录回合。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.remove_effects -->
#### `StaticDialogueActions.remove_effects(role, ids, body_part)` {#staticdialogueactions-remove_effects}

移除或清除状态效果。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `ids`（<code>StaticDialogueStringValue[]</code>）— ID 列表。
    - `body_part`（<code>StaticDialogueStringValue</code>，可选）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.remove_items -->
#### `StaticDialogueActions.remove_items(role, id)` {#staticdialogueactions-remove_items}

移除或清除物品。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.replace_mutation -->
#### `StaticDialogueActions.replace_mutation(role, id, variant)` {#staticdialogueactions-replace_mutation}

调用替换突变。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `variant`（<code>StaticDialogueStringValue</code>，可选）— 指定变体。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.set_actor_value -->
#### `StaticDialogueActions.set_actor_value(role, key, value)` {#staticdialogueactions-set_actor_value}

设置角色值。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>string|string[]</code>）— 要写入的值。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.set_ally_rule -->
#### `StaticDialogueActions.set_ally_rule(rule, enabled)` {#staticdialogueactions-set_ally_rule}

设置盟友规则。

- **参数**
    - `rule`（<code>StaticDialogueStringValue</code>）— 指定规则。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.set_first_topic -->
#### `StaticDialogueActions.set_first_topic(topic)` {#staticdialogueactions-set_first_topic}

设置首个对话主题。

- **参数**
    - `topic`（<code>StaticDialogueStringValue</code>）— 指定对话主题。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.set_string -->
#### `StaticDialogueActions.set_string(target, values, expand_tags)` {#staticdialogueactions-set_string}

设置字符串。

- **参数**
    - `target`（[<code>StaticDialogueVariable</code>](#staticdialoguevariable)）— 目标对象或位置。
    - `values`（<code>StaticDialogueStringValue[]</code>）— 数值列表。
    - `expand_tags`（<code>boolean</code>，可选）— 是否开启展开 tags。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.set_translated_string -->
#### `StaticDialogueActions.set_translated_string(target, values, expand_tags)` {#staticdialogueactions-set_translated_string}

设置已翻译字符串。

- **参数**
    - `target`（[<code>StaticDialogueVariable</code>](#staticdialoguevariable)）— 目标对象或位置。
    - `values`（<code>(string|LocalizedText|StaticDialogueLocalizedVariable)[]</code>）— 数值列表。
    - `expand_tags`（<code>boolean</code>，可选）— 是否开启展开 tags。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.transfer_items -->
#### `StaticDialogueActions.transfer_items(id, count, debt)` {#staticdialogueactions-transfer_items}

调用转移物品。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `count`（<code>integer</code>，可选）— 用于决定单复数或循环次数。
    - `debt`（<code>integer</code>，可选）— `debt`的数值。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

<!-- ccb-lua-function:StaticDialogueActions.update_map -->
#### `StaticDialogueActions.update_map(id, terrain)` {#staticdialogueactions-update_map}

调用更新地图。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `terrain`（<code>StaticDialogueStringValue</code>，可选）— 指定地形。
- **返回值**
    - 返回 [<code>StaticDialogueAction</code>](#staticdialogueaction)。

### StaticDialoguePredicates

<!-- ccb-lua-class:StaticDialoguePredicates -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10160</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10160)

编写 `.data.lua` 静态对话时可用的内置条件判断（如检查属性、特性、物品、任务和变量）。

**函数与方法 (18):**

<!-- ccb-lua-function:StaticDialoguePredicates.actor_state -->
#### `StaticDialoguePredicates.actor_state(role, state)` {#staticdialoguepredicates-actor_state}

调用角色状态。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `state`（<code>StaticDialogueActorState</code>）— 指定状态。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.all -->
#### `StaticDialoguePredicates.all(conditions)` {#staticdialoguepredicates-all}

调用全部。

- **参数**
    - `conditions`（<code>StaticDialoguePredicate[]</code>）— 条件列表。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.any -->
#### `StaticDialoguePredicates.any(conditions)` {#staticdialoguepredicates-any}

调用任意。

- **参数**
    - `conditions`（<code>StaticDialoguePredicate[]</code>）— 条件列表。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.any_equal -->
#### `StaticDialoguePredicates.any_equal(values)` {#staticdialoguepredicates-any_equal}

调用任意 equal。

- **参数**
    - `values`（<code>StaticDialogueStringValue[]</code>）— 数值列表。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.assigned_missions -->
#### `StaticDialoguePredicates.assigned_missions(minimum, maximum)` {#staticdialoguepredicates-assigned_missions}

调用已分配任务。

- **参数**
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>，可选）— 最大的数值。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.available_missions -->
#### `StaticDialoguePredicates.available_missions(role, minimum, maximum)` {#staticdialoguepredicates-available_missions}

调用可用任务。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>，可选）— 最大的数值。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.conversation_state -->
#### `StaticDialoguePredicates.conversation_state(state)` {#staticdialoguepredicates-conversation_state}

调用对话状态。

- **参数**
    - `state`（<code>&#x27;daylight&#x27;|&#x27;has_speaker&#x27;|&#x27;radio&#x27;|&#x27;has_reason&#x27;|&#x27;mission_offers_generic_rewards&#x27;</code>）— 指定状态。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.handler -->
#### `StaticDialoguePredicates.handler(id)` {#staticdialoguepredicates-handler}

调用回调。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.has_any_trait -->
#### `StaticDialoguePredicates.has_any_trait(role, ids)` {#staticdialoguepredicates-has_any_trait}

判断是否拥有任意特性。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `ids`（<code>StaticDialogueStringValue[]</code>）— ID 列表。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.has_effect -->
#### `StaticDialoguePredicates.has_effect(role, id, intensity, body_part)` {#staticdialoguepredicates-has_effect}

判断是否拥有状态效果。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `intensity`（<code>number</code>，可选）— 强度的数值。
    - `body_part`（<code>StaticDialogueStringValue</code>，可选）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.has_flag -->
#### `StaticDialoguePredicates.has_flag(role, id)` {#staticdialoguepredicates-has_flag}

判断是否拥有标记。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.has_inventory -->
#### `StaticDialoguePredicates.has_inventory(role, id, count, charges)` {#staticdialoguepredicates-has_inventory}

判断是否拥有背包。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
    - `count`（<code>number</code>，可选）— 用于决定单复数或循环次数。
    - `charges`（<code>number</code>，可选）— 充能次数（数值）。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.has_item -->
#### `StaticDialoguePredicates.has_item(role, id)` {#staticdialoguepredicates-has_item}

判断是否拥有物品。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.has_mission -->
#### `StaticDialoguePredicates.has_mission(id)` {#staticdialoguepredicates-has_mission}

判断是否拥有任务。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.has_trait -->
#### `StaticDialoguePredicates.has_trait(role, id)` {#staticdialoguepredicates-has_trait}

判断是否拥有特性。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.minimum_attribute -->
#### `StaticDialoguePredicates.minimum_attribute(role, attribute, minimum)` {#staticdialoguepredicates-minimum_attribute}

调用最小属性。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `attribute`（<code>&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;intelligence&#x27;|&#x27;perception&#x27;</code>）— 指定属性。
    - `minimum`（<code>number</code>）— 最小的数值。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.negate -->
#### `StaticDialoguePredicates.negate(condition)` {#staticdialoguepredicates-negate}

调用取反。

- **参数**
    - `condition`（[<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)）— 指定条件。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

<!-- ccb-lua-function:StaticDialoguePredicates.wears -->
#### `StaticDialoguePredicates.wears(role, id)` {#staticdialoguepredicates-wears}

调用穿着。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 指定角色职责。
    - `id`（<code>StaticDialogueStringValue</code>）— 唯一 ID。
- **返回值**
    - 返回 [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)。

### CcbNpcDialogueActionsApi

<!-- ccb-lua-class:CcbNpcDialogueActionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18167)

NPC 对话动作相关接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbNpcDialogueActionsApi.finish -->
#### `CcbNpcDialogueActionsApi.finish(handle)` {#ccbnpcdialogueactionsapi-finish}

调用完成。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcDialogueActionsApi.provoke_combat -->
#### `CcbNpcDialogueActionsApi.provoke_combat(handle)` {#ccbnpcdialogueactionsapi-provoke_combat}

调用provoke 战斗。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbDetachedDialogueParticipant

<!-- ccb-lua-class:CcbDetachedDialogueParticipant -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12655</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12655)

用于描述detached 对话参与者的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;computer&#x27;&#124;&#x27;zone&#x27;&#124;&#x27;topic&#x27;&#124;&#x27;talker&#x27;&#124;&#x27;item&#x27;</code> | 对应类型的配置项。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |

### CcbInventoryConsumeDialogueSumValue

<!-- ccb-lua-class:CcbInventoryConsumeDialogueSumValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17554</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17554)

用于描述背包消耗对话合计值的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>coverage</code> | <code>number</code> | 覆盖率的数值。 |
| <code>fulfilled</code> | <code>boolean</code> | 是否开启`fulfilled`。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>removed_items</code> | <code>integer</code> | 已移除物品的数值。 |
| <code>modified_charge_stacks</code> | <code>integer</code> | modified 充能 stacks的数值。 |

### CcbNpcDialogueMissions

<!-- ccb-lua-class:CcbNpcDialogueMissions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17925</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17925)

用于描述NPC 对话任务的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>available_count</code> | <code>integer</code> | 可用数量（数值）。 |
| <code>assigned_count</code> | <code>integer</code> | 已分配数量（数值）。 |
| <code>selected?</code> | [<code>CcbNpcSelectedMissionSnapshot</code>](services-npcs.md#ccbnpcselectedmissionsnapshot) | 对应选中的的配置项。 |
| <code>selected_stale</code> | <code>boolean</code> | 是否开启选中的 stale。 |

### CcbNpcDialogueResult

<!-- ccb-lua-class:CcbNpcDialogueResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18178</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18178)

ccb NPC 对话的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>CcbNpcDialogueStatus</code> | 对应状态的配置项。 |
| <code>started</code> | <code>boolean</code> | 是否开启`started`。 |
| <code>completed</code> | <code>boolean</code> | 是否开启`completed`。 |

### CcbPlatformDialogueDeferredTranslation

<!-- ccb-lua-class:CcbPlatformDialogueDeferredTranslation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13018)

用于描述平台对话 deferred translation的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>context?</code> | <code>string</code> | 上下文的名称或 ID。 |

### CcbPlatformDialogueEndHook

<!-- ccb-lua-class:CcbPlatformDialogueEndHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12677</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12677)

用于描述平台对话结束钩子的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | 对应说话方的配置项。 |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | 对应对话 NPC的配置项。 |
| <code>last_topic</code> | <code>string</code> | 最后对话主题的名称或 ID。 |
| <code>by_radio?</code> | <code>boolean</code> | 是否开启按无线电。 |
| <code>reason?</code> | <code>string</code> | 原因的名称或 ID。 |

### CcbPlatformDialogueExtensionDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueExtensionDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13048)

用于描述平台对话 extension 描述表的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | 是否开启insert 之前 standard exits。 |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | 对应回复的配置项。 |

### CcbPlatformDialogueLimits

<!-- ccb-lua-class:CcbPlatformDialogueLimits -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13053</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13053)

用于描述平台对话上限的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>topics</code> | <code>integer</code> | `topics`的数值。 |
| <code>extensions</code> | <code>integer</code> | `extensions`的数值。 |
| <code>responses_per_topic</code> | <code>integer</code> | 回复 per 对话主题的数值。 |
| <code>id_bytes</code> | <code>integer</code> | `id_bytes`的数值。 |
| <code>text_bytes</code> | <code>integer</code> | 文本 bytes的数值。 |

### CcbPlatformDialogueOptionHook

<!-- ccb-lua-class:CcbPlatformDialogueOptionHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12669)

用于描述平台对话选项钩子的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | 对应说话方的配置项。 |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | 对应对话 NPC的配置项。 |
| <code>current_topic</code> | <code>string</code> | 当前对话主题的名称或 ID。 |
| <code>selected_topic</code> | <code>string</code> | 选中的对话主题的名称或 ID。 |
| <code>by_radio?</code> | <code>boolean</code> | 是否开启按无线电。 |
| <code>reason?</code> | <code>string</code> | 原因的名称或 ID。 |

### CcbPlatformDialogueRenderHook

<!-- ccb-lua-class:CcbPlatformDialogueRenderHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13074</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13074)

用于描述平台对话 render 钩子的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | 对应说话方的配置项。 |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | 对应对话 NPC的配置项。 |
| <code>has_speaker</code> | <code>boolean</code> | 控制是否拥有说话方。 |
| <code>has_interlocutor</code> | <code>boolean</code> | 控制是否拥有对话 NPC。 |
| <code>by_radio</code> | <code>boolean</code> | 是否开启按无线电。 |
| <code>reason</code> | <code>string</code> | 原因的名称或 ID。 |
| <code>topic</code> | <code>string</code> | 对话主题的名称或 ID。 |
| <code>phase</code> | <code>&#x27;line&#x27;&#124;&#x27;responses&#x27;</code> | 对应阶段的配置项。 |

### CcbPlatformDialogueResponse

<!-- ccb-lua-class:CcbPlatformDialogueResponse -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12812)

用于描述平台对话回复的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | 文本。 |
| <code>topic?</code> | <code>string</code> | 对话主题的名称或 ID。 |

### CcbPlatformDialogueResponseDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueResponseDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13021)

用于描述平台对话回复描述表的平台接口或数据结构。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | 文本。 |
| <code>text_translation?</code> | [<code>CcbPlatformDialogueDeferredTranslation</code>](#ccbplatformdialoguedeferredtranslation) | 对应文本 translation的配置项。 |
| <code>topic?</code> | <code>string</code> | 对话主题的名称或 ID。 |
| <code>condition?</code> | <code>boolean&#124;fun(context: PlatformDialogueContext): boolean</code> | 对应条件的配置项。 |
| <code>text_condition?</code> | <code>boolean&#124;fun(context: PlatformDialogueContext): boolean</code> | 对应文本条件的配置项。 |
| <code>false_text?</code> | <code>string</code> | false 文本。 |
| <code>false_text_translation?</code> | [<code>CcbPlatformDialogueDeferredTranslation</code>](#ccbplatformdialoguedeferredtranslation) | 对应false 文本 translation的配置项。 |
| <code>success_consequence?</code> | <code>&#x27;none&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;helpless&#x27;&#124;&#x27;action&#x27;</code> | 对应成功 consequence的配置项。 |
| <code>switch?</code> | <code>boolean</code> | 是否开启`switch`。 |
| <code>default?</code> | <code>boolean</code> | 是否开启默认。 |
| <code>on_action?</code> | <code>fun(context: PlatformDialogueContext, trial_success: boolean): nil</code> | 在动作回调函数。 |
| <code>success_opinion?</code> | <code>table&lt;string, integer&gt;</code> | 成功好感键值表。 |
| <code>on_select?</code> | <code>fun(context: PlatformDialogueContext): string&#124;{ topic?: string }&#124;nil</code> | 在 select回调函数。 |

### CcbPlatformDialogueStartHook

<!-- ccb-lua-class:CcbPlatformDialogueStartHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12662</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12662)

用于描述平台对话开始钩子的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | 对应说话方的配置项。 |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | 对应对话 NPC的配置项。 |
| <code>initial_topic</code> | <code>string</code> | 初始对话主题的名称或 ID。 |
| <code>by_radio?</code> | <code>boolean</code> | 是否开启按无线电。 |
| <code>reason?</code> | <code>string</code> | 原因的名称或 ID。 |

### CcbPlatformDialogueTopicDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueTopicDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13039)

用于描述平台对话对话主题描述表的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>dynamic_line</code> | <code>string&#124;fun(context: PlatformDialogueContext): string</code> | 对应动态连线的配置项。 |
| <code>dynamic_line_translation?</code> | [<code>CcbPlatformDialogueDeferredTranslation</code>](#ccbplatformdialoguedeferredtranslation) | 对应动态连线 translation的配置项。 |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | 对应回复的配置项。 |
| <code>on_enter?</code> | <code>fun(context: PlatformDialogueContext): nil</code> | 在 enter回调函数。 |
| <code>speaker_effects?</code> | <code>(fun(context: PlatformDialogueContext): nil)&#124;(fun(context: PlatformDialogueContext): nil)[]</code> | 说话方状态效果列表。 |

### StaticDialogueAction

<!-- ccb-lua-class:StaticDialogueAction -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10319)

用于描述对话动作的静态配置表。

### StaticDialogueConditionalLine

<!-- ccb-lua-class:StaticDialogueConditionalLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10270</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10270)

用于描述对话条件连线的静态配置表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | 对应条件的配置项。 |
| <code>yes?</code> | <code>StaticDialogueLine</code> | 对应`yes`的配置项。 |
| <code>no?</code> | <code>StaticDialogueLine</code> | 对应`no`的配置项。 |

### StaticDialogueEffectOptions

<!-- ccb-lua-class:StaticDialogueEffectOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10321</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10321)

配置静态对话状态效果时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>turns?</code> | <code>integer</code> | 回合数（数值）。 |
| <code>permanent?</code> | <code>boolean</code> | 是否开启永久。 |
| <code>body_part?</code> | <code>StaticDialogueStringValue</code> | 目标身体部位 ID。 |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |
| <code>intensity?</code> | <code>number</code> | 强度的数值。 |

### StaticDialogueEntryRule

<!-- ccb-lua-class:StaticDialogueEntryRule -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10526)

用于描述对话条目规则的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | 对应条件的配置项。 |
| <code>once?</code> | <code>string</code> | `once`的名称或 ID。 |
| <code>actions?</code> | <code>(StaticDialogueNativeAction&#124;StaticDialogueAction)[]</code> | 动作列表。 |
| <code>opinion?</code> | [<code>StaticDialogueOpinion</code>](#staticdialogueopinion) | 对应好感的配置项。 |
| <code>mission_opinion?</code> | [<code>StaticDialogueOpinion</code>](#staticdialogueopinion) | 对应任务好感的配置项。 |

### StaticDialogueGenderedLine

<!-- ccb-lua-class:StaticDialogueGenderedLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10260</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10260)

用于描述对话性别化连线的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>gendered</code> | <code>string</code> | 性别化的名称或 ID。 |
| <code>participants</code> | <code>StaticDialogueParticipant[]</code> | 参与者列表。 |

### StaticDialogueHandlerLine

<!-- ccb-lua-class:StaticDialogueHandlerLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10278)

用于描述对话回调连线的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | 回调的名称或 ID。 |

### StaticDialogueJoinedLine

<!-- ccb-lua-class:StaticDialogueJoinedLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10267)

用于描述对话 joined 连线的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>joined</code> | <code>StaticDialogueLine[]</code> | `joined`列表。 |

### StaticDialogueLocalizedVariable

<!-- ccb-lua-class:StaticDialogueLocalizedVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10151</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10151) · **继承:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

用于描述对话 localized 变量的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>fallback?</code> | <code>string&#124;LocalizedText</code> | 默认值（支持多语言翻译）。 |

### StaticDialogueMissionResult

<!-- ccb-lua-class:StaticDialogueMissionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10328)

静态对话任务的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>success?</code> | <code>boolean</code> | 是否开启成功。 |
| <code>step?</code> | <code>integer</code> | 步骤的数值。 |

### StaticDialogueOpinion

<!-- ccb-lua-class:StaticDialogueOpinion -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10477)

用于描述对话好感的静态配置表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>trust?</code> | <code>integer</code> | 信任度的数值。 |
| <code>fear?</code> | <code>integer</code> | 恐惧的数值。 |
| <code>value?</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>anger?</code> | <code>integer</code> | 愤怒的数值。 |
| <code>owed?</code> | <code>integer</code> | `owed`的数值。 |
| <code>sold?</code> | <code>integer</code> | `sold`的数值。 |

### StaticDialogueOutcome

<!-- ccb-lua-class:StaticDialogueOutcome -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10485)

用于描述对话 outcome的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>next_topic?</code> | <code>string</code> | 下一个对话主题的名称或 ID。 |
| <code>native_actions?</code> | <code>StaticDialogueNativeAction[]</code> | 原生动作列表。 |
| <code>actions?</code> | <code>(StaticDialogueNativeAction&#124;StaticDialogueAction)[]</code> | 动作列表。 |
| <code>opinion?</code> | [<code>StaticDialogueOpinion</code>](#staticdialogueopinion) | 对应好感的配置项。 |
| <code>mission_opinion?</code> | [<code>StaticDialogueOpinion</code>](#staticdialogueopinion) | 对应任务好感的配置项。 |

### StaticDialoguePetOptions

<!-- ccb-lua-class:StaticDialoguePetOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10447)

配置静态对话宠物时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cost?</code> | <code>integer</code> | 消耗的数值。 |
| <code>count?</code> | <code>integer</code> | 数量。 |
| <code>pacified?</code> | <code>boolean</code> | 是否开启`pacified`。 |
| <code>name?</code> | <code>string&#124;LocalizedText&#124;StaticDialogueLocalizedVariable</code> | 显示名称（或稳定名称）。 |

### StaticDialoguePredicate

<!-- ccb-lua-class:StaticDialoguePredicate -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10142)

用于描述对话条件的静态配置表。

### StaticDialogueRandomLine

<!-- ccb-lua-class:StaticDialogueRandomLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10264)

用于描述对话随机连线的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>choices</code> | <code>StaticDialogueLine[]</code> | 选项列表。 |

### StaticDialogueRepeatReply

<!-- ccb-lua-class:StaticDialogueRepeatReply -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10519</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10519)

用于描述对话 repeat 回复的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>reply</code> | [<code>StaticDialogueReply</code>](#staticdialoguereply) | 对应回复的配置项。 |
| <code>items?</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>categories?</code> | <code>string[]</code> | 分类列表。 |
| <code>interlocutor_inventory?</code> | <code>boolean</code> | 是否开启对话 NPC背包。 |
| <code>include_containers?</code> | <code>boolean</code> | 是否开启包含 containers。 |

### StaticDialogueReply

<!-- ccb-lua-class:StaticDialogueReply -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10503</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10503) · **继承:** [<code>StaticDialogueOutcome</code>](#staticdialogueoutcome)

用于描述对话回复的静态配置表。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | 对应条件的配置项。 |
| <code>show_when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | 对应show 条件的配置项。 |
| <code>text?</code> | <code>string&#124;LocalizedText</code> | 文本（支持多语言翻译）。 |
| <code>text_when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | 对应文本条件的配置项。 |
| <code>false_text?</code> | <code>string&#124;LocalizedText</code> | false 文本（支持多语言翻译）。 |
| <code>trial?</code> | [<code>StaticDialogueTrial</code>](#staticdialoguetrial) | 对应`trial`的配置项。 |
| <code>success?</code> | [<code>StaticDialogueOutcome</code>](#staticdialogueoutcome) | 对应成功的配置项。 |
| <code>failure?</code> | [<code>StaticDialogueOutcome</code>](#staticdialogueoutcome) | 对应失败的配置项。 |
| <code>switch?</code> | <code>boolean</code> | 是否开启`switch`。 |
| <code>default?</code> | <code>boolean</code> | 是否开启默认。 |
| <code>show_always?</code> | <code>boolean</code> | 是否开启`show_always`。 |
| <code>show_reason?</code> | <code>string</code> | show 原因的名称或 ID。 |
| <code>failure_topic?</code> | <code>string</code> | 失败对话主题的名称或 ID。 |
| <code>failure_explanation?</code> | <code>string&#124;LocalizedText</code> | 失败 explanation（支持多语言翻译）。 |

### StaticDialogueSpecialLine

<!-- ccb-lua-class:StaticDialogueSpecialLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10275)

用于描述对话特殊连线的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>special</code> | <code>&#x27;hint&#x27;&#124;&#x27;consume_reason&#x27;&#124;&#x27;list_faction_camp_sites&#x27;</code> | 对应特殊的配置项。 |

### StaticDialogueStringVariable

<!-- ccb-lua-class:StaticDialogueStringVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10148) · **继承:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

用于描述对话字符串变量的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>fallback?</code> | <code>string</code> | 默认值的名称或 ID。 |

### StaticDialogueTopicOptions

<!-- ccb-lua-class:StaticDialogueTopicOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10533</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10533)

配置静态对话对话主题时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string&#124;string[]</code> | 唯一标识 ID。 |
| <code>line?</code> | <code>StaticDialogueLine</code> | 对应连线的配置项。 |
| <code>replies?</code> | <code>StaticDialogueReply[]</code> | 回复列表。 |
| <code>repeat_replies?</code> | <code>StaticDialogueRepeatReply[]</code> | repeat 回复列表。 |
| <code>on_enter?</code> | <code>StaticDialogueEntryRule[]</code> | 在 enter列表。 |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | 是否开启insert 之前 standard exits。 |
| <code>replace_native_replies?</code> | <code>boolean</code> | 是否开启替换原生回复。 |

### StaticDialogueTrial

<!-- ccb-lua-class:StaticDialogueTrial -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10496</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10496)

用于描述对话 trial的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind?</code> | <code>&#x27;none&#x27;&#124;&#x27;lie&#x27;&#124;&#x27;persuade&#x27;&#124;&#x27;intimidate&#x27;&#124;&#x27;skill_check&#x27;&#124;&#x27;condition&#x27;</code> | 对应类型的配置项。 |
| <code>difficulty?</code> | <code>integer</code> | 难度的数值。 |
| <code>skill?</code> | <code>string</code> | 技能的名称或 ID。 |
| <code>when?</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | 对应条件的配置项。 |
| <code>modifiers?</code> | <code>StaticDialogueTrialModifier[]</code> | `modifiers`列表。 |

### StaticDialogueTrialModifier

<!-- ccb-lua-class:StaticDialogueTrialModifier -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10492</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10492)

用于描述对话 trial 修正值的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>score</code> | <code>string</code> | 得分的名称或 ID。 |
| <code>scale</code> | <code>integer</code> | 比例尺的数值。 |

### StaticDialogueVariable

<!-- ccb-lua-class:StaticDialogueVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10144)

用于描述对话变量的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scope</code> | <code>&#x27;speaker&#x27;&#124;&#x27;interlocutor&#x27;&#124;&#x27;global&#x27;&#124;&#x27;conversation&#x27;&#124;&#x27;indirect&#x27;</code> | 对应作用域的配置项。 |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |
