---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-npcs
title: NPC、派系与任务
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
translation_source_fingerprint: b3a65f3f73d57cb36b93e9b630be392bc44164053eabc6a8b4c544d41a4eec93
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-npcs/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-npcs/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-npcs/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-npcs/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-npcs%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-npcs%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# NPC、派系与任务

管理 NPC、派系好感、跟随队友、玩家营地、任务板、交互菜单、背景故事和文本片段。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [NPC 对话与地图生成](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=98 volume_functions=169 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**查询并弹出一个简单的确认对话框**

```lua
local ccb = require("ccb")
local res = ccb.services.interaction.confirm("要领取补给吗？")
if res.ok and res.value then
    ccb.services.message("你选择了确认。")
end
```

## 本页包含的子模块

| 子模块 | 用途说明 | 函数数 |
| --- | --- | --- |
| [<code>ccb.services.npcs</code>](#ccbnpcsapi) | 管理 NPC 属性、命令、医疗、训练、对话与队伍 | 55 |
| [<code>ccb.services.factions</code>](#ccbfactionsapi) | 查询和修改派系信息、成员、声望与关系 | 15 |
| [<code>ccb.services.followers</code>](#ccbfollowersapi) | 列出、添加或移除跟随队伍的成员 | 3 |
| [<code>ccb.services.camps</code>](#ccbcampsapi) | 创建、管理玩家营地、成员和任务板 | 10 |
| [<code>ccb.services.missions</code>](#ccbmissionsapi) | 查询、预留、分配任务及修改期限 | 21 |
| [<code>ccb.services.interaction</code>](#ccbplatforminteractionapi) | 弹出确认框、菜单、文字或数字输入框 | 4 |
| [<code>ccb.services.lore</code>](#ccbplatformloreapi) | 记录和查询玩家已读过的背景故事片段 | 3 |
| [<code>ccb.services.snippets</code>](#ccbplatformsnippetsapi) | 读取、抽选并展开文本片段库内容 | 9 |
| [<code>ccb.services.text</code>](#ccbplatformtextapi) | 按说话人、物品和语境展开动态文本 | 1 |

## 类型与函数详情

### CcbNpcsApi

<!-- ccb-lua-class:CcbNpcsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18218</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18218)

管理 NPC 的服务：态度、命令、医疗、训练、任务、对话触发与位置控制。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>orders</code> | [<code>CcbNpcOrdersApi</code>](#ccbnpcordersapi) | 对应`orders`的配置项。 |
| <code>medical</code> | [<code>CcbNpcMedicalApi</code>](#ccbnpcmedicalapi) | 对应`medical`的配置项。 |
| <code>grooming</code> | [<code>CcbNpcGroomingApi</code>](#ccbnpcgroomingapi) | 对应`grooming`的配置项。 |
| <code>training</code> | [<code>CcbNpcTrainingApi</code>](#ccbnpctrainingapi) | 对应训练的配置项。 |
| <code>missions</code> | [<code>CcbNpcMissionsApi</code>](#ccbnpcmissionsapi) | 对应任务的配置项。 |
| <code>dialogue</code> | [<code>CcbNpcDialogueActionsApi</code>](dialogue.md#ccbnpcdialogueactionsapi) | 对应对话的配置项。 |

**函数与方法 (55):**

<!-- ccb-lua-function:CcbNpcsApi.add_debt -->
#### `ccb.services.npcs.add_debt(handle, amount)` {#ccbnpcsapi-add_debt}

添加`debt`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.add_faction_rep -->
#### `ccb.services.npcs.add_faction_rep(handle, amount)` {#ccbnpcsapi-add_faction_rep}

添加派系 rep。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.ai_rule_catalog -->
#### `ccb.services.npcs.ai_rule_catalog()` {#ccbnpcsapi-ai_rule_catalog}

调用AI 规则 catalog。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbNpcsApi.ai_rules -->
#### `ccb.services.npcs.ai_rules(handle)` {#ccbnpcsapi-ai_rules}

调用AI 规则。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.become_hostile -->
#### `ccb.services.npcs.become_hostile(handle)` {#ccbnpcsapi-become_hostile}

调用become 敌对。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.class -->
#### `ccb.services.npcs.class(id)` {#ccbnpcsapi-class}

调用类别。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 [<code>CcbNpcClassSnapshot</code>](#ccbnpcclasssnapshot)。

<!-- ccb-lua-function:CcbNpcsApi.classes -->
#### `ccb.services.npcs.classes(options)` {#ccbnpcsapi-classes}

调用`classes`。

- **参数**
    - `options`（[<code>CcbNpcQueryOptions</code>](#ccbnpcqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbNpcClassPage</code>](#ccbnpcclasspage)。

<!-- ccb-lua-function:CcbNpcsApi.clear_stolen_item_claim -->
#### `ccb.services.npcs.clear_stolen_item_claim(handle)` {#ccbnpcsapi-clear_stolen_item_claim}

移除或清除stolen 物品 claim。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.companion_state -->
#### `ccb.services.npcs.companion_state(handle)` {#ccbnpcsapi-companion_state}

调用companion 状态。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.copy_ai_rules -->
#### `ccb.services.npcs.copy_ai_rules(target, source)` {#ccbnpcsapi-copy_ai_rules}

调用复制 AI 规则。

- **参数**
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
    - `source`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 来源的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.count_allies -->
#### `ccb.services.npcs.count_allies(global)` {#ccbnpcsapi-count_allies}

统计`allies`数量。

- **参数**
    - `global`（<code>boolean</code>，可选）— 是否开启全局。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbNpcsApi.destinations -->
#### `ccb.services.npcs.destinations(handle)` {#ccbnpcsapi-destinations}

调用`destinations`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.drop_stolen_items -->
#### `ccb.services.npcs.drop_stolen_items(handle)` {#ccbnpcsapi-drop_stolen_items}

调用丢弃 stolen 物品。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.drop_weapon -->
#### `ccb.services.npcs.drop_weapon(handle)` {#ccbnpcsapi-drop_weapon}

调用丢弃武器。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.find_unique -->
#### `ccb.services.npcs.find_unique(unique_id)` {#ccbnpcsapi-find_unique}

查找唯一。

- **参数**
    - `unique_id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.follow -->
#### `ccb.services.npcs.follow(follower, leader)` {#ccbnpcsapi-follow}

调用跟随。

- **参数**
    - `follower`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 随从的临时句柄。
    - `leader`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `leader`的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.follow_temporarily -->
#### `ccb.services.npcs.follow_temporarily(handle)` {#ccbnpcsapi-follow_temporarily}

调用跟随 temporarily。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.get -->
#### `ccb.services.npcs.get(handle)` {#ccbnpcsapi-get}

调用读取。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.has_follower_nearby -->
#### `ccb.services.npcs.has_follower_nearby(origin, class, radius)` {#ccbnpcsapi-has_follower_nearby}

判断是否拥有随从附近。

- **参数**
    - `origin`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 起点坐标。
    - `class`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 类别的游戏 ID。
    - `radius`（<code>integer</code>，可选）— 作用或搜索半径（格数）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.has_role_nearby -->
#### `ccb.services.npcs.has_role_nearby(origin, role, radius)` {#ccbnpcsapi-has_role_nearby}

判断是否拥有角色职责附近。

- **参数**
    - `origin`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 起点坐标。
    - `role`（<code>string</code>）— 角色职责的名称或 ID。
    - `radius`（<code>integer</code>，可选）— 作用或搜索半径（格数）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.join_player -->
#### `ccb.services.npcs.join_player(handle, avatar)` {#ccbnpcsapi-join_player}

调用join 玩家。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 主角的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.lead_to -->
#### `ccb.services.npcs.lead_to(handle, goal)` {#ccbnpcsapi-lead_to}

调用lead 到。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `goal`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标的地图坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.leave_player -->
#### `ccb.services.npcs.leave_player(handle, avatar)` {#ccbnpcsapi-leave_player}

调用leave 玩家。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 主角的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.list -->
#### `ccb.services.npcs.list(options)` {#ccbnpcsapi-list}

列出当前条目。

- **参数**
    - `options`（[<code>CcbNpcQueryOptions</code>](#ccbnpcqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.loaded -->
#### `ccb.services.npcs.loaded()` {#ccbnpcsapi-loaded}

调用已加载。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.make_neutral -->
#### `ccb.services.npcs.make_neutral(handle)` {#ccbnpcsapi-make_neutral}

调用`make_neutral`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.make_thankful -->
#### `ccb.services.npcs.make_thankful(handle)` {#ccbnpcsapi-make_thankful}

调用`make_thankful`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.modify_opinion -->
#### `ccb.services.npcs.modify_opinion(handle, deltas)` {#ccbnpcsapi-modify_opinion}

调整好感。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `deltas`（[<code>CcbNpcOpinion</code>](#ccbnpcopinion)）— 指定变化量。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.offer_item -->
#### `ccb.services.npcs.offer_item(recipient, giver, item, use_item)` {#ccbnpcsapi-offer_item}

调用提供物品。

- **参数**
    - `recipient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `recipient`的临时句柄。
    - `giver`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `giver`的临时句柄。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品或物品 ID。
    - `use_item`（<code>boolean</code>，可选）— 是否开启使用物品。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.open_companion_missions -->
#### `ccb.services.npcs.open_companion_missions(handle, role)` {#ccbnpcsapi-open_companion_missions}

调用打开 companion 任务。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `role`（<code>string</code>，可选）— 角色职责的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.open_control_menu -->
#### `ccb.services.npcs.open_control_menu(avatar)` {#ccbnpcsapi-open_control_menu}

调用打开控制菜单。

- **参数**
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 主角的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.open_dialogue -->
#### `ccb.services.npcs.open_dialogue(target, speaker, topic)` {#ccbnpcsapi-open_dialogue}

调用打开对话。

- **参数**
    - `target`（<code>GameHandle|CcbDialogueParticipant</code>）— 目标对象或位置。
    - `speaker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 说话方的临时句柄。
    - `topic`（<code>string</code>，可选）— 对话主题的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.open_rules -->
#### `ccb.services.npcs.open_rules(handle)` {#ccbnpcsapi-open_rules}

调用打开规则。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.plan_travel -->
#### `ccb.services.npcs.plan_travel(handle, goal)` {#ccbnpcsapi-plan_travel}

调用规划 travel。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `goal`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标的地图坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.record_refusal -->
#### `ccb.services.npcs.record_refusal(handle, request)` {#ccbnpcsapi-record_refusal}

调用记录 refusal。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `request`（<code>CcbNpcRefusalRequest</code>）— 指定请求。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.rename -->
#### `ccb.services.npcs.rename(handle, name)` {#ccbnpcsapi-rename}

调用重命名。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.request_talk -->
#### `ccb.services.npcs.request_talk(handle)` {#ccbnpcsapi-request_talk}

调用请求 talk。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_ai_policy -->
#### `ccb.services.npcs.set_ai_policy(handle, family, rule)` {#ccbnpcsapi-set_ai_policy}

设置AI 策略。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `family`（<code>&#x27;aim&#x27;|&#x27;engagement&#x27;|&#x27;cbm_recharge&#x27;|&#x27;cbm_reserve&#x27;</code>）— 指定`family`。
    - `rule`（<code>string</code>）— 规则的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_ally_override -->
#### `ccb.services.npcs.set_ally_override(handle, rule, state)` {#ccbnpcsapi-set_ally_override}

设置盟友覆盖。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `rule`（<code>string</code>）— 规则的名称或 ID。
    - `state`（<code>&#x27;inherit&#x27;|&#x27;allow&#x27;|&#x27;deny&#x27;</code>）— 指定状态。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_ally_rule -->
#### `ccb.services.npcs.set_ally_rule(handle, rule, enabled)` {#ccbnpcsapi-set_ally_rule}

设置盟友规则。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `rule`（<code>string</code>）— 规则的名称或 ID。
    - `enabled`（<code>boolean</code>，可选）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_attitude -->
#### `ccb.services.npcs.set_attitude(handle, attitude)` {#ccbnpcsapi-set_attitude}

设置态度。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `attitude`（<code>string</code>）— 态度的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_class -->
#### `ccb.services.npcs.set_class(handle, class)` {#ccbnpcsapi-set_class}

设置类别。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `class`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 类别的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_companion_role -->
#### `ccb.services.npcs.set_companion_role(handle, role)` {#ccbnpcsapi-set_companion_role}

设置companion 角色职责。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `role`（<code>string</code>）— 角色职责的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_faction -->
#### `ccb.services.npcs.set_faction(handle, faction)` {#ccbnpcsapi-set_faction}

设置派系。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `faction`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 派系 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_first_topic -->
#### `ccb.services.npcs.set_first_topic(handle, topic)` {#ccbnpcsapi-set_first_topic}

设置首个对话主题。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `topic`（<code>string</code>）— 对话主题的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_goal -->
#### `ccb.services.npcs.set_goal(handle, goal)` {#ccbnpcsapi-set_goal}

设置目标。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `goal`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标的地图坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_guard_position -->
#### `ccb.services.npcs.set_guard_position(handle, position)` {#ccbnpcsapi-set_guard_position}

设置guard 坐标。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_guarding -->
#### `ccb.services.npcs.set_guarding(handle, enabled)` {#ccbnpcsapi-set_guarding}

设置`guarding`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.set_radio_representative -->
#### `ccb.services.npcs.set_radio_representative(handle, avatar, enabled)` {#ccbnpcsapi-set_radio_representative}

设置无线电 representative。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 主角的临时句柄。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.start_fleeing -->
#### `ccb.services.npcs.start_fleeing(handle)` {#ccbnpcsapi-start_fleeing}

调用开始 fleeing。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.start_mugging -->
#### `ccb.services.npcs.start_mugging(handle)` {#ccbnpcsapi-start_mugging}

调用开始 mugging。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.stop_temporary_following -->
#### `ccb.services.npcs.stop_temporary_following(handle)` {#ccbnpcsapi-stop_temporary_following}

调用`stop_temporary_following`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.take_control -->
#### `ccb.services.npcs.take_control(handle, avatar)` {#ccbnpcsapi-take_control}

调用take 控制。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 主角的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.visible_allies -->
#### `ccb.services.npcs.visible_allies()` {#ccbnpcsapi-visible_allies}

调用可见 allies。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcsApi.warn_player_departure -->
#### `ccb.services.npcs.warn_player_departure(handle)` {#ccbnpcsapi-warn_player_departure}

调用warn 玩家 departure。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcOrdersApi

<!-- ccb-lua-class:CcbNpcOrdersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18183</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18183)

`NpcOrders`相关接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbNpcOrdersApi.choose_combat_style -->
#### `CcbNpcOrdersApi.choose_combat_style(handle)` {#ccbnpcordersapi-choose_combat_style}

调用选择战斗 style。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcOrdersApi.open_character_sheet -->
#### `CcbNpcOrdersApi.open_character_sheet(handle)` {#ccbnpcordersapi-open_character_sheet}

调用打开角色 sheet。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcOrdersApi.open_pickup_rules -->
#### `CcbNpcOrdersApi.open_pickup_rules(handle)` {#ccbnpcordersapi-open_pickup_rules}

调用打开拾取规则。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcOrdersApi.run -->
#### `CcbNpcOrdersApi.run(handle, order)` {#ccbnpcordersapi-run}

调用运行。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `order`（<code>&#x27;dismount&#x27;|&#x27;drop_carried_items&#x27;|&#x27;drop_weapon&#x27;|&#x27;wake&#x27;|&#x27;clear_temporary_rules&#x27;|&#x27;lead_to_safety&#x27;</code>）— 指定顺序。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcMissionsApi

<!-- ccb-lua-class:CcbNpcMissionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18043</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18043)

NPC 任务相关接口集合。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbNpcMissionsApi.add_assigned -->
#### `CcbNpcMissionsApi.add_assigned(provider, owner, mission)` {#ccbnpcmissionsapi-add_assigned}

添加已分配。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `mission`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 任务句柄或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.assign_selected -->
#### `CcbNpcMissionsApi.assign_selected(provider, owner)` {#ccbnpcmissionsapi-assign_selected}

调用分配选中的。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.assigned_for_owner -->
#### `CcbNpcMissionsApi.assigned_for_owner(provider, owner)` {#ccbnpcmissionsapi-assigned_for_owner}

调用已分配对应所属方。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.available_count -->
#### `CcbNpcMissionsApi.available_count(provider)` {#ccbnpcmissionsapi-available_count}

调用可用数量。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.claim_selected_reward -->
#### `CcbNpcMissionsApi.claim_selected_reward(provider, owner)` {#ccbnpcmissionsapi-claim_selected_reward}

调用claim 选中的 reward。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.clear_selected -->
#### `CcbNpcMissionsApi.clear_selected(provider, owner)` {#ccbnpcmissionsapi-clear_selected}

移除或清除选中的。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.fail_selected -->
#### `CcbNpcMissionsApi.fail_selected(provider, owner)` {#ccbnpcmissionsapi-fail_selected}

调用失败选中的。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.offer -->
#### `CcbNpcMissionsApi.offer(provider, mission)` {#ccbnpcmissionsapi-offer}

调用提供。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `mission`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 任务句柄或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.open_selected_reward_trade -->
#### `CcbNpcMissionsApi.open_selected_reward_trade(provider, owner)` {#ccbnpcmissionsapi-open_selected_reward_trade}

调用打开选中的 reward 交易。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.select -->
#### `CcbNpcMissionsApi.select(provider, token)` {#ccbnpcmissionsapi-select}

调用`select`。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_condition -->
#### `CcbNpcMissionsApi.selected_condition(provider, owner, predicate)` {#ccbnpcmissionsapi-selected_condition}

调用选中的条件。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `predicate`（<code>CcbNpcSelectedMissionPredicate</code>）— 指定条件。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_generic_rewards -->
#### `CcbNpcMissionsApi.selected_has_generic_rewards(provider)` {#ccbnpcmissionsapi-selected_has_generic_rewards}

调用选中的是否拥有 generic rewards。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_goal -->
#### `CcbNpcMissionsApi.selected_has_goal(provider, goal)` {#ccbnpcmissionsapi-selected_has_goal}

调用选中的是否拥有目标。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `goal`（<code>CcbNpcMissionGoal</code>）— 指定目标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.state -->
#### `CcbNpcMissionsApi.state(provider)` {#ccbnpcmissionsapi-state}

调用状态。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMissionsApi.succeed_selected -->
#### `CcbNpcMissionsApi.succeed_selected(provider, owner, force)` {#ccbnpcmissionsapi-succeed_selected}

调用成功选中的。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `force`（<code>boolean</code>，可选）— 是否开启强制。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcMedicalApi

<!-- ccb-lua-class:CcbNpcMedicalApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18106)

`NpcMedical`相关接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbNpcMedicalApi.open_bionic_service -->
#### `CcbNpcMedicalApi.open_bionic_service(provider, operation, patient)` {#ccbnpcmedicalapi-open_bionic_service}

调用打开仿生插件 service。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `operation`（<code>&#x27;install&#x27;|&#x27;remove&#x27;</code>）— 指定操作。
    - `patient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `patient`的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMedicalApi.provide_aid -->
#### `CcbNpcMedicalApi.provide_aid(provider, patient, level, include_allies)` {#ccbnpcmedicalapi-provide_aid}

调用provide 辅助工具。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `patient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `patient`的临时句柄。
    - `level`（<code>&#x27;basic&#x27;|&#x27;advanced&#x27;</code>，可选）— 指定等级。
    - `include_allies`（<code>boolean</code>，可选）— 是否开启包含 allies。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcMedicalApi.repair_bionic_limbs -->
#### `CcbNpcMedicalApi.repair_bionic_limbs(provider, patient)` {#ccbnpcmedicalapi-repair_bionic_limbs}

调用修理仿生插件 limbs。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `patient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `patient`的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcTrainingApi

<!-- ccb-lua-class:CcbNpcTrainingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18150)

NPC 训练相关接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbNpcTrainingApi.offerings -->
#### `CcbNpcTrainingApi.offerings(teacher, student)` {#ccbnpctrainingapi-offerings}

调用`offerings`。

- **参数**
    - `teacher`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `teacher`的临时句柄。
    - `student`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 学员的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcTrainingApi.start -->
#### `CcbNpcTrainingApi.start(teacher, students, subject)` {#ccbnpctrainingapi-start}

调用开始。

- **参数**
    - `teacher`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `teacher`的临时句柄。
    - `students`（<code>GameHandle[]</code>）— `students`列表。
    - `subject`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— `subject`的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcTrainingApi.start_selected -->
#### `CcbNpcTrainingApi.start_selected(provider, student, mode)` {#ccbnpctrainingapi-start_selected}

调用开始选中的。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `student`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 学员的临时句柄。
    - `mode`（<code>&#x27;player&#x27;|&#x27;seminar&#x27;|&#x27;npc&#x27;</code>）— 指定模式。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbNpcGroomingApi

<!-- ccb-lua-class:CcbNpcGroomingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18124)

`NpcGrooming`相关接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbNpcGroomingApi.open_style -->
#### `CcbNpcGroomingApi.open_style(provider, client, area)` {#ccbnpcgroomingapi-open_style}

调用打开 style。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `client`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `client`的临时句柄。
    - `area`（<code>&#x27;hair&#x27;|&#x27;beard&#x27;</code>）— 指定区域。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNpcGroomingApi.provide -->
#### `CcbNpcGroomingApi.provide(provider, client, service)` {#ccbnpcgroomingapi-provide}

调用`provide`。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供方的临时句柄。
    - `client`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `client`的临时句柄。
    - `service`（<code>&#x27;haircut&#x27;|&#x27;shave&#x27;</code>）— 指定`service`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbFactionsApi

<!-- ccb-lua-class:CcbFactionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17201)

派系相关接口集合。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbFactionsApi.food -->
#### `ccb.services.factions.food(id, options)` {#ccbfactionsapi-food}

调用食物。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `options`（[<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.for_character -->
#### `ccb.services.factions.for_character(character)` {#ccbfactionsapi-for_character}

调用对应角色。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.get -->
#### `ccb.services.factions.get(id)` {#ccbfactionsapi-get}

调用读取。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.list -->
#### `ccb.services.factions.list(options)` {#ccbfactionsapi-list}

列出当前条目。

- **参数**
    - `options`（[<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.members -->
#### `ccb.services.factions.members(id, options)` {#ccbfactionsapi-members}

调用成员。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `options`（[<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.modify_food -->
#### `ccb.services.factions.modify_food(id, kcal)` {#ccbfactionsapi-modify_food}

调整食物。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `kcal`（<code>integer</code>）— 千卡的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.modify_reputation -->
#### `ccb.services.factions.modify_reputation(id, deltas)` {#ccbfactionsapi-modify_reputation}

调整`reputation`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `deltas`（<code>table&lt;string, integer&gt;</code>）— 变化量键值表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.modify_resources -->
#### `ccb.services.factions.modify_resources(id, deltas)` {#ccbfactionsapi-modify_resources}

调整资源。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `deltas`（<code>table&lt;string, integer&gt;</code>）— 变化量键值表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.relationship -->
#### `ccb.services.factions.relationship(id, target)` {#ccbfactionsapi-relationship}

调用关系。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `target`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标对象或位置。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.relationships -->
#### `ccb.services.factions.relationships(id, options)` {#ccbfactionsapi-relationships}

调用`relationships`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `options`（[<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.rename -->
#### `ccb.services.factions.rename(id, name)` {#ccbfactionsapi-rename}

调用重命名。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.set_known -->
#### `ccb.services.factions.set_known(id, known)` {#ccbfactionsapi-set_known}

设置已知。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `known`（<code>boolean</code>）— 是否开启已知。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.set_policy -->
#### `ccb.services.factions.set_policy(id, options)` {#ccbfactionsapi-set_policy}

设置策略。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `options`（[<code>CcbFactionPolicyOptions</code>](#ccbfactionpolicyoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.set_relationship -->
#### `ccb.services.factions.set_relationship(id, target, options)` {#ccbfactionsapi-set_relationship}

设置关系。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `target`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标对象或位置。
    - `options`（[<code>CcbFactionRelationshipOptions</code>](#ccbfactionrelationshipoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFactionsApi.set_reputation -->
#### `ccb.services.factions.set_reputation(id, values)` {#ccbfactionsapi-set_reputation}

设置`reputation`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `values`（<code>table&lt;string, integer&gt;</code>）— 数值键值表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbFollowersApi

<!-- ccb-lua-class:CcbFollowersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16304)

随从相关接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbFollowersApi.add -->
#### `ccb.services.followers.add(npc)` {#ccbfollowersapi-add}

调用添加。

- **参数**
    - `npc`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标 NPC 句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFollowersApi.list -->
#### `ccb.services.followers.list()` {#ccbfollowersapi-list}

列出当前条目。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbFollowersApi.remove -->
#### `ccb.services.followers.remove(npc)` {#ccbfollowersapi-remove}

调用移除。

- **参数**
    - `npc`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标 NPC 句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampsApi

<!-- ccb-lua-class:CcbCampsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14509)

营地相关接口集合。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>resources</code> | [<code>CcbCampResourcesApi</code>](#ccbcampresourcesapi) | 对应资源的配置项。 |
| <code>food</code> | [<code>CcbCampFoodApi</code>](#ccbcampfoodapi) | 对应食物的配置项。 |
| <code>inventory</code> | [<code>CcbCampInventoryApi</code>](#ccbcampinventoryapi) | 对应背包的配置项。 |
| <code>tasks</code> | [<code>CcbCampTasksApi</code>](#ccbcamptasksapi) | 对应任务的配置项。 |
| <code>expansions</code> | [<code>CcbCampExpansionsApi</code>](#ccbcampexpansionsapi) | 对应`expansions`的配置项。 |

**函数与方法 (10):**

<!-- ccb-lua-function:CcbCampsApi.assign_worker -->
#### `ccb.services.camps.assign_worker(camp, manager, worker)` {#ccbcampsapi-assign_worker}

调用分配成员。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.create -->
#### `ccb.services.camps.create(owner_faction, manager, omt_position, name, options)` {#ccbcampsapi-create}

调用创建。

- **参数**
    - `owner_faction`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 所属方派系的游戏 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `omt_position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— omt 坐标。
    - `name`（<code>string</code>）— 名称。
    - `options`（[<code>CcbCampCreateOptions</code>](#ccbcampcreateoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.get -->
#### `ccb.services.camps.get(camp, manager)` {#ccbcampsapi-get}

调用读取。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.has_player_owned_camp -->
#### `ccb.services.camps.has_player_owned_camp()` {#ccbcampsapi-has_player_owned_camp}

判断是否拥有玩家 owned 营地。

- **参数**
    - 无需传参
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.list -->
#### `ccb.services.camps.list(center, options)` {#ccbcampsapi-list}

列出当前条目。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `options`（[<code>CcbCampListOptions</code>](#ccbcamplistoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.recall_worker -->
#### `ccb.services.camps.recall_worker(camp, manager, worker)` {#ccbcampsapi-recall_worker}

调用recall 成员。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.remove -->
#### `ccb.services.camps.remove(camp, manager)` {#ccbcampsapi-remove}

调用移除。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.rename -->
#### `ccb.services.camps.rename(camp, manager, name)` {#ccbcampsapi-rename}

调用重命名。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.set_board_position -->
#### `ccb.services.camps.set_board_position(camp, manager, position)` {#ccbcampsapi-set_board_position}

设置board 坐标。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampsApi.set_owner -->
#### `ccb.services.camps.set_owner(camp, manager, owner)` {#ccbcampsapi-set_owner}

设置所属方。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `owner`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 所属方的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampExpansionsApi

<!-- ccb-lua-class:CcbCampExpansionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14433</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14433)

营地 expansions相关接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbCampExpansionsApi.create -->
#### `CcbCampExpansionsApi.create(camp, manager, position, type, name)` {#ccbcampexpansionsapi-create}

调用创建。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `type`（<code>string</code>）— 类型的名称或 ID。
    - `name`（<code>string</code>）— 名称。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampExpansionsApi.get -->
#### `CcbCampExpansionsApi.get(camp, manager, token)` {#ccbcampexpansionsapi-get}

调用读取。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `token`（[<code>CampExpansionToken</code>](#campexpansiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampExpansionsApi.list -->
#### `CcbCampExpansionsApi.list(camp, manager, options)` {#ccbcampexpansionsapi-list}

列出当前条目。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `options`（[<code>CcbCampExpansionPageOptions</code>](#ccbcampexpansionpageoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampExpansionsApi.remove -->
#### `CcbCampExpansionsApi.remove(camp, manager, token)` {#ccbcampexpansionsapi-remove}

调用移除。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `token`（[<code>CampExpansionToken</code>](#campexpansiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampFoodApi

<!-- ccb-lua-class:CcbCampFoodApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14123)

营地食物相关接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbCampFoodApi.add -->
#### `CcbCampFoodApi.add(camp, manager, kcal)` {#ccbcampfoodapi-add}

调用添加。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `kcal`（<code>integer</code>）— 千卡的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampFoodApi.consume -->
#### `CcbCampFoodApi.consume(camp, manager, kcal)` {#ccbcampfoodapi-consume}

调用消耗。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `kcal`（<code>integer</code>）— 千卡的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampInventoryApi

<!-- ccb-lua-class:CcbCampInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14476)

营地背包相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbCampInventoryApi.storage_tiles -->
#### `CcbCampInventoryApi.storage_tiles(camp, manager, options)` {#ccbcampinventoryapi-storage_tiles}

调用存储方格。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `options`（<code>table&lt;string, integer&gt;</code>，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampResourcesApi

<!-- ccb-lua-class:CcbCampResourcesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14085)

营地资源相关接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbCampResourcesApi.add -->
#### `CcbCampResourcesApi.add(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-add}

调用添加。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `resource_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 资源 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampResourcesApi.adjust -->
#### `CcbCampResourcesApi.adjust(camp, manager, changes)` {#ccbcampresourcesapi-adjust}

调用调整。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `changes`（<code>CcbCampResourceChange[]</code>）— 变更内容列表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampResourcesApi.consume -->
#### `CcbCampResourcesApi.consume(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-consume}

调用消耗。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `resource_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 资源 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampResourcesApi.snapshot -->
#### `CcbCampResourcesApi.snapshot(camp, manager, options)` {#ccbcampresourcesapi-snapshot}

读取当前状态快照。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `options`（<code>table&lt;string, integer&gt;</code>，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCampTasksApi

<!-- ccb-lua-class:CcbCampTasksApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14323)

营地任务相关接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbCampTasksApi.cancel -->
#### `CcbCampTasksApi.cancel(camp, manager, worker, token)` {#ccbcamptasksapi-cancel}

调用取消。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.claim -->
#### `CcbCampTasksApi.claim(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-claim}

调用`claim`。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 指定令牌。
    - `destination_holder`（[<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder)）— 指定目标位置持有者。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.complete -->
#### `CcbCampTasksApi.complete(camp, manager, worker, token)` {#ccbcamptasksapi-complete}

调用完成。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.create -->
#### `CcbCampTasksApi.create(camp, manager, worker, kind, descriptor)` {#ccbcamptasksapi-create}

调用创建。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `kind`（<code>CcbCampTaskKind</code>）— 指定类型。
    - `descriptor`（<code>CcbCampResourceWorkDescriptor|CcbCampRecipeWorkDescriptor|CcbCampUpgradeWorkDescriptor</code>，可选）— 描述配置表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.get -->
#### `CcbCampTasksApi.get(camp, manager, worker, token)` {#ccbcamptasksapi-get}

调用读取。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.page -->
#### `CcbCampTasksApi.page(camp, manager, worker, options)` {#ccbcamptasksapi-page}

调用分页。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `options`（<code>table&lt;string, integer&gt;</code>，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.recall -->
#### `CcbCampTasksApi.recall(camp, manager, worker, token)` {#ccbcamptasksapi-recall}

调用`recall`。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.resolve -->
#### `CcbCampTasksApi.resolve(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-resolve}

调用`resolve`。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 指定令牌。
    - `destination_holder`（[<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder)，可选）— 指定目标位置持有者。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.retry -->
#### `CcbCampTasksApi.retry(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-retry}

调用`retry`。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 指定令牌。
    - `destination_holder`（[<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder)）— 指定目标位置持有者。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCampTasksApi.start -->
#### `CcbCampTasksApi.start(camp, manager, worker, token, requests_or_duration, duration_turns)` {#ccbcamptasksapi-start}

调用开始。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 营地句柄或 ID。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责人的临时句柄。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 成员的临时句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 指定令牌。
    - `requests_or_duration`（<code>CcbCampRecipeItemRequest[]|integer</code>，可选）— 指定requests or 时长。
    - `duration_turns`（<code>integer</code>，可选）— 时长回合数（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMissionsApi

<!-- ccb-lua-class:CcbMissionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16885</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16885)

任务相关接口集合。

**函数与方法 (21):**

<!-- ccb-lua-function:CcbMissionsApi.abandon -->
#### `ccb.services.missions.abandon(owner, token)` {#ccbmissionsapi-abandon}

调用`abandon`。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.active -->
#### `ccb.services.missions.active(owner, options)` {#ccbmissionsapi-active}

调用启用。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `options`（[<code>CcbMissionActiveOptions</code>](#ccbmissionactiveoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbMissionActivePage</code>](#ccbmissionactivepage)。

<!-- ccb-lua-function:CcbMissionsApi.assign -->
#### `ccb.services.missions.assign(owner, token)` {#ccbmissionsapi-assign}

调用分配。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.cancel -->
#### `ccb.services.missions.cancel(token)` {#ccbmissionsapi-cancel}

调用取消。

- **参数**
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.complete -->
#### `ccb.services.missions.complete(owner, token, force)` {#ccbmissionsapi-complete}

调用完成。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
    - `force`（<code>boolean</code>，可选）— 是否开启强制。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.definition -->
#### `ccb.services.missions.definition(id)` {#ccbmissionsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbMissionsApi.definitions -->
#### `ccb.services.missions.definitions(options)` {#ccbmissionsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbMissionQueryOptions</code>](#ccbmissionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbMissionsApi.fail -->
#### `ccb.services.missions.fail(owner, token)` {#ccbmissionsapi-fail}

调用失败。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.finish -->
#### `ccb.services.missions.finish(owner, token)` {#ccbmissionsapi-finish}

调用完成。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.get -->
#### `ccb.services.missions.get(token)` {#ccbmissionsapi-get}

调用读取。

- **参数**
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.has_active -->
#### `ccb.services.missions.has_active(owner, id)` {#ccbmissionsapi-has_active}

判断是否拥有启用。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.is_complete -->
#### `ccb.services.missions.is_complete(owner, token, npc_id)` {#ccbmissionsapi-is_complete}

检查是否处于完成状态。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
    - `npc_id`（<code>integer</code>，可选）— `npc_id`的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.list -->
#### `ccb.services.missions.list(owner, options)` {#ccbmissionsapi-list}

列出当前条目。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `options`（[<code>CcbMissionQueryOptions</code>](#ccbmissionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbMissionPage</code>](#ccbmissionpage)。

<!-- ccb-lua-function:CcbMissionsApi.random_definition -->
#### `ccb.services.missions.random_definition(origin, position)` {#ccbmissionsapi-random_definition}

调用随机定义。

- **参数**
    - `origin`（[<code>GameEnum</code>](entrypoint-and-core.md#gameenum)）— 起点坐标。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.reserve -->
#### `ccb.services.missions.reserve(id, npc_id)` {#ccbmissionsapi-reserve}

调用`reserve`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `npc_id`（<code>integer</code>，可选）— `npc_id`的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.reserve_random -->
#### `ccb.services.missions.reserve_random(origin, position, npc_id)` {#ccbmissionsapi-reserve_random}

调用reserve 随机。

- **参数**
    - `origin`（[<code>GameEnum</code>](entrypoint-and-core.md#gameenum)）— 起点坐标。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `npc_id`（<code>integer</code>，可选）— `npc_id`的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.select -->
#### `ccb.services.missions.select(owner, token)` {#ccbmissionsapi-select}

调用`select`。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.selected -->
#### `ccb.services.missions.selected(owner)` {#ccbmissionsapi-selected}

调用选中的。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.set_deadline -->
#### `ccb.services.missions.set_deadline(token, deadline)` {#ccbmissionsapi-set_deadline}

设置截止时间。

- **参数**
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
    - `deadline`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)，可选）— 截止时间的游戏时刻。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.set_target -->
#### `ccb.services.missions.set_target(owner, token, position)` {#ccbmissionsapi-set_target}

设置目标。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMissionsApi.step_complete -->
#### `ccb.services.missions.step_complete(owner, token, step)` {#ccbmissionsapi-step_complete}

调用步骤完成。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 指定令牌。
    - `step`（<code>integer</code>）— 步骤的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformInteractionApi

<!-- ccb-lua-class:CcbPlatformInteractionApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13464</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13464)

平台交互相关接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbPlatformInteractionApi.choose -->
#### `ccb.services.interaction.choose(entries, options)` {#ccbplatforminteractionapi-choose}

调用选择。

- **参数**
    - `entries`（<code>CcbPlatformInteractionChoice[]</code>）— 条目列表。
    - `options`（[<code>CcbPlatformInteractionChoiceOptions</code>](#ccbplatforminteractionchoiceoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbPlatformInteractionChoiceResult</code>](#ccbplatforminteractionchoiceresult)。

<!-- ccb-lua-function:CcbPlatformInteractionApi.confirm -->
#### `ccb.services.interaction.confirm(message)` {#ccbplatforminteractionapi-confirm}

调用确认。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_number -->
#### `ccb.services.interaction.input_number(description, default_value)` {#ccbplatforminteractionapi-input_number}

调用输入数值。

- **参数**
    - `description`（<code>string</code>）— 说明的名称或 ID。
    - `default_value`（<code>integer</code>）— 默认值（数值）。
- **返回值**
    - 返回 [<code>PlatformInteractionNumberInputResult</code>](state-tasks-presentation.md#platforminteractionnumberinputresult)。

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_text -->
#### `ccb.services.interaction.input_text(title, options)` {#ccbplatforminteractionapi-input_text}

调用输入文本。

- **参数**
    - `title`（<code>string|fun():string</code>）— 指定标题。
    - `options`（[<code>PlatformInteractionTextInputOptions</code>](state-tasks-presentation.md#platforminteractiontextinputoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>PlatformInteractionTextInputResult</code>](state-tasks-presentation.md#platforminteractiontextinputresult)。

### CcbPlatformLoreApi

<!-- ccb-lua-class:CcbPlatformLoreApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7648)

平台背景故事相关接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbPlatformLoreApi.known_snippets -->
#### `ccb.services.lore.known_snippets()` {#ccbplatformloreapi-known_snippets}

调用已知文本片段。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformLoreApi.knows_snippet -->
#### `ccb.services.lore.knows_snippet(id)` {#ccbplatformloreapi-knows_snippet}

调用knows 文本片段。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformLoreApi.remember_snippet -->
#### `ccb.services.lore.remember_snippet(id)` {#ccbplatformloreapi-remember_snippet}

调用remember 文本片段。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回布尔值（`true` / `false`）。

### CcbPlatformSnippetsApi

<!-- ccb-lua-class:CcbPlatformSnippetsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7752</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7752)

平台文本片段相关接口集合。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbPlatformSnippetsApi.expand -->
#### `ccb.services.snippets.expand(text)` {#ccbplatformsnippetsapi-expand}

调用展开。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.get -->
#### `ccb.services.snippets.get(id)` {#ccbplatformsnippetsapi-get}

调用读取。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has -->
#### `ccb.services.snippets.has(id)` {#ccbplatformsnippetsapi-has}

调用是否拥有。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has_category -->
#### `ccb.services.snippets.has_category(category)` {#ccbplatformsnippetsapi-has_category}

判断是否拥有分类。

- **参数**
    - `category`（<code>string</code>）— 分类的名称或 ID。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_expand -->
#### `ccb.services.snippets.native_expand(text)` {#ccbplatformsnippetsapi-native_expand}

调用原生展开。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random -->
#### `ccb.services.snippets.native_random(category)` {#ccbplatformsnippetsapi-native_random}

调用原生随机。

- **参数**
    - `category`（<code>string</code>）— 分类的名称或 ID。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random_id -->
#### `ccb.services.snippets.native_random_id(category)` {#ccbplatformsnippetsapi-native_random_id}

调用原生随机 ID。

- **参数**
    - `category`（<code>string</code>）— 分类的名称或 ID。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random -->
#### `ccb.services.snippets.random(category)` {#ccbplatformsnippetsapi-random}

调用随机。

- **参数**
    - `category`（<code>string</code>）— 分类的名称或 ID。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random_named -->
#### `ccb.services.snippets.random_named(category)` {#ccbplatformsnippetsapi-random_named}

调用随机 named。

- **参数**
    - `category`（<code>string</code>）— 分类的名称或 ID。
- **返回值**
    - 返回 `any` 对象。

### CcbPlatformTextApi

<!-- ccb-lua-class:CcbPlatformTextApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7787)

平台文本相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformTextApi.expand_for -->
#### `ccb.services.text.expand_for(text, speaker_handle, interlocutor_handle, item_id, context, fallback_to_avatar)` {#ccbplatformtextapi-expand_for}

调用展开对应。

- **参数**
    - `text`（<code>string</code>）— 要显示或处理的文本。
    - `speaker_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 目标对象的临时句柄。
    - `interlocutor_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 目标对象的临时句柄。
    - `item_id`（<code>string</code>，可选）— 物品 ID。
    - `context`（<code>table&lt;string,any&gt;</code>，可选）— 翻译上下文标签，用于区分同词不同义。
    - `fallback_to_avatar`（<code>boolean</code>，可选）— 是否开启默认值到主角。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CampBlueprintNeeds

<!-- ccb-lua-class:CampBlueprintNeeds -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2039</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2039)

营地蓝图生理需求相关数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>duration_moves?</code> | <code>integer</code> | 时长耗时的数值。 |
| <code>skills?</code> | <code>table&lt;string, integer&gt;</code> | 技能键值表。 |
| <code>components?</code> | <code>RecipeComponentAlternative[][]</code> | 材料列表。 |
| <code>tools?</code> | <code>RecipeToolAlternative[][]</code> | 工具列表。 |
| <code>qualities?</code> | <code>RequirementQualityAlternative[][]</code> | 工具品质列表。 |

### CampBlueprintOptions

<!-- ccb-lua-class:CampBlueprintOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2046)

配置营地蓝图时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>update</code> | <code>string</code> | 更新的名称或 ID。 |
| <code>name?</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>resources?</code> | <code>string[]</code> | 资源列表。 |
| <code>provides?</code> | <code>CampBlueprintToken[]</code> | `provides`列表。 |
| <code>requires?</code> | <code>CampBlueprintToken[]</code> | 需要列表。 |
| <code>excludes?</code> | <code>CampBlueprintToken[]</code> | `excludes`列表。 |
| <code>parameter_labels?</code> | <code>table&lt;string, table&lt;string, string&#124;LocalizedText&gt;&gt;</code> | `parameter_labels`键值表。 |
| <code>needs?</code> | [<code>CampBlueprintNeeds</code>](#campblueprintneeds) | 对应生理需求的配置项。 |
| <code>check_needs?</code> | <code>boolean</code> | 是否开启检查生理需求。 |

### CampBlueprintToken

<!-- ccb-lua-class:CampBlueprintToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2035</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2035)

营地蓝图令牌相关数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>amount?</code> | <code>integer</code> | 数量或变化量。 |

### CampExpansionToken

<!-- ccb-lua-class:CampExpansionToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14138</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14138)

营地扩建令牌相关数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>expansion_id</code> | <code>integer</code> | 扩建 ID的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>camp_stable_id</code> | <code>integer</code> | 营地稳定 ID的数值。 |
| <code>camp_identity_generation</code> | <code>integer</code> | 营地 identity 世代的数值。 |
| <code>owner_faction</code> | <code>string</code> | 所属方派系的名称或 ID。 |
| <code>is_valid</code> | <code>fun(self: CampExpansionToken): boolean</code> | 是否是否有效回调函数。 |

### CampMigrationOptions

<!-- ccb-lua-class:CampMigrationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8093)

配置营地迁移时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>faction</code> | <code>string</code> | 派系的名称或 ID。 |

### CampTaskToken

<!-- ccb-lua-class:CampTaskToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14273)

营地任务令牌相关数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | 任务 ID的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>camp_stable_id</code> | <code>integer</code> | 营地稳定 ID的数值。 |
| <code>camp_identity_generation</code> | <code>integer</code> | 营地 identity 世代的数值。 |
| <code>manager_stable_id</code> | <code>integer</code> | 负责人稳定 ID的数值。 |
| <code>worker_stable_id</code> | <code>integer</code> | 成员稳定 ID的数值。 |
| <code>manager_identity_generation</code> | <code>integer</code> | 负责人 identity 世代的数值。 |
| <code>worker_identity_generation</code> | <code>integer</code> | 成员 identity 世代的数值。 |
| <code>is_valid</code> | <code>fun(self: CampTaskToken): boolean</code> | 是否是否有效回调函数。 |

### CcbCampCreateOptions

<!-- ccb-lua-class:CcbCampCreateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14517</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14517)

配置ccb 营地创建时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 类型的名称或 ID。 |

### CcbCampExpansionDirection

<!-- ccb-lua-class:CcbCampExpansionDirection -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14402)

用于描述营地扩建方向的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>integer</code> | 横坐标。 |
| <code>y</code> | <code>integer</code> | 纵坐标。 |

### CcbCampExpansionPage

<!-- ccb-lua-class:CcbCampExpansionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14423</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14423)

ccb 营地扩建的分页查询结果。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 营地的临时句柄。 |
| <code>items</code> | <code>CcbCampExpansionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 是否开启完成。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampExpansionPageOptions

<!-- ccb-lua-class:CcbCampExpansionPageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14419)

配置ccb 营地扩建分页时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbCampExpansionSnapshot

<!-- ccb-lua-class:CcbCampExpansionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14406)

ccb 营地扩建的只读状态快照。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | [<code>CampExpansionToken</code>](#campexpansiontoken) | 对应令牌的配置项。 |
| <code>expansion_id</code> | <code>integer</code> | 扩建 ID的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 营地的临时句柄。 |
| <code>camp_stable_id</code> | <code>integer</code> | 营地稳定 ID的数值。 |
| <code>direction</code> | [<code>CcbCampExpansionDirection</code>](#ccbcampexpansiondirection) | 对应方向的配置项。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>type</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 所属方的游戏 ID。 |
| <code>work_in_progress</code> | <code>boolean</code> | 是否开启work 内进度。 |

### CcbCampFoodMutation

<!-- ccb-lua-class:CcbCampFoodMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14114</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14114)

用于描述营地食物突变的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 营地的临时句柄。 |
| <code>before_kcal</code> | <code>integer</code> | 之前千卡的数值。 |
| <code>after_kcal</code> | <code>integer</code> | 之后千卡的数值。 |
| <code>amount_kcal</code> | <code>integer</code> | 数量千卡的数值。 |
| <code>added</code> | <code>boolean</code> | 是否开启`added`。 |
| <code>consumed</code> | <code>boolean</code> | 是否开启`consumed`。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |

### CcbCampFoodSnapshot

<!-- ccb-lua-class:CcbCampFoodSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14069)

ccb 营地食物的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kcal</code> | <code>integer</code> | 千卡的数值。 |
| <code>consumes_food</code> | <code>boolean</code> | 是否开启consumes 食物。 |

### CcbCampListOptions

<!-- ccb-lua-class:CcbCampListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14485)

配置ccb 营地列表时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius_omt?</code> | <code>integer</code> | 半径 omt的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbCampListPage

<!-- ccb-lua-class:CcbCampListPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14501</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14501)

ccb 营地列表的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbCampSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>center</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 中心的地图坐标。 |
| <code>radius_omt</code> | <code>integer</code> | 半径 omt的数值。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>complete</code> | <code>boolean</code> | 是否开启完成。 |

### CcbCampRecipeEscrowItemSnapshot

<!-- ccb-lua-class:CcbCampRecipeEscrowItemSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14249</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14249)

ccb 营地配方 escrow 物品的只读状态快照。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>uid</code> | <code>integer</code> | 唯一编号的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>charges</code> | <code>integer</code> | 充能次数（数值）。 |
| <code>tool</code> | <code>boolean</code> | 是否开启工具。 |
| <code>valid</code> | <code>boolean</code> | 控制是否有效。 |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | 物品键值表。 |
| <code>error?</code> | <code>string</code> | 操作失败时的错误信息表（含 `code` 和 `message`）。 |
| <code>source_holder</code> | [<code>CcbCampRecipeHolderSnapshot</code>](#ccbcamprecipeholdersnapshot) | 对应来源持有者的配置项。 |

### CcbCampRecipeEscrowPage

<!-- ccb-lua-class:CcbCampRecipeEscrowPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14259</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14259)

ccb 营地配方 escrow的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbCampRecipeEscrowItemSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>complete</code> | <code>boolean</code> | 是否开启完成。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampRecipeHolder

<!-- ccb-lua-class:CcbCampRecipeHolder -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14163)

用于描述营地配方持有者的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | 对应类型的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | 对应槽位的配置项。 |

### CcbCampRecipeHolderSnapshot

<!-- ccb-lua-class:CcbCampRecipeHolderSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14243</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14243)

ccb 营地配方持有者的只读状态快照。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | 对应类型的配置项。 |
| <code>character_id</code> | <code>integer</code> | 角色 ID的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | 对应槽位的配置项。 |

### CcbCampRecipeItemRequest

<!-- ccb-lua-class:CcbCampRecipeItemRequest -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14237</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14237)

用于描述营地配方物品请求的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 物品的临时句柄。 |
| <code>source_holder</code> | [<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder) | 对应来源持有者的配置项。 |
| <code>quantity</code> | <code>integer</code> | 数量（数值）。 |
| <code>tool</code> | <code>boolean</code> | 是否开启工具。 |

### CcbCampRecipeWorkDescriptor

<!-- ccb-lua-class:CcbCampRecipeWorkDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14168</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14168)

用于描述营地配方 work 描述表的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>recipe_id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 配方 ID。 |
| <code>batch</code> | <code>integer</code> | 批量（数值）。 |
| <code>duration_turns</code> | <code>integer</code> | 时长回合数（数值）。 |
| <code>source_holders</code> | <code>CcbCampRecipeHolder[]</code> | 来源 holders列表。 |
| <code>destination_holder</code> | [<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder) | 对应目标位置持有者的配置项。 |

### CcbCampRecipeWorkSnapshot

<!-- ccb-lua-class:CcbCampRecipeWorkSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14205</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14205)

ccb 营地配方 work的只读状态快照。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>recipe_id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 配方 ID。 |
| <code>batch</code> | <code>integer</code> | 批量（数值）。 |
| <code>duration_turns</code> | <code>integer</code> | 时长回合数（数值）。 |
| <code>source_holders</code> | <code>CcbCampRecipeHolderSnapshot[]</code> | 来源 holders列表。 |
| <code>destination_holder</code> | [<code>CcbCampRecipeHolderSnapshot</code>](#ccbcamprecipeholdersnapshot) | 对应目标位置持有者的配置项。 |

### CcbCampResourceChange

<!-- ccb-lua-class:CcbCampResourceChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14065)

用于描述营地资源变更的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>delta</code> | <code>integer</code> | 变化量（数值）。 |

### CcbCampResourceEntry

<!-- ccb-lua-class:CcbCampResourceEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14059</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14059)

用于描述营地资源条目的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>ammo_id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 弹药 ID。 |
| <code>available</code> | <code>integer</code> | 可用的数值。 |
| <code>consumed</code> | <code>integer</code> | `consumed`的数值。 |

### CcbCampResourcePage

<!-- ccb-lua-class:CcbCampResourcePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14073</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14073)

ccb 营地资源的分页查询结果。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 营地的临时句柄。 |
| <code>resources</code> | <code>CcbCampResourceEntry[]</code> | 资源列表。 |
| <code>food</code> | [<code>CcbCampFoodSnapshot</code>](#ccbcampfoodsnapshot) | 对应食物的配置项。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 是否开启完成。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampResourceWorkChange

<!-- ccb-lua-class:CcbCampResourceWorkChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14152</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14152)

用于描述营地资源 work 变更的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>amount</code> | <code>integer</code> | 数量或变化量。 |

### CcbCampResourceWorkDescriptor

<!-- ccb-lua-class:CcbCampResourceWorkDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14156</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14156)

用于描述营地资源 work 描述表的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>resource_inputs?</code> | <code>CcbCampResourceWorkChange[]</code> | 资源 inputs列表。 |
| <code>resource_outputs?</code> | <code>CcbCampResourceWorkChange[]</code> | 资源 outputs列表。 |
| <code>food_input_kcal?</code> | <code>integer</code> | 食物输入千卡的数值。 |
| <code>food_output_kcal?</code> | <code>integer</code> | 食物输出千卡的数值。 |
| <code>duration_turns</code> | <code>integer</code> | 时长回合数（数值）。 |

### CcbCampSnapshot

<!-- ccb-lua-class:CcbCampSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14489)

ccb 营地的只读状态快照。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>stable_id</code> | <code>integer</code> | 稳定 ID的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>board_name</code> | <code>string</code> | board 名称。 |
| <code>valid</code> | <code>boolean</code> | 控制是否有效。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>board_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | board 坐标。 |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 所属方的游戏 ID。 |
| <code>assigned_worker_count</code> | <code>integer</code> | 已分配成员数量（数值）。 |

### CcbCampStorageTile

<!-- ccb-lua-class:CcbCampStorageTile -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14462)

用于描述营地存储方格的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>holder</code> | [<code>CcbItemHolder</code>](services-items.md#ccbitemholder) | 对应持有者的配置项。 |

### CcbCampStorageTilePage

<!-- ccb-lua-class:CcbCampStorageTilePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14465)

ccb 营地存储方格的分页查询结果。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 营地的临时句柄。 |
| <code>items</code> | <code>CcbCampStorageTile[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 是否开启完成。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |
| <code>page_api</code> | <code>string</code> | 分页 api的名称或 ID。 |

### CcbCampTaskPage

<!-- ccb-lua-class:CcbCampTaskPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14311</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14311)

ccb 营地任务的分页查询结果。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 营地的临时句柄。 |
| <code>manager</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 负责人的临时句柄。 |
| <code>worker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 成员的临时句柄。 |
| <code>tasks</code> | <code>CcbCampTaskSnapshot[]</code> | 任务列表。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 是否开启完成。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCampTaskReservation

<!-- ccb-lua-class:CcbCampTaskReservation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14267</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14267)

