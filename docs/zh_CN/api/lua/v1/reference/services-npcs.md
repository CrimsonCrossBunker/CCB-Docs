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
translation_source_fingerprint: 2aa85deef236b0e064222d742611b46409974988276cea7dfa4e271a707ba39a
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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [NPC、队友、派系与营地](../../../../mods/npcs-factions-and-camps.md) · [对话树、动态台词与任务链](../../../../mods/dialogue-and-mapgen.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=98 volume_functions=169 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**查询并弹出一个简单的确认对话框**

```lua
local ccb = require("ccb")
-- 弹出支持回放与联机同步的确认框，玩家点确认时 res.value 为 true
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

## 模块与函数详解

### `ccb.services.npcs` {#ccbnpcsapi}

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

按指定整数差值增减该 NPC 对玩家的欠款余额（op_of_u.owed）。正数表示增加 NPC 欠玩家的金额，负数表示冲抵欠款或增加玩家对 NPC 的欠债；若累加结果超出 32 位有符号整数上限，则返回 error.code 为 'numeric_overflow' 的错误结果。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `amount`（<code>integer</code>）— 要累加的欠款差值（原生货币计价单位），取值范围必须在 -1000000..1000000 之间，超出该区间会抛出参数异常。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 amount（本次变动额）、before（修改前欠款）、after（修改后欠款）与 changed（布尔值）。

<!-- ccb-lua-function:CcbNpcsApi.add_faction_rep -->
#### `ccb.services.npcs.add_faction_rep(handle, amount)` {#ccbnpcsapi-add_faction_rep}

通过指定 NPC 调整其所属阵营对玩家的整体声望，同时为该阵营的喜爱度（likes）、尊重度（respects）与信任度（trusts）加上 amount。若该 NPC 没有所属阵营则返回 'missing_faction' 错误；若其阵营属于独狼阵营（lone_wolf_faction），调用会成功完成但不会改动任何声望值（changed 为 false）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄（用于定位其当前所属阵营）。
    - `amount`（<code>integer</code>）— 要增减的声望整数值，必须在 -1000000..1000000 范围内（正数提升阵营好感，负数降低阵营好感）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 amount、changed（布尔值）以及记录修改前后 likes、respects、trusts 三项整数值的 before 与 after 子表。

<!-- ccb-lua-function:CcbNpcsApi.ai_rule_catalog -->
#### `ccb.services.npcs.ai_rule_catalog()` {#ccbnpcsapi-ai_rule_catalog}

获取引擎当前注册的全部原生 NPC AI 策略族与盟友布尔规则名称目录。可用于校验或枚举 set_ai_policy、set_ally_rule 与 set_ally_override 所需的合法规则字符串。

- **参数**
    - 无需传参
- **返回值**
    - 返回一个包含 aim、engagement、cbm_recharge、cbm_reserve 与 allies 五个键的表，每项均为按字母序排列的合法原生规则 ID 字符串数组（string[]）。

<!-- ccb-lua-function:CcbNpcsApi.ai_rules -->
#### `ccb.services.npcs.ai_rules(handle)` {#ccbnpcsapi-ai_rules}

读取指定存活 NPC 当前的完整 AI 战术策略与盟友行为规则只读快照。返回快照同时区分了叠加临时覆盖后的实际生效规则（allies）、底层基础开关（base_allies）、当前激活的覆盖项（overrides）以及拾取白名单是否非空。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为脱离底层引用的 CcbNpcAiRulesSnapshot 快照表。

<!-- ccb-lua-function:CcbNpcsApi.become_hostile -->
#### `ccb.services.npcs.become_hostile(handle)` {#ccbnpcsapi-become_hostile}

通过原生敌对化流程将指定 NPC 立即转为敌对击杀态度（NPCATT_KILL）。若该 NPC 调用前并非处于 NPCATT_KILL 状态，还会同步触发原生的敌对声效与游戏事件。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（变更前后的态度 ID 字符串）、changed（是否原本非敌对）与 event_emitted（是否触发了敌对事件）。

<!-- ccb-lua-function:CcbNpcsApi.class -->
#### `ccb.services.npcs.class(id)` {#ccbnpcsapi-class}

根据职业 ID 读取单个 NPC 职业（npc_class）的静态定义快照。注意本函数直接返回快照表而不包装在 CcbResult 中；若传入的 GameId 种类不是 'npc_class' 或在内容库中未定义，将直接抛出参数异常。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标 NPC 职业的 GameId（其 kind 必须为 'npc_class' 且已注册有效）。
- **返回值**
    - 直接返回脱离底层引用的 CcbNpcClassSnapshot 快照表（含 id、name、job_description、common、sells_belongings、restock_interval、work_hours、shop_item_group_count 及初始法术/生化插件/专长列表）。

<!-- ccb-lua-function:CcbNpcsApi.classes -->
#### `ccb.services.npcs.classes(options)` {#ccbnpcsapi-classes}

分页检索内容库中已注册的 NPC 职业（npc_class）静态定义，结果按职业 ID 字节序升序排列。支持按关键字对职业 ID 或本地化职业名称进行不区分 ASCII 大小写的子串过滤；注意本函数直接返回分页表，不包装在 CcbResult 中。

- **参数**
    - `options`（[<code>CcbNpcQueryOptions</code>](#ccbnpcqueryoptions)，可选）— 可选的查询分页配置表（CcbNpcQueryOptions）：offset 为起始偏移（默认 0，范围 0..1000000）；limit 为单页最大返回条数（默认 64，超过 256 时自动裁剪为 256）；query 为不超过 128 字节的过滤子串。省略时返回前 64 条职业定义。
- **返回值**
    - 直接返回 CcbNpcClassPage 分页表，包含 items（CcbNpcClassSnapshot 数组）、offset、limit、total（匹配总数）、returned（本页条数）与 has_more（是否还有后续页）。

<!-- ccb-lua-function:CcbNpcsApi.clear_stolen_item_claim -->
#### `ccb.services.npcs.clear_stolen_item_claim(handle)` {#ccbnpcsapi-clear_stolen_item_claim}

清除该 NPC 当前持有的被盗物品追索标记（known_stolen_item），并将其态度重置为中立无特殊意图（NPCATT_NULL）。与 drop_stolen_items 不同，本操作不会从玩家物品栏中移除或丢弃任何物品，适合在剧情和解或赔偿完成后消除盗窃指控。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 cleared（调用前该 NPC 是否确实记录了被盗物品指控）与 attitude（重置后的态度 ID 字符串 'NPCATT_NULL'）。

<!-- ccb-lua-function:CcbNpcsApi.companion_state -->
#### `ccb.services.npcs.companion_state(handle)` {#ccbnpcsapi-companion_state}

读取指定 NPC 当前的营地与同伴外派任务状态快照。可用于检查该同伴是否正在执行外派任务、所属职责、目的地大地图坐标、出发时间、预计归来时间以及是否已到归期（return_due）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 assigned、source_role、role、kind、parameters、position、destination、departure_time、return_time、return_due、exertion、travel_time、point_count 与 inventory_stacks。

<!-- ccb-lua-function:CcbNpcsApi.copy_ai_rules -->
#### `ccb.services.npcs.copy_ai_rules(target, source)` {#ccbnpcsapi-copy_ai_rules}

将源 NPC（source）的全部 AI 战术策略、盟友开关、临时覆盖及自动拾取白名单规则完整复制到目标 NPC（target）。仅复制规则配置本身，不会触发目标 NPC 重新装备武器或推进游戏回合；若 target 与 source 为同一名 NPC，则作为无副作用的空操作处理。

- **参数**
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收规则配置的目标存活 NPC 精确 GameHandle 句柄。
    - `source`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供规则模板的源存活 NPC 精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 target 在复制前后的 AI 规则快照 before 与 after（均为 CcbNpcAiRulesSnapshot）。

<!-- ccb-lua-function:CcbNpcsApi.count_allies -->
#### `ccb.services.npcs.count_allies(global)` {#ccbnpcsapi-count_allies}

统计玩家当前拥有的盟友 NPC 数量并直接返回整数。默认仅统计当前已加载现实泡场景中的盟友数；当 global 设为 true 时，会扫描全大地图缓冲区统计所有存活且非幻觉的玩家盟友总数。

- **参数**
    - `global`（<code>boolean</code>，可选）— 可选布尔值；设为 true 时跨整个大地图统计所有存活非幻觉盟友，省略或设为 false 时仅统计当前加载场景内的盟友。
- **返回值**
    - 直接返回符合统计范围的玩家盟友整数数量（无活动游戏世界时返回 0）。

<!-- ccb-lua-function:CcbNpcsApi.destinations -->
#### `ccb.services.npcs.destinations(handle)` {#ccbnpcsapi-destinations}

列出可供指定 NPC 远行前往的候选大地图目的地列表。结果自动汇总玩家已探明且不与该 NPC 当前大地图地形格重合的所有有效营地、玩家当前所在大地图格（若与 NPC 不同格）以及玩家当前大地图自动远行的目标点，最多返回按类别与 ID 排好序的前 128 项。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 items（每项含 id、kind、label 及 abs_omt 坐标系的 position）、total、returned 与 truncated。

<!-- ccb-lua-function:CcbNpcsApi.drop_stolen_items -->
#### `ccb.services.npcs.drop_stolen_items(handle)` {#ccbnpcsapi-drop_stolen_items}

执行原生的赃物归还流程：从当前主玩家角色的物品栏及嵌套容器中递归移出所有归属于该 NPC 所属阵营的被盗物品，直接放到玩家脚下地块上，并清除该 NPC 的被盗追索状态。若有匹配赃物被卸下，这些物品原先的存活 GameHandle 会立即失效，且玩家的制作物品缓存会自动刷新。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 追讨赃物的目标存活 NPC 精确 GameHandle 句柄（按该 NPC 所属阵营判定玩家背包中的哪些物品属于该阵营赃物）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 dropped（是否实际从玩家身上卸下了匹配赃物）、claim_cleared（调用前是否存在追索标记）与 attitude（操作后的 NPC 态度 ID 字符串）。

<!-- ccb-lua-function:CcbNpcsApi.drop_weapon -->
#### `ccb.services.npcs.drop_weapon(handle)` {#ccbnpcsapi-drop_weapon}

对指定 NPC 执行原生对话效果中的弃武逻辑，将其当前持握的实体武器移除并丢弃在脚下地图格上（被丢弃武器的旧 GameHandle 随即失效）。幻觉 NPC 会被自动忽略；与 orders.run(handle, 'drop_weapon') 不同，对徒手 NPC 调用本函数不会报错拒绝，而是按原生路径返回 value.dropped = false（非幻觉调用仍会推进物品查询变更代次）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含布尔字段 dropped，仅当非幻觉 NPC 实际持握并丢下实体武器时为 true。

<!-- ccb-lua-function:CcbNpcsApi.find_unique -->
#### `ccb.services.npcs.find_unique(unique_id)` {#ccbnpcsapi-find_unique}

按剧情或 JSON/Lua 模板中声明的稳定唯一标识符（unique_id）精确查找存活的唯一 NPC 并返回其快照。绝不执行附近搜索或按普通姓名模糊回退；若该 unique_id 未注册或对应 NPC 已死亡失联，则返回 error.code 为 'not_found' 的失败结果。

- **参数**
    - `unique_id`（<code>string</code>）— 目标唯一 NPC 的稳定唯一 ID 字符串，长度必须为 1..256 字节且不得包含空字符（\0）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为包含精确存活句柄的脱离引用快照 CcbNpcSnapshot。

<!-- ccb-lua-function:CcbNpcsApi.follow -->
#### `ccb.services.npcs.follow(follower, leader)` {#ccbnpcsapi-follow}

通过原生招募流程让 follower 正式追随领导角色 leader，一并执行随从名册登记、阵营切换、既有目标清理及现金移交等原生招募副作用。若目标领导者为玩家化身且需要获取招募前后的快照对比与移交现金额明细，也可使用 join_player。

- **参数**
    - `follower`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被招募为随从的存活 NPC 精确 GameHandle 句柄。
    - `leader`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责带领该 NPC 的存活角色（Character）精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为布尔值 true。

<!-- ccb-lua-function:CcbNpcsApi.follow_temporarily -->
#### `ccb.services.npcs.follow_temporarily(handle)` {#ccbnpcsapi-follow_temporarily}

让指定 NPC 进入临时跟随状态（NPCATT_FOLLOW），并清空其原有的任务、大地图远行目标与驻守哨位，但不会将其编入玩家阵营或转移现金。适用于短期护送、同行脱困等无需正式入队的剧情阶段，后续可通过 stop_temporary_following 解除。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 attitude_before、attitude_after、topic_before、topic_after、changed 与 blocked_by_ally（恒为 false）。

<!-- ccb-lua-function:CcbNpcsApi.get -->
#### `ccb.services.npcs.get(handle)` {#ccbnpcsapi-get}

根据精确的存活 NPC 句柄捕获该 NPC 当前时刻的完整状态快照（包含坐标、职业、阵营、态度、性格、好感、AI 规则、外派任务状态与对话任务摘要）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为脱离底层引用的 CcbNpcSnapshot 快照表。

<!-- ccb-lua-function:CcbNpcsApi.has_follower_nearby -->
#### `ccb.services.npcs.has_follower_nearby(origin, class, radius)` {#ccbnpcsapi-has_follower_nearby}

检查观察者 origin 同一高度层（同 Z 层）指定半径内，是否存在职业为 class、已登记在随从名册中且当前处于跟随状态、并到观察者之间存在无阻碍可行走路径（clear_path）的随从 NPC。

- **参数**
    - `origin`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为距离与路径判定起点的观察者生物或角色精确 GameHandle 句柄。
    - `class`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要匹配的随从职业 GameId（其 kind 必须为 'npc_class' 且已注册有效）。
    - `radius`（<code>integer</code>，可选）— 可选的同层地图格距离上限（按 rl_dist 计算），取值范围 0..1000；省略时默认为 4 格。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为布尔值，存在至少一名符合职业、跟随关系且路径畅通的附近随从时为 true。

<!-- ccb-lua-function:CcbNpcsApi.has_role_nearby -->
#### `ccb.services.npcs.has_role_nearby(origin, role, radius)` {#ccbnpcsapi-has_role_nearby}

检查观察者 origin 同一高度层（同 Z 层）指定半径内，是否存在同伴外派职责标识（companion_mission_role_id）等于 role 的已加载 NPC。仅判定同层地图格距离（rl_dist），不要求盟友身份或无障碍寻路路径。

- **参数**
    - `origin`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为搜索中心的观察者生物或角色精确 GameHandle 句柄。
    - `role`（<code>string</code>）— 要匹配的职责 ID 字符串（例如 'FOREMAN'、'REFUGEE MERCHANT'），长度不超过 256 字节且不得包含空字符（\0）。
    - `radius`（<code>integer</code>，可选）— 可选的同层地图格搜索半径（按 rl_dist 计算），取值范围 0..1000；省略时默认为 48 格。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为布尔值，半径内存在匹配职责的已加载 NPC 时为 true。

<!-- ccb-lua-function:CcbNpcsApi.join_player -->
#### `ccb.services.npcs.join_player(handle, avatar)` {#ccbnpcsapi-join_player}

将指定 NPC 正式招募进玩家队伍：登记到随从名册、将阵营设为 your_followers、态度设为 NPCATT_FOLLOW、清空原有的任务/远行目标/驻守点与自定义职业名称，并将该 NPC 携带的现金全额转入指定玩家化身账户。必须显式提供目标玩家化身的精确句柄，不会回退到全局玩家。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要编入玩家队伍的存活 NPC 精确 GameHandle 句柄。
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收该随从及转移现金的玩家化身精确 GameHandle 句柄（必填，无全局默认回退）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（入队前后的 CcbNpcSnapshot 快照）、transferred_cash（转移给玩家的整数现金额）与 avatar_id（玩家化身整数角色 ID）。

<!-- ccb-lua-function:CcbNpcsApi.lead_to -->
#### `ccb.services.npcs.lead_to(handle, goal)` {#ccbnpcsapi-lead_to}

将指定 NPC 的大地图目标点设为 goal，并将其态度切换为在前引路（NPCATT_LEAD）。目标坐标必须为世界绝对大地图地形格坐标系（abs_omt），且 Z 轴高度须在世界边界（-10..10）之内。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `goal`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 引路目的地三维坐标，必须为 abs_omt 坐标系的 TripointCoord（可通过 services.coords.tripoint_abs_omt 构造）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 changed（目标点是否改变）、goal（设定的 abs_omt 坐标）与 attitude（切换后的态度 ID 字符串 'NPCATT_LEAD'）。

<!-- ccb-lua-function:CcbNpcsApi.leave_player -->
#### `ccb.services.npcs.leave_player(handle, avatar)` {#ccbnpcsapi-leave_player}

让指定随从 NPC 正式脱离玩家队伍：推送离队消息、从随从名册移除、清空营地工作优先级、为其创建独立的个人阵营（solo_<姓名>&lt;ID&gt;）、将首轮话题重置为陌生人中立话题、清除跟随态度与当前任务，并立即重算其长期行动目标。必须显式提供当前拥有该随从的玩家化身句柄。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要脱离队伍的存活 NPC 精确 GameHandle 句柄。
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前拥有该随从的玩家化身精确 GameHandle 句柄（必填，无全局默认回退）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（离队前后的 CcbNpcSnapshot 快照）、created_faction（是否成功新建了独立个人阵营）与 avatar_id（玩家化身整数角色 ID）。

<!-- ccb-lua-function:CcbNpcsApi.list -->
#### `ccb.services.npcs.list(options)` {#ccbnpcsapi-list}

分页查询当前场景中已加载的存活 NPC 快照列表，结果按角色原生整数 ID 升序稳定排序。支持通过 options.query 对 NPC 名称、unique_id 或职业 ID 进行不区分 ASCII 大小写的子串匹配过滤。

- **参数**
    - `options`（[<code>CcbNpcQueryOptions</code>](#ccbnpcqueryoptions)，可选）— 可选的分页与过滤配置表（CcbNpcQueryOptions）：offset 为起始偏移（默认 0，范围 0..1000000）；limit 为单页条数上限（默认 64，超过 256 时自动裁剪为 256）；query 为不超过 128 字节的过滤关键字。省略时返回前 64 名已加载 NPC。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为分页结果表，包含 items（CcbNpcSnapshot 数组）、offset、limit、total、returned 与 has_more。

<!-- ccb-lua-function:CcbNpcsApi.loaded -->
#### `ccb.services.npcs.loaded()` {#ccbnpcsapi-loaded}

按引擎场景原生迭代顺序一次性获取当前现实泡内全部已加载 NPC 的完整快照数组，不做 ID 排序、数量截断、视野过滤或阵营筛选。若脚本接下来需要批量移动或变更场景中的多名 NPC，建议在循环修改前先调用一次本函数固定快照列表。

- **参数**
    - 无需传参
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为包含所有已加载 NPC 快照的稠密数组（CcbNpcSnapshot[]，每项均携带绑定当前代次的精确 GameHandle）。

<!-- ccb-lua-function:CcbNpcsApi.make_neutral -->
#### `ccb.services.npcs.make_neutral(handle)` {#ccbnpcsapi-make_neutral}

对指定 NPC 执行原生的陌生人中立化处理：将其态度设为 NPCATT_NULL，并将首轮对话话题重置为默认的陌生人中立话题（talk_stranger_neutral）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 attitude_before、attitude_after、topic_before、topic_after、changed 与 blocked_by_ally（恒为 false）。

<!-- ccb-lua-function:CcbNpcsApi.make_thankful -->
#### `ccb.services.npcs.make_thankful(handle)` {#ccbnpcsapi-make_thankful}

让指定 NPC 对玩家转为感激状态：若其原本处于抢劫、驱逐警告、逃跑或敌对击杀态度则平息为中立（NPCATT_NULL），在尚未进入好友话题时将首轮对话话题切换为友好陌生人（talk_stranger_friendly），并将其性格侵略性（aggression）降低 1 点。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 attitude_before、attitude_after、topic_before、topic_after、aggression_before 与 aggression_after。

<!-- ccb-lua-function:CcbNpcsApi.modify_opinion -->
#### `ccb.services.npcs.modify_opinion(handle, deltas)` {#ccbnpcsapi-modify_opinion}

按增量表批量修改该 NPC 对玩家存储的好感与交易评价字段。支持同时调整 trust（信任）、fear（畏惧）、value（重视度）、anger（愤怒）、owed（欠款）与 sold（累计售出额）中的一项或多项；其中 sold 会被钳制为非负整数（>= 0），其余项按 32 位有符号整数边界钳制。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `deltas`（[<code>CcbNpcOpinion</code>](#ccbnpcopinion)）— 至少包含一个评价增量键的表（允许键名为 'trust'、'fear'、'value'、'anger'、'owed'、'sold'，每项增量须为 -1000000..1000000 之间的整数；传入空表或未知键名会抛出参数异常）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含修改前的快照 before 以及修改后的快照 after 与 effective（结构均为 CcbNpcOpinion）。

<!-- ccb-lua-function:CcbNpcsApi.offer_item -->
#### `ccb.services.npcs.offer_item(recipient, giver, item, use_item)` {#ccbnpcsapi-offer_item}

让给予者角色 giver 将自己持有的精确物品 item 递交给目标 NPC recipient，执行原生的接收估值、穿戴持握或当场服用判定。若物品当前不属于 giver 则返回 'not_owned' 错误；操作完成后会自动刷新双方的制作物品缓存，并详细汇报物品被收下、消耗、部分使用还是原样拒收。

- **参数**
    - `recipient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收物品的目标存活 NPC 精确 GameHandle 句柄。
    - `giver`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 递出物品的存活角色（Character）精确 GameHandle 句柄（必填，不会隐式回退到玩家化身）。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前归属于 giver 的目标物品精确 GameHandle 句柄。
    - `use_item`（<code>boolean</code>，可选）— 可选布尔值；设为 true 时请求 NPC 尝试当场使用或消耗该物品（如药品、食物），省略或设为 false 时按普通赠予装备/物品处理。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 accepted（outcome 不为 'retained' 时为 true）、outcome（'transferred'&#124;'consumed'&#124;'removed'&#124;'used_partial'&#124;'retained'）、reason（NPC 答复原因文本）、uid、requested_use、giver_moves_spent、recipient_has_item、giver_has_item 与 remaining_charges。

<!-- ccb-lua-function:CcbNpcsApi.open_companion_missions -->
#### `ccb.services.npcs.open_companion_missions(handle, role)` {#ccbnpcsapi-open_companion_missions}

将指定 NPC 的同伴任务职责设为 role，并同步打开原生的同伴外派任务管理界面。仅支持原生同伴任务界面内置的六种职责标识，若传入其他自定义职责字符串或省略参数将直接抛出参数异常。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `role`（<code>string</code>，可选）— 原生同伴任务菜单职责 ID 字符串；尽管类型声明标记为可选，底层 C++ 绑定实际要求必填，且仅支持 'SCAVENGER'、'COMMUNE CROPS'、'FOREMAN'、'REFUGEE MERCHANT'、'PLANT FIELD' 或 'HARVEST FIELD' 之一。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 role_before、role_after 以及界面关闭后的同伴外派状态快照 state（结构同 companion_state 返回值）。

<!-- ccb-lua-function:CcbNpcsApi.open_control_menu -->
#### `ccb.services.npcs.open_control_menu(avatar)` {#ccbnpcsapi-open_control_menu}

同步打开原生的盟友角色控制权切换菜单，允许玩家从合格随从中选择一人接管操控。若玩家在菜单中实际切换了受控角色，底层会交换角色实体身份并立即使此前捕获的所有存活 GameHandle 失效（handles_invalidated 为 true），后续必须重新获取句柄。

- **参数**
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的当前玩家化身精确 GameHandle 句柄；省略时自动回退到当前主活动玩家化身。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为 CcbNpcControlMenuResult 表，包含 changed（控制权是否转移）、speaker_id_before、speaker_id_after 与 handles_invalidated。

<!-- ccb-lua-function:CcbNpcsApi.open_dialogue -->
#### `ccb.services.npcs.open_dialogue(target, speaker, topic)` {#ccbnpcsapi-open_dialogue}

在玩家化身 speaker 与目标对象 target（支持存活 NPC、可交谈怪物或计算机终端）之间同步打开原生对话界面，并在对话窗口彻底关闭后返回结果。若对话期间触发了角色控制权切换，此前持有的存活句柄会自动失效；返回结果仅汇报本次同步对话的启动与完成状态，不包含任何持久会话令牌。

- **参数**
    - `target`（<code>GameHandle|CcbDialogueParticipant</code>）— 交谈对象，可传入存活 NPC、可交谈怪物或计算机的精确 GameHandle，也可传入携带底层句柄的 CcbDialogueParticipant 表。
    - `speaker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发起对话的玩家化身精确 GameHandle 句柄（必填，不回退到全局玩家）。
    - `topic`（<code>string</code>，可选）— 可选的起始对话话题 ID 字符串（1..256 个非控制字符，必须已在引擎或运行时对话注册表中存在，否则抛出异常）；省略时打开目标的默认起始话题。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为脱离会话的 CcbNpcDialogueResult 表，包含 status（'not_started'&#124;'rejected'&#124;'completed'）、started 与 completed。

<!-- ccb-lua-function:CcbNpcsApi.open_rules -->
#### `ccb.services.npcs.open_rules(handle)` {#ccbnpcsapi-open_rules}

为指定 NPC 同步打开原生的随从 AI 战术与行为规则完整配置窗口（不要求该 NPC 具有玩家盟友身份）。窗口关闭后返回打开前后的完整 AI 规则快照，便于脚本比对玩家在界面中所做的修改。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄（无需是玩家盟友）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含界面打开前后的规则快照 before 与 after（均为 CcbNpcAiRulesSnapshot）。

<!-- ccb-lua-function:CcbNpcsApi.plan_travel -->
#### `ccb.services.npcs.plan_travel(handle, goal)` {#ccbnpcsapi-plan_travel}

在不改动 NPC 任何状态的前提下，只读试算该 NPC 从当前大地图位置前往目标大地图地形格 goal 的远行路径与预计耗时。适合在派遣界面中预先评估可达性、大地图步数以及预计到达时间浮动区间（eta 的 80% 至 120%）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `goal`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标大地图地形格三维坐标，必须为 abs_omt 坐标系的 TripointCoord（Z 轴须在 -10..10 世界边界内）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 origin、destination、reachable（布尔值）、reason（不可达时为 'invalid_target' 或 'unreachable'，可达时为 nil）、path_length 以及 eta、eta_min、eta_max（均为 TimeDuration）。

<!-- ccb-lua-function:CcbNpcsApi.record_refusal -->
#### `ccb.services.npcs.record_refusal(handle, request)` {#ccbnpcsapi-record_refusal}

为指定 NPC 施加与原生对话拒绝效果完全一致的请求冷却状态（Effect），用于标记该 NPC 近期已拒绝过某类请求。各请求类别对应原生固定冷却时长：'follow'、'lead'、'training' 为 6 小时，'personal_info' 为 3 小时，'equipment' 为 1 小时。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `request`（<code>CcbNpcRefusalRequest</code>）— 被拒绝的请求类别，必须为 'follow'（请求跟随）、'lead'（请求带路）、'equipment'（索要物品装备）、'training'（请求训练）或 'personal_info'（询问个人信息）之一，传入其他字符串会抛出参数异常。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为 CcbNpcRefusalResult 表，包含 request、effect（施加的 GameId&lt;effect&gt;）、duration（TimeDuration）、already_active（调用前是否已存在该冷却效果）与 active（调用后是否处于生效中）。

<!-- ccb-lua-function:CcbNpcsApi.rename -->
#### `ccb.services.npcs.rename(handle, name)` {#ccbnpcsapi-rename}

修改指定存活 NPC 的角色名称（identity.name）。新名称长度必须为 1..256 字节，且不得包含换行符、制表符等任何 ASCII 控制字符，否则会抛出参数异常。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `name`（<code>string</code>）— 新的 NPC 名称字符串（1..256 字节，不含控制字符）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含修改前后的名称字符串 before 与 after。

<!-- ccb-lua-function:CcbNpcsApi.request_talk -->
#### `ccb.services.npcs.request_talk(handle)` {#ccbnpcsapi-request_talk}

让指定 NPC 进入主动找玩家交谈的态度（NPCATT_TALK）。若该 NPC 原本已是 NPCATT_TALK 态度则不做重复处理并返回 changed = false；否则切换态度，且仅当该 NPC 当前视线能看到主玩家角色时在消息栏推送「某人想和你谈谈」的提示。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含布尔字段 changed，表示本次是否实际将态度切换到了 NPCATT_TALK。

<!-- ccb-lua-function:CcbNpcsApi.set_ai_policy -->
#### `ccb.services.npcs.set_ai_policy(handle, family, rule)` {#ccbnpcsapi-set_ai_policy}

修改指定 NPC 在瞄准（aim）、交战距离策略（engagement）、生化插件充能（cbm_recharge）或生化电量保留（cbm_reserve）四大策略族中的选定策略。更新瞄准或交战策略会自动使射程缓存失效，其中更新交战策略还会立即触发该 NPC 重新评估并换持更优武器。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `family`（<code>&#x27;aim&#x27;|&#x27;engagement&#x27;|&#x27;cbm_recharge&#x27;|&#x27;cbm_reserve&#x27;</code>）— 要修改的策略族名称，必须为 'aim'、'engagement'、'cbm_recharge' 或 'cbm_reserve' 之一。
    - `rule`（<code>string</code>）— 该策略族下的合法原生策略 ID 字符串（须存在于 services.npcs.ai_rule_catalog()[family] 中，否则抛出参数异常）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含修改前后的完整 AI 规则快照 before 与 after（均为 CcbNpcAiRulesSnapshot）。

<!-- ccb-lua-function:CcbNpcsApi.set_ally_override -->
#### `ccb.services.npcs.set_ally_override(handle, rule, state)` {#ccbnpcsapi-set_ally_override}

为指定 NPC 的某条盟友布尔行为规则设置或清除临时战术覆盖状态，而不改动其底层持久基础开关。设为 'allow' 或 'deny' 可临时强制开启或禁止该规则（也可通过 orders.run(handle, 'clear_temporary_rules') 批量清空），设为 'inherit' 则移除临时覆盖并恢复遵循底层基础开关。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `rule`（<code>string</code>）— 原生盟友规则 ID 字符串（须存在于 services.npcs.ai_rule_catalog().allies 中）。
    - `state`（<code>&#x27;inherit&#x27;|&#x27;allow&#x27;|&#x27;deny&#x27;</code>）— 目标覆盖状态，必须为 'inherit'（清除覆盖并继承基础开关）、'allow'（临时强制启用）或 'deny'（临时强制禁用）之一。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含修改前后的完整 AI 规则快照 before 与 after（均为 CcbNpcAiRulesSnapshot）。

<!-- ccb-lua-function:CcbNpcsApi.set_ally_rule -->
#### `ccb.services.npcs.set_ally_rule(handle, rule, enabled)` {#ccbnpcsapi-set_ally_rule}

设置或翻转指定 NPC 的某条盟友行为底层基础布尔开关，并在更新后自动刷新射程缓存及触发最优武器重选。当省略 enabled 时，会参照当前叠加了临时覆盖后的「实际生效状态」取反并写回底层基础开关；返回表中的 before 与 after 始终反映底层基础开关本身的状态。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `rule`（<code>string</code>）— 原生盟友规则 ID 字符串（须存在于 services.npcs.ai_rule_catalog().allies 中）。
    - `enabled`（<code>boolean</code>，可选）— 可选布尔值；显式传入 true 或 false 时直接设定底层基础标志，省略时按当前实际生效状态（含临时覆盖）取反切换底层标志。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 rule（规则 ID）、before、after（修改前后的底层基础布尔标志）与 changed（基础标志是否发生改变）。

<!-- ccb-lua-function:CcbNpcsApi.set_attitude -->
#### `ccb.services.npcs.set_attitude(handle, attitude)` {#ccbnpcsapi-set_attitude}

直接覆写指定 NPC 的底层态度枚举值，不触发阵营变更、随从名册增删或敌对事件广播等额外对话副作用。同时支持大写原生枚举名（如 'NPCATT_FOLLOW'）与小写简写名（如 'follow'）；若需要完整的招募或敌对化流程，请优先使用 join_player、become_hostile、start_fleeing 等高层方法。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `attitude`（<code>string</code>）— 目标态度名称字符串，支持 'null'、'talk'、'follow'、'lead'、'wait'、'mug'、'wait_for_leave'、'kill'、'flee'、'heal'、'activity'、'flee_temp'、'recover_goods' 或其对应的 'NPCATT_*' 大写形式。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（变更前后的 'NPCATT_*' 态度 ID 字符串）与 changed（布尔值）。

<!-- ccb-lua-function:CcbNpcsApi.set_class -->
#### `ccb.services.npcs.set_class(handle, class)` {#ccbnpcsapi-set_class}

更新指定存活 NPC 记录的职业标识（myclass）。该操作仅修改职业 ID 字段本身，不会重新随机生成或覆盖该 NPC 现有的属性、技能与随身装备。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `class`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标职业的 GameId（其 kind 必须为 'npc_class' 且在内容库中已定义）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（修改前后的 GameId&lt;npc_class&gt;）与 changed（布尔值）。

<!-- ccb-lua-function:CcbNpcsApi.set_companion_role -->
#### `ccb.services.npcs.set_companion_role(handle, role)` {#ccbnpcsapi-set_companion_role}

设置或清空指定 NPC 的同伴外派任务职责标识（companion_mission_role_id）。可传入空字符串 '' 清除职责，也可写入自定义 Mod 职责 ID 供 has_role_nearby 检索；返回表中的 native_menu_role 会指示该职责是否属于 open_companion_missions 支持的六种内置菜单职责。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `role`（<code>string</code>）— 职责 ID 字符串（允许为空字符串 '' 以清空职责，长度不超过 256 字节且不得包含空字符 \0）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（修改前后的职责字符串）、changed（布尔值）与 native_menu_role（是否属于六种原生同伴菜单职责）。

<!-- ccb-lua-function:CcbNpcsApi.set_faction -->
#### `ccb.services.npcs.set_faction(handle, faction)` {#ccbnpcsapi-set_faction}

切换指定存活 NPC 所属的阵营并同步刷新其底层阵营关联。该操作仅变更阵营归属，不会自动修改玩家随从名册或转移现金；若要将其正式招募为玩家队友，请使用 join_player 或 follow。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `faction`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标阵营的 GameId（其 kind 必须为 'faction' 且有效）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（切换前后的 GameId&lt;faction&gt;）与 changed（布尔值）。

<!-- ccb-lua-function:CcbNpcsApi.set_first_topic -->
#### `ccb.services.npcs.set_first_topic(handle, topic)` {#ccbnpcsapi-set_first_topic}

修改下次与该 NPC 开启常规交谈时默认进入的首个对话话题 ID（chatbin.first_topic）。常用于在任务阶段推进或关系变化后，持久改变该 NPC 的默认开场对话节点。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `topic`（<code>string</code>）— 新的起始话题 ID 字符串（长度必须为 1..256 字节，且不得包含 ASCII 控制字符）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（修改前后的首轮话题 ID 字符串）与 changed（布尔值）。

<!-- ccb-lua-function:CcbNpcsApi.set_goal -->
#### `ccb.services.npcs.set_goal(handle, goal)` {#ccbnpcsapi-set_goal}

为指定 NPC 规划大地图路线并正式下达远行任务（NPC_MISSION_TRAVELLING），同时清空其驻守点并将态度重置为 NPCATT_NULL。若目标大地图格无效或无法寻得可行路线，函数不会抛出异常，而是清空该 NPC 现有的远行目标与路径，并在 value 中返回 accepted = false 及具体原因。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `goal`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 远行目的地大地图地形格三维坐标，必须为 abs_omt 坐标系的 TripointCoord（Z 轴须在 -10..10 世界边界内）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，若寻路成功则 value 包含 accepted = true、changed、goal、path_length、mission 与 attitude；若不可达或目标无效则包含 accepted = false、changed = false、reason（'unreachable' 或 'invalid_target'）与 path_length = 0。

<!-- ccb-lua-function:CcbNpcsApi.set_guard_position -->
#### `ccb.services.npcs.set_guard_position(handle, position)` {#ccbnpcsapi-set_guard_position}

将指定 NPC 的精确驻守哨位（guard_pos）设定到给定的三维世界绝对地图格坐标。注意：与接受大地图地形格（abs_omt）的 set_goal 和 lead_to 不同，本函数要求传入细粒度的世界绝对地图格坐标（abs_ms）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 驻守哨位的世界绝对地图格坐标，必须为 abs_ms 坐标系的 TripointCoord（Z 轴须在 -10..10 世界边界内，可通过 services.coords.tripoint_abs_ms 构造）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 changed（驻守哨位是否发生改变）与 position（设定后的 abs_ms 坐标）。

<!-- ccb-lua-function:CcbNpcsApi.set_guarding -->
#### `ccb.services.npcs.set_guarding(handle, enabled)` {#ccbnpcsapi-set_guarding}

通过原生驻守指派流程开启或解除指定 NPC 的原地驻守状态。传入 true 时让该 NPC 在当前位置进入驻守职责（若位于玩家营地范围内则按原生逻辑登记为营地驻留人员），传入 false 时解除驻守恢复跟随或待命。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `enabled`（<code>boolean</code>）— 目标驻守状态；true 为指派驻守，false 为解除驻守。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含操作前后的完整 NPC 快照 before 与 after（均为 CcbNpcSnapshot）。

<!-- ccb-lua-function:CcbNpcsApi.set_radio_representative -->
#### `ccb.services.npcs.set_radio_representative(handle, avatar, enabled)` {#ccbnpcsapi-set_radio_representative}

开启或取消指定 NPC 作为玩家化身可通过双向无线电远程联络的阵营代表资格。开启后会同时置位该 NPC 的 faction_representative 标志并将其角色 ID 记入该玩家化身的无线电联络人列表，关闭时则同步清除。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 绑定该无线电联络人的玩家化身精确 GameHandle 句柄（必填，无全局默认回退）。
    - `enabled`（<code>boolean</code>）— 是否设为无线电阵营代表；true 为登记启用，false 为撤销移除。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 before、after（修改前后的布尔状态）、changed（布尔值）与 avatar_id（玩家化身整数角色 ID）。

<!-- ccb-lua-function:CcbNpcsApi.start_fleeing -->
#### `ccb.services.npcs.start_fleeing(handle)` {#ccbnpcsapi-start_fleeing}

通过原生对话逃跑效果让指定 NPC 立即进入逃离状态（NPCATT_FLEE），使其在后续行动轮中逃离玩家。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 attitude_before、attitude_after、topic_before、topic_after、changed 与 blocked_by_ally（恒为 false）。

<!-- ccb-lua-function:CcbNpcsApi.start_mugging -->
#### `ccb.services.npcs.start_mugging(handle)` {#ccbnpcsapi-start_mugging}

通过原生对话抢劫效果让指定 NPC 立即进入拦路抢劫状态（NPCATT_MUG），对玩家发起威吓索财行为。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 attitude_before、attitude_after、topic_before、topic_after、changed 与 blocked_by_ally（恒为 false）。

<!-- ccb-lua-function:CcbNpcsApi.stop_temporary_following -->
#### `ccb.services.npcs.stop_temporary_following(handle)` {#ccbnpcsapi-stop_temporary_following}

解除非盟友 NPC 的临时跟随状态，通过原生 stop_following 将其态度重置回 NPCATT_NULL。若目标 NPC 已是正式编入玩家阵营的盟友，本函数会自动跳过修改以保护队友关系，并在返回表中标记 blocked_by_ally = true（正式队友离队请改用 leave_player）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 attitude_before、attitude_after、topic_before、topic_after、changed 以及标明是否因正式盟友身份而拦截的 blocked_by_ally。

<!-- ccb-lua-function:CcbNpcsApi.take_control -->
#### `ccb.services.npcs.take_control(handle, avatar)` {#ccbnpcsapi-take_control}

不弹出选择菜单、直接将操控权从当前玩家化身 avatar 切换到指定的玩家盟友 NPC handle 身上。若目标 NPC 不是玩家盟友则返回 'not_an_ally' 错误；切换一旦完成，底层会交换角色实体存储并立即作废切换前捕获的所有存活 GameHandle，后续逻辑必须改用 value.avatar 中返回的新化身句柄。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要接管操控的存活盟友 NPC 精确 GameHandle 句柄（必须已属于玩家盟友）。
    - `avatar`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前受控的玩家化身精确 GameHandle 句柄（必填，无全局默认回退）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 avatar（新签发的当前受控玩家化身精确 GameHandle）、controlled_id（被接管角色整数 ID）、controlled_name（被接管角色名称）与 handles_invalidated（恒为 true）。

<!-- ccb-lua-function:CcbNpcsApi.visible_allies -->
#### `ccb.services.npcs.visible_allies()` {#ccbnpcsapi-visible_allies}

按场景原生遍历顺序获取当前现实泡内既属于玩家盟友、又处于当前玩家视野可见范围内的全部存活 NPC 快照数组。注意返回的是基于当前视线的即时场景快照，而非跨大地图的全局随从名册。

- **参数**
    - 无需传参
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 为当前视野内所有可见玩家盟友的稠密快照数组（CcbNpcSnapshot[]，每项均携带精确存活 GameHandle）。

<!-- ccb-lua-function:CcbNpcsApi.warn_player_departure -->
#### `ccb.services.npcs.warn_player_departure(handle)` {#ccbnpcsapi-warn_player_departure}

让指定 NPC 进入警告驱逐状态（NPCATT_WAIT_FOR_LEAVE），限令玩家离开并根据其性格侵略性将耐心倒计时（patience）重置为 15 - aggression。性格侵略性越高的 NPC 留给玩家撤离的回合数越少，耐心耗尽后会转为敌对。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 patience_before、patience_after（重置前后的整数耐心值）与 attitude（切换后的态度 ID 字符串 'NPCATT_WAIT_FOR_LEAVE'）。

### `CcbNpcOrdersApi` {#ccbnpcordersapi}

<!-- ccb-lua-class:CcbNpcOrdersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18183</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18183)

services.npcs.orders 是 NPC 快捷战术指令与原生管理面板子服务，封装了原生对话动作中的下马、丢弃随身物品、丢弃武器、唤醒、清除临时规则、带路撤离等单步指令，以及自动拾取白名单、武术流派选择和角色属性单界面。Mod 作者可在自定义交互菜单或同伴管理脚本中对存活 NPC 直接下达指令或同步唤起原生配置窗口。所有方法均要求传入当前世界代次有效的精确 NPC GameHandle，不会按位置或名称隐式猜测目标。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbNpcOrdersApi.choose_combat_style -->
#### `CcbNpcOrdersApi.choose_combat_style(handle)` {#ccbnpcordersapi-choose_combat_style}

为指定 NPC 同步打开原生的武术与格斗流派选择菜单，允许从该 NPC 已习得的流派列表中切换当前使用的战斗流派。菜单关闭后会记录并返回切换前后的流派 ID 及是否发生更改。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 changed（流派是否改变）、before 与 after（切换前后的 GameId&lt;martial_art&gt;）。

<!-- ccb-lua-function:CcbNpcOrdersApi.open_character_sheet -->
#### `CcbNpcOrdersApi.open_character_sheet(handle)` {#ccbnpcordersapi-open_character_sheet}

同步打开指定 NPC 的原生角色属性详情界面，向玩家展示该 NPC 的四维属性、技能等级、特质变异与状态效果。这是一个只读界面查看操作，玩家关闭窗口后函数即返回完成确认。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 completed（恒为 true）与 npc_id（该 NPC 的原生整数角色 ID）。

<!-- ccb-lua-function:CcbNpcOrdersApi.open_pickup_rules -->
#### `CcbNpcOrdersApi.open_pickup_rules(handle)` {#ccbnpcordersapi-open_pickup_rules}

为指定 NPC 同步打开原生的自动拾取白名单规则编辑界面（不要求该 NPC 具有玩家盟友身份）。窗口关闭后汇报打开前后该 NPC 的拾取白名单是否包含有效规则条目。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄（无需是玩家盟友）。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 had_rules_before 与 has_rules_after 两个布尔字段，分别表示编辑前后拾取白名单是否非空。

<!-- ccb-lua-function:CcbNpcOrdersApi.run -->
#### `CcbNpcOrdersApi.run(handle, order)` {#ccbnpcordersapi-run}

对指定 NPC 立即执行一项原生单步战术或日常指令，支持下马、原地丢弃携带物品、丢弃手持武器、唤醒、清除临时 AI 覆盖规则以及带路前往安全地带。注意：当 order 为 'drop_weapon' 且该 NPC 当前未持握任何武器时，会返回 error.code 为 'unarmed' 的失败结果；若传入未定义的指令字符串则会直接抛出参数异常。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的精确 GameHandle 句柄。
    - `order`（<code>&#x27;dismount&#x27;|&#x27;drop_carried_items&#x27;|&#x27;drop_weapon&#x27;|&#x27;wake&#x27;|&#x27;clear_temporary_rules&#x27;|&#x27;lead_to_safety&#x27;</code>）— 要下达的指令名称，必须为 'dismount'（下马）、'drop_carried_items'（原地丢弃随身物品）、'drop_weapon'（丢弃手持武器）、'wake'（唤醒睡眠中的 NPC）、'clear_temporary_rules'（清除所有临时 AI 规则覆盖）或 'lead_to_safety'（带路撤往安全处）之一。
- **返回值**
    - 返回 CcbResult；当 ok 为 true 时，value 表包含 order、mounted_before/mounted_after（执行前后骑乘状态）、armed_before/armed_after（执行前后持武状态）以及 before/after（执行前后的 CcbNpcProviderState 状态快照）。

### `CcbNpcMissionsApi` {#ccbnpcmissionsapi}

<!-- ccb-lua-class:CcbNpcMissionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18043</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18043)

管理特定 NPC 对话槽位（chatbin）中提供与已指派任务的专用服务接口，挂载于 `ccb.services.npcs.missions`。Mod 作者在编写自定义 NPC 任务委托对话、选中任务目标条件分支以及任务报酬结算逻辑时使用该模块。所有函数均必须显式传入存活的提供方 NPC 句柄（绝不隐式推断环境对话对象）；若当前正处于与该 NPC 的活动对话会话中，选中任务状态与参与方权限会自动同原生对话上下文保持一致。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbNpcMissionsApi.add_assigned -->
#### `CcbNpcMissionsApi.add_assigned(provider, owner, mission)` {#ccbnpcmissionsapi-add_assigned}

以指定 NPC 为任务发布者新建并预留一个指定类型的任务实例，随即直接指派给目标玩家角色并记入该 NPC 的已指派任务列表。若预留或原生指派过程中发生拒绝或异常，引擎会自动回滚新建实例，避免残留悬空任务记录。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为任务发布方并持有已指派记录的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 直接承接该任务的存活玩家角色（Avatar）句柄（`GameHandle`），不会隐式选择默认玩家。
    - `mission`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要创建并指派的任务类型定义 ID（`GameId<mission>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcMissionAssignmentResult` 表（包含新建任务的 `mission` 快照、`owner` 句柄，以及操作前后的提供者任务状态 `before` 与 `after`）；被引擎拒绝时 `error.code` 为 `"rejected"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.assign_selected -->
#### `CcbNpcMissionsApi.assign_selected(provider, owner)` {#ccbnpcmissionsapi-assign_selected}

将该 NPC 当前选中的未指派可接任务正式指派给目标玩家或当前活动对话参与方，并将其从 NPC 的可接列表移入已指派列表。仅当选中任务属于该 NPC 且尚处于未指派（available）状态时才允许指派。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有当前选中待接任务的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 承接该任务的存活玩家角色或当前活动远程控制对话参与方句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcMissionActionResult` 表（`action == "assign"`，含操作前后 NPC 任务集合快照与提供者自身状态快照）；若无选中任务或任务不可接取，则 `error.code` 为 `"no_selected_mission"` 或 `"not_available"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.assigned_for_owner -->
#### `CcbNpcMissionsApi.assigned_for_owner(provider, owner)` {#ccbnpcmissionsapi-assigned_for_owner}

查询通过该 NPC 指派且归属于指定玩家（或当前活动对话参与方）的有效任务列表。过滤规则与原生对话系统完全一致，能够避免将 NPC 名下指派给其他角色的任务混淆进当前对话所有者的视图中。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发布并管理任务列表的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要筛选名下已承接任务的存活玩家角色或当前活动对话参与方句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为按该 `owner` 过滤后的 `CcbNpcMissionPage` 分页表（最多返回 256 条有效任务快照 `items`，并附带 `total`、`returned` 与 `truncated`）。

<!-- ccb-lua-function:CcbNpcMissionsApi.available_count -->
#### `CcbNpcMissionsApi.available_count(provider)` {#ccbnpcmissionsapi-available_count}

统计该 NPC 当前可供接取的有效、未指派任务总数。采用与原生对话相同的过滤逻辑，自动剔除已失效、非本 NPC 发布或已被接走的任务条目。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要统计可接任务数量的存活 NPC 句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为非负整数，表示该 NPC 当前提供的有效未指派任务数量。

<!-- ccb-lua-function:CcbNpcMissionsApi.claim_selected_reward -->
#### `CcbNpcMissionsApi.claim_selected_reward(provider, owner)` {#ccbnpcmissionsapi-claim_selected_reward}

为已成功完结的当前选中任务结算通用 NPC 任务报酬，将任务价值累加到该 NPC 对目标玩家的欠款/好感信用余额（`owed`）中并标记报酬已领取。每个任务实例的通用报酬只能领取一次，且在提交前会预检成功状态、通用报酬开关及整数溢出边界。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发放通用任务报酬的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 拥有该已成功任务的存活玩家角色或当前活动对话参与方句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcMissionActionResult` 表（`action == "reward"`，`owed_delta` 记录本次记入 NPC 欠款余额的报酬增量）；若前置校验不通过，`error.code` 为 `"not_successful"`、`"no_generic_reward"`、`"already_claimed"` 或 `"reward_overflow"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.clear_selected -->
#### `CcbNpcMissionsApi.clear_selected(provider, owner)` {#ccbnpcmissionsapi-clear_selected}

从该 NPC 的已指派列表中清理一个已经结束（完成或失败）的当前选中任务；若该任务配置了后续任务（`follow_up`），会自动预留该后续任务并放入 NPC 的可接任务列表。清理完成后会自动将 NPC 或当前对话讲者的默认选中任务推进到剩余的首个有效任务。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 清理已结束任务的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 拥有该已结束任务的存活玩家角色或当前活动对话参与方句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcMissionActionResult` 表（`action == "clear"`，反映旧任务移出、后续任务生成以及选中项更新后的状态）；若选中任务仍在进行中则 `error.code` 为 `"not_finished"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.fail_selected -->
#### `CcbNpcMissionsApi.fail_selected(provider, owner)` {#ccbnpcmissionsapi-fail_selected}

将该 NPC 名下指派给目标玩家的当前选中进行中任务结算为失败，并同步施加原生 NPC 印象惩罚（信任度 `-1`、看重度 `-1`、愤怒值 `+1`）。仅对处于活动进行中（`in_progress`）状态的选中任务生效。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发布该任务的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 承接该进行中任务的存活玩家角色或当前活动对话参与方句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcMissionActionResult` 表（`action == "failure"`，包含结算前后的任务集合状态与提供者状态快照）；若选中任务并非进行中状态则 `error.code` 为 `"not_active"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.offer -->
#### `CcbNpcMissionsApi.offer(provider, mission)` {#ccbnpcmissionsapi-offer}

以指定 NPC 为发布者新建并预留一个未指派的任务实例，将其追加到该 NPC 的可接任务列表（`chatbin.missions`）中供后续对话或脚本指派。若列表写入失败会自动回滚已预留的任务实例。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供该新任务的存活 NPC 句柄（`GameHandle`）。
    - `mission`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要预留并挂入可接列表的任务类型定义 ID（`GameId<mission>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcMissionOfferResult` 表（含新建未指派任务的 `mission` 快照，以及操作前后的提供者任务状态 `before` 与 `after`）。

<!-- ccb-lua-function:CcbNpcMissionsApi.open_selected_reward_trade -->
#### `CcbNpcMissionsApi.open_selected_reward_trade(provider, owner)` {#ccbnpcmissionsapi-open_selected_reward_trade}

按原生 `mission_reward` 流程将当前选中任务的价值记入 NPC 欠款一次，并立即打开或向当前对话排队打开原生任务报酬交易界面。在活动对话之外独立运行时，`owner` 必须是当前主控玩家角色，且未选中任务时会保留原生的诊断处理路径。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为原生对话交易提供方（beta）的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前主控玩家角色或活动对话中受玩家控制的参与方句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；当原生报酬交易窗口成功打开或已排入当前对话队列时 `value` 为布尔值 `true`；若交易不可用或参与方不匹配，则 `error.code` 为 `"reward_trade_unavailable"` 或 `"unsupported_participants"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.select -->
#### `CcbNpcMissionsApi.select(provider, token)` {#ccbnpcmissionsapi-select}

将该 NPC 所提供或已指派的具体任务实例设为该 NPC（或当前活动对话讲者）的当前选中任务。目标任务必须唯一归属于该 NPC 的可接或已指派集合，且在活动对话中必须对当前对话参与方可见。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 拥有该任务实例的存活 NPC 句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 由该 NPC 提供或已指派的具体任务实例令牌（`MissionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含切换前后提供者任务状态快照 `before` 与 `after` 的 `CcbNpcMissionsStateResult` 表；任务不属于该 NPC 或无权在当前对话中选中时返回 `"not_provided_here"` 或 `"wrong_assignee"` 错误。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_condition -->
#### `CcbNpcMissionsApi.selected_condition(provider, owner, predicate)` {#ccbnpcmissionsapi-selected_condition}

针对该 NPC（或当前活动对话）的当前选中任务评估指定的原生任务状态谓词（目标已完成、目标未完成或已失败）。若当前没有选中任务或选中的任务指针已失效，不报错而是返回布尔结果 `false`。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有当前选中任务的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于检查物品与世界目标达成情况的存活玩家角色或当前活动对话参与方句柄（`GameHandle`）。
    - `predicate`（<code>CcbNpcSelectedMissionPredicate</code>）— 要评估的原生选中任务谓词名称（`CcbNpcSelectedMissionPredicate`），取值为 `'complete'`、`'incomplete'` 或 `'failed'`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值（缺失或过期的选中项固定返回 `false`）；若传入未知的谓词名称则 `error.code` 为 `"invalid_predicate"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_generic_rewards -->
#### `CcbNpcMissionsApi.selected_has_generic_rewards(provider)` {#ccbnpcmissionsapi-selected_has_generic_rewards}

检查该 NPC（或当前活动对话）的当前选中任务是否配置了通用 NPC 任务报酬（`has_generic_rewards`）。行为与原生对话条件一致：当未选中任何任务（空指针）时静默返回 `true` 且不输出原生调试告警，而当非空选中指针已失效时返回错误。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要检查当前选中任务报酬属性的存活 NPC 句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值（未选中任务时返回 `true`）；若原本选中的非空任务已销毁失效，则 `error.code` 为 `"stale_mission"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.selected_has_goal -->
#### `CcbNpcMissionsApi.selected_has_goal(provider, goal)` {#ccbnpcmissionsapi-selected_has_goal}

检查该 NPC（或当前活动对话）的当前选中任务是否采用指定的原生任务目标枚举类型（`mission_goal`）。当没有选中任务或选中任务已失效时返回 `false`。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有当前选中任务的存活 NPC 句柄（`GameHandle`）。
    - `goal`（<code>CcbNpcMissionGoal</code>）— 原生 `mission_goal` 枚举名称字符串（`CcbNpcMissionGoal`，例如 `'MGOAL_FIND_ITEM'`、`'MGOAL_KILL_MONSTER'` 等）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表示目标枚举是否一致的布尔值；若 `goal` 不是合法的原生任务目标名称则 `error.code` 为 `"invalid_mission_goal"`。

<!-- ccb-lua-function:CcbNpcMissionsApi.state -->
#### `CcbNpcMissionsApi.state(provider)` {#ccbnpcmissionsapi-state}

读取指定 NPC 当前完整的对话任务状态快照，包括可接任务页、已指派任务页以及当前选中任务。若在与该 NPC 的活动对话中读取，会自动同步该对话讲者的选中任务与参与方已指派列表，并通过 `selected_stale` / `selected_invalid` 标记异常选中状态。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要查询任务状态的存活 NPC 句柄（`GameHandle`），不会隐式选择环境 NPC。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcMissionsState` 快照表（包含 `provider_id`、`available`、`assigned`、有效时的 `selected` 快照以及 `selected_stale` / `selected_invalid` 诊断字段）。

<!-- ccb-lua-function:CcbNpcMissionsApi.succeed_selected -->
#### `CcbNpcMissionsApi.succeed_selected(provider, owner, force)` {#ccbnpcmissionsapi-succeed_selected}

将该 NPC 名下指派给目标玩家的当前选中进行中任务按成功收尾结算（`wrap_up`），并根据任务价值同步提升该 NPC 对玩家的好感（`value` 增加、`anger` 降低）及其所属阵营的声望与实力。默认要求任务原生目标已达成；若需在目标未完成时强行结案，须显式传入 `force = true`。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发布该任务的存活 NPC 句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 承接该进行中任务的存活玩家角色或当前活动对话参与方句柄（`GameHandle`）。
    - `force`（<code>boolean</code>，可选）— 可选布尔值；设为 `true` 时允许跳过目标完成度检查强制成功结算，省略或为 `false` 时目标未完成会拒绝结算。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcMissionActionResult` 表（`action == "success"`，`forced` 标记是否使用了未完成目标的强制覆盖，并附带操作前后的任务与提供者快照）；目标未完成且未强制覆盖时 `error.code` 为 `"goal_incomplete"`。

### `CcbNpcMedicalApi` {#ccbnpcmedicalapi}

<!-- ccb-lua-class:CcbNpcMedicalApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18106)

