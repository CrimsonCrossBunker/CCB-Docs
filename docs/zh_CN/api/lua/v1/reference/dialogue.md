---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.dialogue
title: NPC 对话系统 (ccb.dialogue)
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
translation_source_fingerprint: 56b56bcae70e99eccccbec395e6d4f453bd71efe9d689629cb5a82d698e7af96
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

# NPC 对话系统 (ccb.dialogue)

本卷介绍怎么用 `ccb.dialogue` 动态注册或扩展 NPC 对话，以及静态对话配置里内置的检查条件和动作。

[Mod API 字典首页](../index.md) · [快速速查表](../cheatsheet.md) · [游戏事件与钩子字典](../hooks-reference.md) · [入门总览](../overview.md) · [按 A–Z 查全部](class-index.md) · 配套教程: [对话与过程式地图生成](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=41 volume_functions=85 -->
**字典分卷:** [入口与核心类型](entrypoint-and-core.md) · [内容定义与构建器 (ccb.content)](content.md) · [运行时与事件载荷 (ccb.runtime)](runtime-and-events.md) · [领域服务接口 (ccb.services)](services.md) · **NPC 对话系统 (ccb.dialogue)** · [状态、任务与界面表现](state-tasks-presentation.md) · [完整类、函数与 A–Z 索引](class-index.md)

> 用 `.data.lua` 静态配置写对话（`ccb.content.define_dialogue_topic`）、内置条件、动作和界面组件的完整列表，见 [静态对话与界面组件参考](declarative-dialogue.md)。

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
    - `descriptor`（`CcbPlatformDialogueExtensionDescriptor`，**必填**）：对话扩展描述表（目标主题 ID 与要追加的回复）。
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
    - `descriptor`（`CcbPlatformDialogueTopicDescriptor`，**必填**）：对话主题描述表（`id`、`dynamic_line`、`responses` 等）。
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

执行「已分配任务数量」操作。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:PlatformDialogueContext.by_radio -->
#### `PlatformDialogueContext:by_radio()` {#platformdialoguecontext-by_radio}

判断这段对话是不是通过无线电远程进行的。

- **参数**
    - 无需传参
- **返回值**
    - 无线电对话返回 `true`，当面交谈返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.clear_selected_mission -->
#### `PlatformDialogueContext:clear_selected_mission()` {#platformdialoguecontext-clear_selected_mission}

移除或清除「选中的任务」。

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

执行「求值条件」操作。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:PlatformDialogueContext.expand_text -->
#### `PlatformDialogueContext:expand_text(text, item_id)` {#platformdialoguecontext-expand_text}

执行「展开文本」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
    - `item_id`（`string`，可选）：文本或 ID：「物品 ID」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:PlatformDialogueContext.fail_selected_mission -->
#### `PlatformDialogueContext:fail_selected_mission()` {#platformdialoguecontext-fail_selected_mission}

执行「失败选中的任务」操作。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.gendered_text -->
#### `PlatformDialogueContext:gendered_text(text, participants)` {#platformdialoguecontext-gendered_text}

执行「性别化文本」操作。

- **参数**
    - `text`（`string`，**必填**）：文本或 ID：「文本」。
    - `participants`（`('speaker'|'interlocutor')[]`，**必填**）：列表数组：「参与者」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:PlatformDialogueContext.generation -->
#### `PlatformDialogueContext:generation()` {#platformdialoguecontext-generation}

执行「世代」操作。

- **参数**
    - 无需传参
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:PlatformDialogueContext.get -->
#### `PlatformDialogueContext:get(key)` {#platformdialoguecontext-get}

读取本次对话会话里的临时键值。

- **参数**
    - `key`（`string`，**必填**）：键名。
- **返回值**
    - 返回保存的值或 `nil`。

<!-- ccb-lua-function:PlatformDialogueContext.get_number -->
#### `PlatformDialogueContext:get_number(key)` {#platformdialoguecontext-get_number}

读取「数值」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `number|nil`：选项取值。

<!-- ccb-lua-function:PlatformDialogueContext.get_string -->
#### `PlatformDialogueContext:get_string(key)` {#platformdialoguecontext-get_string}

读取「字符串」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `string|nil`：选项取值。

<!-- ccb-lua-function:PlatformDialogueContext.grant_item_to_speaker -->
#### `PlatformDialogueContext:grant_item_to_speaker(item_type)` {#platformdialoguecontext-grant_item_to_speaker}

执行「授予物品到说话方」操作。

- **参数**
    - `item_type`（`GameId`，**必填**）：强类型游戏 ID：「物品类型」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor -->
#### `PlatformDialogueContext:has_interlocutor()` {#platformdialoguecontext-has_interlocutor}

判断是否拥有或存在「对话 NPC」。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor_effect -->
#### `PlatformDialogueContext:has_interlocutor_effect(effect_type)` {#platformdialoguecontext-has_interlocutor_effect}

判断是否拥有或存在「对话 NPC状态效果」。

- **参数**
    - `effect_type`（`GameId`，**必填**）：强类型游戏 ID：「状态效果类型」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:PlatformDialogueContext.has_reason -->
#### `PlatformDialogueContext:has_reason()` {#platformdialoguecontext-has_reason}

判断是否拥有或存在「原因」。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:PlatformDialogueContext.has_speaker -->
#### `PlatformDialogueContext:has_speaker()` {#platformdialoguecontext-has_speaker}

判断是否拥有或存在「说话方」。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor -->
#### `PlatformDialogueContext:interlocutor()` {#platformdialoguecontext-interlocutor}

获取当前对话对象（通常是 NPC）的句柄。

- **参数**
    - 无需传参
- **返回值**
    - 返回对话对象句柄。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor_at_safe_space -->
#### `PlatformDialogueContext:interlocutor_at_safe_space()` {#platformdialoguecontext-interlocutor_at_safe_space}

执行「对话 NPC at 安全空间」操作。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor_variable_string -->
#### `PlatformDialogueContext:interlocutor_variable_string(key)` {#platformdialoguecontext-interlocutor_variable_string}

执行「对话 NPC变量字符串」操作。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `string|nil`：选项取值。

<!-- ccb-lua-function:PlatformDialogueContext.offer_item_to_interlocutor -->
#### `PlatformDialogueContext:offer_item_to_interlocutor(use_item)` {#platformdialoguecontext-offer_item_to_interlocutor}

执行「提供物品到对话 NPC」操作。

- **参数**
    - `use_item`（`boolean`，**必填**）：布尔开关：「使用物品」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:PlatformDialogueContext.purchase_pet -->
#### `PlatformDialogueContext:purchase_pet(monster_type, options)` {#platformdialoguecontext-purchase_pet}

执行「购买宠物」操作。

- **参数**
    - `monster_type`（`GameId`，**必填**）：强类型游戏 ID：「怪物类型」。
    - `options`（`PlatformPurchasePetOptions`，可选）：字段：「选项」。
- **返回值**
    - `boolean`：布尔开关。

<!-- ccb-lua-function:PlatformDialogueContext.reason -->
#### `PlatformDialogueContext:reason()` {#platformdialoguecontext-reason}

执行「原因」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:PlatformDialogueContext.remove -->
#### `PlatformDialogueContext:remove(key)` {#platformdialoguecontext-remove}

执行「移除」操作。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.roll_trial -->
#### `PlatformDialogueContext:roll_trial(kind, difficulty, skill)` {#platformdialoguecontext-roll_trial}

按口才、恐吓或欺骗等属性执行一次对话检定掷骰。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `difficulty`（`integer`，**必填**）：数值配置：「难度」。
    - `skill`（`string`，可选）：文本或 ID：「技能」。
- **返回值**
    - 检定通过返回 `true`，失败返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.sample_technique -->
#### `PlatformDialogueContext:sample_technique(critical, dodge_counter, block_counter, blacklist)` {#platformdialoguecontext-sample_technique}

执行「抽样招式」操作。

- **参数**
    - `critical`（`boolean`，**必填**）：布尔开关：「critical」。
    - `dodge_counter`（`boolean`，**必填**）：布尔开关：「闪避 counter」。
    - `block_counter`（`boolean`，**必填**）：布尔开关：「格挡 counter」。
    - `blacklist`（`(string|GameId)[]`，可选）：列表数组：「黑名单」。
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:PlatformDialogueContext.set -->
#### `PlatformDialogueContext:set(key, value)` {#platformdialoguecontext-set}

在本次对话会话里写入一个临时键值。

- **参数**
    - `key`（`string`，**必填**）：键名。
    - `value`（`boolean|number|string|NullValue|nil`，**必填**）：要写入的值。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.set_conditional -->
#### `PlatformDialogueContext:set_conditional(key, value)` {#platformdialoguecontext-set_conditional}

设置「条件」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`boolean`，**必填**）：布尔开关：「值」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.set_interlocutor_variable_string -->
#### `PlatformDialogueContext:set_interlocutor_variable_string(key, value)` {#platformdialoguecontext-set_interlocutor_variable_string}

设置「对话 NPC变量字符串」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`string`，**必填**）：文本或 ID：「值」。
- **返回值**
    - 无返回值（仅执行操作）

<!-- ccb-lua-function:PlatformDialogueContext.set_speaker_variable_string -->
#### `PlatformDialogueContext:set_speaker_variable_string(key, value)` {#platformdialoguecontext-set_speaker_variable_string}

设置「说话方变量字符串」。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`string`，**必填**）：文本或 ID：「值」。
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

执行「说话方变量字符串」操作。

- **参数**
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `string|nil`：选项取值。

<!-- ccb-lua-function:PlatformDialogueContext.start_trade -->
#### `PlatformDialogueContext:start_trade()` {#platformdialoguecontext-start_trade}

直接打开与当前 NPC 的交易界面。

- **参数**
    - 无需传参
- **返回值**
    - 返回是否成功开启交易的布尔值。

<!-- ccb-lua-function:PlatformDialogueContext.succeed_selected_mission -->
#### `PlatformDialogueContext:succeed_selected_mission()` {#platformdialoguecontext-succeed_selected_mission}

执行「成功选中的任务」操作。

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

执行「对话主题物品」操作。

- **参数**
    - 无需传参
- **返回值**
    - `string`：文本或 ID。

<!-- ccb-lua-function:PlatformDialogueContext.trial_chance -->
#### `PlatformDialogueContext:trial_chance(kind, difficulty, skill)` {#platformdialoguecontext-trial_chance}

执行「trial 概率」操作。

- **参数**
    - `kind`（`string`，**必填**）：文本或 ID：「类型」。
    - `difficulty`（`integer`，**必填**）：数值配置：「难度」。
    - `skill`（`string`，可选）：文本或 ID：「技能」。
- **返回值**
    - `integer`：数值配置。

<!-- ccb-lua-function:PlatformDialogueContext.valid -->
#### `PlatformDialogueContext:valid()` {#platformdialoguecontext-valid}

执行「是否有效」操作。

- **参数**
    - 无需传参
- **返回值**
    - `boolean`：布尔开关。

### StaticDialogueActions

<!-- ccb-lua-class:StaticDialogueActions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10332)