用于描述营地任务 reservation的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>resources</code> | <code>CcbCampResourceWorkChange[]</code> | 资源列表。 |
| <code>food_kcal</code> | <code>integer</code> | 食物千卡的数值。 |
| <code>active</code> | <code>boolean</code> | 当前是否处于启用状态。 |
| <code>discarded</code> | <code>boolean</code> | 是否开启`discarded`。 |

### CcbCampTaskSnapshot

<!-- ccb-lua-class:CcbCampTaskSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14286</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14286)

ccb 营地任务的只读状态快照。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>task_id</code> | <code>integer</code> | 任务 ID的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>camp</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 营地的临时句柄。 |
| <code>owner?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 所属方的游戏 ID。 |
| <code>manager</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 负责人的临时句柄。 |
| <code>worker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 成员的临时句柄。 |
| <code>kind</code> | <code>CcbCampTaskKind</code> | 对应类型的配置项。 |
| <code>parameter_schema</code> | <code>string</code> | `parameter_schema`的名称或 ID。 |
| <code>resource_work?</code> | [<code>CcbCampResourceWorkDescriptor</code>](#ccbcampresourceworkdescriptor) | 对应资源 work的配置项。 |
| <code>recipe_work?</code> | [<code>CcbCampRecipeWorkSnapshot</code>](#ccbcamprecipeworksnapshot) | 对应配方 work的配置项。 |
| <code>upgrade_work?</code> | [<code>CcbCampUpgradeWorkSnapshot</code>](#ccbcampupgradeworksnapshot) | 对应升级 work的配置项。 |
| <code>recipe_escrow?</code> | [<code>CcbCampRecipeEscrowPage</code>](#ccbcamprecipeescrowpage) | 对应配方 escrow的配置项。 |
| <code>recipe_commit_marker</code> | <code>integer</code> | 配方提交 marker的数值。 |
| <code>upgrade_commit_marker</code> | <code>integer</code> | 升级提交 marker的数值。 |
| <code>upgrade_applying_marker</code> | <code>integer</code> | 升级 applying marker的数值。 |
| <code>recipe_recovery_required</code> | <code>boolean</code> | 是否开启配方 recovery 必填。 |
| <code>reservation</code> | [<code>CcbCampTaskReservation</code>](#ccbcamptaskreservation) | 对应`reservation`的配置项。 |
| <code>state</code> | <code>CcbCampTaskState</code> | 对应状态的配置项。 |
| <code>started_at</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | started 位置的游戏时刻。 |
| <code>due_at</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 到期位置的游戏时刻。 |
| <code>finished_at?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | finished 位置的游戏时刻。 |
| <code>reservation_active</code> | <code>boolean</code> | 是否开启reservation 启用。 |
| <code>token?</code> | [<code>CampTaskToken</code>](#camptasktoken) | 对应令牌的配置项。 |

### CcbCampUpgradeCoreTarget

<!-- ccb-lua-class:CcbCampUpgradeCoreTarget -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14181</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14181)

用于描述营地升级 core 目标的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | 对应类型的配置项。 |
| <code>generation</code> | <code>integer</code> | 世代的数值。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>terrain</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | 对应地图生成参数的配置项。 |

### CcbCampUpgradeCoreTargetSnapshot

<!-- ccb-lua-class:CcbCampUpgradeCoreTargetSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14212)

ccb 营地升级 core 目标的只读状态快照。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;camp_core&#x27;</code> | 对应类型的配置项。 |
| <code>generation</code> | <code>integer</code> | 世代的数值。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>terrain</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | 对应地图生成参数的配置项。 |

### CcbCampUpgradeExpansionTarget

<!-- ccb-lua-class:CcbCampUpgradeExpansionTarget -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14188</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14188)

用于描述营地升级扩建目标的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | 对应类型的配置项。 |
| <code>expansion</code> | [<code>CampExpansionToken</code>](#campexpansiontoken) | 对应扩建的配置项。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>terrain</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | 对应地图生成参数的配置项。 |

### CcbCampUpgradeExpansionTargetSnapshot

<!-- ccb-lua-class:CcbCampUpgradeExpansionTargetSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14219</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14219)

ccb 营地升级扩建目标的只读状态快照。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;expansion&#x27;</code> | 对应类型的配置项。 |
| <code>expansion_id</code> | <code>integer</code> | 扩建 ID的数值。 |
| <code>expansion_generation</code> | <code>integer</code> | 扩建世代的数值。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>terrain</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>mapgen_args</code> | <code>CcbCampUpgradeMapgenArguments</code> | 对应地图生成参数的配置项。 |

### CcbCampUpgradeMapgenArgument

<!-- ccb-lua-class:CcbCampUpgradeMapgenArgument -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14175)

用于描述营地升级地图生成参数的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;int&#x27;&#124;&#x27;bool&#x27;&#124;&#x27;string&#x27;</code> | 对应类型的配置项。 |
| <code>value</code> | <code>integer&#124;boolean&#124;string</code> | 操作成功时返回的具体结果数据。 |

### CcbCampUpgradeWorkDescriptor

<!-- ccb-lua-class:CcbCampUpgradeWorkDescriptor -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14197</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14197)

用于描述营地升级 work 描述表的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>upgrade_id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 升级 ID。 |
| <code>blueprint_id</code> | <code>string</code> | 蓝图 ID。 |
| <code>target</code> | <code>CcbCampUpgradeTarget</code> | 对应目标的配置项。 |
| <code>duration_turns</code> | <code>integer</code> | 时长回合数（数值）。 |
| <code>source_holders</code> | <code>CcbCampRecipeHolder[]</code> | 来源 holders列表。 |
| <code>destination_holder</code> | [<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder) | 对应目标位置持有者的配置项。 |

### CcbCampUpgradeWorkSnapshot

<!-- ccb-lua-class:CcbCampUpgradeWorkSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14229)