提供由指定 NPC 医护角色执行的伤情救治、CBM 生化插件安装/拆除手术及仿生义肢维修服务，挂载于 `ccb.services.npcs.medical`。Mod 作者在实现聚落诊所医生、随队军医交互或剧情手术事件时使用该模块。所有接口均需写权限且必须显式传入提供方 NPC 与患者角色句柄，不会隐式回退到全局主控玩家。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbNpcMedicalApi.open_bionic_service -->
#### `CcbNpcMedicalApi.open_bionic_service(provider, operation, patient)` {#ccbnpcmedicalapi-open_bionic_service}

由指定 NPC 作为主刀医护人员，为目标角色打开原生 CBM 生化插件安装或拆除手术服务流程。患者可以是玩家、任意存活 NPC 乃至提供方 NPC 本人，不受盟友身份限制。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 负责执行生化插件手术的存活 NPC 句柄（`GameHandle`）。
    - `operation`（<code>&#x27;install&#x27;|&#x27;remove&#x27;</code>）— 手术操作类型，取值为 `'install'`（安装生化插件）或 `'remove'`（拆除生化插件）；其他取值会抛出参数异常。
    - `patient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接受手术的存活角色句柄（`GameHandle`），支持玩家、任意 NPC 或 `provider` 自身，无隐式主控玩家回退。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `operation`、`changed`（患者已安装生化插件数量是否有变动）以及手术前后 `patient_before`、`patient_after`、`provider_before`、`provider_after` 状态快照的表。

<!-- ccb-lua-function:CcbNpcMedicalApi.provide_aid -->
#### `CcbNpcMedicalApi.provide_aid(provider, patient, level, include_allies)` {#ccbnpcmedicalapi-provide_aid}

由指定 NPC 为当前主控玩家角色（可选连同同行盟友）执行基础或高级医疗包扎与外伤救治。底层对应原生的 `lesser_give_aid` / `give_aid` 及其全队变体，并在返回结果中完整记录救治前后的角色生命与创伤状态。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供医疗救治的存活 NPC 句柄（`GameHandle`）。
    - `patient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接受救治的当前主控玩家角色（Avatar）句柄（`GameHandle`）；必填且必须是当前主控玩家，无隐式回退。
    - `level`（<code>&#x27;basic&#x27;|&#x27;advanced&#x27;</code>，可选）— 可选救治等级，取值为 `'basic'`（基础救治）或 `'advanced'`（高级救治）；省略时默认为 `'basic'`。
    - `include_allies`（<code>boolean</code>，可选）— 可选布尔值；设为 `true` 时一并救治玩家的随行盟友，省略时默认为 `false`（仅救治玩家本人）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `level`、`include_allies` 以及救治前后 `patient_before`、`patient_after`、`provider_before`、`provider_after` 状态快照的表。

