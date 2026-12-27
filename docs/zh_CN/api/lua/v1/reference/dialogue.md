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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [对话树、动态台词与任务链](../../../../mods/dialogue-and-mapgen.md) · [NPC、队友、派系与营地](../../../../mods/npcs-factions-and-camps.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=41 volume_functions=85 -->

> 用 `.data.lua` 写静态对话（`ccb.content.define_dialogue_topic`）、内置条件、动作和界面组件的完整列表，见 [对话条件与动作列表](declarative-dialogue.md)。

## 对话系统常用入口

| 入口 | 类型 | 函数数 |
| --- | --- | --- |
| <code>ccb.dialogue</code> | [<code>CcbPlatformDialogueApi</code>](#ccbplatformdialogueapi) | 3 |
| <code>ccb.content.dialogue_predicates</code> | [<code>StaticDialoguePredicates</code>](#staticdialoguepredicates) | 18 |
| <code>ccb.content.dialogue_actions</code> | [<code>StaticDialogueActions</code>](#staticdialogueactions) | 24 |
| <code>PlatformDialogueContext</code> | [<code>PlatformDialogueContext</code>](#platformdialoguecontext) | 38 |

## 模块与函数详解

### 动态对话入口 · `ccb.dialogue` {#ccbplatformdialogueapi}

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
  -- 无冲突地向难民中心警卫对话追加一条新回复，不覆盖原版或其他 Mod 的选项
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
  -- 注册动态对话节点：每次打开时实时拼接当前游戏回合数作为 NPC 台词
  ccb.dialogue.register_topic {
      id = "TALK_MY_DYNAMIC",
      dynamic_line = function(ctx)
          return "现在是第 " .. tostring(ccb.services.turn()) .. " 回合。"
      end,
      responses = { { text = "知道了", topic = "TALK_DONE" } },
  }
  ```

### 对话回调上下文 · `PlatformDialogueContext` {#platformdialoguecontext}

<!-- ccb-lua-class:PlatformDialogueContext -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12816</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12816)

对话回调收到的上下文对象，可读写双方变量、判定检定、查任务、给予或交换物品以及结束对话。

**函数与方法 (38):**

<!-- ccb-lua-function:PlatformDialogueContext.assigned_mission_count -->
#### `PlatformDialogueContext:assigned_mission_count()` {#platformdialoguecontext-assigned_mission_count}

返回当前实时对话会话中已分配给对话发起方（`speaker` / `alpha`）的活动任务列表长度。仅在当前对话回调有效期内可读取。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前对话关联并归属于发起方的已分配任务数量（非负整数）。

<!-- ccb-lua-function:PlatformDialogueContext.by_radio -->
#### `PlatformDialogueContext:by_radio()` {#platformdialoguecontext-by_radio}

判断这段对话是不是通过无线电远程进行的。

- **参数**
    - 无需传参
- **返回值**
    - 无线电对话返回 `true`，当面交谈返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.clear_selected_mission -->
#### `PlatformDialogueContext:clear_selected_mission()` {#platformdialoguecontext-clear_selected_mission}

按照原生对话 `clear_mission` 规则，清除当前交谈对象（NPC `interlocutor`）在会话中选中的任务，并按原生顺序更新后续默认选中任务。仅允许在可写的 `on_action` 响应回调中使用；若交谈对象不是 NPC 或当前未选中已分配任务，则保持原生空操作（no-op）。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.end_interlocutor_conversation -->
#### `PlatformDialogueContext:end_interlocutor_conversation()` {#platformdialoguecontext-end_interlocutor_conversation}

立即结束当前 NPC 对话。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.evaluate_conditional -->
#### `PlatformDialogueContext:evaluate_conditional(key)` {#platformdialoguecontext-evaluate_conditional}

对当前对话帧上以 `key` 注册的对话条件闭包求值并返回布尔结果。可在只读或可写对话回调中用于读取此前通过 `set_conditional`（或原生条件槽）写入的会话级布尔标记。

- **参数**
    - `key`（<code>string</code>）— 当前对话帧中的条件槽键名字符串。
- **返回值**
    - 返回该条件槽在当前对话下的求值结果（布尔值）；若该键名尚未注册条件槽，则返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.expand_text -->
#### `PlatformDialogueContext:expand_text(text, item_id)` {#platformdialoguecontext-expand_text}

基于当前实时对话参与者与上下文变量，对给定文本执行一次原生对话标签（如 `<u_name>`、`<npc_name>`）与词条片段（snippet）展开。此过程会推进游戏共享随机数流，但不会改写任何对话变量。

- **参数**
    - `text`（<code>string</code>）— 待展开的原始文本字符串（支持空串或任意长度原生标签文本）。
    - `item_id`（<code>string</code>，可选）— 可选的关联物品类型 ID 字符串，用于解析文本中依赖当前物品的标签；省略或传空字符串时使用原生空物品 ID。
- **返回值**
    - 返回完成一次标签与词条片段替换后的结果字符串。

<!-- ccb-lua-function:PlatformDialogueContext.fail_selected_mission -->
#### `PlatformDialogueContext:fail_selected_mission()` {#platformdialoguecontext-fail_selected_mission}

对当前 NPC 交谈对象所选中的任务应用原生对话任务失败结算（`mission_failure`），完整保留原生失败收尾流程与 NPC 好感/观感惩罚。仅允许在可写的 `on_action` 响应回调中运行；交谈对象非 NPC 或未选中任务时为空操作。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.gendered_text -->
#### `PlatformDialogueContext:gendered_text(text, participants)` {#platformdialoguecontext-gendered_text}

结合当前实时对话参与者的语法性别（grammatical gender），通过原生性别化翻译目录翻译指定台词文本。仅执行性别化本地化查找，不会自动展开词条片段或 `<u_name>` 等对话标签。

- **参数**
    - `text`（<code>string</code>）— 待按参与者语法性别翻译的源文本字符串。
    - `participants`（<code>(&#x27;speaker&#x27;|&#x27;interlocutor&#x27;)[]</code>）— 影响本句语法性别变体的参与者角色数组，元素只能为 `"speaker"`（映射为 `u`）或 `"interlocutor"`（映射为 `npc`）。
- **返回值**
    - 返回匹配参与者语法性别后的已翻译文本字符串。

<!-- ccb-lua-function:PlatformDialogueContext.generation -->
#### `PlatformDialogueContext:generation()` {#platformdialoguecontext-generation}

读取当前对话会话的代数编号（generation），用于追踪会话生命周期；已过期的上下文对象无法跨会话复用且读取时会抛出异常。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前实时对话会话的单调递增代数整数。

<!-- ccb-lua-function:PlatformDialogueContext.get -->
#### `PlatformDialogueContext:get(key)` {#platformdialoguecontext-get}

读取本次对话会话里的临时键值。

- **参数**
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回保存的值或 `nil`。

<!-- ccb-lua-function:PlatformDialogueContext.get_number -->
#### `PlatformDialogueContext:get_number(key)` {#platformdialoguecontext-get_number}

从当前实时对话帧的上下文变量槽中按数值类型读取 `key` 对应的变量。仅在当前回调上下文有效期间可访问。

- **参数**
    - `key`（<code>string</code>）— 对话帧上下文变量的原始键名字符串。
- **返回值**
    - 若该键存在则返回其浮点/整数数值（若底层存储类型非数值会触发原生类型转换诊断）；若变量不存在则返回 `nil`。

<!-- ccb-lua-function:PlatformDialogueContext.get_string -->
#### `PlatformDialogueContext:get_string(key)` {#platformdialoguecontext-get_string}

从当前实时对话帧的上下文变量槽中直接读取原生字符串值。不会把数组序列化为文本，也不会把已存在的 `Null` 值混同为未定义变量。

- **参数**
    - `key`（<code>string</code>）— 对话帧上下文变量的原始键名字符串（不自动拼接任何前缀）。
- **返回值**
    - 若变量未设置则返回 `nil`；若变量存在则返回其原生字符串槽内容（当存放的是 `Null` 或类型不匹配时返回空字符串 `""` 并保留原生诊断）。

<!-- ccb-lua-function:PlatformDialogueContext.grant_item_to_speaker -->
#### `PlatformDialogueContext:grant_item_to_speaker(item_type)` {#platformdialoguecontext-grant_item_to_speaker}

生成 1 件具有原生默认状态（按充能计数的物品为 1 充能，枪械/工具带默认弹药，并保留 `PRESERVE_SPAWN_LOC` 标记）的指定类型物品并发放给对话发起方（`speaker` / `alpha`），背包放不下时自动掉落在脚下；若存在具名交谈对象还会弹出原生赠予提示。仅允许在可写的 `on_action` 响应回调中使用，且仅接受单个物品类型 ID（不支持物品组）。

- **参数**
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要发放的已注册物品类型强类型 ID（`GameId<item>`，即 `kind == "item"` 的 `GameId`）。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor -->
#### `PlatformDialogueContext:has_interlocutor()` {#platformdialoguecontext-has_interlocutor}

判断当前对话会话是否存在交谈对象（`interlocutor` / `beta` 参与者，例如 NPC、怪物、电脑终端家具或物品）。

- **参数**
    - 无需传参
- **返回值**
    - 当前对话存在有效交谈对象时返回 `true`，无交谈对象（如独白或纯无对象会话）时返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.has_interlocutor_effect -->
#### `PlatformDialogueContext:has_interlocutor_effect(effect_type)` {#platformdialoguecontext-has_interlocutor_effect}

检查当前交谈对象（`interlocutor`）身上是否挂有指定状态效果。遵循原生对话 `npc_has_effect` 的隐式部位规则：当当前对话的 `reason` 字符串恰好是一个合法身体部位 ID 时，会自动限定检查该部位，否则检查全身。

- **参数**
    - `effect_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的状态效果类型强类型 ID（`GameId<effect>`，即 `kind == "effect"` 的 `GameId`）。
- **返回值**
    - 若存在交谈对象且其对应部位（或全身）处于该状态效果下则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.has_reason -->
#### `PlatformDialogueContext:has_reason()` {#platformdialoguecontext-has_reason}

判断当前对话帧中是否存有非空的对话原因/结果说明文本（`dialogue.reason`，常由前一步递交物品、任务交互或拒绝原因写入）。

- **参数**
    - 无需传参
- **返回值**
    - 当当前对话帧的 `reason` 字符串非空时返回 `true`，为空时返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.has_speaker -->
#### `PlatformDialogueContext:has_speaker()` {#platformdialoguecontext-has_speaker}

判断当前对话会话是否存在对话发起方（`speaker` / `alpha` 参与者，通常为主控玩家角色）。

- **参数**
    - 无需传参
- **返回值**
    - 当前对话存在发起方参与者时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor -->
#### `PlatformDialogueContext:interlocutor()` {#platformdialoguecontext-interlocutor}

获取当前对话对象（通常是 NPC）的句柄。

- **参数**
    - 无需传参
- **返回值**
    - 返回对话对象句柄。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor_at_safe_space -->
#### `PlatformDialogueContext:interlocutor_at_safe_space()` {#platformdialoguecontext-interlocutor_at_safe_space}

使用原生大地图与个体安全判定（`overmapbuffer::is_safe` 且 `talker::is_safe`）检查当前交谈对象（`interlocutor` / `beta`）所处位置是否安全无敌对威胁。

- **参数**
    - 无需传参
- **返回值**
    - 当存在交谈对象且其所在大地图格与自身周围均判定为安全时返回 `true`，无交谈对象或存在威胁时返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.interlocutor_variable_string -->
#### `PlatformDialogueContext:interlocutor_variable_string(key)` {#platformdialoguecontext-interlocutor_variable_string}

直接读取当前交谈对象（`interlocutor` / `beta`，不论其底层是 NPC、怪物还是电脑家具）身上保存的原生实体字符串变量，不依赖其转换成何种脚本句柄类型。

- **参数**
    - `key`（<code>string</code>）— 交谈对象身上的原生变量键名字符串（不自动添加前缀）。
- **返回值**
    - 若无交谈对象或该键不存在则返回 `nil`；若存在则返回其原生字符串值（存放 `Null` 时返回空字符串 `""`）。

<!-- ccb-lua-function:PlatformDialogueContext.offer_item_to_interlocutor -->
#### `PlatformDialogueContext:offer_item_to_interlocutor(use_item)` {#platformdialoguecontext-offer_item_to_interlocutor}

在可写的 `on_action` 响应回调中打开选物流程，由发起方向当前交谈对象递交一件随身物品。本地单人交互会立即完成并返回交谈对象的原生反馈文本；远程联机玩家对 NPC 递交物品时会排入异步选择队列并先返回空字符串 `""`，最终反馈文本会在进入下一话题前写入对话 `reason`。非 NPC 交谈对象按各自原生覆写处理（基础对话者默认返回 `"Nope."`）。

- **参数**
    - `use_item`（<code>boolean</code>）— 递交意图开关：传 `true` 请求交谈对象当场使用、吃下或装备该物品；传 `false` 仅请求对方收下并携带该物品。
- **返回值**
    - 返回原生递交结果或回绝原因字符串（远程异步排队未决期间返回空字符串 `""`）。

<!-- ccb-lua-function:PlatformDialogueContext.purchase_pet -->
#### `PlatformDialogueContext:purchase_pet(monster_type, options)` {#platformdialoguecontext-purchase_pet}

在可写的 `on_action` 响应回调中，通过当前对话的发起方（买方）向交谈对象（卖方）购买并生成指定怪物类型的宠物。完整保留原生扣费/欠款结算、周围空位放置、驯服/安抚状态、命名与提示反馈；即使周围空位不足仅部分成功放置，只要买方未拒绝交易仍按原生规则视为成功。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要购买并生成的已注册怪物类型强类型 ID（`GameId<monster>`，即 `kind == "monster"` 的 `GameId`）。
    - `options`（[<code>PlatformPurchasePetOptions</code>](class-index.md#platformpurchasepetoptions)，可选）— 可选的购买配置表（`PlatformPurchasePetOptions`）：`cost` 为向零截断的整数价格（默认 `0`）；`count` 为向零截断的生成数量（默认 `1`）；`pacified` 为 `true` 时给生成的宠物附加原生 `pacified` 温顺效果（默认 `false`）；`name` 为已翻译好的宠物自定义名称字符串（省略或传空串时使用原生未命名宠物提示）。
- **返回值**
    - 交易被接受并执行放置时返回 `true`；若买方拒绝或无法支付购买费用则返回 `false`。

<!-- ccb-lua-function:PlatformDialogueContext.reason -->
#### `PlatformDialogueContext:reason()` {#platformdialoguecontext-reason}

读取当前对话帧中记录的原因或动作反馈文本（`dialogue.reason`）。若当前无原因记录则返回空字符串 `""`。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前对话帧的 `reason` 字符串（未设置时为 `""`）。

<!-- ccb-lua-function:PlatformDialogueContext.remove -->
#### `PlatformDialogueContext:remove(key)` {#platformdialoguecontext-remove}

在可写对话回调中删除当前对话帧上下文中指定键名的临时对话变量。注意它只移除当前会话帧的上下文变量，不会删除发起方或交谈对象身上的持久化实体变量。

- **参数**
    - `key`（<code>string</code>）— 要从当前对话帧上下文中移除的变量键名字符串。
- **返回值**
    - 无返回值。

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

针对当前生物交谈对象（`Creature` 类型的 `interlocutor`），为发起方（`speaker`）按原生武术与武器规则随机抽取一项可用格斗技 ID。可在只读回调中安全运行：它会推进共享游戏随机数流（RNG），但不会真正发起攻击。若发起方或生物交谈对象缺失将抛出异常。

- **参数**
    - `critical`（<code>boolean</code>）— 是否按暴击（Critical）触发条件筛选可用格斗技。
    - `dodge_counter`（<code>boolean</code>）— 是否按闪避反击（Dodge Counter）触发条件筛选格斗技。
    - `block_counter`（<code>boolean</code>）— 是否按格挡反击（Block Counter）触发条件筛选格斗技。
    - `blacklist`（<code>(string|GameId)[]</code>，可选）— 可选的排除格斗技列表，元素可为原始格斗技 ID 字符串或 `martial_art_technique` 类型的 `GameId`，保持传入顺序与重复项；省略时不排除任何格斗技。
- **返回值**
    - 返回抽中的原生格斗技 ID 字符串；若无满足条件的格斗技，则返回原生未命中回退文本（如 `"tec_none"` 或空串）。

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

在可写对话回调中向当前对话帧写入或覆盖一个具名布尔条件槽，供后续 `evaluate_conditional(key)` 或原生对话条件直接按固定布尔值读取。

- **参数**
    - `key`（<code>string</code>）— 当前对话帧中的条件槽键名字符串。
    - `value`（<code>boolean</code>）— 该条件槽在后续求值时固定返回的布尔值。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.set_interlocutor_variable_string -->
#### `PlatformDialogueContext:set_interlocutor_variable_string(key, value)` {#platformdialoguecontext-set_interlocutor_variable_string}

在可写的 `on_action` 响应回调中，向当前交谈对象（包括 NPC、怪物以及可对话电脑家具）直接写入原生字符串变量。若当前对话不存在交谈对象则静默跳过。

- **参数**
    - `key`（<code>string</code>）— 保存在交谈对象身上的原生变量键名字符串（原样保存，不自动附加任何前缀）。
    - `value`（<code>string</code>）— 要持久化写入交谈对象的字符串值。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.set_speaker_variable_string -->
#### `PlatformDialogueContext:set_speaker_variable_string(key, value)` {#platformdialoguecontext-set_speaker_variable_string}

在可写的 `on_action` 响应回调中，向当前对话发起方（`speaker` / `alpha`）写入原生字符串变量，并向世界事件总线广播原生 `u_var_changed` 变量变更事件。若当前无发起方则静默跳过。

- **参数**
    - `key`（<code>string</code>）— 保存在发起方身上的原生变量键名字符串（原样保存，不自动附加任何前缀）。
    - `value`（<code>string</code>）— 要持久化写入发起方的字符串值。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.speaker -->
#### `PlatformDialogueContext:speaker()` {#platformdialoguecontext-speaker}

获取当前对话里的“说话发起方”（通常是玩家主角）句柄。

- **参数**
    - 无需传参
- **返回值**
    - 返回说话方句柄。

<!-- ccb-lua-function:PlatformDialogueContext.speaker_variable_string -->
#### `PlatformDialogueContext:speaker_variable_string(key)` {#platformdialoguecontext-speaker_variable_string}

直接读取当前对话发起方（`speaker` / `alpha`）身上保存的原生实体字符串变量，不依赖其转换成何种脚本句柄类型。

- **参数**
    - `key`（<code>string</code>）— 发起方身上的原生变量键名字符串（不自动添加前缀）。
- **返回值**
    - 若无发起方或该键不存在则返回 `nil`；若存在则返回其原生字符串值（存放 `Null` 时返回空字符串 `""`）。

<!-- ccb-lua-function:PlatformDialogueContext.start_trade -->
#### `PlatformDialogueContext:start_trade()` {#platformdialoguecontext-start_trade}

直接打开与当前 NPC 的交易界面。

- **参数**
    - 无需传参
- **返回值**
    - 返回是否成功开启交易的布尔值。

<!-- ccb-lua-function:PlatformDialogueContext.succeed_selected_mission -->
#### `PlatformDialogueContext:succeed_selected_mission()` {#platformdialoguecontext-succeed_selected_mission}

对当前 NPC 交谈对象所选中的任务应用原生对话任务完成结算（`mission_success`），自动执行任务收尾、NPC 好感加成与阵营声望更新。仅允许在可写的 `on_action` 响应回调中运行；交谈对象非 NPC 或未选中任务时为空操作。

- **参数**
    - 无需传参
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:PlatformDialogueContext.topic -->
#### `PlatformDialogueContext:topic()` {#platformdialoguecontext-topic}

读取当前正停留在哪一个对话主题 ID。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前主题 ID 字符串。

<!-- ccb-lua-function:PlatformDialogueContext.topic_item -->
#### `PlatformDialogueContext:topic_item()` {#platformdialoguecontext-topic_item}

读取当前实时对话帧中记录的关联物品类型原始字符串（`dialogue.cur_item`），不做物品注册有效性校验。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前对话帧关联的物品类型 ID 原始文本（未关联物品时通常为 `"null"` 或空字符串）。

<!-- ccb-lua-function:PlatformDialogueContext.trial_chance -->
#### `PlatformDialogueContext:trial_chance(kind, difficulty, skill)` {#platformdialoguecontext-trial_chance}

计算当前对话下某项社交话术或技能检定（Trial）的预计成功百分比（`0..100`），仅做只读测算，不消耗随机数也不提升演讲技能经验。若发起方带有调试心灵控制特质（`DEBUG_MIND_CONTROL`）则固定返回 `100`。

- **参数**
    - `kind`（<code>string</code>）— 检定类别字符串，必须为 `"none"`（恒为 100%）、`"lie"`（欺骗）、`"persuade"`（说服）、`"intimidate"`（威吓）或 `"skill_check"`（技能等级检定）之一。
    - `difficulty`（<code>integer</code>）— 检定难度或基础成功率整数：当 `kind` 为 `"lie"` / `"persuade"` / `"intimidate"` 时，表示叠加双方社交修正前的**基础成功百分比**（`0..100`，数值越大越容易成功）；当 `kind` 为 `"skill_check"` 时，表示发起方必须达到的**最低技能等级**（达标返回 `100`，否则返回 `0`）。
    - `skill`（<code>string</code>，可选）— 当且仅当 `kind == "skill_check"` 时必填的已注册技能 ID 字符串（如 `"mechanics"`、`"firstaid"`）；其他检定类别下必须省略或传空字符串，否则将抛出参数异常。
- **返回值**
    - 返回钳制在 `0` 到 `100` 之间的整数成功概率百分比。

<!-- ccb-lua-function:PlatformDialogueContext.valid -->
#### `PlatformDialogueContext:valid()` {#platformdialoguecontext-valid}

检查当前回调作用域的对话上下文对象是否仍然有效可用。一旦所属回调返回或底层对话会话结束，本方法将返回 `false`。

- **参数**
    - 无需传参
- **返回值**
    - 上下文仍绑定在当前活跃对话回调会话上时返回 `true`，已过期或销毁时返回 `false`。

### 静态对话内置动作 · `dialogue_actions` {#staticdialogueactions}

<!-- ccb-lua-class:StaticDialogueActions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10332</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10332)

编写 `.data.lua` 静态对话时可用的内置动作工厂（如加状态效果、接交任务、改好感、发提示）。

**函数与方法 (24):**

<!-- ccb-lua-function:StaticDialogueActions.add_effect -->
#### `StaticDialogueActions.add_effect(role, id, options)` {#staticdialogueactions-add_effect}

构造一个向指定对话参与者施加状态效果（Effect）的声明式对话动作。配置表 `options` 中必须在有限回合数 `turns` 与永久标记 `permanent = true` 之间二选一，不可同时启用或同时缺省。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 受影响参与者的角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `id`（<code>StaticDialogueStringValue</code>）— 要施加的状态效果类型 ID，可传字面量字符串或 `StaticDialogueStringVariable` 动态变量引用。
    - `options`（[<code>StaticDialogueEffectOptions</code>](#staticdialogueeffectoptions)）— 状态效果参数表（`StaticDialogueEffectOptions`）：临时效果须提供持续回合数 `turns`（整数），永久效果须设 `permanent = true`；可选 `body_part` 指定目标身体部位（默认 `"bp_null"` 即全身）；可选 `force` 为 `true` 时无视常规免疫规则（默认 `false`）；可选 `intensity` 指定初始强度（默认 `0` 即采用该效果的原生初始强度）。
- **返回值**
    - 返回可在有序对话结算列表（`StaticDialogueOutcome.actions`）中使用的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.adjust_faction_trust -->
#### `StaticDialogueActions.adjust_faction_trust(amount)` {#staticdialogueactions-adjust_faction_trust}

构造一个调整当前交谈对象所属阵营对玩家信任度（`faction.trusts_u`）的声明式对话动作。

- **参数**
    - `amount`（<code>number</code>）— 信任度增减数值；正数提升该阵营对玩家的信任，负数降低信任。
- **返回值**
    - 返回调整交谈对象阵营信任度的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.assign_mission -->
#### `StaticDialogueActions.assign_mission(id, deadline)` {#staticdialogueactions-assign_mission}

构造一个创建指定类型的新任务并直接分配给对话发起方（若发起方为有效角色）的声明式对话动作。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 要分配的任务类型 ID（`mission_type_id`），可传字面量字符串或 `StaticDialogueStringVariable` 动态变量引用。
    - `deadline`（<code>number</code>，可选）— 可选的绝对截止回合数（从世界第 0 回合 `turn_zero` 起算的回合数）；省略或传 `0` 时保留该任务类型定义自带的截止时间。
- **返回值**
    - 返回创建并分配新任务的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.clear_actor_value -->
#### `StaticDialogueActions.clear_actor_value(role, key)` {#staticdialogueactions-clear_actor_value}

构造一个移除指定对话参与者身上某个持久化实体变量的声明式对话动作。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 目标参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `key`（<code>string</code>）— 要从该参与者身上删除的原生变量键名字符串。
- **返回值**
    - 返回清除参与者指定变量的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.conditional -->
#### `StaticDialogueActions.conditional(when, then_actions, else_actions)` {#staticdialogueactions-conditional}

构造一个在对话结算时按 `StaticDialoguePredicate` 条件动态分支的声明式复合动作：条件成立时依次运行 `then_actions`，不成立时依次运行可选的 `else_actions`。

- **参数**
    - `when`（[<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)）— 决定走哪一条分支的声明式对话条件对象（`StaticDialoguePredicate`）。
    - `then_actions`（<code>StaticDialogueAction|StaticDialogueAction[]</code>）— 当 `when` 求值为真时执行的单个 `StaticDialogueAction` 或有序动作数组。
    - `else_actions`（<code>StaticDialogueAction|StaticDialogueAction[]</code>，可选）— 可选的假分支动作；当 `when` 求值为假时执行的单个 `StaticDialogueAction` 或有序动作数组，省略时假分支不执行任何动作。
- **返回值**
    - 返回封装了条件分支逻辑的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.finish_mission -->
#### `StaticDialogueActions.finish_mission(id, result)` {#staticdialogueactions-finish_mission}

构造一个按任务类型推进任务步骤或直接完结（成功/失败）当前对话关联任务的声明式对话动作。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 目标任务类型 ID（`mission_type_id`），可传字面量字符串或 `StaticDialogueStringVariable` 动态变量引用。
    - `result`（[<code>StaticDialogueMissionResult</code>](#staticdialoguemissionresult)）— 任务结算方式表（`StaticDialogueMissionResult`），必须在 `success`（布尔值：`true` 为完成任务，`false` 为任务失败）与 `step`（整数：将任务推进到指定步骤）之间严格二选一，同时提供或同时省略均会抛出异常。
- **返回值**
    - 返回完结或推进指定任务的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.give_equipment -->
#### `StaticDialogueActions.give_equipment(allowance)` {#staticdialogueactions-give_equipment}

构造一个打开免费领取装备交易窗口的声明式对话动作，允许发起方从 NPC 交谈对象处无偿拿取不超过指定信用额度（allowance）的物品。

- **参数**
    - `allowance`（<code>integer|StaticDialogueTrialModifier[]</code>）— 允许免费领取的信用额度：可传入固定整数金额，或传入 `StaticDialogueTrialModifier[]` 修正项数组（每项 `{ score: string, scale: integer }` 按双方对话属性动态累加额度，`score == "TOTAL"` 时按 `scale` 倍乘总额度）。
- **返回值**
    - 返回按额度开放 NPC 装备馈赠的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.handler -->
#### `StaticDialogueActions.handler(id)` {#staticdialogueactions-handler}

构造一个委托给当前 Mod 已注册运行时处理器的声明式对话动作。触发时，目标处理器会收到一个处于可写 `on_action` 状态的实时 `PlatformDialogueContext`。

- **参数**
    - `id`（<code>string</code>）— 当前 Mod 通过 `ccb.runtime` 注册的非空处理器 ID 字符串。
- **返回值**
    - 返回触发指定运行时可写对话处理器的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.notify_player -->
#### `StaticDialogueActions.notify_player(message, severity)` {#staticdialogueactions-notify_player}

构造一个向玩家控制的对话发起方发送本地化提示消息的声明式对话动作：在展开对话变量标签后写入消息日志，若发起方是主控玩家角色还会弹出提示框。

- **参数**
    - `message`（<code>string|LocalizedText|StaticDialogueLocalizedVariable</code>）— 要展示的提示内容，支持字面量字符串、`LocalizedText` 本地化文本对象或 `StaticDialogueLocalizedVariable` 本地化对话变量引用。
    - `severity`（<code>string</code>，可选）— 可选的原生消息级别名称（对应 `game_message_type`，如 `"neutral"`、`"good"`、`"bad"`、`"warning"`、`"info"`）；省略时默认为 `"neutral"`。
- **返回值**
    - 返回向玩家弹窗并记录日志消息的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.offer_mission -->
#### `StaticDialogueActions.offer_mission(id)` {#staticdialogueactions-offer_mission}

构造一个将指定类型的新任务添加到当前 NPC 交谈对象可提供任务池中的声明式对话动作，供玩家随后在任务对话中查看或接取。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 要加入交谈对象待提供列表的任务类型 ID（`mission_type_id`），可传字面量字符串或 `StaticDialogueStringVariable` 动态变量引用。
- **返回值**
    - 返回向交谈对象添加可提供任务的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.open_conversation -->
#### `StaticDialogueActions.open_conversation(topic)` {#staticdialogueactions-open_conversation}

构造一个为主控玩家发起方立即开启新对话会话的声明式对话动作。若传入非空话题 ID 则打开该独立虚拟话题会话；若解析为空字符串，则重新与当前交谈对象克隆体开启交谈。

- **参数**
    - `topic`（<code>StaticDialogueStringValue</code>）— 要打开的目标对话话题 ID（可传字面量字符串或 `StaticDialogueStringVariable`）；解析为空字符串 `""` 时沿用当前交谈对象。
- **返回值**
    - 返回为主控玩家开启新对话的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.purchase_pet -->
#### `StaticDialogueActions.purchase_pet(id, options)` {#staticdialogueactions-purchase_pet}

构造一个由对话发起方向交谈对象购买并生成指定怪物宠物的声明式对话动作，按原生 `buy_monster` 规则完成费用结算、周围生成、温顺标记与命名。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 要购买的怪物类型 ID（`mtype_id`），可传字面量字符串或 `StaticDialogueStringVariable` 动态变量引用。
    - `options`（[<code>StaticDialoguePetOptions</code>](#staticdialoguepetoptions)）— 宠物购买配置表（`StaticDialoguePetOptions`）：可选 `cost` 为购买价格整数（默认 `0`）；可选 `count` 为生成只数整数（默认 `1`）；可选 `pacified` 为 `true` 时附加原生温顺效果（默认 `false`）；可选 `name` 指定宠物的显示名称（支持字符串、`LocalizedText` 或 `StaticDialogueLocalizedVariable`）。
- **返回值**
    - 返回执行对话购买宠物的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.record_time -->
#### `StaticDialogueActions.record_time(target)` {#staticdialogueactions-record_time}

构造一个将当前游戏时刻（自第 0 回合 `turn_zero` 起经过的回合数）以数值形式写入指定作用域对话变量的声明式对话动作。

- **参数**
    - `target`（[<code>StaticDialogueVariable</code>](#staticdialoguevariable)）— 目标变量描述表（`StaticDialogueVariable`，包含 `scope` 作用域与 `key` 变量键名）。
- **返回值**
    - 返回把当前游戏回合时间戳写入目标变量的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.record_turn -->
#### `StaticDialogueActions.record_turn(role, key)` {#staticdialogueactions-record_turn}

构造一个将当前日历回合整数格式化为十进制字符串并写入指定参与者实体变量的声明式对话动作。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 目标参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `key`（<code>string</code>）— 保存在该参与者身上的原生变量键名字符串。
- **返回值**
    - 返回把当前回合号以字符串形式记录到参与者变量中的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.remove_effects -->
#### `StaticDialogueActions.remove_effects(role, ids, body_part)` {#staticdialogueactions-remove_effects}

构造一个从指定对话参与者身上批量移除一个或多个状态效果的声明式对话动作。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 目标参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `ids`（<code>StaticDialogueStringValue[]</code>）— 要移除的状态效果类型 ID 数组（每项可为字面量字符串或 `StaticDialogueStringVariable`）。
    - `body_part`（<code>StaticDialogueStringValue</code>，可选）— 可选的目标身体部位 ID（支持字符串或 `StaticDialogueStringVariable`）：省略时默认为 `"bp_null"`（仅移除全身无部位效果）；传入具体部位 ID 时仅移除该部位上的效果；传入 `"ALL"` 时会遍历该参与者所有身体部位及 `"bp_null"` 一并清除。
- **返回值**
    - 返回批量移除参与者状态效果的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.remove_items -->
#### `StaticDialogueActions.remove_items(role, id)` {#staticdialogueactions-remove_items}

构造一个清空指定对话参与者随身背包中全部匹配给定物品类型 ID 物品的声明式对话动作。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被移除物品的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `id`（<code>StaticDialogueStringValue</code>）— 要全部移除的物品类型 ID（`itype_id`），可传字面量字符串或 `StaticDialogueStringVariable` 动态变量引用。
- **返回值**
    - 返回清空参与者指定类型随身物品的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.replace_mutation -->
#### `StaticDialogueActions.replace_mutation(role, id, variant)` {#staticdialogueactions-replace_mutation}

构造一个为指定角色参与者赋予某项特质/变异，并自动移除其身上所有共享相同变异互斥分类（`types`）的既有异种变异的声明式对话动作。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 目标角色参与者，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象；底层须为有效 `Character`）。
    - `id`（<code>StaticDialogueStringValue</code>）— 要赋予的新特质/变异类型 ID（`trait_id`），可传字面量字符串或 `StaticDialogueStringVariable`。
    - `variant`（<code>StaticDialogueStringValue</code>，可选）— 可选的变异外观/子变体 ID（支持字符串或 `StaticDialogueStringVariable`）；省略时使用该变异的默认形态。
- **返回值**
    - 返回替换互斥分类并赋予目标变异的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.set_actor_value -->
#### `StaticDialogueActions.set_actor_value(role, key, value)` {#staticdialogueactions-set_actor_value}

构造一个向指定参与者写入原生实体字符串变量并广播原生 `u_var_changed` 事件的声明式对话动作。当 `value` 传入字符串数组时，会在动作执行时使用世界随机数流从中均匀随机抽取一项写入。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 目标参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `key`（<code>string</code>）— 要写入该参与者身上的原生变量键名字符串。
    - `value`（<code>string|string[]</code>）— 要写入的单个字符串，或包含至少 1 个候选字符串的随机池数组。
- **返回值**
    - 返回写入参与者变量并发送变更事件的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.set_ally_rule -->
#### `StaticDialogueActions.set_ally_rule(rule, enabled)` {#staticdialogueactions-set_ally_rule}

构造一个开启或关闭当前 NPC 交谈对象某项同伴战术 AI 规则（`ally_rule`）的声明式对话动作。

- **参数**
    - `rule`（<code>StaticDialogueStringValue</code>）— 原生同伴 AI 规则名称（可传字面量字符串或 `StaticDialogueStringVariable`）。
    - `enabled`（<code>boolean</code>）— 传 `true` 启用该同伴 AI 规则，传 `false` 清除该规则。
- **返回值**
    - 返回设置交谈对象同伴 AI 规则的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.set_first_topic -->
#### `StaticDialogueActions.set_first_topic(topic)` {#staticdialogueactions-set_first_topic}

构造一个修改当前交谈对象（`interlocutor`）今后再次开启对话时的起始话题 ID（`first_topic`）的声明式对话动作。

- **参数**
    - `topic`（<code>StaticDialogueStringValue</code>）— 新的起始对话话题 ID，可传字面量字符串或 `StaticDialogueStringVariable` 动态变量引用。
- **返回值**
    - 返回更新交谈对象起始话题的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.set_string -->
#### `StaticDialogueActions.set_string(target, values, expand_tags)` {#staticdialogueactions-set_string}

构造一个从非空候选列表中随机挑选一项（动作触发时求值），并写入指定作用域对话变量的声明式对话动作，适合存储内部 ID 或无需翻译的原始文本。

- **参数**
    - `target`（[<code>StaticDialogueVariable</code>](#staticdialoguevariable)）— 目标变量描述表（`StaticDialogueVariable`，指定 `scope` 作用域与 `key` 键名）。
    - `values`（<code>StaticDialogueStringValue[]</code>）— 包含至少 1 个 `StaticDialogueStringValue`（字面量字符串或动态变量引用）的候选数组；多项时在执行期等概率随机取一项。
    - `expand_tags`（<code>boolean</code>，可选）— 写入前是否对求值后的字符串展开对话变量标签；省略时默认为 `false`。
- **返回值**
    - 返回随机取值并写入目标字符串变量的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.set_translated_string -->
#### `StaticDialogueActions.set_translated_string(target, values, expand_tags)` {#staticdialogueactions-set_translated_string}

构造一个从非空可翻译文本候选列表中随机挑选一项，翻译为当前语言文本后写入目标对话变量的声明式对话动作，适合存储需要展示给玩家的本地化词句。

- **参数**
    - `target`（[<code>StaticDialogueVariable</code>](#staticdialoguevariable)）— 目标变量描述表（`StaticDialogueVariable`，指定 `scope` 作用域与 `key` 键名）。
    - `values`（<code>(string|LocalizedText|StaticDialogueLocalizedVariable)[]</code>）— 包含至少 1 个可本地化文本项（字符串、`LocalizedText` 或 `StaticDialogueLocalizedVariable`）的候选数组；多项时在执行期等概率随机抽取一项并翻译。
    - `expand_tags`（<code>boolean</code>，可选）— 翻译后写入变量前是否展开对话变量标签；省略时默认为 `false`。
- **返回值**
    - 返回随机选取、翻译并写入目标变量的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.transfer_items -->
#### `StaticDialogueActions.transfer_items(id, count, debt)` {#staticdialogueactions-transfer_items}

构造一个将指定数量的物品（按充能计数的物品按充能数扣除）从发起方转移给交谈对象的声明式对话动作：自动把物品归属权改为交谈对象阵营、弹出交付或缺少物品提示，并在成功交付后累加交谈对象欠玩家的债务金额。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 要转移的物品类型 ID（`itype_id`），可传字面量字符串或 `StaticDialogueStringVariable`。
    - `count`（<code>integer</code>，可选）— 要转移的件数或充能数整数；省略时默认为 `1`。
    - `debt`（<code>integer</code>，可选）— 交付成功后追加到交谈对象欠款（debt）上的金额整数；省略时默认为 `0`。
- **返回值**
    - 返回从发起方向交谈对象移交物品并结算欠款的 `StaticDialogueAction` 动作对象。

<!-- ccb-lua-function:StaticDialogueActions.update_map -->
#### `StaticDialogueActions.update_map(id, terrain)` {#staticdialogueactions-update_map}

构造一个立即在目标大地图格运行具名地图增量更新（`update_mapgen`）的声明式对话动作：会关联参与者当前选中的任务，并在更新后自动刷新受影响 Z 层的活动地图缓存。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 已注册的 `update_mapgen` 更新定义 ID，可传字面量字符串或 `StaticDialogueStringVariable`。
    - `terrain`（<code>StaticDialogueStringValue</code>，可选）— 可选的目标大地图地形（overmap terrain）匹配 ID；指定时在周围 3 个大地图半径（`OMAPX * 3`）内搜索最近的匹配大地图格应用更新，省略时直接在对话参与者当前所在的大地图格运行。
- **返回值**
    - 返回执行具名大地图增量更新并刷新缓存的 `StaticDialogueAction` 动作对象。

### 静态对话内置条件 · `dialogue_predicates` {#staticdialoguepredicates}

<!-- ccb-lua-class:StaticDialoguePredicates -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10160</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10160)

编写 `.data.lua` 静态对话时可用的内置条件判断（如检查属性、特性、物品、任务和变量）。

**函数与方法 (18):**

<!-- ccb-lua-function:StaticDialoguePredicates.actor_state -->
#### `StaticDialoguePredicates.actor_state(role, state)` {#staticdialoguepredicates-actor_state}

构造一个检查指定对话参与者某项内置生理、社交、训练或任务状态的声明式对话条件。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `state`（<code>StaticDialogueActorState</code>）— 内置参与者状态枚举名：支持性别（`"male"`、`"female"`）、NPC 状态与关系（`"available"` 未处于忙碌效果、`"following"`、`"friendly"`、`"hostile"`）、向对方提供训练（`"offers_skill_training"`、`"offers_style_training"`、`"offers_spell_training"`）、当前选中任务状态（`"mission_complete"`、`"mission_incomplete"`、`"mission_failed"`）、行动与感官环境（`"has_activity"`、`"has_weapon"`、`"outside"`、`"can_see"`、`"deaf"`）以及实体身份类别（`"is_avatar"`、`"is_npc"`、`"is_character"`）。
- **返回值**
    - 返回检查参与者指定内置状态的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.all -->
#### `StaticDialoguePredicates.all(conditions)` {#staticdialoguepredicates-all}

构造一个逻辑“与”（短路合取）复合条件：按数组顺序依次求值每个子条件，遇到第一个为假的子条件即停止并返回假，全部为真（或数组为空）时返回真。

- **参数**
    - `conditions`（<code>StaticDialoguePredicate[]</code>）— 按顺序求值的 `StaticDialoguePredicate` 子条件数组。
- **返回值**
    - 返回所有子条件均成立时才为真的 `StaticDialoguePredicate` 复合条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.any -->
#### `StaticDialoguePredicates.any(conditions)` {#staticdialoguepredicates-any}

构造一个逻辑“或”（短路析取）复合条件：按数组顺序依次求值每个子条件，遇到第一个为真的子条件即停止并返回真，全部为假（或数组为空）时返回假。

- **参数**
    - `conditions`（<code>StaticDialoguePredicate[]</code>）— 按顺序求值的 `StaticDialoguePredicate` 子条件数组。
- **返回值**
    - 返回任一子条件成立即为真的 `StaticDialoguePredicate` 复合条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.any_equal -->
#### `StaticDialoguePredicates.any_equal(values)` {#staticdialoguepredicates-any_equal}

构造一个动态字符串查重条件：在对话求值时解析数组中的每一项字符串或对话变量，当至少有两项解析结果相同时判定为真。

- **参数**
    - `values`（<code>StaticDialogueStringValue[]</code>）— 待求值并两两比对的 `StaticDialogueStringValue`（字面量字符串或动态对话变量引用）数组。
- **返回值**
    - 返回检测候选值中是否存在重复字符串的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.assigned_missions -->
#### `StaticDialoguePredicates.assigned_missions(minimum, maximum)` {#staticdialoguepredicates-assigned_missions}

构造一个检查当前对话中已分配任务总数（`dialogue.missions_assigned`）是否落在给定闭区间内的声明式对话条件。

- **参数**
    - `minimum`（<code>integer</code>）— 已分配任务数量的最小下界（含该值，非负整数）。
    - `maximum`（<code>integer</code>，可选）— 可选的已分配任务数量最大上界（含该值，非负整数）；省略时不设上限，只要不少于 `minimum` 即成立。
- **返回值**
    - 返回校验当前会话已分配任务数量范围的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.available_missions -->
#### `StaticDialoguePredicates.available_missions(role, minimum, maximum)` {#staticdialoguepredicates-available_missions}

构造一个检查指定对话参与者当前可向玩家提供的新任务数量（`available_missions`）是否落在给定闭区间内的声明式对话条件。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查任务池的参与者角色，通常取 `"interlocutor"`（交谈对象）或 `"speaker"`。
    - `minimum`（<code>integer</code>）— 可提供任务数量的最小下界（含该值，非负整数）。
    - `maximum`（<code>integer</code>，可选）— 可选的可提供任务数量最大上界（含该值，非负整数）；省略时不设上限。
- **返回值**
    - 返回校验参与者可提供任务数量范围的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.conversation_state -->
#### `StaticDialoguePredicates.conversation_state(state)` {#staticdialoguepredicates-conversation_state}

构造一个检查当前对话会话整体环境或上下文状态的声明式对话条件。

- **参数**
    - `state`（<code>&#x27;daylight&#x27;|&#x27;has_speaker&#x27;|&#x27;radio&#x27;|&#x27;has_reason&#x27;|&#x27;mission_offers_generic_rewards&#x27;</code>）— 会话状态枚举字符串：`"daylight"`（当前世界处于白昼而非夜晚）、`"has_speaker"`（会话存在发起方）、`"radio"`（本次对话通过无线电远程进行）、`"has_reason"`（当前对话帧中存有非空 `reason` 文本）或 `"mission_offers_generic_rewards"`（交谈对象当前选中的任务支持通用任务报酬）。
- **返回值**
    - 返回检查指定会话级状态的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.handler -->
#### `StaticDialoguePredicates.handler(id)` {#staticdialoguepredicates-handler}

构造一个委托给当前 Mod 已注册运行时只读处理器的声明式对话条件。对话求值时会调用该处理器并传入只读的 `PlatformDialogueContext`，处理器必须返回单个布尔值。

- **参数**
    - `id`（<code>string</code>）— 当前 Mod 通过 `ccb.runtime` 注册的非空条件处理器 ID 字符串。
- **返回值**
    - 返回调用指定运行时布尔条件处理器的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.has_any_trait -->
#### `StaticDialoguePredicates.has_any_trait(role, ids)` {#staticdialoguepredicates-has_any_trait}

构造一个检查指定对话参与者是否拥有给定特质/变异列表中**任意一项**的声明式对话条件。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `ids`（<code>StaticDialogueStringValue[]</code>）— 候选特质/变异 ID（`trait_id`）数组，每项可为字面量字符串或 `StaticDialogueStringVariable`。
- **返回值**
    - 返回参与者具备列表中任一特质时即为真的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.has_effect -->
#### `StaticDialoguePredicates.has_effect(role, id, intensity, body_part)` {#staticdialoguepredicates-has_effect}

构造一个检查指定对话参与者是否带有某种状态效果（且可选满足最低强度或特定身体部位）的声明式对话条件。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `id`（<code>StaticDialogueStringValue</code>）— 状态效果类型 ID（`efftype_id`），可传字面量字符串或 `StaticDialogueStringVariable`。
    - `intensity`（<code>number</code>，可选）— 可选的最低效果强度门槛（含该值）；省略时只要该状态效果存在即视为满足。
    - `body_part`（<code>StaticDialogueStringValue</code>，可选）— 可选的目标身体部位 ID（支持字符串或 `StaticDialogueStringVariable`）；省略或求值为空串时，若当前对话 `reason` 恰好为合法身体部位 ID 则检查该部位，否则检查全身。
- **返回值**
    - 返回检查参与者状态效果及强度/部位的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.has_flag -->
#### `StaticDialoguePredicates.has_flag(role, id)` {#staticdialoguepredicates-has_flag}

构造一个检查指定对话参与者是否拥有某项角色特质标志（`json_character_flag`）的声明式对话条件；若传入特殊标志 `"MUTATION_THRESHOLD"`，则检查该参与者是否已突破任一变异阈值。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `id`（<code>StaticDialogueStringValue</code>）— 角色标志 ID 字符串（如 `"CANNIBAL"`、`"PSYCHOPATH"` 或 `"MUTATION_THRESHOLD"`），支持 `StaticDialogueStringVariable` 动态引用。
- **返回值**
    - 返回检查参与者角色标志或变异阈值的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.has_inventory -->
#### `StaticDialoguePredicates.has_inventory(role, id, count, charges)` {#staticdialoguepredicates-has_inventory}

构造一个按件数（`count`）或充能数（`charges`）精确检查参与者随身物品存量的声明式对话条件。`count` 与 `charges` 至少须提供其中之一（都省略时在构建期抛出异常）；对按充能计数的物品，仅传 `count` 也会按原生背包规则自动折算为充能数检查。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查背包的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `id`（<code>StaticDialogueStringValue</code>）— 要检查的物品类型 ID（`itype_id`），可传字面量字符串或 `StaticDialogueStringVariable`。
    - `count`（<code>number</code>，可选）— 可选的所需最低物品件数（对按充能计数的物品且未指定 `charges` 时作为所需充能数）；与 `charges` 至少填一项。
    - `charges`（<code>number</code>，可选）— 可选的所需最低充能总数；与 `count` 同时提供大于 0 的值时需同时满足件数与充能数要求。
- **返回值**
    - 返回按原生件数与充能规则校验背包存量的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.has_item -->
#### `StaticDialoguePredicates.has_item(role, id)` {#staticdialoguepredicates-has_item}

构造一个检查指定对话参与者随身是否至少持有 1 件（或至少 1 点充能）某类物品的声明式对话条件。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `id`（<code>StaticDialogueStringValue</code>）— 物品类型 ID（`itype_id`），可传字面量字符串或 `StaticDialogueStringVariable`。
- **返回值**
    - 返回参与者持有至少 1 件或 1 充能该物品时为真的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.has_mission -->
#### `StaticDialoguePredicates.has_mission(id)` {#staticdialoguepredicates-has_mission}

构造一个检查当前对话发起方（`speaker`）是否正持有一个处于活跃状态的指定类型任务的声明式对话条件。

- **参数**
    - `id`（<code>StaticDialogueStringValue</code>）— 要检查的任务类型 ID（`mission_type_id`），可传字面量字符串或 `StaticDialogueStringVariable`。
- **返回值**
    - 返回发起方名下存在该类型活跃任务时为真的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.has_trait -->
#### `StaticDialoguePredicates.has_trait(role, id)` {#staticdialoguepredicates-has_trait}

构造一个检查指定对话参与者是否拥有某项特定特质或变异的声明式对话条件。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `id`（<code>StaticDialogueStringValue</code>）— 特质或变异类型 ID（`trait_id`），可传字面量字符串或 `StaticDialogueStringVariable`。
- **返回值**
    - 返回参与者拥有该特质/变异时为真的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.minimum_attribute -->
#### `StaticDialoguePredicates.minimum_attribute(role, attribute, minimum)` {#staticdialoguepredicates-minimum_attribute}

构造一个检查指定对话参与者当前有效四维属性值（含负伤、状态与装备修正后的当前值）是否不低于给定下限的声明式对话条件。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `attribute`（<code>&#x27;strength&#x27;|&#x27;dexterity&#x27;|&#x27;intelligence&#x27;|&#x27;perception&#x27;</code>）— 要检查的四维属性名，必须为 `"strength"`（力量）、`"dexterity"`（敏捷）、`"intelligence"`（智力）或 `"perception"`（感知）之一。
    - `minimum`（<code>number</code>）— 要求的最低有效属性值（含该值，满足 `当前属性 >= minimum` 即为真）。
- **返回值**
    - 返回校验参与者当前四维属性门槛的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.negate -->
#### `StaticDialoguePredicates.negate(condition)` {#staticdialoguepredicates-negate}

构造一个逻辑“非”（取反）条件，对传入子条件的布尔求值结果取反。

- **参数**
    - `condition`（[<code>StaticDialoguePredicate</code>](#staticdialoguepredicate)）— 需要逻辑取反的 `StaticDialoguePredicate` 子条件对象。
- **返回值**
    - 返回在 `condition` 为假时成立、为真时不成立的 `StaticDialoguePredicate` 条件对象。

<!-- ccb-lua-function:StaticDialoguePredicates.wears -->
#### `StaticDialoguePredicates.wears(role, id)` {#staticdialoguepredicates-wears}

构造一个检查指定对话参与者当前是否正穿戴着某类衣物、护甲或随身佩戴物品的声明式对话条件（仅放在背包内而未穿戴在身上不计入）。

- **参数**
    - `role`（<code>StaticDialogueParticipant</code>）— 被检查穿戴状态的参与者角色，取 `"speaker"`（发起方）或 `"interlocutor"`（交谈对象）。
    - `id`（<code>StaticDialogueStringValue</code>）— 要求正在穿戴的物品类型 ID（`itype_id`），可传字面量字符串或 `StaticDialogueStringVariable`。
- **返回值**
    - 返回参与者正穿戴着该类型物品时为真的 `StaticDialoguePredicate` 条件对象。

### `CcbNpcDialogueActionsApi` {#ccbnpcdialogueactionsapi}

<!-- ccb-lua-class:CcbNpcDialogueActionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18167</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18167)

挂载于 `ccb.services.npcs.dialogue` 的独立 NPC 对话状态变更接口。Mod 作者可在运行时可写上下文中直接对指定存活 NPC 句柄触发原生结束交谈或挑衅开战流程，无需处于交互式对话窗口内。接口统一返回 `CcbResult`，成功时提供操作前后 NPC 起始话题与态度变化的对比快照。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbNpcDialogueActionsApi.finish -->
#### `CcbNpcDialogueActionsApi.finish(handle)` {#ccbnpcdialogueactionsapi-finish}

对指定存活 NPC 执行原生结束交谈操作（`talk_function::end_conversation`），输出告别反馈并将其起始对话话题更新为 `"TALK_DONE"`。必须在可写运行时上下文中调用。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确指向目标存活 NPC 的运行时实体句柄（`GameHandle`）；若句柄失效或并非 NPC，则返回带错误信息的失败 `CcbResult`。
- **返回值**
    - 返回 `CcbResult`；当 `ok == true` 时，`value` 为状态对比表 `{ topic_before: string, topic_after: string, attitude_before: integer, attitude_after: integer, changed: boolean }`，记录操作前后的起始话题、原生 `npc_attitude` 枚举整数以及起始话题是否发生变更。

<!-- ccb-lua-function:CcbNpcDialogueActionsApi.provoke_combat -->
#### `CcbNpcDialogueActionsApi.provoke_combat(handle)` {#ccbnpcdialogueactionsapi-provoke_combat}

对指定存活 NPC 执行原生言语挑衅开战操作（`talk_function::insult_combat`），触发敌对台词并将其态度转为攻击敌对状态（`NPCATT_KILL`）。必须在可写运行时上下文中调用。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确指向目标存活 NPC 的运行时实体句柄（`GameHandle`）；若句柄失效或并非 NPC，则返回带错误信息的失败 `CcbResult`。
- **返回值**
    - 返回 `CcbResult`；当 `ok == true` 时，`value` 为状态对比表 `{ topic_before: string, topic_after: string, attitude_before: integer, attitude_after: integer, hostile: boolean, changed: boolean }`，其中 `hostile` 表示操作后 NPC 是否已处于 `NPCATT_KILL` 敌对状态，`changed` 表示起始话题或态度是否发生了变化。

## 参数与返回值结构表 (36)

#### `CcbDetachedDialogueParticipant` {#ccbdetacheddialogueparticipant}

<!-- ccb-lua-class:CcbDetachedDialogueParticipant -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12655</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12655)

用于描述detached 对话参与者的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;computer&#x27;&#124;&#x27;zone&#x27;&#124;&#x27;topic&#x27;&#124;&#x27;talker&#x27;&#124;&#x27;item&#x27;</code> | 对应类型的配置项。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |

#### `CcbInventoryConsumeDialogueSumValue` {#ccbinventoryconsumedialoguesumvalue}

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

#### `CcbNpcDialogueMissions` {#ccbnpcdialoguemissions}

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

#### `CcbNpcDialogueResult` {#ccbnpcdialogueresult}

<!-- ccb-lua-class:CcbNpcDialogueResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18178</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18178)

ccb NPC 对话的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>CcbNpcDialogueStatus</code> | 对应状态的配置项。 |
| <code>started</code> | <code>boolean</code> | 是否开启`started`。 |
| <code>completed</code> | <code>boolean</code> | 是否开启`completed`。 |

#### `CcbPlatformDialogueDeferredTranslation` {#ccbplatformdialoguedeferredtranslation}

<!-- ccb-lua-class:CcbPlatformDialogueDeferredTranslation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13018)

用于描述平台对话 deferred translation的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>context?</code> | <code>string</code> | 上下文的名称或 ID。 |

#### `CcbPlatformDialogueEndHook` {#ccbplatformdialogueendhook}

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

#### `CcbPlatformDialogueExtensionDescriptor` {#ccbplatformdialogueextensiondescriptor}

<!-- ccb-lua-class:CcbPlatformDialogueExtensionDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13048)

用于描述平台对话 extension 描述表的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>insert_before_standard_exits?</code> | <code>boolean</code> | 是否开启insert 之前 standard exits。 |
| <code>responses</code> | <code>CcbPlatformDialogueResponses</code> | 对应回复的配置项。 |

#### `CcbPlatformDialogueLimits` {#ccbplatformdialoguelimits}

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

#### `CcbPlatformDialogueOptionHook` {#ccbplatformdialogueoptionhook}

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

#### `CcbPlatformDialogueRenderHook` {#ccbplatformdialoguerenderhook}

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

#### `CcbPlatformDialogueResponse` {#ccbplatformdialogueresponse}

<!-- ccb-lua-class:CcbPlatformDialogueResponse -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12812)

用于描述平台对话回复的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>text</code> | <code>string</code> | 文本。 |
| <code>topic?</code> | <code>string</code> | 对话主题的名称或 ID。 |

#### `CcbPlatformDialogueResponseDescriptor` {#ccbplatformdialogueresponsedescriptor}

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

#### `CcbPlatformDialogueStartHook` {#ccbplatformdialoguestarthook}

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

#### `CcbPlatformDialogueTopicDescriptor` {#ccbplatformdialoguetopicdescriptor}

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

#### `StaticDialogueAction` {#staticdialogueaction}

<!-- ccb-lua-class:StaticDialogueAction -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10319</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10319)

用于描述对话动作的静态配置表。

#### `StaticDialogueConditionalLine` {#staticdialogueconditionalline}

<!-- ccb-lua-class:StaticDialogueConditionalLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10270</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10270)

用于描述对话条件连线的静态配置表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>when</code> | [<code>StaticDialoguePredicate</code>](#staticdialoguepredicate) | 对应条件的配置项。 |
| <code>yes?</code> | <code>StaticDialogueLine</code> | 对应`yes`的配置项。 |
| <code>no?</code> | <code>StaticDialogueLine</code> | 对应`no`的配置项。 |

#### `StaticDialogueEffectOptions` {#staticdialogueeffectoptions}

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

#### `StaticDialogueEntryRule` {#staticdialogueentryrule}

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

#### `StaticDialogueGenderedLine` {#staticdialoguegenderedline}

<!-- ccb-lua-class:StaticDialogueGenderedLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10260</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10260)

用于描述对话性别化连线的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>gendered</code> | <code>string</code> | 性别化的名称或 ID。 |
| <code>participants</code> | <code>StaticDialogueParticipant[]</code> | 参与者列表。 |

#### `StaticDialogueHandlerLine` {#staticdialoguehandlerline}

<!-- ccb-lua-class:StaticDialogueHandlerLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10278</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10278)

用于描述对话回调连线的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handler</code> | <code>string</code> | 回调的名称或 ID。 |

#### `StaticDialogueJoinedLine` {#staticdialoguejoinedline}

<!-- ccb-lua-class:StaticDialogueJoinedLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10267)

用于描述对话 joined 连线的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>joined</code> | <code>StaticDialogueLine[]</code> | `joined`列表。 |

#### `StaticDialogueLocalizedVariable` {#staticdialoguelocalizedvariable}

<!-- ccb-lua-class:StaticDialogueLocalizedVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10151</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10151) · **继承:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