ccb 营地升级 work的只读状态快照。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>upgrade_id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 升级 ID。 |
| <code>blueprint_id</code> | <code>string</code> | 蓝图 ID。 |
| <code>target</code> | <code>CcbCampUpgradeTargetSnapshot</code> | 对应目标的配置项。 |
| <code>duration_turns</code> | <code>integer</code> | 时长回合数（数值）。 |
| <code>source_holders</code> | <code>CcbCampRecipeHolderSnapshot[]</code> | 来源 holders列表。 |
| <code>destination_holder</code> | [<code>CcbCampRecipeHolderSnapshot</code>](#ccbcamprecipeholdersnapshot) | 对应目标位置持有者的配置项。 |

### CcbFactionPage

<!-- ccb-lua-class:CcbFactionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17008</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17008)

ccb 派系的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbFactionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbFactionPolicy

<!-- ccb-lua-class:CcbFactionPolicy -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16988</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16988)

用于描述派系策略的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>consumes_food</code> | <code>boolean</code> | 是否开启consumes 食物。 |
| <code>lone_wolf</code> | <code>boolean</code> | 是否开启`lone_wolf`。 |
| <code>limited_area_claim</code> | <code>boolean</code> | 是否开启limited 区域 claim。 |
| <code>stealing</code> | <code>&#x27;ask&#x27;&#124;&#x27;always&#x27;&#124;&#x27;never&#x27;</code> | 对应`stealing`的配置项。 |