<!-- ccb-lua-function:CcbNpcMedicalApi.repair_bionic_limbs -->
#### `CcbNpcMedicalApi.repair_bionic_limbs(provider, patient)` {#ccbnpcmedicalapi-repair_bionic_limbs}

由指定 NPC 为当前主控玩家角色执行仿生义肢（Bionic Limbs）修复服务。患者参数必须显式指向当前主控玩家角色，否则会以 `"invalid_patient"` 错误拒绝。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供仿生义肢修复的存活 NPC 句柄（`GameHandle`）。
    - `patient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接受修复的当前主控玩家角色（Avatar）句柄（`GameHandle`）；必填，无隐式回退。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含修复前后患者与提供方生命值及身体状态快照（`patient_before`、`patient_after`、`provider_before`、`provider_after`）的表。

### `CcbNpcTrainingApi` {#ccbnpctrainingapi}

<!-- ccb-lua-class:CcbNpcTrainingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18150</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18150)

用于查询角色间可传授的技能、专长、武术流派与法术目录，并发起单人授课或多人研讨班（`ACT_TRAIN`）训练活动，挂载于 `ccb.services.npcs.training`。Mod 作者在制作门派导师、付费教学对话或随从互教机制时使用该模块。授课教师与受训学员均须通过精确的存活角色句柄传入，且直接启动训练前会严格校验教师对每位学员的授课资格。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbNpcTrainingApi.offerings -->
#### `CcbNpcTrainingApi.offerings(teacher, student)` {#ccbnpctrainingapi-offerings}

查询指定教师角色当前可向指定学员角色传授的全部技能、专长（Proficiency）、武术流派与法术清单。返回的数据为脱离底层对象的独立快照，保留原生教学排序，适合在自定义教学菜单中先行展示与校验。

- **参数**
    - `teacher`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 担任授课教师的存活角色（NPC 或玩家角色）句柄（`GameHandle`）。
    - `student`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接受教学资格评估的存活学员角色句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbNpcTrainingOfferings` 快照表，包含 `skills`、`proficiencies`、`styles`、`spells` 四个 `GameId` 数组、对应数量统计字段以及表示是否存在任一可教项目的 `has_any` 布尔值。