用于描述对话 localized 变量的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>fallback?</code> | <code>string&#124;LocalizedText</code> | 默认值（支持多语言翻译）。 |

#### `StaticDialogueMissionResult` {#staticdialoguemissionresult}

<!-- ccb-lua-class:StaticDialogueMissionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10328</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10328)

静态对话任务的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>success?</code> | <code>boolean</code> | 是否开启成功。 |
| <code>step?</code> | <code>integer</code> | 步骤的数值。 |

#### `StaticDialogueOpinion` {#staticdialogueopinion}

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

#### `StaticDialogueOutcome` {#staticdialogueoutcome}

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

#### `StaticDialoguePetOptions` {#staticdialoguepetoptions}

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

#### `StaticDialoguePredicate` {#staticdialoguepredicate}

<!-- ccb-lua-class:StaticDialoguePredicate -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10142</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10142)

用于描述对话条件的静态配置表。

#### `StaticDialogueRandomLine` {#staticdialoguerandomline}

<!-- ccb-lua-class:StaticDialogueRandomLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10264)

用于描述对话随机连线的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>choices</code> | <code>StaticDialogueLine[]</code> | 选项列表。 |

#### `StaticDialogueRepeatReply` {#staticdialoguerepeatreply}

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

#### `StaticDialogueReply` {#staticdialoguereply}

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