### CcbFactionPolicyOptions

<!-- ccb-lua-class:CcbFactionPolicyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L465)

配置ccb 派系策略时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>consumes_food?</code> | <code>boolean</code> | 是否开启consumes 食物。 |
| <code>stealing?</code> | <code>boolean</code> | 是否开启`stealing`。 |

### CcbFactionQueryOptions

<!-- ccb-lua-class:CcbFactionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L460)

配置ccb 派系查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbFactionRelationshipOptions

<!-- ccb-lua-class:CcbFactionRelationshipOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L469)

配置ccb 派系关系时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kill_on_sight?</code> | <code>boolean</code> | 是否开启击杀在视线。 |
| <code>watch_your_back?</code> | <code>boolean</code> | 是否开启`watch_your_back`。 |
| <code>share_my_stuff?</code> | <code>boolean</code> | 是否开启`share_my_stuff`。 |
| <code>guard_your_stuff?</code> | <code>boolean</code> | 是否开启`guard_your_stuff`。 |
| <code>lets_you_in?</code> | <code>boolean</code> | 是否开启lets you 内。 |

### CcbFactionReputation

<!-- ccb-lua-class:CcbFactionReputation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16973)

用于描述派系 reputation的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>likes</code> | <code>integer</code> | `likes`的数值。 |
| <code>respects</code> | <code>integer</code> | `respects`的数值。 |
| <code>trusts</code> | <code>integer</code> | `trusts`的数值。 |
| <code>ranking</code> | <code>string</code> | `ranking`的名称或 ID。 |
| <code>respect</code> | <code>string</code> | `respect`的名称或 ID。 |