<!-- ccb-lua-function:CcbNpcTrainingApi.start -->
#### `CcbNpcTrainingApi.start(teacher, students, subject)` {#ccbnpctrainingapi-start}

让指定教师立即向 1 至 64 名指定学员传授给定的技能、专长、武术流派或法术，将教师与学员置入 `ACT_TRAIN` 训练活动。启动前会校验所有学员句柄互不重复且不包含教师本人，并确认教师对数组中的每一位学员都具备该科目的传授条件。

- **参数**
    - `teacher`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 担任授课教师的存活角色（NPC 或玩家角色）句柄（`GameHandle`）。
    - `students`（<code>GameHandle[]</code>）— 1 起始的非空稠密存活学员句柄数组（`GameHandle[]`，长度 `1..64`，元素不得重复且不能包含 `teacher`）。
    - `subject`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要传授的科目定义 ID，必须是 `GameId<skill>`、`GameId<proficiency>`、`GameId<martial_art>` 或 `GameId<spell>` 之一。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `started`（教师是否已进入 `ACT_TRAIN`）、`teacher`、`subject`、`student_count` 及 `teacher_activity_before` / `teacher_activity_after` 的表；若任一学员不在该科目的可教范围内则 `error.code` 为 `"not_offered"`。

<!-- ccb-lua-function:CcbNpcTrainingApi.start_selected -->
#### `CcbNpcTrainingApi.start_selected(provider, student, mode)` {#ccbnpctrainingapi-start_selected}

基于该 NPC 在原生对话中已选定的课程，按单人受训、多人研讨班或玩家反教 NPC 三种模式之一发起训练。在远程或付费对话会话中，研讨班可能会先排队弹出同行随从选择界面，付费课程也可能会在正式进入 `ACT_TRAIN` 前排队等待交易付款确认。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 关联了已选定对话课程的存活 NPC 句柄（`GameHandle`）。
    - `student`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前主控玩家角色或活动对话中受玩家控制的参与方句柄（`GameHandle`）；当 `mode` 为 `'npc'` 时，由该玩家参与方向 `provider` 授课。
    - `mode`（<code>&#x27;player&#x27;|&#x27;seminar&#x27;|&#x27;npc&#x27;</code>）— 授课模式：`'player'` 表示 NPC 单独教玩家，`'seminar'` 表示开启允许玩家挑选附近合格随从与自己共同受训的研讨班，`'npc'` 表示由玩家教该 NPC。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `mode`、`provider`、`student` 以及反映双方当前是否已进入 `ACT_TRAIN` 活动的布尔标记 `provider_training` 与 `player_training` 的表。

### `CcbNpcGroomingApi` {#ccbnpcgroomingapi}

<!-- ccb-lua-class:CcbNpcGroomingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18124)

提供由理发师或美容服务 NPC 为主控玩家打开发型/胡须造型选择器以及进行理发、剃须的服务接口，挂载于 `ccb.services.npcs.grooming`。Mod 作者在构建据点理发店、生活品质提升服务与士气互动脚本时使用该模块。所有操作均要求显式传入服务提供方 NPC 与当前主控玩家角色（Avatar）句柄，不支持隐式角色回退。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbNpcGroomingApi.open_style -->
#### `CcbNpcGroomingApi.open_style(provider, client, area)` {#ccbnpcgroomingapi-open_style}

由指定 NPC 理发师为当前主控玩家打开原生的发型或胡须造型更换界面（对应 `barber_hair` 与 `barber_beard`）。完成后会统计并返回玩家角色在更换造型前后的外观特征（Mutation）数量变化。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供造型修剪服务的存活 NPC 句柄（`GameHandle`）。
    - `client`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接受造型修剪的当前主控玩家角色（Avatar）句柄（`GameHandle`）；必填，无隐式回退。
    - `area`（<code>&#x27;hair&#x27;|&#x27;beard&#x27;</code>）— 要更换造型的部位，取值为 `'hair'`（发型）或 `'beard'`（胡须造型）；其他字符串会抛出参数异常。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `area`、`completed`（`true`）以及操作前后玩家特征计数 `mutation_count_before` 与 `mutation_count_after` 的表。

<!-- ccb-lua-function:CcbNpcGroomingApi.provide -->
#### `CcbNpcGroomingApi.provide(provider, client, service)` {#ccbnpcgroomingapi-provide}

由指定 NPC 为当前主控玩家执行一次理发或剃须洗护服务（对应原生 `buy_haircut` 与 `buy_shave`）。除应用原生心情与清洁效果外，还会返回服务前后玩家角色的状态快照。

- **参数**
    - `provider`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供理发或剃须服务的存活 NPC 句柄（`GameHandle`）。
    - `client`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接受服务的当前主控玩家角色（Avatar）句柄（`GameHandle`）；必填，无隐式回退。
    - `service`（<code>&#x27;haircut&#x27;|&#x27;shave&#x27;</code>）— 服务项目名称，取值为 `'haircut'`（理发）或 `'shave'`（剃须）；其他取值会抛出参数异常。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `service` 以及服务前后客户角色状态快照 `before` 与 `after` 的表。

### `ccb.services.factions` {#ccbfactionsapi}

<!-- ccb-lua-class:CcbFactionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17201</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17201)

世界中各阵营（Faction）档案、成员名册、玩家声望、规模实力、食物营养储备、行事策略及阵营间外交关系的查询与修改接口，挂载于 `ccb.services.factions`。Mod 作者在设计派系声望奖惩、阵营同盟/敌对演化或据点后勤联动系统时使用该模块。查询接口均返回脱离底层引用的有界分页快照，修改接口则会对数值区间与名称字节长度做严格边界检查。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbFactionsApi.food -->
#### `ccb.services.factions.food(id, options)` {#ccbfactionsapi-food}

读取指定阵营当前的共享食物热量储备（千卡）以及分页展示的维生素营养储量明细。维生素条目按内部维生素 ID 顺序分页返回，便于安全检视含大量自定义营养素的阵营库存。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询食物与营养储备的阵营 ID（`GameId<faction>`）。
    - `options`（[<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions)，可选）— 可选分页配置表（`CcbFactionQueryOptions`），支持 `offset`（起始偏移，范围 `0..1000000`，默认 `0`）与 `limit`（维生素分页条数上限，默认 `64`，最大截断至 `256`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含整数 `kcal`（总千卡数）与 `vitamins` 分页表（`items` 每项含 `GameId<vitamin>` 类型的 `id` 与整数 `amount`，外加 `offset`、`limit`、`total`、`returned`、`has_more`）的表。

<!-- ccb-lua-function:CcbFactionsApi.for_character -->
#### `ccb.services.factions.for_character(character)` {#ccbfactionsapi-for_character}

查询指定存活角色当前隶属的阵营详情快照。必须传入精确的存活角色句柄，不会隐式回退到全局主控玩家。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要查询所属阵营的存活角色句柄（`GameHandle`），无全局玩家回退。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为该角色所属阵营的 `CcbFactionSnapshot` 快照表；若该角色当前没有有效所属阵营，则 `error.code` 为 `"not_found"`。

<!-- ccb-lua-function:CcbFactionsApi.get -->
#### `ccb.services.factions.get(id)` {#ccbfactionsapi-get}

按阵营 ID 读取单个阵营的完整状态快照，包括名称、简介、玩家知晓状态、声望、资源实力、策略、货币及成员规模。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要读取详情的阵营 ID（`GameId<faction>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbFactionSnapshot` 完整快照表；若当前世界中不存在该阵营则 `error.code` 为 `"not_found"`。

<!-- ccb-lua-function:CcbFactionsApi.list -->
#### `ccb.services.factions.list(options)` {#ccbfactionsapi-list}

按阵营 ID 字典序分页列出当前世界中的阵营快照，可选通过关键字同时对阵营 ID 与显示名称进行不区分 ASCII 大小写的子串过滤。

- **参数**
    - `options`（[<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions)，可选）— 可选查询与分页配置表（`CcbFactionQueryOptions`），支持 `offset`（范围 `0..1000000`，默认 `0`）、`limit`（默认 `64`，最大截断至 `256`）及 `query`（最多 128 字节的过滤词，默认不过滤）；省略时使用默认分页列出全部阵营。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbFactionPage` 分页表（含 `items` 阵营快照数组、`offset`、`limit`、`total`、`returned` 与 `has_more`）。

<!-- ccb-lua-function:CcbFactionsApi.members -->
#### `ccb.services.factions.members(id, options)` {#ccbfactionsapi-members}

分页查询指定阵营登记在册的成员记录列表，包含每位成员的角色数值 ID、姓名及玩家是否已结识该成员。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询成员名册的阵营 ID（`GameId<faction>`）。
    - `options`（[<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions)，可选）— 可选分页配置表（`CcbFactionQueryOptions`），支持 `offset`（范围 `0..1000000`，默认 `0`）与 `limit`（默认 `64`，最大截断至 `256`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为成员分页表，其中 `items` 每项包含 `id`（整数角色 ID）、`name`（姓名）与 `known_by_player`（布尔值），并带有 `offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbFactionsApi.modify_food -->
#### `ccb.services.factions.modify_food(id, kcal)` {#ccbfactionsapi-modify_food}

按给定的非零千卡增量增加或扣减指定阵营的食物热量储备。扣减数量超过当前可用食物热量时会自动截断至扣完为止（不会扣成负数），并在返回表中的 `clamped` 字段标明是否发生了截断。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要增减食物储备的阵营 ID（`GameId<faction>`）。
    - `kcal`（<code>integer</code>）— 非零食物热量变化值（单位：千卡 kcal，范围 `-1000000000..1000000000`；正数为增加，负数为消耗，传入 `0` 会抛出参数异常）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `requested`（请求千卡增量）、`applied`（实际生效千卡增量）、`before`、`after` 与 `clamped` 布尔值的表。

<!-- ccb-lua-function:CcbFactionsApi.modify_reputation -->
#### `ccb.services.factions.modify_reputation(id, deltas)` {#ccbfactionsapi-modify_reputation}

对指定阵营面向玩家的声望维度（好感度 `likes`、敬意度 `respects`、信任度 `trusts`）施加相对整数增减。未在参数表中列出的声望字段保持原值不变。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要调整玩家声望的阵营 ID（`GameId<faction>`）。
    - `deltas`（<code>table&lt;string, integer&gt;</code>）— 声望增量表，至少提供 `likes`、`respects` 或 `trusts` 中的一个整数增量（每项范围 `-1000000..1000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含修改前后声望快照 `before` 与 `after`（`CcbFactionReputation`）的表。

<!-- ccb-lua-function:CcbFactionsApi.modify_resources -->
#### `ccb.services.factions.modify_resources(id, deltas)` {#ccbfactionsapi-modify_resources}

对指定阵营的宏观规模与资源指标（人员规模 `size`、战斗实力 `power`、财富 `wealth`）施加相对整数增减。各项指标在加减后均会以 `0` 为下限进行非负截断，未传入的字段保持不变。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要调整宏观资源指标的阵营 ID（`GameId<faction>`）。
    - `deltas`（<code>table&lt;string, integer&gt;</code>）— 资源增量表，至少提供 `size`、`power` 或 `wealth` 中的一个整数增量（每项范围 `-1000000000..1000000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含修改前后阵营资源快照 `before` 与 `after`（`CcbFactionResources`）的表。

<!-- ccb-lua-function:CcbFactionsApi.relationship -->
#### `ccb.services.factions.relationship(id, target)` {#ccbfactionsapi-relationship}