编写 `.data.lua` 静态对话时可用的内置动作工厂（如加状态效果、接交任务、改好感、发提示）。

**函数与方法 (24):**

<!-- ccb-lua-function:StaticDialogueActions.add_effect -->
#### `StaticDialogueActions.add_effect(role, id, options)` {#staticdialogueactions-add_effect}

添加「状态效果」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `options`（`StaticDialogueEffectOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.adjust_faction_trust -->
#### `StaticDialogueActions.adjust_faction_trust(amount)` {#staticdialogueactions-adjust_faction_trust}

调整「派系信任度」。

- **参数**
    - `amount`（`number`，**必填**）：数值配置：「数量」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.assign_mission -->
#### `StaticDialogueActions.assign_mission(id, deadline)` {#staticdialogueactions-assign_mission}

执行「分配任务」操作。

- **参数**
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `deadline`（`number`，可选）：数值配置：「截止时间」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.clear_actor_value -->
#### `StaticDialogueActions.clear_actor_value(role, key)` {#staticdialogueactions-clear_actor_value}

移除或清除「角色值」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.conditional -->
#### `StaticDialogueActions.conditional(when, then_actions, else_actions)` {#staticdialogueactions-conditional}

执行「条件」操作。

- **参数**
    - `when`（`StaticDialoguePredicate`，**必填**）：字段：「条件」。
    - `then_actions`（`StaticDialogueAction|StaticDialogueAction[]`，**必填**）：列表数组：「then 动作」。
    - `else_actions`（`StaticDialogueAction|StaticDialogueAction[]`，可选）：列表数组：「else 动作」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.finish_mission -->
#### `StaticDialogueActions.finish_mission(id, result)` {#staticdialogueactions-finish_mission}

执行「完成任务」操作。

- **参数**
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `result`（`StaticDialogueMissionResult`，**必填**）：字段：「结果」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.give_equipment -->
#### `StaticDialogueActions.give_equipment(allowance)` {#staticdialogueactions-give_equipment}

执行「给予装备」操作。

- **参数**
    - `allowance`（`integer|StaticDialogueTrialModifier[]`，**必填**）：列表数组：「allowance」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.handler -->
#### `StaticDialogueActions.handler(id)` {#staticdialogueactions-handler}

执行「回调」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.notify_player -->
#### `StaticDialogueActions.notify_player(message, severity)` {#staticdialogueactions-notify_player}

执行「通知玩家」操作。

- **参数**
    - `message`（`string|LocalizedText|StaticDialogueLocalizedVariable`，**必填**）：可翻译文本：「消息」。
    - `severity`（`string`，可选）：文本或 ID：「严重级别」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.offer_mission -->
#### `StaticDialogueActions.offer_mission(id)` {#staticdialogueactions-offer_mission}

执行「提供任务」操作。

- **参数**
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.open_conversation -->
#### `StaticDialogueActions.open_conversation(topic)` {#staticdialogueactions-open_conversation}

执行「打开对话」操作。

- **参数**
    - `topic`（`StaticDialogueStringValue`，**必填**）：字段：「对话主题」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.purchase_pet -->
#### `StaticDialogueActions.purchase_pet(id, options)` {#staticdialogueactions-purchase_pet}

执行「购买宠物」操作。

- **参数**
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `options`（`StaticDialoguePetOptions`，**必填**）：字段：「选项」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.record_time -->
#### `StaticDialogueActions.record_time(target)` {#staticdialogueactions-record_time}

执行「记录时间」操作。

- **参数**
    - `target`（`StaticDialogueVariable`，**必填**）：字段：「目标」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.record_turn -->
#### `StaticDialogueActions.record_turn(role, key)` {#staticdialogueactions-record_turn}

执行「记录回合」操作。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.remove_effects -->
#### `StaticDialogueActions.remove_effects(role, ids, body_part)` {#staticdialogueactions-remove_effects}

移除或清除「状态效果」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `ids`（`StaticDialogueStringValue[]`，**必填**）：列表数组：「ID 列表」。
    - `body_part`（`StaticDialogueStringValue`，可选）：字段：「身体部件」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.remove_items -->
#### `StaticDialogueActions.remove_items(role, id)` {#staticdialogueactions-remove_items}

移除或清除「物品」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.replace_mutation -->
#### `StaticDialogueActions.replace_mutation(role, id, variant)` {#staticdialogueactions-replace_mutation}

执行「替换突变」操作。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `variant`（`StaticDialogueStringValue`，可选）：字段：「variant」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.set_actor_value -->
#### `StaticDialogueActions.set_actor_value(role, key, value)` {#staticdialogueactions-set_actor_value}

设置「角色值」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `key`（`string`，**必填**）：文本或 ID：「键」。
    - `value`（`string|string[]`，**必填**）：列表数组：「值」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.set_ally_rule -->
#### `StaticDialogueActions.set_ally_rule(rule, enabled)` {#staticdialogueactions-set_ally_rule}

设置「盟友规则」。

- **参数**
    - `rule`（`StaticDialogueStringValue`，**必填**）：字段：「规则」。
    - `enabled`（`boolean`，**必填**）：布尔开关：「已启用」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.set_first_topic -->
#### `StaticDialogueActions.set_first_topic(topic)` {#staticdialogueactions-set_first_topic}

设置「首个对话主题」。

- **参数**
    - `topic`（`StaticDialogueStringValue`，**必填**）：字段：「对话主题」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.set_string -->
#### `StaticDialogueActions.set_string(target, values, expand_tags)` {#staticdialogueactions-set_string}

设置「字符串」。

- **参数**
    - `target`（`StaticDialogueVariable`，**必填**）：字段：「目标」。
    - `values`（`StaticDialogueStringValue[]`，**必填**）：列表数组：「数值」。
    - `expand_tags`（`boolean`，可选）：布尔开关：「展开 tags」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.set_translated_string -->
#### `StaticDialogueActions.set_translated_string(target, values, expand_tags)` {#staticdialogueactions-set_translated_string}

设置「已翻译字符串」。

- **参数**
    - `target`（`StaticDialogueVariable`，**必填**）：字段：「目标」。
    - `values`（`(string|LocalizedText|StaticDialogueLocalizedVariable)[]`，**必填**）：可翻译文本：「数值」。
    - `expand_tags`（`boolean`，可选）：布尔开关：「展开 tags」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.transfer_items -->
#### `StaticDialogueActions.transfer_items(id, count, debt)` {#staticdialogueactions-transfer_items}

执行「转移物品」操作。

- **参数**
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `count`（`integer`，可选）：数值配置：「数量」。
    - `debt`（`integer`，可选）：数值配置：「debt」。
- **返回值**
    - `StaticDialogueAction`：字段。

<!-- ccb-lua-function:StaticDialogueActions.update_map -->
#### `StaticDialogueActions.update_map(id, terrain)` {#staticdialogueactions-update_map}

执行「更新地图」操作。

- **参数**
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `terrain`（`StaticDialogueStringValue`，可选）：字段：「地形」。
- **返回值**
    - `StaticDialogueAction`：字段。

### StaticDialoguePredicates

<!-- ccb-lua-class:StaticDialoguePredicates -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10160</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10160)

编写 `.data.lua` 静态对话时可用的内置条件判断（如检查属性、特性、物品、任务和变量）。

**函数与方法 (18):**

<!-- ccb-lua-function:StaticDialoguePredicates.actor_state -->
#### `StaticDialoguePredicates.actor_state(role, state)` {#staticdialoguepredicates-actor_state}

执行「角色状态」操作。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `state`（`StaticDialogueActorState`，**必填**）：字段：「状态」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.all -->
#### `StaticDialoguePredicates.all(conditions)` {#staticdialoguepredicates-all}

执行「all」操作。

- **参数**
    - `conditions`（`StaticDialoguePredicate[]`，**必填**）：列表数组：「条件」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.any -->
#### `StaticDialoguePredicates.any(conditions)` {#staticdialoguepredicates-any}

执行「any」操作。

- **参数**
    - `conditions`（`StaticDialoguePredicate[]`，**必填**）：列表数组：「条件」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.any_equal -->
#### `StaticDialoguePredicates.any_equal(values)` {#staticdialoguepredicates-any_equal}

执行「any equal」操作。

- **参数**
    - `values`（`StaticDialogueStringValue[]`，**必填**）：列表数组：「数值」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.assigned_missions -->
#### `StaticDialoguePredicates.assigned_missions(minimum, maximum)` {#staticdialoguepredicates-assigned_missions}

执行「已分配任务」操作。

- **参数**
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，可选）：数值配置：「最大」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.available_missions -->
#### `StaticDialoguePredicates.available_missions(role, minimum, maximum)` {#staticdialoguepredicates-available_missions}

执行「可用任务」操作。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `minimum`（`integer`，**必填**）：数值配置：「最小」。
    - `maximum`（`integer`，可选）：数值配置：「最大」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.conversation_state -->
#### `StaticDialoguePredicates.conversation_state(state)` {#staticdialoguepredicates-conversation_state}

执行「对话状态」操作。

- **参数**
    - `state`（`'daylight'|'has_speaker'|'radio'|'has_reason'|'mission_offers_generic_rewards'`，**必填**）：选项取值：「状态」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.handler -->
#### `StaticDialoguePredicates.handler(id)` {#staticdialoguepredicates-handler}

执行「回调」操作。

- **参数**
    - `id`（`string`，**必填**）：文本或 ID：「ID」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.has_any_trait -->
#### `StaticDialoguePredicates.has_any_trait(role, ids)` {#staticdialoguepredicates-has_any_trait}

判断是否拥有或存在「any 特性」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `ids`（`StaticDialogueStringValue[]`，**必填**）：列表数组：「ID 列表」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.has_effect -->
#### `StaticDialoguePredicates.has_effect(role, id, intensity, body_part)` {#staticdialoguepredicates-has_effect}

判断是否拥有或存在「状态效果」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `intensity`（`number`，可选）：数值配置：「强度」。
    - `body_part`（`StaticDialogueStringValue`，可选）：字段：「身体部件」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.has_flag -->
#### `StaticDialoguePredicates.has_flag(role, id)` {#staticdialoguepredicates-has_flag}

判断是否拥有或存在「标记」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.has_inventory -->
#### `StaticDialoguePredicates.has_inventory(role, id, count, charges)` {#staticdialoguepredicates-has_inventory}

判断是否拥有或存在「背包」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
    - `count`（`number`，可选）：数值配置：「数量」。
    - `charges`（`number`，可选）：数值配置：「充能次数」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.has_item -->
#### `StaticDialoguePredicates.has_item(role, id)` {#staticdialoguepredicates-has_item}

判断是否拥有或存在「物品」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.has_mission -->
#### `StaticDialoguePredicates.has_mission(id)` {#staticdialoguepredicates-has_mission}

判断是否拥有或存在「任务」。

- **参数**
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.has_trait -->
#### `StaticDialoguePredicates.has_trait(role, id)` {#staticdialoguepredicates-has_trait}

判断是否拥有或存在「特性」。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.minimum_attribute -->
#### `StaticDialoguePredicates.minimum_attribute(role, attribute, minimum)` {#staticdialoguepredicates-minimum_attribute}

执行「最小属性」操作。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `attribute`（`'strength'|'dexterity'|'intelligence'|'perception'`，**必填**）：选项取值：「属性」。
    - `minimum`（`number`，**必填**）：数值配置：「最小」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.negate -->
#### `StaticDialoguePredicates.negate(condition)` {#staticdialoguepredicates-negate}

执行「取反」操作。

- **参数**
    - `condition`（`StaticDialoguePredicate`，**必填**）：字段：「条件」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

<!-- ccb-lua-function:StaticDialoguePredicates.wears -->
#### `StaticDialoguePredicates.wears(role, id)` {#staticdialoguepredicates-wears}

执行「穿着」操作。

- **参数**
    - `role`（`StaticDialogueParticipant`，**必填**）：字段：「role」。
    - `id`（`StaticDialogueStringValue`，**必填**）：字段：「ID」。
- **返回值**
    - `StaticDialoguePredicate`：字段。

### CcbDetachedDialogueParticipant

<!-- ccb-lua-class:CcbDetachedDialogueParticipant -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12655</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12655)

用于描述「detached 对话参与者」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;computer&#x27;&#124;&#x27;zone&#x27;&#124;&#x27;topic&#x27;&#124;&#x27;talker&#x27;&#124;&#x27;item&#x27;</code> | 选项取值：设置或读取「类型」。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>position</code> | <code>TripointCoord</code> | 三维地图坐标：设置或读取「坐标」。 |

### CcbInventoryConsumeDialogueSumValue

<!-- ccb-lua-class:CcbInventoryConsumeDialogueSumValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17554</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17554)

用于描述「背包消耗对话合计值」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>coverage</code> | <code>number</code> | 数值配置：设置或读取「覆盖率」。 |
| <code>fulfilled</code> | <code>boolean</code> | 布尔开关：设置或读取「fulfilled」。 |
| <code>changed</code> | <code>boolean</code> | 布尔开关：设置或读取「变更」。 |
| <code>removed_items</code> | <code>integer</code> | 数值配置：设置或读取「removed 物品」。 |
| <code>modified_charge_stacks</code> | <code>integer</code> | 数值配置：设置或读取「modified 充能 stacks」。 |

### CcbNpcDialogueActionsApi

<!-- ccb-lua-class:CcbNpcDialogueActionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18167)

与「NPC 对话动作」相关的服务接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbNpcDialogueActionsApi.finish -->
#### `CcbNpcDialogueActionsApi.finish(handle)` {#ccbnpcdialogueactionsapi-finish}

执行「完成」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcDialogueActionsApi.provoke_combat -->
#### `CcbNpcDialogueActionsApi.provoke_combat(handle)` {#ccbnpcdialogueactionsapi-provoke_combat}

执行「provoke 战斗」操作。

- **参数**
    - `handle`（`GameHandle`，**必填**）：临时引用编号（`GameHandle`）：「临时句柄」。
- **返回值**
    - `CcbResult`：操作返回结果，先检查 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcDialogueMissions

<!-- ccb-lua-class:CcbNpcDialogueMissions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17925</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17925)

用于描述「NPC 对话任务」的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>available_count</code> | <code>integer</code> | 数值配置：设置或读取「可用数量」。 |
| <code>assigned_count</code> | <code>integer</code> | 数值配置：设置或读取「已分配数量」。 |
| <code>selected?</code> | <code>CcbNpcSelectedMissionSnapshot</code> | 字段（可选）：设置或读取「选中的」。 |
| <code>selected_stale</code> | <code>boolean</code> | 布尔开关：设置或读取「选中的 stale」。 |

### CcbNpcDialogueResult

<!-- ccb-lua-class:CcbNpcDialogueResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18178</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18178)

用于描述「NPC 对话结果」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>CcbNpcDialogueStatus</code> | 字段：设置或读取「状态」。 |
| <code>started</code> | <code>boolean</code> | 布尔开关：设置或读取「started」。 |
| <code>completed</code> | <code>boolean</code> | 布尔开关：设置或读取「completed」。 |

### CcbPlatformDialogueDeferredTranslation

<!-- ccb-lua-class:CcbPlatformDialogueDeferredTranslation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13018)

用于描述「平台对话 deferred translation」的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>context?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「上下文」。 |

### CcbPlatformDialogueEndHook

<!-- ccb-lua-class:CcbPlatformDialogueEndHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12677</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12677)

用于描述「平台对话结束钩子」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | 字段：设置或读取「说话方」。 |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | 字段：设置或读取「对话 NPC」。 |
| <code>last_topic</code> | <code>string</code> | 文本或 ID：设置或读取「最后对话主题」。 |
| <code>by_radio?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「按无线电」。 |
| <code>reason?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「原因」。 |

### CcbPlatformDialogueExtensionDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueExtensionDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13048)

用于描述「平台对话 extension 描述表」的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「insert 之前 standard exits」。 |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | 字段：设置或读取「回复」。 |

### CcbPlatformDialogueLimits

<!-- ccb-lua-class:CcbPlatformDialogueLimits -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13053</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13053)

用于描述「平台对话上限」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>topics</code> | <code>integer</code> | 数值配置：设置或读取「topics」。 |
| <code>extensions</code> | <code>integer</code> | 数值配置：设置或读取「extensions」。 |
| <code>responses_per_topic</code> | <code>integer</code> | 数值配置：设置或读取「回复 per 对话主题」。 |
| <code>id_bytes</code> | <code>integer</code> | 数值配置：设置或读取「ID bytes」。 |
| <code>text_bytes</code> | <code>integer</code> | 数值配置：设置或读取「文本 bytes」。 |

### CcbPlatformDialogueOptionHook

<!-- ccb-lua-class:CcbPlatformDialogueOptionHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12669)

用于描述「平台对话选项钩子」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | 字段：设置或读取「说话方」。 |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | 字段：设置或读取「对话 NPC」。 |
| <code>current_topic</code> | <code>string</code> | 文本或 ID：设置或读取「当前对话主题」。 |
| <code>selected_topic</code> | <code>string</code> | 文本或 ID：设置或读取「选中的对话主题」。 |
| <code>by_radio?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「按无线电」。 |
| <code>reason?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「原因」。 |

### CcbPlatformDialogueRenderHook

<!-- ccb-lua-class:CcbPlatformDialogueRenderHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13074</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13074)

用于描述「平台对话 render 钩子」的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | 字段：设置或读取「说话方」。 |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | 字段：设置或读取「对话 NPC」。 |
| <code>has_speaker</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有说话方」。 |
| <code>has_interlocutor</code> | <code>boolean</code> | 布尔开关：设置或读取「是否拥有对话 NPC」。 |
| <code>by_radio</code> | <code>boolean</code> | 布尔开关：设置或读取「按无线电」。 |
| <code>reason</code> | <code>string</code> | 文本或 ID：设置或读取「原因」。 |
| <code>topic</code> | <code>string</code> | 文本或 ID：设置或读取「对话主题」。 |
| <code>phase</code> | <code>&#x27;line&#x27;&#124;&#x27;responses&#x27;</code> | 选项取值：设置或读取「阶段」。 |

### CcbPlatformDialogueResponse

<!-- ccb-lua-class:CcbPlatformDialogueResponse -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12812)

用于描述「平台对话回复」的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | 文本或 ID：设置或读取「文本」。 |
| <code>topic?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「对话主题」。 |

### CcbPlatformDialogueResponseDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueResponseDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13021</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13021)

用于描述「平台对话回复描述表」的平台接口或数据结构。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | 文本或 ID：设置或读取「文本」。 |
| <code>text_translation?</code> | <code>CcbPlatformDialogueDeferredTranslation</code> | 字段（可选）：设置或读取「文本 translation」。 |
| <code>topic?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「对话主题」。 |
| <code>condition?</code> | <code>boolean&#124;fun(context: PlatformDialogueContext): boolean</code> | 选项取值（可选）：设置或读取「条件」。 |
| <code>text_condition?</code> | <code>boolean&#124;fun(context: PlatformDialogueContext): boolean</code> | 选项取值（可选）：设置或读取「文本条件」。 |
| <code>false_text?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「false 文本」。 |
| <code>false_text_translation?</code> | <code>CcbPlatformDialogueDeferredTranslation</code> | 字段（可选）：设置或读取「false 文本 translation」。 |
| <code>success_consequence?</code> | <code>&#x27;none&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;helpless&#x27;&#124;&#x27;action&#x27;</code> | 选项取值（可选）：设置或读取「成功 consequence」。 |
| <code>switch?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「switch」。 |
| <code>default?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「默认」。 |
| <code>on_action?</code> | <code>fun(context: PlatformDialogueContext, trial_success: boolean): nil</code> | 回调函数（可选）：设置或读取「在动作」。 |
| <code>success_opinion?</code> | <code>table&lt;string, integer&gt;</code> | 映射配置表（可选）：设置或读取「成功好感」。 |
| <code>on_select?</code> | <code>fun(context: PlatformDialogueContext): string&#124;{ topic?: string }&#124;nil</code> | 回调函数（可选）：设置或读取「在 select」。 |

### CcbPlatformDialogueStartHook

<!-- ccb-lua-class:CcbPlatformDialogueStartHook -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12662</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12662)

用于描述「平台对话开始钩子」的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>speaker</code> | <code>CcbDialogueParticipant</code> | 字段：设置或读取「说话方」。 |
| <code>interlocutor</code> | <code>CcbDialogueParticipant</code> | 字段：设置或读取「对话 NPC」。 |
| <code>initial_topic</code> | <code>string</code> | 文本或 ID：设置或读取「初始对话主题」。 |
| <code>by_radio?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「按无线电」。 |
| <code>reason?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「原因」。 |

### CcbPlatformDialogueTopicDescriptor

<!-- ccb-lua-class:CcbPlatformDialogueTopicDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13039)

用于描述「平台对话对话主题描述表」的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>dynamic_line</code> | <code>string&#124;fun(context: PlatformDialogueContext): string</code> | 选项取值：设置或读取「动态连线」。 |
| <code>dynamic_line_translation?</code> | <code>CcbPlatformDialogueDeferredTranslation</code> | 字段（可选）：设置或读取「动态连线 translation」。 |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | 字段：设置或读取「回复」。 |
| <code>on_enter?</code> | <code>fun(context: PlatformDialogueContext): nil</code> | 回调函数（可选）：设置或读取「在 enter」。 |
| <code>speaker_effects?</code> | <code>(fun(context: PlatformDialogueContext): nil)&#124;(fun(context: PlatformDialogueContext): nil)[]</code> | 列表数组（可选）：设置或读取「说话方状态效果」。 |

### StaticDialogueAction

<!-- ccb-lua-class:StaticDialogueAction -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10319)

用于描述「对话动作」的静态配置表。

### StaticDialogueConditionalLine

<!-- ccb-lua-class:StaticDialogueConditionalLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10270</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10270)

用于描述「对话条件连线」的静态配置表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when</code> | <code>StaticDialoguePredicate</code> | 字段：设置或读取「条件」。 |
| <code>yes?</code> | <code>StaticDialogueLine</code> | 字段（可选）：设置或读取「yes」。 |
| <code>no?</code> | <code>StaticDialogueLine</code> | 字段（可选）：设置或读取「no」。 |

### StaticDialogueEffectOptions

<!-- ccb-lua-class:StaticDialogueEffectOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10321</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10321)

用于描述「对话状态效果选项」的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>turns?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「回合数」。 |
| <code>permanent?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「permanent」。 |
| <code>body_part?</code> | <code>StaticDialogueStringValue</code> | 字段（可选）：设置或读取「身体部件」。 |
| <code>force?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「强制」。 |
| <code>intensity?</code> | <code>number</code> | 数值配置（可选）：设置或读取「强度」。 |

### StaticDialogueEntryRule

<!-- ccb-lua-class:StaticDialogueEntryRule -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10526)

用于描述「对话条目规则」的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | <code>StaticDialoguePredicate</code> | 字段（可选）：设置或读取「条件」。 |
| <code>once?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「once」。 |
| <code>actions?</code> | <code>(StaticDialogueNativeAction&#124;StaticDialogueAction)[]</code> | 列表数组（可选）：设置或读取「动作」。 |
| <code>opinion?</code> | <code>StaticDialogueOpinion</code> | 字段（可选）：设置或读取「好感」。 |
| <code>mission_opinion?</code> | <code>StaticDialogueOpinion</code> | 字段（可选）：设置或读取「任务好感」。 |

### StaticDialogueGenderedLine

<!-- ccb-lua-class:StaticDialogueGenderedLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10260</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10260)

用于描述「对话性别化连线」的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>gendered</code> | <code>string</code> | 文本或 ID：设置或读取「性别化」。 |
| <code>participants</code> | <code>StaticDialogueParticipant[]</code> | 列表数组：设置或读取「参与者」。 |

### StaticDialogueHandlerLine

<!-- ccb-lua-class:StaticDialogueHandlerLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10278)

用于描述「对话回调连线」的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | 文本或 ID：设置或读取「回调」。 |

### StaticDialogueJoinedLine

<!-- ccb-lua-class:StaticDialogueJoinedLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10267)

用于描述「对话 joined 连线」的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>joined</code> | <code>StaticDialogueLine[]</code> | 列表数组：设置或读取「joined」。 |

### StaticDialogueLocalizedVariable

<!-- ccb-lua-class:StaticDialogueLocalizedVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10151</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10151) · **继承:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

用于描述「对话 localized 变量」的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>fallback?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「默认值」。 |

### StaticDialogueMissionResult

<!-- ccb-lua-class:StaticDialogueMissionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10328)

用于描述「对话任务结果」的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>success?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「成功」。 |
| <code>step?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「步骤」。 |

### StaticDialogueOpinion

<!-- ccb-lua-class:StaticDialogueOpinion -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10477</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10477)

用于描述「对话好感」的静态配置表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>trust?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「信任度」。 |
| <code>fear?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「恐惧」。 |
| <code>value?</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>anger?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「愤怒」。 |
| <code>owed?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「owed」。 |
| <code>sold?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「sold」。 |

### StaticDialogueOutcome

<!-- ccb-lua-class:StaticDialogueOutcome -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10485)

用于描述「对话 outcome」的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>next_topic?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「下一个对话主题」。 |
| <code>native_actions?</code> | <code>StaticDialogueNativeAction[]</code> | 列表数组（可选）：设置或读取「原生动作」。 |
| <code>actions?</code> | <code>(StaticDialogueNativeAction&#124;StaticDialogueAction)[]</code> | 列表数组（可选）：设置或读取「动作」。 |
| <code>opinion?</code> | <code>StaticDialogueOpinion</code> | 字段（可选）：设置或读取「好感」。 |
| <code>mission_opinion?</code> | <code>StaticDialogueOpinion</code> | 字段（可选）：设置或读取「任务好感」。 |

### StaticDialoguePetOptions

<!-- ccb-lua-class:StaticDialoguePetOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10447)

用于描述「对话宠物选项」的静态配置表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cost?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「消耗」。 |
| <code>count?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「数量」。 |
| <code>pacified?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「pacified」。 |
| <code>name?</code> | <code>string&#124;LocalizedText&#124;StaticDialogueLocalizedVariable</code> | 显示名称（或稳定名称）。 |

### StaticDialoguePredicate

<!-- ccb-lua-class:StaticDialoguePredicate -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10142)

用于描述「对话条件」的静态配置表。

### StaticDialogueRandomLine

<!-- ccb-lua-class:StaticDialogueRandomLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10264)

用于描述「对话随机连线」的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>choices</code> | <code>StaticDialogueLine[]</code> | 列表数组：设置或读取「选项」。 |

### StaticDialogueRepeatReply

<!-- ccb-lua-class:StaticDialogueRepeatReply -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10519</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10519)

用于描述「对话 repeat 回复」的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>reply</code> | <code>StaticDialogueReply</code> | 字段：设置或读取「回复」。 |
| <code>items?</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>categories?</code> | <code>string[]</code> | 列表数组（可选）：设置或读取「分类」。 |
| <code>interlocutor_inventory?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「对话 NPC背包」。 |
| <code>include_containers?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「include containers」。 |

### StaticDialogueReply

<!-- ccb-lua-class:StaticDialogueReply -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10503</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10503) · **继承:** [<code>StaticDialogueOutcome</code>](#staticdialogueoutcome)

用于描述「对话回复」的静态配置表。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when?</code> | <code>StaticDialoguePredicate</code> | 字段（可选）：设置或读取「条件」。 |
| <code>show_when?</code> | <code>StaticDialoguePredicate</code> | 字段（可选）：设置或读取「show 条件」。 |
| <code>text?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「文本」。 |
| <code>text_when?</code> | <code>StaticDialoguePredicate</code> | 字段（可选）：设置或读取「文本条件」。 |
| <code>false_text?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「false 文本」。 |
| <code>trial?</code> | <code>StaticDialogueTrial</code> | 字段（可选）：设置或读取「trial」。 |
| <code>success?</code> | <code>StaticDialogueOutcome</code> | 字段（可选）：设置或读取「成功」。 |
| <code>failure?</code> | <code>StaticDialogueOutcome</code> | 字段（可选）：设置或读取「failure」。 |
| <code>switch?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「switch」。 |
| <code>default?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「默认」。 |
| <code>show_always?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「show always」。 |
| <code>show_reason?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「show 原因」。 |
| <code>failure_topic?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「failure 对话主题」。 |
| <code>failure_explanation?</code> | <code>string&#124;LocalizedText</code> | 可翻译文本（可选）：设置或读取「failure explanation」。 |

### StaticDialogueSpecialLine

<!-- ccb-lua-class:StaticDialogueSpecialLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10275)

用于描述「对话特殊连线」的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>special</code> | <code>&#x27;hint&#x27;&#124;&#x27;consume_reason&#x27;&#124;&#x27;list_faction_camp_sites&#x27;</code> | 选项取值：设置或读取「特殊」。 |

### StaticDialogueStringVariable

<!-- ccb-lua-class:StaticDialogueStringVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10148) · **继承:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

用于描述「对话字符串变量」的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>fallback?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「默认值」。 |

### StaticDialogueTopicOptions

<!-- ccb-lua-class:StaticDialogueTopicOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10533</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10533)

用于描述「对话对话主题选项」的静态配置表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string&#124;string[]</code> | 唯一标识 ID。 |
| <code>line?</code> | <code>StaticDialogueLine</code> | 字段（可选）：设置或读取「连线」。 |
| <code>replies?</code> | <code>StaticDialogueReply[]</code> | 列表数组（可选）：设置或读取「回复」。 |
| <code>repeat_replies?</code> | <code>StaticDialogueRepeatReply[]</code> | 列表数组（可选）：设置或读取「repeat 回复」。 |
| <code>on_enter?</code> | <code>StaticDialogueEntryRule[]</code> | 列表数组（可选）：设置或读取「在 enter」。 |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「insert 之前 standard exits」。 |
| <code>replace_native_replies?</code> | <code>boolean</code> | 布尔开关（可选）：设置或读取「替换原生回复」。 |

### StaticDialogueTrial

<!-- ccb-lua-class:StaticDialogueTrial -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10496</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10496)

用于描述「对话 trial」的静态配置表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind?</code> | <code>&#x27;none&#x27;&#124;&#x27;lie&#x27;&#124;&#x27;persuade&#x27;&#124;&#x27;intimidate&#x27;&#124;&#x27;skill_check&#x27;&#124;&#x27;condition&#x27;</code> | 选项取值（可选）：设置或读取「类型」。 |
| <code>difficulty?</code> | <code>integer</code> | 数值配置（可选）：设置或读取「难度」。 |
| <code>skill?</code> | <code>string</code> | 文本或 ID（可选）：设置或读取「技能」。 |
| <code>when?</code> | <code>StaticDialoguePredicate</code> | 字段（可选）：设置或读取「条件」。 |
| <code>modifiers?</code> | <code>StaticDialogueTrialModifier[]</code> | 列表数组（可选）：设置或读取「modifiers」。 |

### StaticDialogueTrialModifier

<!-- ccb-lua-class:StaticDialogueTrialModifier -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10492</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10492)

用于描述「对话 trial 修正值」的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>score</code> | <code>string</code> | 文本或 ID：设置或读取「得分」。 |
| <code>scale</code> | <code>integer</code> | 数值配置：设置或读取「比例尺」。 |

### StaticDialogueVariable

<!-- ccb-lua-class:StaticDialogueVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10144)

用于描述「对话变量」的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scope</code> | <code>&#x27;speaker&#x27;&#124;&#x27;interlocutor&#x27;&#124;&#x27;global&#x27;&#124;&#x27;conversation&#x27;&#124;&#x27;indirect&#x27;</code> | 选项取值：设置或读取「作用域」。 |
| <code>key</code> | <code>string</code> | 文本或 ID：设置或读取「键」。 |