### CcbFactionResources

<!-- ccb-lua-class:CcbFactionResources -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16980</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16980)

用于描述派系资源的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>size</code> | <code>integer</code> | 大小的数值。 |
| <code>power</code> | <code>integer</code> | 威力的数值。 |
| <code>wealth</code> | <code>integer</code> | `wealth`的数值。 |
| <code>food_kcal</code> | <code>integer</code> | 食物千卡的数值。 |
| <code>wealth_description</code> | <code>string</code> | wealth 说明的名称或 ID。 |
| <code>combat_ability</code> | <code>string</code> | 战斗 ability的名称或 ID。 |

### CcbFactionSnapshot

<!-- ccb-lua-class:CcbFactionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16994</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16994)

ccb 派系的只读状态快照。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>summary</code> | <code>string</code> | `summary`的名称或 ID。 |
| <code>known_by_player</code> | <code>boolean</code> | 是否开启已知按玩家。 |
| <code>reputation</code> | [<code>CcbFactionReputation</code>](#ccbfactionreputation) | 对应`reputation`的配置项。 |
| <code>resources</code> | [<code>CcbFactionResources</code>](#ccbfactionresources) | 对应资源的配置项。 |
| <code>policy</code> | [<code>CcbFactionPolicy</code>](#ccbfactionpolicy) | 对应策略的配置项。 |
| <code>currency?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 货币的游戏 ID。 |
| <code>monster_faction?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 怪物派系的游戏 ID。 |
| <code>members</code> | <code>integer</code> | 成员的数值。 |
| <code>relationship_targets</code> | <code>integer</code> | 关系目标的数值。 |

### CcbMissionActiveOptions

<!-- ccb-lua-class:CcbMissionActiveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L456)

配置ccb 任务启用时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbMissionActivePage

<!-- ccb-lua-class:CcbMissionActivePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16865)

ccb 任务启用的分页查询结果。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |
| <code>owner</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 所属方的临时句柄。 |

### CcbMissionMutation

<!-- ccb-lua-class:CcbMissionMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16874</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16874)