查询源阵营 `id` 对目标阵营 `target` 的单向外交关系标志快照。即使双方尚未显式配置外交关系记录，也会返回全部标志均为 `false` 且 `defined = false` 的完整结构化快照。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 外交关系的主体源阵营 ID（`GameId<faction>`）。
    - `target`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 外交关系所针对的目标阵营 ID（`GameId<faction>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `target`、`defined`（是否已显式登记关系）及 `kill_on_sight`、`watch_your_back`、`share_my_stuff`、`share_public_goods`、`guard_your_stuff`、`lets_you_in`、`defend_your_space`、`knows_your_voice` 八个布尔标志的关系快照表。

<!-- ccb-lua-function:CcbFactionsApi.relationships -->
#### `ccb.services.factions.relationships(id, options)` {#ccbfactionsapi-relationships}

分页列出指定阵营当前已显式登记的全部对外阵营外交关系快照。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要枚举对外关系列表的阵营 ID（`GameId<faction>`）。
    - `options`（[<code>CcbFactionQueryOptions</code>](#ccbfactionqueryoptions)，可选）— 可选分页配置表（`CcbFactionQueryOptions`），支持 `offset`（范围 `0..1000000`，默认 `0`）与 `limit`（默认 `64`，最大截断至 `256`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为外交关系分页表（含 `items` 单向关系快照数组、`offset`、`limit`、`total`、`returned` 与 `has_more`）。

<!-- ccb-lua-function:CcbFactionsApi.rename -->
#### `ccb.services.factions.rename(id, name)` {#ccbfactionsapi-rename}

修改指定阵营在当前世界存档中的显示名称。新名称不得为空、不得超过 40 字节，且不能包含任何控制字符。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要重命名的阵营 ID（`GameId<faction>`）。
    - `name`（<code>string</code>）— 新的非空阵营名称字符串（长度 1..40 字节，禁止包含 ASCII 控制字符）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含修改前后阵营名称 `before` 与 `after` 的表。

<!-- ccb-lua-function:CcbFactionsApi.set_known -->
#### `ccb.services.factions.set_known(id, known)` {#ccbfactionsapi-set_known}

设置玩家角色是否已知晓指定阵营（决定该阵营是否显示在玩家的已知阵营情报列表中）。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要更新知晓状态的阵营 ID（`GameId<faction>`）。
    - `known`（<code>boolean</code>）— 布尔值；`true` 表示标记为玩家已知，`false` 表示标记为玩家未知。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含变更前后布尔状态 `before`、`after` 以及 `changed` 的表。

<!-- ccb-lua-function:CcbFactionsApi.set_policy -->
#### `ccb.services.factions.set_policy(id, options)` {#ccbfactionsapi-set_policy}

更新指定阵营的食物消耗开关和/或玩家拿取阵营物品时的偷窃确认策略。至少须指定一个策略字段，省略的字段保留原有设置。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要修改策略的阵营 ID（`GameId<faction>`）。
    - `options`（[<code>CcbFactionPolicyOptions</code>](#ccbfactionpolicyoptions)）— 策略选项表（`CcbFactionPolicyOptions`），至少提供布尔值 `consumes_food`（是否消耗有限食物库存）和字符串 `stealing`（取值为 `'ask'` 每次询问、`'always'` 总是允许偷取或 `'never'` 绝不偷取）中的一项。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含更新前后阵营策略快照 `before` 与 `after`（`CcbFactionPolicy`）的表。

<!-- ccb-lua-function:CcbFactionsApi.set_relationship -->
#### `ccb.services.factions.set_relationship(id, target, options)` {#ccbfactionsapi-set_relationship}

设置或局部更新源阵营 `id` 对目标阵营 `target` 的单向外交关系布尔标志。源阵营与目标阵营都必须存在于当前世界中，未在 `options` 中列出的关系标志保持原值。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 外交关系的主体源阵营 ID（`GameId<faction>`）。
    - `target`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 外交关系的目标阵营 ID（`GameId<faction>`），必须同样是当前世界中已存在的阵营。
    - `options`（[<code>CcbFactionRelationshipOptions</code>](#ccbfactionrelationshipoptions)）— 外交关系标志表（`CcbFactionRelationshipOptions`），至少包含 `kill_on_sight`、`watch_your_back`、`share_my_stuff`、`share_public_goods`、`guard_your_stuff`、`lets_you_in`、`defend_your_space`、`knows_your_voice` 中的一个布尔键值。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含修改前后关系快照 `before`、`after` 及 `changed` 布尔值的表；若目标阵营不存在则 `error.code` 为 `"target_not_found"`。

<!-- ccb-lua-function:CcbFactionsApi.set_reputation -->
#### `ccb.services.factions.set_reputation(id, values)` {#ccbfactionsapi-set_reputation}

将指定阵营对玩家的声望字段（好感度 `likes`、敬意度 `respects`、信任度 `trusts`）直接设定为给定的绝对整数值，并保留未传入字段的原值。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要设定玩家声望的阵营 ID（`GameId<faction>`）。
    - `values`（<code>table&lt;string, integer&gt;</code>）— 声望目标值表，至少提供 `likes`、`respects` 或 `trusts` 中的一个有符号整数绝对值；省略的字段保持不变。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含设定前后声望快照 `before` 与 `after`（`CcbFactionReputation`）的表。

### `ccb.services.followers` {#ccbfollowersapi}

<!-- ccb-lua-class:CcbFollowersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16304)

查询与维护玩家持久化随从名册（Follower Roster）的服务接口，挂载于 `ccb.services.followers`。Mod 作者在编写同伴招募入队、离队解雇或全局随从点名逻辑时使用该模块。只读列表查询可在常规可读上下文中使用，而添加或移除随从必须在具备写权限的活动脚本回调（Active Callback）内运行。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbFollowersApi.add -->
#### `ccb.services.followers.add(npc)` {#ccbfollowersapi-add}

将指定的存活 NPC 登记进玩家的全局持久化随从名册中。该操作必须在具备写权限的活动脚本回调（Active Callback）内运行。

- **参数**
    - `npc`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要加入随从名册的存活 NPC 句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含该 NPC 的整数 `id`、`name` 以及操作前后在册布尔状态 `before`、`after` 与 `changed` 的表。

<!-- ccb-lua-function:CcbFollowersApi.list -->
#### `ccb.services.followers.list()` {#ccbfollowersapi-list}

读取当前玩家持久化随从名册中的独立快照列表（单次上限 128 条）。若随从当前已加载在活动世界中，条目会一并附带其最新的 `GameHandle` 与绝对地图格坐标；未加载的远方随从也会保留其角色 `id` 与 `available = false` 标记。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `items`、`total`、`returned`、`limit`（`128`）及 `truncated` 的表，其中 `items` 每项含 `id`、`available`、`name`，以及在场时的 `handle` 和 `position`。

<!-- ccb-lua-function:CcbFollowersApi.remove -->
#### `ccb.services.followers.remove(npc)` {#ccbfollowersapi-remove}

将指定的存活 NPC 从玩家的全局持久化随从名册中移除。该操作必须在具备写权限的活动脚本回调（Active Callback）内运行。

- **参数**
    - `npc`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要移出随从名册的存活 NPC 句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含该 NPC 的整数 `id`、`name` 以及操作前后在册布尔状态 `before`、`after` 与 `changed` 的表。

### `ccb.services.camps` {#ccbcampsapi}

<!-- ccb-lua-class:CcbCampsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14509</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14509)

阵营营地（Basecamp）的核心生命周期与驻扎工人管理服务，挂载于 `ccb.services.camps`，并聚合了 `resources`、`food`、`inventory`、`tasks` 与 `expansions` 五个子模块。Mod 作者在创建或拆除据点营地、检索周边营地、迁移公告板、变更归属阵营及调配驻扎 NPC 工人时使用该模块。除 `has_player_owned_camp` 外，所有操作均须显式传入经阵营授权的 `manager` 角色句柄与精确坐标或营地句柄，绝不从玩家当前位置隐式推断。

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

将一名隶属于营地归属阵营且当前空闲的存活大地图 NPC 派驻为指定营地的工人。若该 NPC 已被派驻到本营地或其他营地，或不属于营地归属阵营，均会拒绝指派。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收工人的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要派驻进营地的存活 NPC 句柄（`GameHandle`），必须与营地同属一个阵营且未被其他营地占用。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含最新 `camp` 句柄、`worker` 句柄、`assigned`（`true`）及当前精确驻扎人数 `assigned_worker_count` 的表；已派驻或阵营不符时 `error.code` 为 `"already_assigned"` 或 `"wrong_owner"`。

<!-- ccb-lua-function:CcbCampsApi.create -->
#### `ccb.services.camps.create(owner_faction, manager, omt_position, name, options)` {#ccbcampsapi-create}

在指定的绝对大地图地形坐标（`abs_omt`）初始化并发布一个归属于特定阵营的新营地。创建过程采用全或无的事务保护：只有当管理员阵营匹配、地形有效且该大地图格尚无其他营地时才会正式落盘发布。

- **参数**
    - `owner_faction`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 显式指定的营地归属阵营 ID（`GameId<faction>`），绝不从全局玩家隐式推断。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 隶属于 `owner_faction` 且具备营地管理资格的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `omt_position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 营地核心所在的绝对大地图地形坐标（`TripointCoord`，尺度必须为 `abs_omt`）。
    - `name`（<code>string</code>）— 营地名称字符串，长度须为 1..25 字节且不含控制字符。
    - `options`（[<code>CcbCampCreateOptions</code>](#ccbcampcreateoptions)）— 营地创建选项表（`CcbCampCreateOptions`），必须通过 `type` 字段提供合法的平台营地基础类型标识符。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为携带新签发营地 `handle` 的独立 `CcbCampSnapshot` 快照表（额外附带 `created = true` 与 `manager` 句柄）；若该大地图格已被占用则 `error.code` 为 `"camp_conflict"`。

<!-- ccb-lua-function:CcbCampsApi.get -->
#### `ccb.services.camps.get(camp, manager)` {#ccbcampsapi-get}

通过营地句柄与授权管理员句柄读取指定营地当前的独立状态快照。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要读取详情的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备访问管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为独立的 `CcbCampSnapshot` 快照表（含 `handle`、`stable_id`、名称、大地图位置、公告板地图格位置、归属阵营与当前驻扎工人数）。

<!-- ccb-lua-function:CcbCampsApi.has_player_owned_camp -->
#### `ccb.services.camps.has_player_owned_camp()` {#ccbcampsapi-has_player_owned_camp}

检查主控玩家的已知营地记录中是否存在至少一个当前归属于玩家所在阵营的有效大地图营地。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，表示玩家当前所属阵营是否拥有玩家名下登记的任一有效营地。

<!-- ccb-lua-function:CcbCampsApi.list -->
#### `ccb.services.camps.list(center, options)` {#ccbcampsapi-list}

以显式给定的绝对大地图地形坐标为中心，在给定大地图半径内有界检索有效的营地快照列表。搜索中心必须显式提供，绝不会隐式读取玩家当前坐标。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的绝对大地图地形坐标（`TripointCoord`，尺度必须为 `abs_omt`）。
    - `options`（[<code>CcbCampListOptions</code>](#ccbcamplistoptions)，可选）— 可选查询配置表（`CcbCampListOptions`），支持 `radius_omt`（大地图格搜索半径，范围 `0..360`，默认 `0`）与 `limit`（最大返回条数，范围 `0..256`，默认 `64`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbCampListPage` 分页表（包含 `items` 营地快照数组、`center`、`radius_omt`、`returned`、`limit` 及表示结果是否未被 `limit` 截断的 `complete` 布尔值）。

<!-- ccb-lua-function:CcbCampsApi.recall_worker -->
#### `ccb.services.camps.recall_worker(camp, manager, worker)` {#ccbcampsapi-recall_worker}

将一名当前驻扎在指定营地的存活 NPC 工人从营地驻扎名单中召回解绑。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 工人当前驻扎的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要从该营地召回的存活 NPC 工人句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含最新 `camp` 句柄、`worker` 句柄、`assigned`（`false`）及召回后驻扎人数 `assigned_worker_count` 的表；若该工人并未驻扎在此营地则 `error.code` 为 `"recall_rejected"`。

<!-- ccb-lua-function:CcbCampsApi.remove -->
#### `ccb.services.camps.remove(camp, manager)` {#ccbcampsapi-remove}

经过移除前置检查后从大地图上正式移除指定营地，并使该营地原有的句柄代数退役失效。当营地仍存在阻止拆除的活动任务或驻扎占用时，会安全拒绝移除。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要拆除移除的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `removed`（`true`）、已退役营地的持久化 `stable_id`、`identity_generation` 及原 `camp` 句柄的表；不满足移除条件时 `error.code` 为 `"removal_rejected"`。

<!-- ccb-lua-function:CcbCampsApi.rename -->
#### `ccb.services.camps.rename(camp, manager, name)` {#ccbcampsapi-rename}

修改指定营地的显示名称。新名称长度必须为 1..25 字节且不得包含控制字符。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要重命名的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `name`（<code>string</code>）— 新的营地名称字符串（长度 1..25 字节，禁止包含控制字符）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含最新 `camp` 句柄以及更名前后名称字符串 `before` 与 `after` 的表。

<!-- ccb-lua-function:CcbCampsApi.set_board_position -->
#### `ccb.services.camps.set_board_position(camp, manager, position)` {#ccbcampsapi-set_board_position}

更新指定营地公告板（Bulletin Board）的绝对地图格坐标（`abs_ms`）。新坐标投影到的大地图地形格必须仍位于该营地核心所在的大地图地形格内，不能跨出营地核心地块。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要迁移公告板位置的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 新的公告板绝对地图格坐标（`TripointCoord`，尺度必须为 `abs_ms`，且必须落在该营地核心大地图格范围内）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `camp` 句柄、变更前后坐标 `before` / `after` 及 `changed` 布尔值的表；若目标地图格不在营地核心大地图格内则 `error.code` 为 `"invalid_position"`。

<!-- ccb-lua-function:CcbCampsApi.set_owner -->
#### `ccb.services.camps.set_owner(camp, manager, owner)` {#ccbcampsapi-set_owner}

将指定营地的归属权转移给另一个已存在的阵营。注意营地归属阵营变更后，原先绑定旧归属阵营签发的扩建区令牌（`CampExpansionToken`）将自动失效。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要变更归属权的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `owner`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 接管营地的新归属阵营 ID（`GameId<faction>`），必须存在于当前世界中。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `camp` 句柄、变更前后阵营 ID `before` / `after` 及 `changed` 布尔值的表；目标阵营不存在时 `error.code` 为 `"owner_not_found"`。

### `CcbCampExpansionsApi` {#ccbcampexpansionsapi}

<!-- ccb-lua-class:CcbCampExpansionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14433</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14433)

管理营地周边大地图地形格上的附属扩建分区（如农田、工坊、车库等地块），挂载于 `ccb.services.camps.expansions`。Mod 作者在通过脚本规划据点扩建版图，或为 `upgrade_work` 营地升级任务获取精确目标扩建区令牌（`CampExpansionToken`）时使用该模块。每个扩建区均绑定所属营地与归属阵营代数进行精确寻址，当扩建区被移除或营地易主时旧令牌会自动失效。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbCampExpansionsApi.create -->
#### `CcbCampExpansionsApi.create(camp, manager, position, type, name)` {#ccbcampexpansionsapi-create}

在营地周边的指定绝对大地图地形坐标登记创建一个新的平台扩建分区，并签发稳定的 `CampExpansionToken`。扩建区坐标必须符合营地扩建域方位规则，且名称须为 1..64 个可打印字节。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 扩建地块所在的绝对大地图地形坐标（`TripointCoord`，尺度必须为 `abs_omt`）。
    - `type`（<code>string</code>）— 合法的平台营地扩建类型字符串。
    - `name`（<code>string</code>）— 扩建区显示名称（长度 1..64 个可打印字节，不含控制字符）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为携带 `CampExpansionToken` 的 `CcbCampExpansionSnapshot` 快照表（额外含 `created = true`）；若坐标冲突或类型不被接受则 `error.code` 为 `"expansion_rejected"`。

<!-- ccb-lua-function:CcbCampExpansionsApi.get -->
#### `CcbCampExpansionsApi.get(camp, manager, token)` {#ccbcampexpansionsapi-get}

凭扩建区令牌精确读取指定营地内单个扩建分区的独立快照。令牌的运行时、世界代数、所属营地与当前营地归属阵营必须全部匹配。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `token`（[<code>CampExpansionToken</code>](#campexpansiontoken)）— 绑定于该营地及当前归属阵营代数的扩建区令牌（`CampExpansionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为独立的 `CcbCampExpansionSnapshot` 快照表；令牌过期或营地易主时返回 `"stale_expansion"` 或 `"stale_owner"` 错误。

<!-- ccb-lua-function:CcbCampExpansionsApi.list -->
#### `CcbCampExpansionsApi.list(camp, manager, options)` {#ccbcampexpansionsapi-list}

按扩建区稳定 ID 顺序分页列出指定营地当前拥有的全部扩建分区快照。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要列出扩建分区的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `options`（[<code>CcbCampExpansionPageOptions</code>](#ccbcampexpansionpageoptions)，可选）— 可选分页配置表（`CcbCampExpansionPageOptions`），支持 `offset`（范围 `0..1000000`，默认 `0`）与 `limit`（范围 `0..256`，默认 `64`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbCampExpansionPage` 分页表（含 `camp`、`items` 扩建区快照数组、`total`、`offset`、`limit`、`returned`、`complete` 与 `truncated`）。

<!-- ccb-lua-function:CcbCampExpansionsApi.remove -->
#### `CcbCampExpansionsApi.remove(camp, manager, token)` {#ccbcampexpansionsapi-remove}

从指定营地中移除由 `token` 精确标识的扩建分区，并令该扩建区代数退役失效。若该扩建区正处于施工占用或存在未完结的关联作业，则会拒绝移除。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `token`（[<code>CampExpansionToken</code>](#campexpansiontoken)）— 要移除的扩建区令牌（`CampExpansionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `removed`（`true`）、已退役扩建区的 `expansion_id`、`identity_generation` 及 `camp` 句柄的表；被营地规则拒绝时 `error.code` 为 `"expansion_rejected"`。

### `CcbCampFoodApi` {#ccbcampfoodapi}

<!-- ccb-lua-class:CcbCampFoodApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14123</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14123)

针对营地所属阵营共享食物储备（以千卡 kcal 计）的受控存入与消耗接口，挂载于 `ccb.services.camps.food`。Mod 作者在实现据点粮仓补给、农田收成入账或营地事件口粮扣减逻辑时使用该模块。入库时会自动校验进行中营地任务的食物预留负债以防整数溢出；消耗时若阵营未开启有限口粮消耗或库存不足，会原子拒绝而不会静默截断。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbCampFoodApi.add -->
#### `CcbCampFoodApi.add(camp, manager, kcal)` {#ccbcampfoodapi-add}

向指定营地所属阵营的共享食物储备中存入给定千卡（kcal）数量的热量。存入前会合并核算营地当前未完结任务的食物预留负债，若存在溢出风险则拒绝写入。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `kcal`（<code>integer</code>）— 要存入的食物热量正整数（单位：千卡 kcal，范围 `1..1000000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbCampFoodMutation` 表（含 `camp`、`before_kcal`、`after_kcal`、`amount_kcal`、`added = true`、`consumed = false` 与 `changed`）。

<!-- ccb-lua-function:CcbCampFoodApi.consume -->
#### `CcbCampFoodApi.consume(camp, manager, kcal)` {#ccbcampfoodapi-consume}

从指定营地所属阵营的共享食物储备中消耗给定千卡（kcal）数量的热量，并按消耗比例同步扣减储备中的维生素。要求营地所属阵营已开启有限食物消耗（`consumes_food == true`）且当前可用千卡充足，余量不足时会原子拒绝而不会部分扣除。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `kcal`（<code>integer</code>）— 要消耗的食物热量正整数（单位：千卡 kcal，范围 `1..1000000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbCampFoodMutation` 表（`consumed = true`，含 `before_kcal`、`after_kcal`、`amount_kcal` 及 `changed`）；若阵营不消耗有限食物或余量不足，则 `error.code` 为 `"food_disabled"` 或 `"insufficient_food"`。

### `CcbCampInventoryApi` {#ccbcampinventoryapi}

<!-- ccb-lua-class:CcbCampInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14476)

用于分页枚举营地登记的实体储物地图格容器（`map_tile` 物品持有者），挂载于 `ccb.services.camps.inventory`。Mod 作者在盘点营地地面仓库实物或配合 `ccb.services.items.page` / `transfer` 读写营地库存物品时使用该模块。该接口返回排序后的储物格持有者描述符而非直接展开全部物品树，从而保证大仓库遍历的安全性与有界开销。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbCampInventoryApi.storage_tiles -->
#### `CcbCampInventoryApi.storage_tiles(camp, manager, options)` {#ccbcampinventoryapi-storage_tiles}

按三维坐标升序分页列出指定营地登记的全部储物地图格容器（`map_tile` 物品持有者）。返回的每个 `holder` 都携带代数安全的 `MapTileToken`，可直接传给 `ccb.services.items.page` 或 `ccb.services.items.transfer` 访问格内实时物品。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要读取储物格列表的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `options`（<code>table&lt;string, integer&gt;</code>，可选）— 可选分页配置表，支持整数 `offset`（范围 `0..1000000`，默认 `0`）与 `limit`（范围 `0..256`，默认 `64`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbCampStorageTilePage` 分页表（含 `camp`、携带 `map_tile` 持有者的 `items` 数组、`total`、`offset`、`limit`、`returned`、`complete`、`truncated` 及固定提示字符串 `page_api = "services.items.page"`）。

### `CcbCampResourcesApi` {#ccbcampresourcesapi}

<!-- ccb-lua-class:CcbCampResourcesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14085</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14085)

查询与增减营地账面虚拟资源池（以 `GameId<item>` 资源伪物品键标识的建材与物资）的服务接口，挂载于 `ccb.services.camps.resources`。Mod 作者在实现自定义营地生产产出、设施维护扣料或据点资源奖励时使用该模块。资源只能通过营地内唯一的伪物品 `GameId<item>` 寻址（不接受底层数组下标），且批量变更会在正式提交前统一预检以保证全部成功或整批不生效。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbCampResourcesApi.add -->
#### `CcbCampResourcesApi.add(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-add}

向指定营地的虚拟资源池中增加单项已登记资源的数量。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `resource_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 营地资源池中已存在的资源伪物品 ID（`GameId<item>`）。
    - `amount`（<code>integer</code>）— 要增加的资源数量正整数（范围 `1..1000000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含最新 `camp` 句柄与 `changed = true` 的表；若资源键未在该营地登记或发生溢出则 `error.code` 为 `"resource_rejected"`。

<!-- ccb-lua-function:CcbCampResourcesApi.adjust -->
#### `CcbCampResourcesApi.adjust(camp, manager, changes)` {#ccbcampresourcesapi-adjust}

对指定营地的虚拟资源池原子性地批量提交一组资源增减变更（1 至 64 项）。提交前会对整批变更统一进行键存在性、预留负债与库存余量预检；只要任意一项不满足条件，整批操作均不会生效。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `changes`（<code>CcbCampResourceChange[]</code>）— 1 起始的非空稠密资源变更数组（`CcbCampResourceChange[]`，长度 `1..64`），每项须指定已登记资源伪物品 `id`（`GameId<item>`）及非零整数 `delta`（范围 `-1000000000..1000000000`，正增负减）。
- **返回值**
    - 返回 `CcbResult`；整批提交成功时 `value` 为包含 `camp` 句柄与 `changed = true` 的表；预检未通过时整批不修改并返回 `"resource_rejected"` 错误。

<!-- ccb-lua-function:CcbCampResourcesApi.consume -->
#### `CcbCampResourcesApi.consume(camp, manager, resource_id, amount)` {#ccbcampresourcesapi-consume}

从指定营地的虚拟资源池中消耗扣减单项已登记资源的数量。若扣除活动任务预留量后剩余可用数量不足，会原子拒绝扣减而不会部分扣除。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `resource_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 营地资源池中已存在的资源伪物品 ID（`GameId<item>`）。
    - `amount`（<code>integer</code>）— 要消耗的资源数量正整数（范围 `1..1000000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `camp` 句柄与 `changed = true` 的表；可用余额不足或资源键无效时 `error.code` 为 `"resource_rejected"`。

<!-- ccb-lua-function:CcbCampResourcesApi.snapshot -->
#### `CcbCampResourcesApi.snapshot(camp, manager, options)` {#ccbcampresourcesapi-snapshot}

分页读取指定营地的去重虚拟资源池库存快照，并一并附带营地所属阵营当前的实时食物储备快照。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要读取资源快照的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `options`（<code>table&lt;string, integer&gt;</code>，可选）— 可选分页配置表，支持整数 `offset`（范围 `0..1000000`，默认 `0`）与 `limit`（范围 `0..512`，默认 `128`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbCampResourcePage` 分页表（含 `camp`、`resources` 资源条目数组、所属阵营 `food` 食物快照以及 `total`、`offset`、`limit`、`returned`、`complete`、`truncated`）。

### `CcbCampTasksApi` {#ccbcamptasksapi}

<!-- ccb-lua-class:CcbCampTasksApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14323</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14323)

管理营地 NPC 工人持久化后台作业（工人占用、资源作业、配方制作与蓝图建筑升级）全生命周期的服务接口，挂载于 `ccb.services.camps.tasks`。Mod 作者在编排营地派遣生产、使用角色物料合成成品或执行大地图地形蓝图升级时使用该模块。涉及实体物品的配方与升级作业会将原料和工具转入任务专属持久化托管仓（Escrow）；取消或完成后必须通过 `claim` / `resolve` / `retry` 原子交割到目标角色容器，绝不会静默丢失托管物品。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbCampTasksApi.cancel -->
#### `CcbCampTasksApi.cancel(camp, manager, worker, token)` {#ccbcamptasksapi-cancel}

取消一个活动的营地任务并释放工人占用。对纯工人占用或资源作业任务会退还预留资源并直接进入 `cancelled` 终态；对带有实体托管物品的 `recipe_work` 或 `upgrade_work` 运行中任务，则会转入 `refund_pending` 待退回状态并保留令牌，确保托管原料与工具绝不丢失。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 绑定于该任务的存活 NPC 工人句柄（`GameHandle`）。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 要取消的活动营地任务令牌（`CampTaskToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为处于 `cancelled` 终态或 `refund_pending`（保留托管物待认领退回）状态的 `CcbCampTaskSnapshot` 快照表。

<!-- ccb-lua-function:CcbCampTasksApi.claim -->
#### `CcbCampTasksApi.claim(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-claim}

将处于 `refund_pending`（待退料）或 `completed_unclaimed`（已完成待领物）状态的配方/升级任务托管物品一次性原子转入指定的目标角色容器，并正式退役该任务。若目标角色容量或槽位无法完整装下全部托管物品，整批交割会回滚，任务与托管仓保持不变。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 令牌记录的工人 NPC 句柄（`GameHandle`）；在恢复待认领托管物时，允许传入身份与令牌一致但当前已卸载的旧句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 处于 `refund_pending` 或 `completed_unclaimed` 状态的营地任务令牌（`CampTaskToken`）。
    - `destination_holder`（[<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder)）— 显式指定的目标角色容器描述符（`CcbCampRecipeHolder`，含 `kind = 'character'`、`character` 句柄及 `slot`），全部托管物必须能原子装入该位置。
- **返回值**
    - 返回 `CcbResult`；交割成功时任务正式进入终态并退役令牌（`token` 变为 `nil`），`value` 为退役后的 `CcbCampTaskSnapshot` 快照表。

<!-- ccb-lua-function:CcbCampTasksApi.complete -->
#### `CcbCampTasksApi.complete(camp, manager, worker, token)` {#ccbcamptasksapi-complete}

对已到达预计完成时刻（`due_at`）的运行中营地任务进行完工结算。纯工人与资源任务会发放资源产出并直接进入 `completed` 终态；配方制作与建筑升级任务在应用合成结果或大地图蓝图变更后，若托管仓内仍有成品或非消耗工具留存，会进入 `completed_unclaimed` 状态等待后续认领。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行该运行中任务的存活 NPC 工人句柄（`GameHandle`）。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 已到期（当前世界时间不早于 `due_at`）的运行中营地任务令牌（`CampTaskToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `completed_unclaimed`（仍有成品/工具待认领）或 `completed` 终态的 `CcbCampTaskSnapshot` 快照表；若尚未到达完工时间则 `error.code` 为 `"not_due"`。

<!-- ccb-lua-function:CcbCampTasksApi.create -->
#### `CcbCampTasksApi.create(camp, manager, worker, kind, descriptor)` {#ccbcamptasksapi-create}

为指定营地、管理员及空闲的同阵营 NPC 工人创建一条持久化的 `pending`（待启动）营地任务记录，并签发对应的 `CampTaskToken`。创建阶段仅验证任务类型、强类型描述符与升级目标地形代数，尚未扣减资源或转走实体物品（实际扣料在 `start` 时发生）。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 与营地同阵营且当前未被派驻占用的存活 NPC 工人句柄（`GameHandle`），不会隐式取默认工人。
    - `kind`（<code>CcbCampTaskKind</code>）— 已注册的营地任务类型（`CcbCampTaskKind`）：`'worker_reservation'`、`'resource_work'`、`'recipe_work'` 或 `'upgrade_work'`；不支持的类型直接拒绝。
    - `descriptor`（<code>CcbCampResourceWorkDescriptor|CcbCampRecipeWorkDescriptor|CcbCampUpgradeWorkDescriptor</code>，可选）— 任务参数描述符表：对 `'resource_work'`、`'recipe_work'`、`'upgrade_work'` 必须传入各自对应的强类型描述符，对 `'worker_reservation'` 则禁止传入（须省略）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为处于 `pending` 状态且携带新 `CampTaskToken` 的 `CcbCampTaskSnapshot` 快照表；工人已被占用时 `error.code` 为 `"worker_busy"`。

<!-- ccb-lua-function:CcbCampTasksApi.get -->
#### `CcbCampTasksApi.get(camp, manager, worker, token)` {#ccbcamptasksapi-get}

凭任务令牌及匹配的营地、管理员、工人句柄只读查询单个持久化营地任务的当前快照。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务绑定的存活营地管理员角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务绑定的工人 NPC 句柄（`GameHandle`）。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 同时绑定于上述三个句柄的营地任务令牌（`CampTaskToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为该任务的 `CcbCampTaskSnapshot` 快照表（包含状态、起止时间、资源预留账本及脱敏的托管物品快照页）。

<!-- ccb-lua-function:CcbCampTasksApi.page -->
#### `CcbCampTasksApi.page(camp, manager, worker, options)` {#ccbcamptasksapi-page}

分页查询指定营地中由给定管理员与工人绑定的全部持久化营地任务记录。若该工人当前已卸载但名下仍留有待恢复或待认领的托管物品记录，也支持凭该工人的身份句柄读取这些可恢复任务。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要检索任务的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务关联的存活管理员角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要查询名下任务记录的工人 NPC 句柄（`GameHandle`）。
    - `options`（<code>table&lt;string, integer&gt;</code>，可选）— 可选分页配置表，支持整数 `offset`（范围 `0..1000000`，默认 `0`）与 `limit`（范围 `0..256`，默认 `64`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbCampTaskPage` 分页表（含 `camp`、`manager`、`worker`、`tasks` 任务快照数组及 `total`、`offset`、`limit`、`returned`、`complete`、`truncated`）。

<!-- ccb-lua-function:CcbCampTasksApi.recall -->
#### `CcbCampTasksApi.recall(camp, manager, worker, token)` {#ccbcamptasksapi-recall}

从活动营地任务中召回绑定的 NPC 工人并中止该任务。与 `cancel` 相同，带有配方或升级托管物品的运行中任务会安全转入 `refund_pending` 状态以保留全部托管物料供后续退回，而纯工人或资源任务则直接进入 `cancelled` 终态。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要召回的存活 NPC 工人句柄（`GameHandle`）。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 要中止并召回工人的活动营地任务令牌（`CampTaskToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `cancelled` 或 `refund_pending` 状态的 `CcbCampTaskSnapshot` 快照表。

<!-- ccb-lua-function:CcbCampTasksApi.resolve -->
#### `CcbCampTasksApi.resolve(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-resolve}

检查或交割营地任务的托管物品：省略 `destination_holder` 时作为纯只读查询返回任务快照；传入 `destination_holder` 时则在写权限下将 `refund_pending` 或 `completed_unclaimed` 托管物品原子转入目标角色并退役任务。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 令牌绑定的工人 NPC 句柄（`GameHandle`）。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 同时绑定于上述三个句柄的营地任务令牌（`CampTaskToken`）。
    - `destination_holder`（[<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder)，可选）— 可选的目标角色容器描述符（`CcbCampRecipeHolder`）；传入时原子认领/退回托管物并退役任务，省略时仅做只读快照读取。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为只读读取到的或已完成托管物交割退役后的 `CcbCampTaskSnapshot` 快照表。

<!-- ccb-lua-function:CcbCampTasksApi.retry -->
#### `CcbCampTasksApi.retry(camp, manager, worker, token, destination_holder)` {#ccbcamptasksapi-retry}

针对此前交割未成功的 `refund_pending` 或 `completed_unclaimed` 配方/升级任务，指定新的或已腾出空间的备用角色容器重试原子认领。若本次转入目标角色仍然失败，所有托管物品与当前任务令牌均会原样保留，可继续重试。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 令牌记录的工人 NPC 句柄（`GameHandle`），支持与令牌身份一致的已卸载旧句柄。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 处于 `refund_pending` 或 `completed_unclaimed` 可重试状态的营地任务令牌（`CampTaskToken`）。
    - `destination_holder`（[<code>CcbCampRecipeHolder</code>](#ccbcamprecipeholder)）— 用于接收托管物品的备用目标角色容器描述符（`CcbCampRecipeHolder`）。
- **返回值**
    - 返回 `CcbResult`；重试交割成功时任务正式退役，`value` 为终态 `CcbCampTaskSnapshot` 快照表。

<!-- ccb-lua-function:CcbCampTasksApi.start -->
#### `CcbCampTasksApi.start(camp, manager, worker, token, requests_or_duration, duration_turns)` {#ccbcamptasksapi-start}

将处于 `pending` 状态的营地任务正式启动为 `running`，锁定工人驻扎占用并原子扣减预留资源或将配方/升级所需的实体原料与工具抽入持久化任务托管仓。若任何原料来源持有者未在任务描述符中预先声明或启动校验失败，已抽取的物品会立即原子回滚至原持有者。

- **参数**
    - `camp`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 任务所属的存活营地句柄（`GameHandle`）。
    - `manager`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 对该营地具备管理权限的存活玩家或 NPC 角色句柄（`GameHandle`）。
    - `worker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 将被派驻锁定的存活 NPC 工人句柄（`GameHandle`）。
    - `token`（[<code>CampTaskToken</code>](#camptasktoken)）— 处于 `pending` 待启动状态的营地任务令牌（`CampTaskToken`）。
    - `requests_or_duration`（<code>CcbCampRecipeItemRequest[]|integer</code>，可选）— 多态启动参数：对 `recipe_work` 与 `upgrade_work` 必须传入要移交托管的 `CcbCampRecipeItemRequest[]` 物品请求数组；对 `worker_reservation`（必填，范围 `0..1000000` 回合）和 `resource_work`（可选）则传入持续回合数整数。
    - `duration_turns`（<code>integer</code>，可选）— 可选的显式持续回合数整数（范围 `0..1000000`）；对 `recipe_work`、`upgrade_work` 与 `resource_work`，若提供此参数则必须与创建描述符中的 `duration_turns` 完全相等。
- **返回值**
    - 返回 `CcbResult`；启动成功时 `value` 为处于 `running` 状态、携带新代数令牌及托管物品页（配方/升级任务）的 `CcbCampTaskSnapshot` 快照表。

### `ccb.services.missions` {#ccbmissionsapi}

<!-- ccb-lua-class:CcbMissionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16885</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16885)

全局静态任务定义（`mission_type`）与运行时任务实例（`mission`）的查询及生命周期管理服务，挂载于 `ccb.services.missions`。Mod 作者在构建主线剧情任务、无线电/终端任务派发、自定义任务追踪面板或跨场景阶段推进逻辑时使用该模块。所有运行时任务实例均使用代数安全的 `MissionToken` 寻址，且涉及角色归属的读写操作必须显式指定拥有者 `owner` 句柄，不会隐式回退到全局玩家或当前焦点任务。

**函数与方法 (21):**

<!-- ccb-lua-function:CcbMissionsApi.abandon -->
#### `ccb.services.missions.abandon(owner, token)` {#ccbmissionsapi-abandon}

放弃并从指定玩家角色的活动任务列表中移除一个进行中的任务实例。只能用于已指派给该玩家且尚处于进行中（`in_progress`）状态的任务；未指派的预留任务请改用 `cancel`。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有该进行中任务的存活玩家角色（Avatar）句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要放弃的活动任务实例令牌（`MissionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `abandoned`（放弃前任务快照）与 `removed`（是否已从全局任务池彻底移除）的 `CcbMissionMutation` 表；若任务非该玩家的进行中任务则 `error.code` 为 `"not_active"`。

<!-- ccb-lua-function:CcbMissionsApi.active -->
#### `ccb.services.missions.active(owner, options)` {#ccbmissionsapi-active}

按角色原生 `active_missions` 向量顺序分页读取指定角色（玩家或 NPC）当前持有的活动任务实例。与按 UID 排序的 `list` 不同，该接口严格保留底层活动任务顺序，适合复现原生对话按首个匹配项处理的逻辑。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要读取活动任务列表的存活角色（玩家或 NPC）句柄（`GameHandle`）。
    - `options`（[<code>CcbMissionActiveOptions</code>](#ccbmissionactiveoptions)，可选）— 可选分页配置表（`CcbMissionActiveOptions`），支持 `offset`（范围 `0..1000000`，默认 `0`）与正整数 `limit`（范围 `1..256`，默认 `64`，传入 `0` 会抛出参数异常）；当 `has_more` 为 `true` 时需继续翻页以遍历全部实例。
- **返回值**
    - 成功时直接返回 `CcbMissionActivePage` 分页表（含按原生向量顺序排列的 `items` 快照数组、`total`、`offset`、`limit`、`returned`、`has_more` 与 `owner`）；若 `owner` 句柄失效则返回错误结果表。

<!-- ccb-lua-function:CcbMissionsApi.assign -->
#### `ccb.services.missions.assign(owner, token)` {#ccbmissionsapi-assign}

将一个尚未指派的预留任务实例正式指派给指定的存活玩家角色或 NPC，并触发该任务类型的原生启动效果。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 承接该任务的存活玩家角色或 NPC 角色句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 处于未指派预留状态的任务实例令牌（`MissionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为指派后的 `CcbMissionSnapshot` 快照表；若该任务此前已被指派则 `error.code` 为 `"already_assigned"`。

<!-- ccb-lua-function:CcbMissionsApi.cancel -->
#### `ccb.services.missions.cancel(token)` {#ccbmissionsapi-cancel}

取消并销毁一个尚未指派给任何角色的预留（`reserved`）任务实例，同时清理其在关联 NPC 对话槽位中的引用。已指派给角色的任务不可使用本函数取消，必须改用 `abandon`。

- **参数**
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要取消销毁的未指派预留任务实例令牌（`MissionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `cancelled`（取消前快照）与 `removed` 布尔值的 `CcbMissionMutation` 表；若任务已被指派则 `error.code` 为 `"assigned"`。

<!-- ccb-lua-function:CcbMissionsApi.complete -->
#### `ccb.services.missions.complete(owner, token, force)` {#ccbmissionsapi-complete}

在校验任务目标完成后，将指定玩家名下的进行中任务按成功收尾完结（`wrap_up`）。若任务原生目标尚未达成且未显式开启 `force = true`，会以 `"goal_incomplete"` 错误拒绝完成。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有该任务的存活玩家角色（Avatar）句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要完成结算的活动任务实例令牌（`MissionToken`）。
    - `force`（<code>boolean</code>，可选）— 可选布尔值；设为 `true` 时即使任务目标尚未完成也强制按成功完结，省略或为 `false` 时必须先满足目标条件。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含 `before`、`after` 快照及 `forced`（是否触发了未完成目标的强制覆盖）的 `CcbMissionMutation` 表。

<!-- ccb-lua-function:CcbMissionsApi.definition -->
#### `ccb.services.missions.definition(id)` {#ccbmissionsapi-definition}

读取指定任务类型定义的独立静态配置快照，涵盖目标类型、难度、报酬价值、期限公式、起源列表、目标物品/怪物及后续任务等元数据。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的任务类型定义 ID（`GameId<mission>`）。
- **返回值**
    - 直接返回该任务定义的独立快照表（包含 `id`、`name`、`description`、`goal`、`difficulty`、`value`、`deadline`、`urgent`、`has_generic_rewards`、`likely_rewards`、`origins`、`follow_up`、`dialogue`、`sources` 等字段）。

<!-- ccb-lua-function:CcbMissionsApi.definitions -->
#### `ccb.services.missions.definitions(options)` {#ccbmissionsapi-definitions}

按任务定义 ID 的字节序升序分页列出当前内容库中已注册的全部静态任务类型定义快照。

- **参数**
    - `options`（[<code>CcbMissionQueryOptions</code>](#ccbmissionqueryoptions)，可选）— 可选分页配置表，支持非负整数 `offset`（默认 `0`，上限截断至 `1000000`）与 `limit`（默认 `64`，上限截断至 `256`）；注意此静态定义列表仅接受 `offset` 与 `limit` 两个选项。
- **返回值**
    - 直接返回任务定义分页表，包含 `items` 定义快照数组、`total`、`offset`、`limit`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbMissionsApi.fail -->
#### `ccb.services.missions.fail(owner, token)` {#ccbmissionsapi-fail}

将指定玩家角色名下的进行中任务实例标记为失败，并执行该任务的原生失败回调逻辑。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有该任务的存活玩家角色（Avatar）句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要标记失败的活动任务实例令牌（`MissionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含失败前后 `before` 与 `after` 快照的 `CcbMissionMutation` 表；若任务并非该玩家的进行中任务则 `error.code` 为 `"not_active"`。

<!-- ccb-lua-function:CcbMissionsApi.finish -->
#### `ccb.services.missions.finish(owner, token)` {#ccbmissionsapi-finish}

不检查原生任务目标达成条件，直接将指定角色（玩家或 NPC）名下的活动任务实例按成功完结收尾（与原生对话动作 `finish_mission` 行为一致）。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有该活动任务的存活角色（玩家或 NPC）句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要直接收尾完结的活动任务实例令牌（`MissionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时执行 `wrap_up` 收尾，`value` 为包含 `before` 与 `after` 快照的 `CcbMissionMutation` 表；若任务不处于该角色的进行中状态则 `error.code` 为 `"not_active"`。

<!-- ccb-lua-function:CcbMissionsApi.get -->
#### `ccb.services.missions.get(token)` {#ccbmissionsapi-get}

凭任务实例令牌从当前世界任务库中读取单个任务实例的独立快照。

- **参数**
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要读取详情的任务实例令牌（`MissionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbMissionSnapshot` 快照表；若任务已销毁或令牌代数过期则返回 `"missing_mission"` 或 `"stale_mission"` 错误。

<!-- ccb-lua-function:CcbMissionsApi.has_active -->
#### `ccb.services.missions.has_active(owner, id)` {#ccbmissionsapi-has_active}

检查指定的存活玩家角色或 NPC 当前是否持有至少一个属于给定任务定义 ID 的有效活动任务。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要检查的存活玩家角色或 NPC 角色句柄（`GameHandle`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要匹配的任务类型定义 ID（`GameId<mission>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表示是否存在匹配活动任务的布尔值。

<!-- ccb-lua-function:CcbMissionsApi.is_complete -->
#### `ccb.services.missions.is_complete(owner, token, npc_id)` {#ccbmissionsapi-is_complete}

评估指定的任务实例针对给定玩家角色是否已满足原生任务目标完成条件。只读检查目标状态，不会修改任务进度或触发结算。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于判定库存与目标达成情况的存活玩家角色（Avatar）句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要检查目标完成度的任务实例令牌（`MissionToken`）。
    - `npc_id`（<code>integer</code>，可选）— 可选的任务发布者 NPC 整数角色 ID（须 `>= -1`），供依赖交付对象身份的原生目标判定使用；省略时按无特定 NPC ID 检查。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表示任务目标是否已达成的布尔值。

<!-- ccb-lua-function:CcbMissionsApi.list -->
#### `ccb.services.missions.list(owner, options)` {#ccbmissionsapi-list}

按任务 UID 升序分页列出当前世界任务库中指派给指定玩家角色的任务实例快照，支持按任务生命周期状态过滤。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要查询名下任务的存活玩家角色（Avatar）句柄（`GameHandle`），不会隐式选择环境玩家。
    - `options`（[<code>CcbMissionQueryOptions</code>](#ccbmissionqueryoptions)，可选）— 可选查询与分页配置表（`CcbMissionQueryOptions`），支持 `offset`（默认 `0`，上限 `1000000`）、`limit`（默认 `64`，上限 `256`）及状态过滤词 `status`（`'all'`、`'reserved'`、`'active'`、`'success'` 或 `'failure'`，默认 `'all'`）。
- **返回值**
    - 成功时直接返回 `CcbMissionPage` 分页表（含按 UID 排序的 `items` 快照数组、`total`、`offset`、`limit`、`returned`、`has_more`、`owner` 与生效的 `status`）；若 `owner` 句柄无效则返回错误结果表。

<!-- ccb-lua-function:CcbMissionsApi.random_definition -->
#### `ccb.services.missions.random_definition(origin, position)` {#ccbmissionsapi-random_definition}

根据给定的任务来源枚举与绝对大地图地形坐标，按原生权重随机抽取一个符合条件的任务类型定义 ID。该函数仅抽取定义 ID，不会在世界任务库中预留或创建任务实例。

- **参数**
    - `origin`（[<code>GameEnum</code>](entrypoint-and-core.md#gameenum)）— 任务来源枚举值（`GameEnum<MissionOrigin>`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 用于评估任务地点条件的大地图绝对地形坐标（`TripointCoord`，尺度必须为 `abs_omt`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为随机选中的 `GameId<mission>`；若无任何任务定义匹配该来源与坐标则 `error.code` 为 `"not_found"`。

<!-- ccb-lua-function:CcbMissionsApi.reserve -->
#### `ccb.services.missions.reserve(id, npc_id)` {#ccbmissionsapi-reserve}

根据指定的任务定义 ID 在当前世界任务库中创建并预留一个尚未指派给任何玩家的新任务实例。预留后的任务处于 `'reserved'` 状态，后续可通过 `assign` 指派给具体角色，或通过 `cancel` 撤销。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要实例化预留的任务类型定义 ID（`GameId<mission>`）。
    - `npc_id`（<code>integer</code>，可选）— 可选的任务发布者 NPC 整数角色 ID（须 `>= -1`）；无关联发布者 NPC 时可省略或传 `nil`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为处于 `'reserved'` 状态并带有新 `MissionToken` 的 `CcbMissionSnapshot` 快照表。

<!-- ccb-lua-function:CcbMissionsApi.reserve_random -->
#### `ccb.services.missions.reserve_random(origin, position, npc_id)` {#ccbmissionsapi-reserve_random}

根据给定的任务来源枚举与绝对大地图地形坐标随机抽取一个匹配的任务定义，并立即在世界任务库中创建预留该未指派任务实例。

- **参数**
    - `origin`（[<code>GameEnum</code>](entrypoint-and-core.md#gameenum)）— 任务来源枚举值（`GameEnum<MissionOrigin>`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 用于抽取与初始化任务目标的大地图绝对地形坐标（`TripointCoord`，尺度必须为 `abs_omt`）。
    - `npc_id`（<code>integer</code>，可选）— 可选的任务发布者 NPC 整数角色 ID（须 `>= -1`）；无关联发布者时可省略或传 `nil`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为新建预留实例的 `CcbMissionSnapshot` 快照表；无匹配可预留任务时 `error.code` 为 `"not_found"`。

<!-- ccb-lua-function:CcbMissionsApi.select -->
#### `ccb.services.missions.select(owner, token)` {#ccbmissionsapi-select}

将一个已指派给指定玩家且正在进行中的任务实例设为该玩家当前激活追踪的焦点任务。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要切换当前焦点任务的存活玩家角色（Avatar）句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 已指派给该玩家且处于进行中状态的任务实例令牌（`MissionToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为已标记 `selected = true` 的 `CcbMissionSnapshot` 快照表；若任务非该玩家的进行中任务则 `error.code` 为 `"not_active"`。

<!-- ccb-lua-function:CcbMissionsApi.selected -->
#### `ccb.services.missions.selected(owner)` {#ccbmissionsapi-selected}

读取指定玩家角色当前在任务界面中激活追踪的焦点任务快照。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要读取当前焦点任务的存活玩家角色（Avatar）句柄（`GameHandle`），不会隐式选择默认玩家。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为当前焦点任务的 `CcbMissionSnapshot` 快照表；若该玩家当前没有选中追踪的任务则 `error.code` 为 `"not_found"`。

<!-- ccb-lua-function:CcbMissionsApi.set_deadline -->
#### `ccb.services.missions.set_deadline(token, deadline)` {#ccbmissionsapi-set_deadline}

为指定的任务实例设定新的截止时间点，或在省略 `deadline` 时清除该任务的截止期限。

- **参数**
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要修改截止时间的任务实例令牌（`MissionToken`）。
    - `deadline`（[<code>TimePoint</code>](entrypoint-and-core.md#timepoint)，可选）— 可选的截止时刻（`TimePoint`）；传入时设为该精确时间点，省略或传 `nil` 时将期限重置为 `turn_zero`（即无截止期限）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含修改前后快照 `before`、`after` 及布尔标记 `cleared`（本次是否清除了截止时间）的 `CcbMissionMutation` 表。

<!-- ccb-lua-function:CcbMissionsApi.set_target -->
#### `ccb.services.missions.set_target(owner, token, position)` {#ccbmissionsapi-set_target}

更新指定角色名下某个进行中任务的大地图导航目标点坐标。目标坐标必须位于原生大地图有效 Z 轴高度范围内。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前持有该进行中任务的存活角色句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要更改目标坐标的活动任务实例令牌（`MissionToken`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 新的任务目标绝对大地图地形坐标（`TripointCoord`，尺度必须为 `abs_omt`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为已写入的目标 `TripointCoord` 坐标对象；坐标超出大地图范围或任务非该角色的进行中任务时分别返回 `"invalid_target"` 或 `"not_active"` 错误。

<!-- ccb-lua-function:CcbMissionsApi.step_complete -->
#### `ccb.services.missions.step_complete(owner, token, step)` {#ccbmissionsapi-step_complete}

推进指定玩家名下某个进行中任务的内部阶段步骤计数（对应原生 `mission::step_complete`）。

- **参数**
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有该进行中任务的存活玩家角色（Avatar）句柄（`GameHandle`）。
    - `token`（[<code>MissionToken</code>](#missiontoken)）— 要推进步骤的活动任务实例令牌（`MissionToken`）。
    - `step`（<code>integer</code>）— 已完成的阶段步骤非负整数编号（有效范围 `0..1000000`，超出范围会抛出参数异常）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为包含步骤推进前后快照 `before`、`after` 及 `step` 整数的 `CcbMissionMutation` 表。

### `ccb.services.interaction` {#ccbplatforminteractionapi}

<!-- ccb-lua-class:CcbPlatformInteractionApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13464</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13464)

在活动脚本交互回调中向玩家弹出同步确认框、单行文本输入框、整数输入框及多项选择菜单的界面交互服务，挂载于 `ccb.services.interaction`。Mod 作者在为主动物品、终端控制台或剧情事件添加玩家即时选择与参数输入交互时使用该模块。所有方法均只能在具备动作权限的活动回调（Active Callback）中运行；在无头（Headless）引擎测试环境下，不可取消的必选菜单会自动选取首个可用项，可取消弹窗则按取消结果返回。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbPlatformInteractionApi.choose -->
#### `ccb.services.interaction.choose(entries, options)` {#ccbplatforminteractionapi-choose}

在活动脚本回调中向玩家弹出原生列表选择菜单，等待玩家选取一个启用条目或取消菜单。在无头（Headless）自动化测试中，若 `allow_cancel` 为 `false` 会自动选中首个 `enabled` 条目，若允许取消（默认）则自动按取消返回。

- **参数**
    - `entries`（<code>CcbPlatformInteractionChoice[]</code>）— 1 起始的非空稠密菜单项数组（`CcbPlatformInteractionChoice[]`），每项须含唯一字符串 `id` 与显示文本 `label`，可选指定 `description`、`enabled`（默认 `true`）及单字节快捷键 `hotkey`（省略时自动分配，空格或 NUL 禁用快捷键）。
    - `options`（[<code>CcbPlatformInteractionChoiceOptions</code>](#ccbplatforminteractionchoiceoptions)，可选）— 可选菜单行为与外观配置表（`CcbPlatformInteractionChoiceOptions`），支持标题 `title`（默认 `'Select an option.'`）、`allow_cancel`（默认 `true`）、`highlight_disabled`（默认 `false`）以及显式控制描述栏开关的 `show_descriptions`（默认当任一条目有非空描述时自动开启）。
- **返回值**
    - 直接返回 `CcbPlatformInteractionChoiceResult` 表：玩家选中启用项时 `accepted` 为 `true`、`cancelled` 为 `false`，并携带 1 起始的 `index` 与对应条目 `id`；取消时 `accepted` 为 `false`、`cancelled` 为 `true`，`index` 与 `id` 均为 `nil`。

<!-- ccb-lua-function:CcbPlatformInteractionApi.confirm -->
#### `ccb.services.interaction.confirm(message)` {#ccbplatforminteractionapi-confirm}

在活动脚本回调中弹出原生「是 / 否」确认对话框，返回玩家是否确认了给定提示信息。

- **参数**
    - `message`（<code>string</code>）— 确认弹窗中显示的提示文本（最多 1024 个 UTF-8 字节，且不得包含内嵌 NUL 字节）。
- **返回值**
    - 直接返回布尔值：玩家确认时返回 `true`，拒绝或取消时返回 `false`。

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_number -->
#### `ccb.services.interaction.input_number(description, default_value)` {#ccbplatforminteractionapi-input_number}

在活动脚本回调中向玩家弹出带默认值的整数输入框。若玩家取消输入，结果表中的 `value` 会安全回退为传入的 `default_value`。

- **参数**
    - `description`（<code>string</code>）— 数字输入框中显示的提示说明文本（最多 1024 个 UTF-8 字节，且不得包含内嵌 NUL 字节）。
    - `default_value`（<code>integer</code>）— 输入框初始预填的默认整数值（32 位有符号整数范围内），取消输入时也作为回退值返回。
- **返回值**
    - 直接返回 `PlatformInteractionNumberInputResult` 表，包含布尔字段 `accepted`、`cancelled` 以及整数 `value`（确认时为玩家输入的整数，取消时为 `default_value`）。

<!-- ccb-lua-function:CcbPlatformInteractionApi.input_text -->
#### `ccb.services.interaction.input_text(title, options)` {#ccbplatforminteractionapi-input_text}

在活动脚本回调中向玩家弹出原生单行文本输入框。标题、帮助说明与历史记录标识符均支持直接传字符串或传入一次性同步求值的无参函数（按 `title` -> `description` -> `identifier` 顺序求值且不会被引擎留存），字符串内容直接透传给原生弹窗而不施加额外的平台字节配额。

- **参数**
    - `title`（<code>string|fun():string</code>）— 输入框标签文本字符串，或在构造弹窗时同步求值一次的无参文本生成函数 `fun(): string`。
    - `options`（[<code>PlatformInteractionTextInputOptions</code>](state-tasks-presentation.md#platforminteractiontextinputoptions)，可选）— 可选输入配置表（`PlatformInteractionTextInputOptions`），支持初始文本 `default`（默认空串）、说明 `description`（字符串或无参函数）、历史记录键 `identifier`（字符串或无参函数）、基础宽度 `width`（默认 `40`）及将字节长度叠加至宽度的 `width_text`（默认空串）。
- **返回值**
    - 直接返回 `PlatformInteractionTextInputResult` 表，包含布尔字段 `accepted`、`cancelled` 以及字符串 `value`（确认时为玩家提交的文本，取消时回退为初始 `default` 文本）。

### `ccb.services.lore` {#ccbplatformloreapi}

<!-- ccb-lua-class:CcbPlatformLoreApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7648)

查询与登记当前存档中玩家已解锁阅读过的具名背景故事片段（Identified Lore Snippet），挂载于 `ccb.services.lore`。Mod 作者在制作世界观文献收集、线索解锁条件判定或自定义读物记录逻辑时使用该模块。传入的片段 ID 必须为 1..512 字节且不含 NUL 字节的有效字符串，写入记录时还要求该 ID 已在内容片段库中注册（或为原生 `"null"` 哨兵值）。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbPlatformLoreApi.known_snippets -->
#### `ccb.services.lore.known_snippets()` {#ccbplatformloreapi-known_snippets}

获取当前存档中玩家角色已经阅读并记录过的全部背景故事片段（Lore Snippet）ID 列表。

- **参数**
    - 无需传参
- **返回值**
    - 直接返回 1 起始的字符串数组（`string[]`），按记录顺序包含全部已知的背景片段 ID；若当前无活动世界运行时则返回空表 `{}`。

<!-- ccb-lua-function:CcbPlatformLoreApi.knows_snippet -->
#### `ccb.services.lore.knows_snippet(id)` {#ccbplatformloreapi-knows_snippet}

检查当前存档中的玩家角色是否已经阅读并记录过指定 ID 的背景故事片段。

- **参数**
    - `id`（<code>string</code>）— 要查询的背景片段 ID 字符串（长度须为 1..512 字节且不得包含 NUL 字节）。
- **返回值**
    - 直接返回布尔值：玩家已记录过该片段 ID 时为 `true`，未记录或无活动世界运行时为 `false`。

<!-- ccb-lua-function:CcbPlatformLoreApi.remember_snippet -->
#### `ccb.services.lore.remember_snippet(id)` {#ccbplatformloreapi-remember_snippet}

将指定的已注册具名背景故事片段 ID 记入玩家角色的已阅档案中。传入未在片段库（`SNIPPET`）中注册的未知 ID（除原生 `"null"` 哨兵外）会抛出参数异常。

- **参数**
    - `id`（<code>string</code>）— 已在内容库中注册的具名背景片段 ID 字符串，或原生哨兵字符串 `"null"`（长度 1..512 字节且不含 NUL 字节）。
- **返回值**
    - 直接返回布尔值：若玩家此前尚未记录过该片段 ID（本次为首次新增解锁）则返回 `true`，若此前已记录过或当前无活动世界运行时则返回 `false`。

### `ccb.services.snippets` {#ccbplatformsnippetsapi}

<!-- ccb-lua-class:CcbPlatformSnippetsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7752</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7752)

文本片段服务模块（`ccb.services.snippets`），用于查询已注册的传闻、书籍摘录与描述片段，或按分类随机抽取并递归展开嵌套的 `<category>` 片段标签。Mod 作者在生成随机风味文本、书籍内容或动态描述时使用本模块：普通随机方法（`expand`、`random`、`random_named`）使用当前 Mod 独立的确定性随机流，不会干扰全局游戏随机序列；`native_*` 系列则共享引擎全局原生 RNG。所有带随机抽取或标签展开的方法均只能在活跃的运行时回调且非纯函数（non-pure）钩子中使用，且不会展开对话参与者标签（对话标签需交由 `ccb.services.text.expand_for` 处理）。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbPlatformSnippetsApi.expand -->
#### `ccb.services.snippets.expand(text)` {#ccbplatformsnippetsapi-expand}

在活跃的运行时回调中，使用当前 Mod 独立的确定性随机流递归展开字符串中的文本片段标签（如 `<category>`），不会推进游戏全局共享的原生 RNG。本函数仅解析文本片段标签，不会替换 `<u_name>` 等对话参与者标签；且禁止在要求纯函数（pure）的钩子中执行。

- **参数**
    - `text`（<code>string</code>）— 待展开片段标签的源文本字符串，不得包含 `NUL` 字节且总长度不超过 `32768` 字节。
- **返回值**
    - 返回将所有文本片段标签递归替换完毕后的本地化字符串。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.get -->
#### `ccb.services.snippets.get(id)` {#ccbplatformsnippetsapi-get}

按具名文本片段的唯一 ID 查询其已注册的本地化正文与显示标题。该查询不消耗任何随机数，若指定的片段 ID 未注册则安全返回 `nil`。

- **参数**
    - `id`（<code>string</code>）— 具名文本片段的稳定字符串 ID，长度须为 `1..512` 个非 `NUL` 字节。
- **返回值**
    - 若找到该片段，返回包含 `id`（片段 ID 字符串）、`text`（已翻译的片段正文）以及 `name`（已翻译的片段名称，未定义名称时为 `nil`）的独立表；若未找到则返回 `nil`。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has -->
#### `ccb.services.snippets.has(id)` {#ccbplatformsnippetsapi-has}

检查指定的具名文本片段 ID 是否已在当前文本片段库中注册。

- **参数**
    - `id`（<code>string</code>）— 待检查的具名文本片段字符串 ID，长度须为 `1..512` 个非 `NUL` 字节。
- **返回值**
    - 若该具名文本片段存在则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.has_category -->
#### `ccb.services.snippets.has_category(category)` {#ccbplatformsnippetsapi-has_category}

检查指定的文本片段分类（category）是否已在当前文本片段库中注册。

- **参数**
    - `category`（<code>string</code>）— 待检查的文本片段分类名称（如传闻、笔记或随机台词分类 ID），长度须为 `1..512` 个非 `NUL` 字节。
- **返回值**
    - 若该文本片段分类已存在则返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_expand -->
#### `ccb.services.snippets.native_expand(text)` {#ccbplatformsnippetsapi-native_expand}

在活跃的运行时回调中，使用游戏全局共享的原生随机数生成器递归展开文本中的原生片段标签。适用于需要与原生系统的随机序列完全同步的场景；文本中的对话参与者标签会原样保留，留待对话上下文（如 `services.text.expand_for`）继续展开。

- **参数**
    - `text`（<code>string</code>）— 待展开的原始输入字符串，不施加额外的字节长度上限；其中的对话标签会保持原样。
- **返回值**
    - 返回使用全局原生 RNG 递归展开片段标签后的字符串。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random -->
#### `ccb.services.snippets.native_random(category)` {#ccbplatformsnippetsapi-native_random}

在活跃的运行时回调中，使用游戏全局共享的原生随机数生成器从指定分类随机抽取一条片段，并递归展开其中嵌套的片段标签。仅限在实时运行时回调且非纯函数钩子中使用；未解析的对话标签会原样保留给 `services.text.expand_for` 处理。

- **参数**
    - `category`（<code>string</code>）— 原生文本片段分类 ID 字符串，无额外的字节长度上限。
- **返回值**
    - 返回抽取并递归展开后的本地化文本字符串；若分类不存在或分类下没有任何片段则返回 `nil`。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.native_random_id -->
#### `ccb.services.snippets.native_random_id(category)` {#ccbplatformsnippetsapi-native_random_id}

在活跃的运行时回调中，使用游戏全局共享的原生随机数生成器从指定分类随机抽取一条拥有独立 ID 的具名文本片段。常与 `services.lore.remember_snippet` 配合，用于抽取并记录玩家已阅读过的传闻或档案条目。

- **参数**
    - `category`（<code>string</code>）— 原生文本片段分类 ID 字符串。
- **返回值**
    - 返回被抽中的具名文本片段 ID 字符串；若该分类不存在或没有可抽取的具名片段，则返回原生空哨兵字符串 `"null"`。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random -->
#### `ccb.services.snippets.random(category)` {#ccbplatformsnippetsapi-random}

在活跃的运行时回调中，使用当前 Mod 独立的确定性随机流从指定分类随机抽取一条文本片段，并继续递归展开其中的嵌套片段标签。抽取与展开均只消耗 Mod 自身的随机种子，不会推进引擎全局共享的原生 RNG。

- **参数**
    - `category`（<code>string</code>）— 文本片段分类 ID 字符串，长度须为 `1..512` 个非 `NUL` 字节。
- **返回值**
    - 返回抽取并展开片段标签后的本地化字符串；若分类不存在或为空则返回 `nil`。

<!-- ccb-lua-function:CcbPlatformSnippetsApi.random_named -->
#### `ccb.services.snippets.random_named(category)` {#ccbplatformsnippetsapi-random_named}

在活跃的运行时回调中，使用当前 Mod 独立的确定性随机流从指定分类随机抽取一条带独立 ID 的具名片段，并返回其完整记录表（不对其正文做二次标签展开）。不会推进引擎全局共享的原生 RNG。

- **参数**
    - `category`（<code>string</code>）— 文本片段分类 ID 字符串，长度须为 `1..512` 个非 `NUL` 字节。
- **返回值**
    - 若成功抽中具名片段，返回包含 `id`（片段 ID）、`text`（本地化正文）与 `name`（本地化标题，无标题时为 `nil`）的独立记录表；若分类不存在或无具名片段则返回 `nil`。

### `ccb.services.text` {#ccbplatformtextapi}

<!-- ccb-lua-class:CcbPlatformTextApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7787)

动态对话与片段标签展开服务（`ccb.services.text`），用于在给定的说话者、交谈对象、关联物品和临时变量上下文中解析原生文本标签（如 `<u_name>`、`<npc_name>`、`<item_name>` 及嵌套片段标签）。Mod 作者在自定义剧情演出、物品触发台词或脱离标准对话树渲染动态文本时使用本模块。展开过程在一次原生解析中同时处理片段与对话标签，随机片段抽取会推进全局共享原生 RNG，且传入的上下文表不会被原地修改。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformTextApi.expand_for -->
#### `ccb.services.text.expand_for(text, speaker_handle, interlocutor_handle, item_id, context, fallback_to_avatar)` {#ccbplatformtextapi-expand_for}

在指定的说话者、交谈对象、关联物品类型与临时对话变量环境中，通过引擎原生标签解析器一次性展开字符串内的所有文本片段标签与对话标签（如 `<u_name>`、`<npc_name>`、`<item_name>` 等）。若展开过程中触发了随机片段抽取，将使用全局共享的原生 RNG；传入的 `context` 变量表仅被复制读取，绝不会被原地修改。

- **参数**
    - `text`（<code>string</code>）— 待展开片段与对话标签的原始文本字符串，完整保留空字符串、超长文本及内嵌 `NUL` 字节，无额外长度限制。
    - `speaker_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的说话者（原生对话 `alpha` / `u` 参与者）实时生物 `GameHandle`。若省略或传 `nil`，则必须同时将 `fallback_to_avatar` 设为 `true`，否则会直接抛出参数错误；若传入了已失效的句柄，会返回句柄错误而不会回退到玩家角色。
    - `interlocutor_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的交谈对象（原生对话 `beta` / `npc` 参与者）实时生物 `GameHandle`。省略或传 `nil` 表示无第二参与者；若传入了已失效的句柄同样会返回句柄错误。
    - `item_id`（<code>string</code>，可选）— 可选的物品类型原始字符串 ID（`itype_id`），供物品相关标签使用；省略、传 `nil` 或传空字符串时使用原生空物品 ID（`NULL_ID`），其校验与诊断遵循原生解析器规则。
    - `context`（<code>table&lt;string,any&gt;</code>，可选）— 可选的临时对话上下文变量表（键须为字符串；值支持字符串、数值、按原生 `1`/`0` 存储的布尔值、`services.types.null`、绝对地图格 `TripointCoord` 以及可共享子节点但不含环引用的稠密数组）。省略时为空上下文。
    - `fallback_to_avatar`（<code>boolean</code>，可选）— 可选的布尔值，省略时默认为 `false`。设为 `true` 时，对于未提供的 `speaker_handle` 或 `interlocutor_handle`，其对应标签会借用当前主控玩家角色（Avatar）展开，但在复制的对话上下文中该参与者槽位仍标记为缺席；显式传入的失效句柄仍会报错，绝不会被玩家角色静默替代。
- **返回值**
    - 返回 `CcbResult` 结果对象：当 `ok == true` 时，`value` 为完成片段与对话标签展开后的结果字符串；若传入的生物句柄已失效，则 `ok == false` 并附带对应的句柄错误信息。

## 参数与返回值结构表 (79)

#### `CampBlueprintNeeds` {#campblueprintneeds}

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

#### `CampBlueprintOptions` {#campblueprintoptions}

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

#### `CampBlueprintToken` {#campblueprinttoken}

<!-- ccb-lua-class:CampBlueprintToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:2035</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L2035)

营地蓝图令牌相关数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>amount?</code> | <code>integer</code> | 数量或变化量。 |

#### `CampExpansionToken` {#campexpansiontoken}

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

#### `CampMigrationOptions` {#campmigrationoptions}

<!-- ccb-lua-class:CampMigrationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:8093</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L8093)

配置营地迁移时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>terrain</code> | <code>string</code> | 地形的名称或 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>faction</code> | <code>string</code> | 派系的名称或 ID。 |

#### `CampTaskToken` {#camptasktoken}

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

#### `CcbCampCreateOptions` {#ccbcampcreateoptions}

<!-- ccb-lua-class:CcbCampCreateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14517</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14517)

配置ccb 营地创建时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 类型的名称或 ID。 |

#### `CcbCampExpansionDirection` {#ccbcampexpansiondirection}

<!-- ccb-lua-class:CcbCampExpansionDirection -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14402</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14402)

用于描述营地扩建方向的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>x</code> | <code>integer</code> | 横坐标。 |
| <code>y</code> | <code>integer</code> | 纵坐标。 |

#### `CcbCampExpansionPage` {#ccbcampexpansionpage}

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

#### `CcbCampExpansionPageOptions` {#ccbcampexpansionpageoptions}

<!-- ccb-lua-class:CcbCampExpansionPageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14419</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14419)