#### `StaticDialogueSpecialLine` {#staticdialoguespecialline}

<!-- ccb-lua-class:StaticDialogueSpecialLine -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10275</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10275)

用于描述对话特殊连线的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>special</code> | <code>&#x27;hint&#x27;&#124;&#x27;consume_reason&#x27;&#124;&#x27;list_faction_camp_sites&#x27;</code> | 对应特殊的配置项。 |

#### `StaticDialogueStringVariable` {#staticdialoguestringvariable}

<!-- ccb-lua-class:StaticDialogueStringVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10148</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10148) · **继承:** [<code>StaticDialogueVariable</code>](#staticdialoguevariable)

用于描述对话字符串变量的静态配置表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>fallback?</code> | <code>string</code> | 默认值的名称或 ID。 |

#### `StaticDialogueTopicOptions` {#staticdialoguetopicoptions}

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

#### `StaticDialogueTrial` {#staticdialoguetrial}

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

#### `StaticDialogueTrialModifier` {#staticdialoguetrialmodifier}

<!-- ccb-lua-class:StaticDialogueTrialModifier -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10492</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10492)

用于描述对话 trial 修正值的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>score</code> | <code>string</code> | 得分的名称或 ID。 |
| <code>scale</code> | <code>integer</code> | 比例尺的数值。 |

#### `StaticDialogueVariable` {#staticdialoguevariable}

<!-- ccb-lua-class:StaticDialogueVariable -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:10144</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L10144)

用于描述对话变量的静态配置表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scope</code> | <code>&#x27;speaker&#x27;&#124;&#x27;interlocutor&#x27;&#124;&#x27;global&#x27;&#124;&#x27;conversation&#x27;&#124;&#x27;indirect&#x27;</code> | 对应作用域的配置项。 |
| <code>key</code> | <code>string</code> | 键的名称或 ID。 |