用于描述任务突变的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before?</code> | [<code>CcbMissionSnapshot</code>](#ccbmissionsnapshot) | 对应之前的配置项。 |
| <code>after?</code> | [<code>CcbMissionSnapshot</code>](#ccbmissionsnapshot) | 对应之后的配置项。 |
| <code>cancelled?</code> | [<code>CcbMissionSnapshot</code>](#ccbmissionsnapshot) | 对应`cancelled`的配置项。 |
| <code>abandoned?</code> | [<code>CcbMissionSnapshot</code>](#ccbmissionsnapshot) | 对应`abandoned`的配置项。 |
| <code>removed?</code> | <code>boolean</code> | 是否开启已移除。 |
| <code>cleared?</code> | <code>boolean</code> | 是否开启`cleared`。 |
| <code>changed?</code> | <code>boolean</code> | 是否开启变更。 |
| <code>step?</code> | <code>integer</code> | 步骤的数值。 |
| <code>forced?</code> | <code>boolean</code> | 是否开启`forced`。 |

### CcbMissionPage

<!-- ccb-lua-class:CcbMissionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16855)

ccb 任务的分页查询结果。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbMissionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |
| <code>owner</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 所属方的临时句柄。 |
| <code>status</code> | <code>&#x27;all&#x27;&#124;&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | 对应状态的配置项。 |

### CcbMissionQueryOptions

<!-- ccb-lua-class:CcbMissionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:451</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L451)

配置ccb 任务查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>status?</code> | <code>string</code> | 状态的名称或 ID。 |

### CcbMissionSnapshot

<!-- ccb-lua-class:CcbMissionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16832</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16832)

ccb 任务的只读状态快照。

**字段 (21):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | [<code>MissionToken</code>](#missiontoken) | 对应令牌的配置项。 |
| <code>uid</code> | <code>integer</code> | 唯一编号的数值。 |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>status</code> | <code>&#x27;reserved&#x27;&#124;&#x27;active&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;</code> | 对应状态的配置项。 |
| <code>assigned</code> | <code>boolean</code> | 是否开启已分配。 |
| <code>in_progress</code> | <code>boolean</code> | 是否开启内进度。 |
| <code>failed</code> | <code>boolean</code> | 是否开启`failed`。 |
| <code>selected</code> | <code>boolean</code> | 是否开启选中的。 |
| <code>has_deadline</code> | <code>boolean</code> | 控制是否拥有截止时间。 |
| <code>deadline?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 截止时间的游戏时刻。 |
| <code>has_target</code> | <code>boolean</code> | 控制是否拥有目标。 |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |
| <code>follow_up?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 跟随 up的游戏 ID。 |
| <code>value</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>item?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 物品的游戏 ID。 |
| <code>npc_id?</code> | <code>integer</code> | `npc_id`的数值。 |
| <code>assigned_player_id?</code> | <code>integer</code> | 已分配玩家 ID的数值。 |
| <code>likely_rewards</code> | <code>table</code> | `likely_rewards`键值表。 |
| <code>has_generic_rewards</code> | <code>boolean</code> | 控制是否拥有 generic rewards。 |

### CcbNpcAiRulesSnapshot

<!-- ccb-lua-class:CcbNpcAiRulesSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17890)

ccb NPC AI 规则的只读状态快照。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>aim</code> | <code>string</code> | 瞄准的名称或 ID。 |
| <code>engagement</code> | <code>string</code> | `engagement`的名称或 ID。 |
| <code>cbm_recharge</code> | <code>string</code> | `cbm_recharge`的名称或 ID。 |
| <code>cbm_reserve</code> | <code>string</code> | `cbm_reserve`的名称或 ID。 |
| <code>allies</code> | <code>string[]</code> | `allies`列表。 |
| <code>base_allies</code> | <code>string[]</code> | 基础 allies列表。 |
| <code>overrides</code> | <code>table&lt;string, boolean&gt;</code> | 覆盖键值表。 |
| <code>pickup_whitelist</code> | <code>boolean</code> | 是否开启拾取白名单。 |

### CcbNpcClassPage

<!-- ccb-lua-class:CcbNpcClassPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18204</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18204)