配置ccb 营地扩建分页时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

#### `CcbCampExpansionSnapshot` {#ccbcampexpansionsnapshot}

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

#### `CcbCampFoodMutation` {#ccbcampfoodmutation}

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

#### `CcbCampFoodSnapshot` {#ccbcampfoodsnapshot}

<!-- ccb-lua-class:CcbCampFoodSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14069</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14069)

ccb 营地食物的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kcal</code> | <code>integer</code> | 千卡的数值。 |
| <code>consumes_food</code> | <code>boolean</code> | 是否开启consumes 食物。 |

#### `CcbCampListOptions` {#ccbcamplistoptions}

<!-- ccb-lua-class:CcbCampListOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14485</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14485)

配置ccb 营地列表时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius_omt?</code> | <code>integer</code> | 半径 omt的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

#### `CcbCampListPage` {#ccbcamplistpage}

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

#### `CcbCampRecipeEscrowItemSnapshot` {#ccbcamprecipeescrowitemsnapshot}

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

#### `CcbCampRecipeEscrowPage` {#ccbcamprecipeescrowpage}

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

#### `CcbCampRecipeHolder` {#ccbcamprecipeholder}

<!-- ccb-lua-class:CcbCampRecipeHolder -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14163</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14163)

用于描述营地配方持有者的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | 对应类型的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | 对应槽位的配置项。 |

#### `CcbCampRecipeHolderSnapshot` {#ccbcamprecipeholdersnapshot}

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

#### `CcbCampRecipeItemRequest` {#ccbcamprecipeitemrequest}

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

#### `CcbCampRecipeWorkDescriptor` {#ccbcamprecipeworkdescriptor}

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

#### `CcbCampRecipeWorkSnapshot` {#ccbcamprecipeworksnapshot}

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

#### `CcbCampResourceChange` {#ccbcampresourcechange}

<!-- ccb-lua-class:CcbCampResourceChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14065</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14065)

用于描述营地资源变更的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>delta</code> | <code>integer</code> | 变化量（数值）。 |

#### `CcbCampResourceEntry` {#ccbcampresourceentry}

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

#### `CcbCampResourcePage` {#ccbcampresourcepage}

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

#### `CcbCampResourceWorkChange` {#ccbcampresourceworkchange}

<!-- ccb-lua-class:CcbCampResourceWorkChange -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14152</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14152)

用于描述营地资源 work 变更的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>amount</code> | <code>integer</code> | 数量或变化量。 |

#### `CcbCampResourceWorkDescriptor` {#ccbcampresourceworkdescriptor}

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

#### `CcbCampSnapshot` {#ccbcampsnapshot}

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

#### `CcbCampStorageTile` {#ccbcampstoragetile}