ccb NPC 类别的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcClassSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbNpcClassSnapshot

<!-- ccb-lua-class:CcbNpcClassSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18199)

ccb NPC 类别的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>job_description</code> | <code>string</code> | job 说明的名称或 ID。 |

### CcbNpcControlMenuResult

<!-- ccb-lua-class:CcbNpcControlMenuResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18212</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18212)

ccb NPC 控制菜单的返回结果表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>speaker_id_before</code> | <code>integer</code> | 说话方 ID 之前的数值。 |
| <code>speaker_id_after</code> | <code>integer</code> | 说话方 ID 之后的数值。 |
| <code>handles_invalidated</code> | <code>boolean</code> | 是否开启句柄 invalidated。 |

### CcbNpcMissionActionResult

<!-- ccb-lua-class:CcbNpcMissionActionResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18033</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18033)

ccb NPC 任务动作的返回结果表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>action</code> | <code>&#x27;assign&#x27;&#124;&#x27;success&#x27;&#124;&#x27;failure&#x27;&#124;&#x27;clear&#x27;&#124;&#x27;reward&#x27;</code> | 对应动作的配置项。 |
| <code>owner</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 所属方的临时句柄。 |
| <code>forced</code> | <code>boolean</code> | 是否开启`forced`。 |
| <code>owed_delta</code> | <code>integer</code> | owed 变化量（数值）。 |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之后的配置项。 |
| <code>provider_before</code> | [<code>CcbNpcProviderState</code>](#ccbnpcproviderstate) | 对应提供方之前的配置项。 |
| <code>provider_after</code> | [<code>CcbNpcProviderState</code>](#ccbnpcproviderstate) | 对应提供方之后的配置项。 |

### CcbNpcMissionAssignmentResult

<!-- ccb-lua-class:CcbNpcMissionAssignmentResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18027</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18027)

ccb NPC 任务 assignment的返回结果表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission</code> | [<code>CcbNpcMissionSnapshot</code>](#ccbnpcmissionsnapshot) | 对应任务的配置项。 |
| <code>owner</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 所属方的临时句柄。 |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之后的配置项。 |

### CcbNpcMissionOfferResult

<!-- ccb-lua-class:CcbNpcMissionOfferResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18022</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18022)

ccb NPC 任务提供的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission</code> | [<code>CcbNpcMissionSnapshot</code>](#ccbnpcmissionsnapshot) | 对应任务的配置项。 |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之后的配置项。 |

### CcbNpcMissionPage

<!-- ccb-lua-class:CcbNpcMissionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17976</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17976)

ccb NPC 任务的分页查询结果。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbNpcMissionSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbNpcMissionSnapshot

<!-- ccb-lua-class:CcbNpcMissionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17963)

ccb NPC 任务的只读状态快照。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | [<code>MissionToken</code>](#missiontoken) | 对应令牌的配置项。 |
| <code>uid</code> | <code>integer</code> | 唯一编号的数值。 |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>status</code> | <code>CcbNpcMissionStatus</code> | 对应状态的配置项。 |
| <code>assigned</code> | <code>boolean</code> | 是否开启已分配。 |
| <code>in_progress</code> | <code>boolean</code> | 是否开启内进度。 |
| <code>failed</code> | <code>boolean</code> | 是否开启`failed`。 |
| <code>has_generic_rewards</code> | <code>boolean</code> | 控制是否拥有 generic rewards。 |
| <code>generic_reward_claimed</code> | <code>boolean</code> | 是否开启`generic_reward_claimed`。 |
| <code>follow_up?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 跟随 up的游戏 ID。 |

### CcbNpcMissionsState

<!-- ccb-lua-class:CcbNpcMissionsState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17982</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17982)