<!-- ccb-lua-class:CcbCampStorageTile -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14462</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14462)

用于描述营地存储方格的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>holder</code> | [<code>CcbItemHolder</code>](services-items.md#ccbitemholder) | 对应持有者的配置项。 |

#### `CcbCampStorageTilePage` {#ccbcampstoragetilepage}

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

#### `CcbCampTaskPage` {#ccbcamptaskpage}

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

#### `CcbCampTaskReservation` {#ccbcamptaskreservation}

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

#### `CcbCampTaskSnapshot` {#ccbcamptasksnapshot}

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

#### `CcbCampUpgradeCoreTarget` {#ccbcampupgradecoretarget}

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

#### `CcbCampUpgradeCoreTargetSnapshot` {#ccbcampupgradecoretargetsnapshot}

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

#### `CcbCampUpgradeExpansionTarget` {#ccbcampupgradeexpansiontarget}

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

#### `CcbCampUpgradeExpansionTargetSnapshot` {#ccbcampupgradeexpansiontargetsnapshot}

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

#### `CcbCampUpgradeMapgenArgument` {#ccbcampupgrademapgenargument}

<!-- ccb-lua-class:CcbCampUpgradeMapgenArgument -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14175</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14175)

用于描述营地升级地图生成参数的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;int&#x27;&#124;&#x27;bool&#x27;&#124;&#x27;string&#x27;</code> | 对应类型的配置项。 |
| <code>value</code> | <code>integer&#124;boolean&#124;string</code> | 操作成功时返回的具体结果数据。 |

#### `CcbCampUpgradeWorkDescriptor` {#ccbcampupgradeworkdescriptor}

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

#### `CcbCampUpgradeWorkSnapshot` {#ccbcampupgradeworksnapshot}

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

#### `CcbFactionPage` {#ccbfactionpage}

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

#### `CcbFactionPolicy` {#ccbfactionpolicy}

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

#### `CcbFactionPolicyOptions` {#ccbfactionpolicyoptions}

<!-- ccb-lua-class:CcbFactionPolicyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L465)

配置ccb 派系策略时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>consumes_food?</code> | <code>boolean</code> | 是否开启consumes 食物。 |
| <code>stealing?</code> | <code>boolean</code> | 是否开启`stealing`。 |

#### `CcbFactionQueryOptions` {#ccbfactionqueryoptions}

<!-- ccb-lua-class:CcbFactionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:460</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L460)

配置ccb 派系查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbFactionRelationshipOptions` {#ccbfactionrelationshipoptions}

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

#### `CcbFactionReputation` {#ccbfactionreputation}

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

#### `CcbFactionResources` {#ccbfactionresources}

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

#### `CcbFactionSnapshot` {#ccbfactionsnapshot}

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

#### `CcbMissionActiveOptions` {#ccbmissionactiveoptions}

<!-- ccb-lua-class:CcbMissionActiveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:456</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L456)

配置ccb 任务启用时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

#### `CcbMissionActivePage` {#ccbmissionactivepage}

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

#### `CcbMissionMutation` {#ccbmissionmutation}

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

#### `CcbMissionPage` {#ccbmissionpage}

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

#### `CcbMissionQueryOptions` {#ccbmissionqueryoptions}

<!-- ccb-lua-class:CcbMissionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:451</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L451)

配置ccb 任务查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>status?</code> | <code>string</code> | 状态的名称或 ID。 |

#### `CcbMissionSnapshot` {#ccbmissionsnapshot}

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

#### `CcbNpcAiRulesSnapshot` {#ccbnpcairulessnapshot}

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

#### `CcbNpcClassPage` {#ccbnpcclasspage}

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

#### `CcbNpcClassSnapshot` {#ccbnpcclasssnapshot}

<!-- ccb-lua-class:CcbNpcClassSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18199</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18199)

ccb NPC 类别的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>job_description</code> | <code>string</code> | job 说明的名称或 ID。 |

#### `CcbNpcControlMenuResult` {#ccbnpccontrolmenuresult}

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

#### `CcbNpcMissionActionResult` {#ccbnpcmissionactionresult}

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

#### `CcbNpcMissionAssignmentResult` {#ccbnpcmissionassignmentresult}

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

#### `CcbNpcMissionOfferResult` {#ccbnpcmissionofferresult}

<!-- ccb-lua-class:CcbNpcMissionOfferResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18022</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18022)

ccb NPC 任务提供的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mission</code> | [<code>CcbNpcMissionSnapshot</code>](#ccbnpcmissionsnapshot) | 对应任务的配置项。 |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之后的配置项。 |

#### `CcbNpcMissionPage` {#ccbnpcmissionpage}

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

#### `CcbNpcMissionSnapshot` {#ccbnpcmissionsnapshot}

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

#### `CcbNpcMissionsState` {#ccbnpcmissionsstate}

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

#### `CcbNpcMissionsStateResult` {#ccbnpcmissionsstateresult}

<!-- ccb-lua-class:CcbNpcMissionsStateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18018)

ccb NPC 任务状态的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbNpcMissionsState</code>](#ccbnpcmissionsstate) | 对应之后的配置项。 |

#### `CcbNpcOpinion` {#ccbnpcopinion}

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

#### `CcbNpcProviderState` {#ccbnpcproviderstate}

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

#### `CcbNpcQueryOptions` {#ccbnpcqueryoptions}

<!-- ccb-lua-class:CcbNpcQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:484</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L484)

配置ccb NPC 查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbNpcRefusalResult` {#ccbnpcrefusalresult}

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

#### `CcbNpcSelectedMissionSnapshot` {#ccbnpcselectedmissionsnapshot}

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

#### `CcbNpcSnapshot` {#ccbnpcsnapshot}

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

#### `CcbNpcSpawnOptions` {#ccbnpcspawnoptions}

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

#### `CcbNpcTrainingOfferings` {#ccbnpctrainingofferings}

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

#### `CcbOfferedSkills` {#ccbofferedskills}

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

#### `CcbPlatformInteractionChoice` {#ccbplatforminteractionchoice}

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

#### `CcbPlatformInteractionChoiceOptions` {#ccbplatforminteractionchoiceoptions}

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

#### `CcbPlatformInteractionChoiceResult` {#ccbplatforminteractionchoiceresult}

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

#### `CcbSellingOffer` {#ccbsellingoffer}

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

#### `MissionToken` {#missiontoken}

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