用于描述NPC 任务状态的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>provider_id</code> | <code>integer</code> | 提供方 ID的数值。 |
| <code>available</code> | [<code>CcbNpcMissionPage</code>](#ccbnpcmissionpage) | 对应可用的配置项。 |
| <code>assigned</code> | [<code>CcbNpcMissionPage</code>](#ccbnpcmissionpage) | 对应已分配的配置项。 |
| <code>selected?</code> | [<code>CcbNpcMissionSnapshot</code>](#ccbnpcmissionsnapshot) | 对应选中的的配置项。 |
| <code>selected_stale?</code> | <code>boolean</code> | 是否开启选中的 stale。 |
| <code>selected_invalid?</code> | <code>boolean</code> | 是否开启选中的 invalid。 |

### CcbNpcMissionsStateResult

<!-- ccb-lua-class:CcbNpcMissionsStateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18018)

ccb NPC 任务状态的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之后的配置项。 |

### CcbNpcOpinion

<!-- ccb-lua-class:CcbNpcOpinion -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17882</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17882)

用于描述NPC 好感的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>trust</code> | <code>integer</code> | 信任度的数值。 |
| <code>fear</code> | <code>integer</code> | 恐惧的数值。 |
| <code>value</code> | <code>integer</code> | 操作成功时返回的具体结果数据。 |
| <code>anger</code> | <code>integer</code> | 愤怒的数值。 |
| <code>owed</code> | <code>integer</code> | `owed`的数值。 |
| <code>sold</code> | <code>integer</code> | `sold`的数值。 |

### CcbNpcProviderState

<!-- ccb-lua-class:CcbNpcProviderState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17990)

用于描述NPC 提供方状态的平台接口或数据结构。

**字段 (17):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>integer</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>avatar</code> | <code>boolean</code> | 是否开启主角。 |
| <code>hp</code> | <code>integer</code> | 生命值（数值）。 |
| <code>maximum_hp</code> | <code>integer</code> | 最大生命值（数值）。 |
| <code>bionics</code> | <code>integer</code> | 仿生插件的数值。 |
| <code>mutations</code> | <code>integer</code> | 突变的数值。 |
| <code>mounted</code> | <code>boolean</code> | 是否开启骑乘中。 |
| <code>bleeding</code> | <code>boolean</code> | 是否开启`bleeding`。 |
| <code>bitten</code> | <code>boolean</code> | 是否开启`bitten`。 |
| <code>infected</code> | <code>boolean</code> | 是否开启`infected`。 |
| <code>inventory_stacks</code> | <code>integer</code> | 背包 stacks的数值。 |
| <code>activity?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 活动的游戏 ID。 |
| <code>owed</code> | <code>integer</code> | `owed`的数值。 |
| <code>attitude</code> | <code>integer</code> | 态度的数值。 |
| <code>busy_turns</code> | <code>integer</code> | busy 回合数（数值）。 |
| <code>current_activity</code> | <code>string</code> | 当前活动的名称或 ID。 |

### CcbNpcQueryOptions

<!-- ccb-lua-class:CcbNpcQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:484</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L484)

配置ccb NPC 查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbNpcRefusalResult

<!-- ccb-lua-class:CcbNpcRefusalResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18011</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18011)

`CcbNpcRefusal`的返回结果表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>request</code> | <code>CcbNpcRefusalRequest</code> | 对应请求的配置项。 |
| <code>effect</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 状态效果的游戏 ID。 |
| <code>duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>already_active</code> | <code>boolean</code> | 是否开启already 启用。 |
| <code>active</code> | <code>boolean</code> | 当前是否处于启用状态。 |

### CcbNpcSelectedMissionSnapshot

<!-- ccb-lua-class:CcbNpcSelectedMissionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17931</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17931)

ccb NPC 选中的任务的只读状态快照。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | [<code>MissionToken</code>](#missiontoken) | 对应令牌的配置项。 |
| <code>uid</code> | <code>integer</code> | 唯一编号的数值。 |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>assigned</code> | <code>boolean</code> | 是否开启已分配。 |
| <code>in_progress</code> | <code>boolean</code> | 是否开启内进度。 |
| <code>failed</code> | <code>boolean</code> | 是否开启`failed`。 |
| <code>has_generic_rewards</code> | <code>boolean</code> | 控制是否拥有 generic rewards。 |

### CcbNpcSnapshot

<!-- ccb-lua-class:CcbNpcSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17900</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17900)

`CcbNpc`的只读状态快照。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>id</code> | <code>integer</code> | 唯一标识 ID。 |
| <code>unique_id</code> | <code>string</code> | 唯一 ID。 |
| <code>assigned_missions_value</code> | <code>integer</code> | 已分配任务值（数值）。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>display_name</code> | <code>string</code> | 显示名称。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>class</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 类别的游戏 ID。 |
| <code>template</code> | <code>GameId&#124;nil</code> | 对应模板的配置项。 |
| <code>faction</code> | <code>GameId&#124;nil</code> | 对应派系的配置项。 |
| <code>attitude</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 态度的游戏 ID。 |
| <code>attitude_name</code> | <code>string</code> | 态度名称。 |
| <code>has_assigned_camp</code> | <code>boolean</code> | 控制是否拥有已分配营地。 |
| <code>dead</code> | <code>boolean</code> | 是否开启`dead`。 |
| <code>enemy</code> | <code>boolean</code> | 是否开启敌人。 |
| <code>friendly</code> | <code>boolean</code> | 是否开启友好。 |
| <code>following</code> | <code>boolean</code> | 是否开启`following`。 |
| <code>leader</code> | <code>boolean</code> | 是否开启`leader`。 |
| <code>player_ally</code> | <code>boolean</code> | 是否开启玩家盟友。 |
| <code>first_topic</code> | <code>string</code> | 首个对话主题的名称或 ID。 |
| <code>opinion</code> | [<code>CcbNpcOpinion</code>](#ccbnpcopinion) | 对应好感的配置项。 |
| <code>ai_rules</code> | [<code>CcbNpcAiRulesSnapshot</code>](#ccbnpcairulessnapshot) | 对应AI 规则的配置项。 |
| <code>dialogue_missions</code> | [<code>CcbNpcDialogueMissions</code>](dialogue.md#ccbnpcdialoguemissions) | 对应对话任务的配置项。 |

### CcbNpcSpawnOptions

<!-- ccb-lua-class:CcbNpcSpawnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20979</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20979)

配置ccb NPC 生成时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 最小半径的数值。 |
| <code>max_radius?</code> | <code>integer</code> | 最大半径的数值。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 是否开启outdoor 仅。 |
| <code>indoor_only?</code> | <code>boolean</code> | 是否开启indoor 仅。 |
| <code>open_air_allowed?</code> | <code>boolean</code> | 是否开启打开 air 允许。 |
| <code>hallucination?</code> | <code>boolean</code> | 是否开启幻觉。 |
| <code>unique_id?</code> | <code>string</code> | 唯一 ID。 |
| <code>traits?</code> | <code>GameId[]</code> | 特性列表。 |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | 寿命的持续时长。 |

### CcbNpcTrainingOfferings

<!-- ccb-lua-class:CcbNpcTrainingOfferings -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18137)

用于描述NPC 训练 offerings的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>teacher</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `teacher`的临时句柄。 |
| <code>student</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 学员的临时句柄。 |
| <code>skills</code> | <code>GameId[]</code> | 技能列表。 |
| <code>proficiencies</code> | <code>GameId[]</code> | 专长列表。 |
| <code>styles</code> | <code>GameId[]</code> | `styles`列表。 |
| <code>spells</code> | <code>GameId[]</code> | 法术列表。 |
| <code>skill_count</code> | <code>integer</code> | 技能数量（数值）。 |
| <code>proficiency_count</code> | <code>integer</code> | 专长数量（数值）。 |
| <code>style_count</code> | <code>integer</code> | style 数量（数值）。 |
| <code>spell_count</code> | <code>integer</code> | 法术数量（数值）。 |
| <code>has_any</code> | <code>boolean</code> | 控制是否拥有任意。 |

### CcbOfferedSkills

<!-- ccb-lua-class:CcbOfferedSkills -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18934</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18934)

用于描述offered 技能的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbPlatformInteractionChoice

<!-- ccb-lua-class:CcbPlatformInteractionChoice -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13467</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13467)

用于描述平台交互选项的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>label</code> | <code>string</code> | 界面上显示的按钮或选项文字。 |
| <code>description?</code> | <code>string</code> | 可读说明文字。 |
| <code>enabled?</code> | <code>boolean</code> | 是否启用。 |
| <code>hotkey?</code> | <code>string</code> | `hotkey`的名称或 ID。 |

### CcbPlatformInteractionChoiceOptions

<!-- ccb-lua-class:CcbPlatformInteractionChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13474)

配置ccb 平台交互选项时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | 标题的名称或 ID。 |
| <code>allow_cancel?</code> | <code>boolean</code> | 控制允许取消。 |
| <code>highlight_disabled?</code> | <code>boolean</code> | 是否开启highlight 已禁用。 |
| <code>show_descriptions?</code> | <code>boolean</code> | 是否开启`show_descriptions`。 |

### CcbPlatformInteractionChoiceResult

<!-- ccb-lua-class:CcbPlatformInteractionChoiceResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13480)

ccb 平台交互选项的返回结果表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>cancelled</code> | <code>boolean</code> | 是否开启`cancelled`。 |
| <code>index?</code> | <code>integer</code> | 索引的数值。 |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |

### CcbSellingOffer

<!-- ccb-lua-class:CcbSellingOffer -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18659</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18659)

用于描述selling 提供的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source_holder</code> | [<code>CcbTradeQuoteHolder</code>](services-items.md#ccbtradequoteholder) | 对应来源持有者的配置项。 |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 物品的临时句柄。 |
| <code>item_name</code> | <code>string</code> | 物品名称。 |
| <code>quantity</code> | <code>integer</code> | 数量（数值）。 |
| <code>price</code> | <code>number</code> | 价格。 |
| <code>count</code> | <code>integer</code> | 数量。 |
| <code>charges</code> | <code>integer</code> | 充能次数（数值）。 |

### MissionToken

<!-- ccb-lua-class:MissionToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16825</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16825)

用于描述令牌的任务相关类型。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>uid</code> | <code>integer</code> | 唯一编号的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>is_valid</code> | <code>fun(self: MissionToken): boolean</code> | 是否是否有效回调函数。 |
