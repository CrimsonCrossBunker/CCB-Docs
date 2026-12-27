---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-characters
title: 角色与属性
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
translation_source_fingerprint: 74853ed187c7984e862c330cc839909b413c3f3ea9deaf860c0dfe7abc7dc383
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-characters/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-characters/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-characters/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-characters/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-characters%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-characters%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 角色与属性

管理角色血量、饥渴、伤口、技能、专长、突变、仿生插件、成就与活动。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [角色属性、技能与日常活动](../../../../mods/scripting-and-services.md) · [食物医药、生理与伤口医疗](../../../../mods/food-medicine-and-wounds.md) · [状态效果、突变与仿生插件](../../../../mods/effects-mutations-and-bionics.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=106 volume_functions=225 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**检查并提高主角的某个技能等级**

```lua
local ccb = require("ccb")
-- 先取主角句柄并校验有效性
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- 为生存（survival）技能增加 120 点练习经验，并检查 res.ok
    local res = ccb.services.skills.practice(avatar, "survival", 120)
    if res.ok then ccb.services.message("练习了生存技能。") end
end
```

## 本页包含的子模块

| 子模块 | 用途说明 | 函数数 |
| --- | --- | --- |
| [<code>ccb.services.handles</code>](entrypoint-and-core.md#ccbhandlesapi) | 获取主角等对象的临时句柄（GameHandle） | 1 |
| [<code>ccb.services.characters</code>](#ccbcharactersapi) | 读写角色血量、受伤、治疗、属性与快照 | 60 |
| [<code>ccb.services.needs</code>](#ccbneedsapi) | 读写饥饿、口渴、热量、疼痛与士气 | 32 |
| [<code>ccb.services.wounds</code>](#ccbplatformwoundsapi) | 查询、增删伤口并保存或恢复热损伤快照 | 11 |
| [<code>ccb.services.vitamins</code>](#ccbvitaminsapi) | 查询和调整角色维生素水平与定义 | 7 |
| [<code>ccb.services.addictions</code>](#ccbaddictionsapi) | 查询和调整角色的成瘾状态与定义 | 8 |
| [<code>ccb.services.morale</code>](#ccbplatformmoraleapi) | 为角色添加或移除士气影响 | 2 |
| [<code>ccb.services.skills</code>](#ccbskillsapi) | 查询、设置技能等级并增加练习经验 | 10 |
| [<code>ccb.services.proficiencies</code>](#ccbproficienciesapi) | 查询、授予、移除或推进专长进度 | 12 |
| [<code>ccb.services.mutations</code>](#ccbmutationsapi) | 查询和修改角色的突变与特性 | 23 |
| [<code>ccb.services.bionics</code>](#ccbplatformbionicsapi) | 查询、安装、移除或开关仿生插件 | 14 |
| [<code>ccb.services.activities</code>](#ccbplatformactivitiesapi) | 安排角色拾取、丢弃、阅读或 NPC 工作等活动 | 20 |
| [<code>ccb.services.progression</code>](#ccbplatformprogressionapi) | 随机授予一项尚未拥有的进度项 | 1 |
| [<code>ccb.services.achievements</code>](#ccbplatformachievementsapi) | 标记某项成就为已完成 | 1 |
| [<code>ccb.services.statistics</code>](#ccbstatisticsapi) | 查询统计项、事件记录与玩家得分 | 10 |

## 模块与函数详解

### `ccb.services.characters` {#ccbcharactersapi}

<!-- ccb-lua-class:CcbCharactersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14653</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14653)

操作角色（主角或 NPC）的服务：读写血量、受伤、治疗、身体部位、属性快照与技能交互。

**函数与方法 (60):**

<!-- ccb-lua-function:CcbCharactersApi.add_faction_trust -->
#### `ccb.services.characters.add_faction_trust(character, amount)` {#ccbcharactersapi-add_faction_trust}

修改指定角色所属阵营对玩家的信任度（trusts_u），在当前值基础上加上有符号整数增量 amount。若该角色不属于任何阵营则返回 unavailable 错误结果；若增减后超出 32 位有符号整数范围则抛出参数异常。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 拥有所属阵营的在场角色句柄（GameHandle）。
    - `amount`（<code>integer</code>）— 要增减的阵营信任度整数，允许范围为 -1000000 到 1000000（正数增加信任，负数降低信任）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 faction_id（阵营 ID 字符串）、before（修改前信任度）、after（修改后信任度）、applied（请求增量）和 changed（布尔值，是否发生实际变化）的表。

<!-- ccb-lua-function:CcbCharactersApi.add_memorial -->
#### `ccb.services.characters.add_memorial(character, male, female)` {#ccbcharactersapi-add_memorial}

向玩家角色的纪念日志（生平大事记）写入一条按角色性别区分文本的记录。仅当 character 为当前玩家化身（Avatar）时才会实际写入日志；传入 NPC 角色句柄时不会报错，也不会写入日志。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）；仅对玩家化身实际记录纪念条目。
    - `male`（<code>string</code>）— 当玩家化身为男性时写入纪念日志的已本地化文本。
    - `female`（<code>string</code>）— 当玩家化身为女性时写入纪念日志的已本地化文本。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值：目标为玩家化身时为 true，目标为非玩家角色（NPC）时为 false。

<!-- ccb-lua-function:CcbCharactersApi.add_msg_if_player -->
#### `ccb.services.characters.add_msg_if_player(character, translated_format, argument)` {#ccbcharactersapi-add_msg_if_player}

通过角色原生的仅玩家消息接口发送一条带单个字符串参数的格式化提示消息。仅当目标角色受玩家控制时才会在消息栏展示，对 NPC 为空操作，且不会通过全局消息服务广播。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `translated_format`（<code>string</code>）— 已完成翻译的格式化模板字符串（遵循原生 add_msg_if_player(format, argument) 占位符语义，如 %s），长度不超过 8192 个 UTF-8 字节且不得包含空字符（NUL）。
    - `argument`（<code>string</code>）— 填入格式化模板的单个字符串参数，长度不超过 8192 个 UTF-8 字节且不得包含空字符（NUL）。
- **返回值**
    - 返回 CcbResult；当目标角色句柄有效并完成原生消息投递时 value 为 true，字符串超长或含 NUL 字节时返回 ok = false 错误结果。

<!-- ccb-lua-function:CcbCharactersApi.add_wet -->
#### `ccb.services.characters.add_wet(character, amount)` {#ccbcharactersapi-add_wet}

按引擎原生的淋湿规则为角色施加潮湿度（参考雨天强度：毛毛雨约 5、小雨约 30、大雨约 60）。会自动检查防雨免疫标志（RAIN_IMMUNE）、羽毛特征（FEATHERS）以及手持或穿戴的防雨装备（RAIN_PROTECT）；当 amount <= 0 或受防雨保护时不会打湿身体部位，传入怪物句柄则返回 wrong_target 错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle），不支持怪物句柄。
    - `amount`（<code>integer</code>）— 原生潮湿强度整数值，允许范围为 -1000000 到 1000000（仅正数会实际增加身体部位潮湿度）。
- **返回值**
    - 返回 CcbResult；成功运行原生淋湿结算流程时 value 为 true。

<!-- ccb-lua-function:CcbCharactersApi.adjust -->
#### `ccb.services.characters.adjust(character, adjustments)` {#ccbcharactersapi-adjust}

对在场角色一次性应用一组有界整数状态增减（涵盖行动点、疼痛、耐力、饥饿、口渴、困倦、专注、辐射、止痛药效、储蓄千卡与现金）。每个非零字段都会经由对应的原生增减器结算（其中 stored_kcal 会跳过疲倦度折算，cash 以美分为单位累加并钳制在 32 位整数范围内）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `adjustments`（[<code>CcbCharacterAdjustments</code>](#ccbcharacteradjustments)）— 状态增量配置表（CcbCharacterAdjustments），可选键包括 moves、pain、stamina、hunger、thirst、sleepiness、focus、radiation、painkiller、stored_kcal（单次范围均为 -1000000..1000000）以及美分现金增量 cash（单次范围 -1000000000..1000000000）。
- **返回值**
    - 返回 CcbCharacterAdjustmentResult（CcbResult）；成功时 value 包含 before 与 after 两个 CcbCharacterMutableState 快照表，记录调整前后的全部 11 项状态数值。

<!-- ccb-lua-function:CcbCharactersApi.armor -->
#### `ccb.services.characters.armor(character, damage_type, body_part)` {#ccbcharactersapi-armor}

查询角色当前穿戴的衣物与护甲在指定身体部位上对某种伤害类型的原生护甲抗性总值。指定的身体部位必须实际存在于该角色当前的解剖结构中，否则会抛出参数异常。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `damage_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 待查询抗性的伤害类型 ID（GameId&lt;damage_type&gt;）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色当前解剖结构中存在的身体部位 ID（GameId&lt;body_part&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为浮点数（number），表示穿戴护甲在该部位对该伤害类型的总抗性数值。

<!-- ccb-lua-function:CcbCharactersApi.attack -->
#### `ccb.services.characters.attack(attacker, target, technique, options)` {#ccbcharactersapi-attack}

令角色 attacker 对在场生物 target 发起一次原生近战攻击。可强制指定武术招式或交由引擎自行判定，并可通过 options 控制是否允许触发特殊攻击、无武器时徒手攻击及覆盖行动点消耗。

- **参数**
    - `attacker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发起近战攻击的在场角色句柄（GameHandle）。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 受击目标的在场生物句柄（GameHandle，可为角色或怪物）。
    - `technique`（<code>string</code>）— 武术招式的原生字符串 ID（matec_id）；传空字符串 "" 表示不强制指定招式。
    - `options`（[<code>CcbCharacterAttackOptions</code>](#ccbcharacterattackoptions)，可选）— 可选的近战参数表（CcbCharacterAttackOptions）：allow_special（布尔值，是否允许触发特殊攻击，默认 true）、allow_unarmed（布尔值，无武器时是否允许徒手攻击，默认 true）、forced_movecost（整数，覆盖本次攻击消耗的行动点，范围 -1..1000000，默认 -1 表示按原生规则计算）。省略时均采用默认值。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 accepted（布尔值，近战攻击是否被接受并结算）、technique（传入的招式 ID 字符串）、attacker 与 target 句柄的表。

<!-- ccb-lua-function:CcbCharactersApi.avatar -->
#### `ccb.services.characters.avatar()` {#ccbcharactersapi-avatar}

获取当前玩家主角的 `GameHandle`（等价于 `ccb.services.handles.avatar()`）。

- **参数**
    - 无需传参
- **返回值**
    - 返回主角句柄。

<!-- ccb-lua-function:CcbCharactersApi.body_parts -->
#### `ccb.services.characters.body_parts(character)` {#ccbcharactersapi-body_parts}

获取角色当前解剖结构中全部身体部位 ID 的独立数组，保持引擎原生顺序且不做排序或数量截断（不包含未限定部位）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbBodyPartsResult（CcbResult）；成功时 value 为按原生解剖顺序排列的 GameId&lt;body_part&gt; 数组。

<!-- ccb-lua-function:CcbCharactersApi.by_id -->
#### `ccb.services.characters.by_id(id)` {#ccbcharactersapi-by_id}

根据角色稳定的原生数字编号（character_id）在当前活跃世界中查找对应的存活角色句柄。若该编号不存在或对应角色已处于死亡状态，则返回 not_found 错误结果。

- **参数**
    - `id`（<code>integer</code>）— 角色稳定的原生整数 ID（对应角色快照中的 id 字段）。
- **返回值**
    - 返回 CcbResult；成功找到存活角色时 value 为对应的实时角色 GameHandle，未找到时返回 ok = false（错误码 not_found）。

<!-- ccb-lua-function:CcbCharactersApi.can_see_location -->
#### `ccb.services.characters.can_see_location(observer, position)` {#ccbcharactersapi-can_see_location}

判断观察者角色当前的视线是否能够看到指定的绝对地图格坐标。若目标坐标超出当前已加载的现实气泡地图范围，会直接返回 false 而不会报错。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为观察者的在场角色句柄（GameHandle）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 待检查可见性的绝对地图格三维坐标（原点为 abs、尺度为 map_square 的 TripointCoord）。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值，观察者当前能看见该地图格时为 true，否则为 false。

<!-- ccb-lua-function:CcbCharactersApi.cast_spell -->
#### `ccb.services.characters.cast_spell(character, spell, options)` {#ccbcharactersapi-cast_spell}

令指定角色通过原生虚拟法术（fake_spell）机制直接施放一个已注册法术，无需角色事先习得该法术或消耗法力。支持在指定坐标非交互施放、默认对自身所在格施放，或开启原生瞄准器选取目标，并在施放后输出对应的玩家或 NPC 触发提示。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 施法的在场角色句柄（GameHandle）。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要构造并施放的法术 ID（GameId&lt;spell&gt;）。
    - `options`（[<code>CcbCharacterCastSpellOptions</code>](#ccbcharactercastspelloptions)，可选）— 可选的施法配置表（CcbCharacterCastSpellOptions）：hit_self（布尔值，是否允许命中施法者自身，默认 false）、min_level（整数，法术初始/最低等级，范围 0..1000，默认 0）、max_level（整数，法术等级上限，传 -1 或省略表示无上限，设为非负数时不得低于 min_level）、message（字符串，玩家施法后显示的消息）、npc_message（字符串，NPC 施法后显示的消息）、target（绝对地图格 TripointCoord，非交互施放目标，省略且未开启 targeted 时默认为施法者当前位置）、targeted（布尔值，是否进入原生瞄准选点，默认 false，不可与 target 同时提供）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 spell、accepted（是否选定目标并完成施法）、cancelled（交互瞄准是否被取消）、targeted、hit_self、min_level、target（目标绝对坐标，取消时为 nil）及可选 max_level 的表。

<!-- ccb-lua-function:CcbCharactersApi.choose_body_part -->
#### `ccb.services.characters.choose_body_part(character, options)` {#ccbcharactersapi-choose_body_part}

为玩家化身筛选满足条件的身体主部位，并在候选部位多于 1 个时弹出交互式单选菜单供玩家选择（仅可在写回调中对玩家化身使用，传入 NPC 句柄会返回 wrong_target 错误）。若无任何部位匹配筛选条件则返回 no_match 错误；若恰好只有 1 个候选主部位则自动选中而不弹出菜单。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前玩家化身的角色句柄（GameHandle）。
    - `options`（[<code>CcbCharacterBodyPartChoiceOptions</code>](#ccbcharacterbodypartchoiceoptions)，可选）— 可选的部位过滤与菜单选项表：wounded（布尔值，限定仅保留有创伤或无创伤的部位）、types（身体部位类型字符串数组，满足其一即保留）、exclude_types（要排除的部位类型字符串数组）、flags（必须全部具备的 JSON 角色部位标志数组）、exclude_flags（具备其一即排除的标志数组）、title（菜单标题字符串，1..512 字节，默认 "Select a body part."）、allow_cancel（布尔值，是否允许玩家取消选择，默认 true）。省略时列出全部主部位并允许取消。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 accepted（是否成功选定部位）、cancelled（玩家是否取消）、body_part（选中的 GameId&lt;body_part&gt;，取消时为 nil）、candidates（候选主部位数量）、interactive（恒为 true）及可选 wounded 的表。

<!-- ccb-lua-function:CcbCharactersApi.choose_technique -->
#### `ccb.services.characters.choose_technique(attacker, target, options)` {#ccbcharactersapi-choose_technique}

在运行时写回调中，依据原生近战规则与攻击者当前使用的武器为本次交锋挑选一项武术招式，但不会实际发起攻击或造成伤害。常用于自定义战斗逻辑中先行获取引擎选出的招式、攻击向量和接触子部位。

- **参数**
    - `attacker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 准备出招的在场角色句柄（GameHandle）。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 攻击目标的在场生物句柄（GameHandle，可为角色或怪物）。
    - `options`（[<code>CcbTechniqueChoiceOptions</code>](services-combat.md#ccbtechniquechoiceoptions)，可选）— 可选的招式筛选条件表（CcbTechniqueChoiceOptions）：critical（布尔值，是否按暴击前提筛选，默认 false）、dodge_counter（布尔值，是否按闪避反击前提筛选，默认 false）、block_counter（布尔值，是否按格挡反击前提筛选，默认 false）、blacklist（禁用招式黑名单稠密数组，元素可为原始字符串或 GameId&lt;martial_art_technique&gt;）。省略时按普通攻击且无黑名单处理。
- **返回值**
    - 返回 CcbTechniqueChoiceResult（CcbResult）；成功时 value 包含 found 与 accepted（布尔值，是否选出了非 tec_none 的有效招式）、technique（GameId&lt;martial_art_technique&gt;）、attack_vector（GameId&lt;attack_vector&gt;）、contact_area（GameId&lt;sub_body_part&gt;）、attacker 与 target。

<!-- ccb-lua-function:CcbCharactersApi.consumption_count -->
#### `ccb.services.characters.consumption_count(character, item, window)` {#ccbcharactersapi-consumption_count}

统计角色在指定回溯时间窗口内记录的饮食或服药消费事件次数。若指定了具体物品类型，匹配时会自动将共享 eats_like 食用别名的同类食品一并计入。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `item`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的食品或药品类型 ID（GameId&lt;item&gt;）；省略时统计窗口内的全部消费记录，不限物品种类。
    - `window`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)，可选）— 可选的回溯时间窗口（TimeDuration），有效范围为 0 回合到 10000 天；省略时默认为 48 小时。
- **返回值**
    - 返回 CcbResult；成功时 value 为时间窗口内匹配的消费事件整数次数。

<!-- ccb-lua-function:CcbCharactersApi.count_nearby -->
#### `ccb.services.characters.count_nearby(origin, observer, options)` {#ccbcharactersapi-count_nearby}

统计指定绝对地图格中心周围给定切比雪夫距离（rl_dist）内符合条件的在场角色数量。若提供了观察者 observer，观察者自身不会计入总数，并支持基于观察者进行敌友态度过滤。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的绝对地图格三维坐标（原点为 abs、尺度为 map_square 的 TripointCoord）。
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的观察者角色句柄（GameHandle）；当 options.attitude 设为非 'any' 的态度过滤时必须提供，否则会抛出参数异常。
    - `options`（[<code>CcbCharacterCountNearbyOptions</code>](#ccbcharactercountnearbyoptions)，可选）— 可选的计数过滤表：radius（整数搜索半径，单位为地图格，范围 0..1000，默认 1000）、attitude（相对观察者的态度过滤字符串，底层仅支持 'any'、'allies'、'not_allies' 或 'hostile'，默认 'any'）、allow_hallucinations（布尔值，是否将幻觉角色纳入统计，默认 false）。
- **返回值**
    - 返回 CcbResult；成功时 value 为周围满足过滤条件的角色整数数量。

<!-- ccb-lua-function:CcbCharactersApi.coverage -->
#### `ccb.services.characters.coverage(character, body_part)` {#ccbcharactersapi-coverage}

查询角色当前穿戴的衣物与护甲在指定身体部位上的原生覆盖率百分比。指定的身体部位必须存在于角色当前的解剖结构中，否则会抛出参数异常。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色当前拥有的身体部位 ID（GameId&lt;body_part&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为整数百分比（通常为 0..100），表示该部位当前的护甲总覆盖率。

<!-- ccb-lua-function:CcbCharactersApi.damage -->
#### `ccb.services.characters.damage(character, damage_type, amount, options)` {#ccbcharactersapi-damage}

对角色造成指定伤害类型和数值的伤害。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色 `GameHandle`。
    - `damage_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤害类型 `GameId`（用 `services.types.id` 构造）。
    - `amount`（<code>number</code>）— 伤害数值。
    - `options`（[<code>CcbCharacterDamageOptions</code>](#ccbcharacterdamageoptions)，可选）— 可选附加参数（指定部位、无视护甲等）。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbCharactersApi.die -->
#### `ccb.services.characters.die(character, options)` {#ccbcharactersapi-die}

按引擎原生死亡规则直接处死指定角色。可通过 options 控制 NPC 死亡后是否移除尸体、是否静默死亡提示，或附加一个在死亡尝试后（即使被免死机制救回仍会挂上）持续一回合的永久状态标记。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要处死的在场角色句柄（GameHandle），须归属于当前活跃游戏世界。
    - `options`（[<code>CcbCharacterDieOptions</code>](#ccbcharacterdieoptions)，可选）— 可选的死亡行为配置表（CcbCharacterDieOptions）：remove_corpse（布尔值，NPC 死亡时是否不生成尸体与死亡掉落，对玩家化身无效）、suppress_message（布尔值，是否静默 NPC 死亡提示消息，对玩家化身无效）、final_effect（GameId&lt;effect&gt;，在原生死亡结算后为该保留角色附加的永久状态效果 ID）。省略时使用引擎默认死亡处理。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 dead（结算后是否处于死亡状态）、changed（本次操作是否使其由生转死）以及已显式传入的 remove_corpse / suppress_message 字段的表。

<!-- ccb-lua-function:CcbCharactersApi.drop_weapon -->
#### `ccb.services.characters.drop_weapon(character)` {#ccbcharactersapi-drop_weapon}

令当前玩家化身立即按原生主动弃械逻辑将手中持握的物品丢落到脚下地图格，并同步失效制作库存缓存与旧物品句柄。仅接受当前玩家化身句柄，传入 NPC 句柄会返回 wrong_target 错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 当前玩家化身的角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含布尔字段 dropped 的表：原本手持实体物品并成功丢下时为 true，空手时为 false。

<!-- ccb-lua-function:CcbCharactersApi.emit -->
#### `ccb.services.characters.emit(character, emission, chance)` {#ccbcharactersapi-emit}

在指定角色当前所处的地图格释放一次原生地块排放物（emit_id，如烟雾、毒气、酸液或火焰场地）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所在地图格将接收排放物的在场角色句柄（GameHandle）。
    - `emission`（<code>string</code>）— 已注册的原生排放物定义字符串 ID（emit_id）。
    - `chance`（<code>number</code>，可选）— 可选的排放概率或强度乘数（有限浮点数，范围 0..1000）；省略时默认为 1.0。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 emission（排放物 ID）、chance（实际应用的乘数）和 position（角色所在绝对地图格 TripointCoord）的表。

<!-- ccb-lua-function:CcbCharactersApi.enchantment_value -->
#### `ccb.services.characters.enchantment_value(character, key, base)` {#ccbcharactersapi-enchantment_value}

读取角色当前原生附魔缓存（enchantment_cache）中某个自定义附魔键对给定基础值修正后的结果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `key`（<code>string</code>）— 非空的原生自定义附魔键名字符串，长度不超过 256 字节且不得包含空字符（NUL）。
    - `base`（<code>number</code>，可选）— 可选的应用附魔修正前的基础数值（有限浮点数，绝对值不超过 1e15）；省略时默认为 0.0。
- **返回值**
    - 返回 CcbResult；成功时 value 为应用附魔缓存加值与乘率修正后的浮点数（number）。

<!-- ccb-lua-function:CcbCharactersApi.explosion -->
#### `ccb.services.characters.explosion(character, options)` {#ccbcharactersapi-explosion}

以指定角色作为伤害归属来源，在其所在位置（或显式指定的绝对地图格）引爆一次原生爆炸，支持附加破片、火焰、EMP 电磁脉冲、电子干扰波及闪光弹效果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供爆炸归属来源与默认爆心位置的在场角色句柄（GameHandle）。
    - `options`（[<code>CcbCharacterExplosionOptions</code>](#ccbcharacterexplosionoptions)，可选）— 可选的爆炸配置表（CcbCharacterExplosionOptions）：power（爆炸威力，默认 0.0）、distance_factor（距离衰减系数，默认 0.75）、max_noise（最大噪音值，默认 90000000）、fire（布尔值，是否生成火焰，默认 false）、target（显式爆心绝对地图格 TripointCoord，省略时取角色所在格）、shrapnel（整数弹壳质量，或含 casing_mass、fragment_mass、recovery、drop 物品 ID 的破片表）、emp_blast（是否触发 EMP 冲击，默认 false）、scrambler_blast（是否触发干扰冲击，默认 false）、flashbang（是否触发闪光弹，默认 false）、flashbang_radius（闪光弹半径，默认 8）、flashbang_avatar_is_immune（玩家化身是否免疫该闪光弹，默认 false）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 queued（恒为 true）、target（实际爆心绝对地图格 TripointCoord）、power、distance_factor 与 fire 的表。

<!-- ccb-lua-function:CcbCharactersApi.get_gender -->
#### `ccb.services.characters.get_gender(character)` {#ccbcharactersapi-get_gender}

读取指定在场角色当前的生理性别字符串。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbCharacterGenderResult（CcbResult）；成功时 value 为字符串 'male' 或 'female'。

<!-- ccb-lua-function:CcbCharactersApi.has_flag -->
#### `ccb.services.characters.has_flag(character, flag)` {#ccbcharactersapi-has_flag}

检查角色当前是否带有指定的 JSON 角色标志（包含变异、仿生插件、状态效果与穿戴装备提供的标志）。传入特殊哨兵标志 MUTATION_THRESHOLD 时，会专门检查角色是否已跨过变异阈值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 待检查的角色标志 ID（GameId&lt;json_flag&gt;）；若为 MUTATION_THRESHOLD 则检查原生变异突破状态。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值，角色拥有该标志（或已突破变异阈值）时为 true。

<!-- ccb-lua-function:CcbCharactersApi.has_part_temp -->
#### `ccb.services.characters.has_part_temp(character, body_part, minimum)` {#ccbcharactersapi-has_part_temp}

判断角色指定身体部位当前的趋近体温（换算为传统身体部位温度刻度，常态体温约为 5000）是否不低于给定的最低阈值。指定的身体部位必须存在于角色当前的解剖结构中。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色当前拥有的身体部位 ID（GameId&lt;body_part&gt;）。
    - `minimum`（<code>number</code>）— 传统身体部位温度刻度下的最低阈值（有限浮点数，范围 -1000000..1000000）。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值：该部位传统趋近体温大于或等于 minimum 时为 true，否则为 false。

<!-- ccb-lua-function:CcbCharactersApi.has_profession -->
#### `ccb.services.characters.has_profession(character, profession_id)` {#ccbcharactersapi-has_profession}

判断角色当前的职业是否与给定的职业 ID 一致；若该 ID 代表一项开局爱好（hobby），也会检查角色所持有的爱好列表中是否包含该项。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `profession_id`（<code>string</code>）— 原生职业或爱好定义的字符串 ID（profession_id）。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值，匹配角色当前职业或任一持有爱好时为 true。

<!-- ccb-lua-function:CcbCharactersApi.heal -->
#### `ccb.services.characters.heal(character, body_part, amount)` {#ccbcharactersapi-heal}

通过原生治疗逻辑为角色指定的单个身体部位恢复生命值（自动受该部位最大生命值上限封顶）。指定的身体部位必须实际存在于角色当前的解剖结构中。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色当前解剖结构中存在的身体部位 ID（GameId&lt;body_part&gt;）。
    - `amount`（<code>integer</code>）— 请求恢复的生命值整数，取值范围必须在 1 到 10000 之间。
- **返回值**
    - 返回 CcbHealingResult（CcbResult）；成功时 value 包含 body_part、requested（请求治疗量）、before（治疗前 HP）、after（治疗后 HP）、maximum（该部位最大 HP）与 healed（实际恢复的 HP 差值）。

<!-- ccb-lua-function:CcbCharactersApi.heal_all -->
#### `ccb.services.characters.heal_all(character, amount)` {#ccbcharactersapi-heal_all}

给角色的所有身体部位统一回复指定血量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色 `GameHandle`。
    - `amount`（<code>integer</code>）— 回复血量整数。
- **返回值**
    - 返回 `CcbResult`。
- **常见用法**（给角色全身回复 10 点血）

  ```lua
  local ccb = require("ccb")
  -- 为主角所有身体部位各回复 10 点生命值
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local res = ccb.services.characters.heal_all(avatar, 10)
  if res.ok then ccb.services.message("感觉精神多了！") end
  ```

<!-- ccb-lua-function:CcbCharactersApi.hp -->
#### `ccb.services.characters.hp(character, body_part)` {#ccbcharactersapi-hp}

读取角色在指定已注册身体部位上的当前生命值。不要求该部位必须存在于角色当前的解剖结构中；若角色缺少该部位，则返回引擎原生的空部位生命值（通常为 0）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的身体部位 ID（GameId&lt;body_part&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为该部位当前的整数生命值。

<!-- ccb-lua-function:CcbCharactersApi.hp_group -->
#### `ccb.services.characters.hp_group(character, group)` {#ccbcharactersapi-hp_group}

读取角色一组身体部位（全部部位、所有主要部位或所有次要部位）当前的原始生命值总和。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `group`（<code>&#x27;ALL&#x27;|&#x27;ALL_MAJOR&#x27;|&#x27;ALL_MINOR&#x27;</code>）— 身体部位分组字符串，仅限 'ALL'（全身所有部位）、'ALL_MAJOR'（所有主要部位）或 'ALL_MINOR'（所有次要部位）。
- **返回值**
    - 返回 CcbResult；成功时 value 为所选分组内全部身体部位当前生命值的整数总和。

<!-- ccb-lua-function:CcbCharactersApi.hp_max -->
#### `ccb.services.characters.hp_max(character, body_part)` {#ccbcharactersapi-hp_max}

读取角色在指定已注册身体部位上的最大生命值上限，不强制要求该部位属于角色当前的解剖结构。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的身体部位 ID（GameId&lt;body_part&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为该身体部位的整数最大生命值。

<!-- ccb-lua-function:CcbCharactersApi.hurt_all -->
#### `ccb.services.characters.hurt_all(character, amount)` {#ccbcharactersapi-hurt_all}

在无攻击者来源的情况下，通过原生 hurtall 对角色全身每一个身体部位同时施加指定数额的直接伤害。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `amount`（<code>integer</code>）— 施加到全身各身体部位的原生整数伤害量。
- **返回值**
    - 返回 CcbResult；成功对角色全身结算该伤害时 value 为 true。

<!-- ccb-lua-function:CcbCharactersApi.intimidation -->
#### `ccb.services.characters.intimidation(character)` {#ccbcharactersapi-intimidation}

读取角色当前的原生威慑力（恐吓）整数分值，已综合计入属性、持握武器、兴奋剂、醉酒程度及附魔修正。必须显式指定角色句柄，不会隐式读取当前对话参与者。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为角色当前的整数威慑力评分。

<!-- ccb-lua-function:CcbCharactersApi.is_alive -->
#### `ccb.services.characters.is_alive(character)` {#ccbcharactersapi-is_alive}

判断指定角色当前是否处于存活状态（即未进入原生死亡状态）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值：角色存活时为 true，已处于死亡状态时为 false。

<!-- ccb-lua-function:CcbCharactersApi.is_in_vehicle -->
#### `ccb.services.characters.is_in_vehicle(character)` {#ccbcharactersapi-is_in_vehicle}

直接查询角色当前所在的地图格上是否有载具占据，与原生对话系统中的载具位置检查完全一致。注意此查询直接看地图格上的载具占据情况，可能与角色快照里缓存的乘员状态标志 movement.in_vehicle 存在差异。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值，角色脚下地图格存在载具时为 true。

<!-- ccb-lua-function:CcbCharactersApi.is_safe -->
#### `ccb.services.characters.is_safe(character)` {#ccbcharactersapi-is_safe}

查询角色当前是否处于安全状态（对应原生 is_in_safe_space()）。对 NPC 会读取其危险度缓存判断周围是否安全；对玩家化身等非 NPC 角色恒返回 true。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值：NPC 危险缓存判定安全或目标为非 NPC 角色时为 true，否则为 false。

<!-- ccb-lua-function:CcbCharactersApi.is_underwater -->
#### `ccb.services.characters.is_underwater(character)` {#ccbcharactersapi-is_underwater}

检查角色当前所在的地图格是否为可潜水的深水地形（map::is_divable），与原生条件谓词 is_underwater 保持一致，而非仅读取生物的下潜状态位。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值，角色所在地图格可潜水时为 true。

<!-- ccb-lua-function:CcbCharactersApi.kill_experience -->
#### `ccb.services.characters.kill_experience(character)` {#ccbcharactersapi-kill_experience}

读取角色当前累积的原生击杀经验值计数。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为有符号整数，表示角色当前的击杀经验值。

<!-- ccb-lua-function:CcbCharactersApi.knockback -->
#### `ccb.services.characters.knockback(creature, options)` {#ccbcharactersapi-knockback}

对在场生物（支持角色与怪物）所在格或显式目标格施加一次原生击退，可配置击退力度、眩晕时长和碰撞伤害倍率。若施力来源方向格与受击退目标格相同，引擎会自动随机挑选一个相邻方向将其推开。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 受击退的在场生物句柄（GameHandle，可为角色或怪物）。
    - `options`（[<code>CcbCharacterKnockbackOptions</code>](#ccbcharacterknockbackoptions)，可选）— 可选的击退配置表（CcbCharacterKnockbackOptions）：force（击退距离/力度整数，范围 -1000..1000，默认 0）、stun（附加眩晕整数，范围 -1000..1000，默认 0）、dam_mult（撞击障碍物时的伤害倍率整数，范围 -1000..1000，默认 0）、target（受击退目标绝对地图格 TripointCoord，默认取该生物当前位置）、direction（施力来源绝对地图格 TripointCoord，默认取该生物当前位置，与 target 重合时自动随机选相邻方向）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 target（实际受击退绝对坐标）、direction（实际施力来源绝对坐标）、force、stun 与 dam_mult 的表。

<!-- ccb-lua-function:CcbCharactersApi.limb_score -->
#### `ccb.services.characters.limb_score(character, score, body_part_type)` {#ccbcharactersapi-limb_score}

计算角色某项肢体功能评分（limb_score，如抓握、行走、平衡、视野或精细操作）当前的有效数值，可按身体部位类型过滤统计范围。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `score`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的肢体功能评分 ID（GameId&lt;limb_score&gt;）。
    - `body_part_type`（<code>string</code>，可选）— 可选的原生身体部位类型字符串（bp_type，1..64 字节）；省略时综合角色全身相关部位计算评分。
- **返回值**
    - 返回 CcbResult；成功时 value 为浮点数（number），表示角色当前有效的肢体功能评分。

<!-- ccb-lua-function:CcbCharactersApi.modify_attributes -->
#### `ccb.services.characters.modify_attributes(character, deltas)` {#ccbcharactersapi-modify_attributes}

按相对增量修改角色四维属性（力量、敏捷、智力、感知）的基础值或加成值。至少须提供一项属性字段；若增减后的任一属性绝对值超过 1000000，则不写入修改并返回 numeric_overflow 错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `deltas`（[<code>CcbCharacterAttributeMutation</code>](#ccbcharacterattributemutation)）— 属性增量配置表（CcbCharacterAttributeMutation），至少包含 strength_base、dexterity_base、intelligence_base、perception_base、strength_bonus、dexterity_bonus、intelligence_bonus、perception_bonus 中的一项整数增量（每项范围 -1000000..1000000）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before（修改前属性快照）、after（修改后属性快照，各含有效值、_base 与 _bonus）以及 relative = true 的表。

<!-- ccb-lua-function:CcbCharactersApi.modify_kill_xp -->
#### `ccb.services.characters.modify_kill_xp(character, delta)` {#ccbcharactersapi-modify_kill_xp}

在角色当前的累积击杀经验值上增减有符号整数 delta；若计算结果溢出原生 32 位有符号整数上下限，则返回 numeric_overflow 错误且不改动原值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `delta`（<code>integer</code>）— 要增减的击杀经验有符号整数（32 位整数范围内）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before（修改前经验）、requested（请求增量）、after（修改后经验）与 relative = true 的表。

<!-- ccb-lua-function:CcbCharactersApi.nearby -->
#### `ccb.services.characters.nearby(observer, options)` {#ccbcharactersapi-nearby}

查找观察者周围指定半径内的存活角色，按距观察者由近到远排序并返回有界分页表。注意：当观察者句柄有效且当前存在活跃地图时，本函数直接返回裸分页表（无 ok 包装）；仅当句柄失效或无活跃地图时才返回 ok = false 的 CcbResult 错误表。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为搜索原点与视线参照的在场角色句柄（GameHandle）。
    - `options`（[<code>CcbCharacterNearbyOptions</code>](#ccbcharacternearbyoptions)，可选）— 可选的附近角色查询表：radius（搜索半径，单位为地图格，范围 0..1000，默认 20）、limit（返回条数上限，范围 0..256，默认 64）、visible_only（布尔值，是否仅保留观察者能看见的角色，默认 true）、include_avatar（布尔值，是否允许包含玩家化身，默认 false）、include_hallucinations（布尔值，是否允许包含幻觉角色，默认 false）。
- **返回值**
    - 句柄有效时直接返回分页表（含 items 数组——每项含 handle、id、name、kind、distance，外加 total、returned、radius、limit、truncated）；句柄失效或地图不可用时返回 ok = false 的 CcbResult 错误表。

<!-- ccb-lua-function:CcbCharactersApi.open_topic -->
#### `ccb.services.characters.open_topic(character, topic)` {#ccbcharactersapi-open_topic}

为当前玩家化身打开一段无特定 NPC 交谈对象、仅围绕指定主题 ID 展开的原生独立对话（常用于内心自白、计算机终端或剧情弹窗）。对 NPC 角色保持原生空操作并返回 false，不会隐式回退到玩家化身。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）；仅对玩家化身实际开启对话窗口。
    - `topic`（<code>string</code>）— 非空的原生对话主题字符串 ID（无额外字节长度限制）。
- **返回值**
    - 返回 CcbResult；成功为玩家化身打开主题会话时 value 为 true，目标为非玩家角色（NPC）时 value 为 false。

<!-- ccb-lua-function:CcbCharactersApi.pick_body_part -->
#### `ccb.services.characters.pick_body_part(character, options)` {#ccbcharactersapi-pick_body_part}

不弹出任何交互界面，从角色满足筛选条件的全部身体主部位中等概率随机抽取一个（可在只读回调中使用，不同于按解剖命中权重抽样的 random_body_part）。若筛选后候选集为空，则返回 no_match 错误结果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle，支持玩家化身与 NPC）。
    - `options`（[<code>CcbCharacterBodyPartPickOptions</code>](#ccbcharacterbodypartpickoptions)，可选）— 可选的部位过滤表（CcbCharacterBodyPartPickOptions）：wounded（布尔值，筛选有创伤或无创伤部位）、types（允许的部位类型字符串数组）、exclude_types（排除的部位类型字符串数组）、flags（必须全部具备的 JSON 部位标志数组）、exclude_flags（需排除的 JSON 部位标志数组）；title 与 allow_cancel 虽为兼容选项结构而接受，但在此非交互函数中会被忽略。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 accepted（恒为 true）、cancelled（恒为 false）、body_part（抽中的 GameId&lt;body_part&gt;）、candidates（匹配的主部位总数）、interactive（恒为 false）及可选 wounded 的表。

<!-- ccb-lua-function:CcbCharactersApi.prevent_death -->
#### `ccb.services.characters.prevent_death(character)` {#ccbcharactersapi-prevent_death}

触发角色原生的免死恢复虚函数钩子（Character::prevent_death()），修复致命受损的核心部位以阻止死亡。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 需要恢复致命受损核心部位的在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 prevented（恒为 true）、was_dead（处理前是否处于死亡状态）与 alive（处理后是否存活）的表。

<!-- ccb-lua-function:CcbCharactersApi.random_body_part -->
#### `ccb.services.characters.random_body_part(character, main_parts_only)` {#ccbcharactersapi-random_body_part}

依据角色解剖结构的原生受击权重随机抽取一个身体部位。与等概率抽取的 pick_body_part 不同，受击权重较高的部位（如躯干）被选中的概率更大。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `main_parts_only`（<code>boolean</code>，可选）— 可选布尔值；设为 true 时会将按权重抽中的子部位映射为其所属的主要身体部位，省略时默认为 false。
- **返回值**
    - 返回 CcbBodyPartIdResult（CcbResult）；成功时 value 为按解剖权重抽中的 GameId&lt;body_part&gt;。

<!-- ccb-lua-function:CcbCharactersApi.ranged_attack -->
#### `ccb.services.characters.ranged_attack(attacker, target)` {#ccbcharactersapi-ranged_attack}

令持握枪械的角色 attacker 以武器当前射击模式向目标生物 target 所在位置开火。仅当攻击者手持枪械、当前模式可发射发数大于 0 且弹药满足原生充足性检查（至少两倍连射发数）时才会实际射击；否则不报错，仅标记 attempted = false。

- **参数**
    - `attacker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持握远程枪械的在场角色句柄（GameHandle）。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被射击的在场生物句柄（GameHandle，可为角色或怪物）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 attempted（布尔值，是否满足枪械与弹药条件并实际开火）、fired（实际射出的子弹发数）、attacker 与 target 的表。

<!-- ccb-lua-function:CcbCharactersApi.recalculate_enchantments -->
#### `ccb.services.characters.recalculate_enchantments(character)` {#ccbcharactersapi-recalculate_enchantments}

立即重建指定角色的原生附魔缓存（recalculate_enchantment_cache()），使装备、变异、效果或仿生变动带来的附魔属性修正即刻刷新。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 需要重建附魔缓存的在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 refreshed = true 和 character（原角色句柄）的表。

<!-- ccb-lua-function:CcbCharactersApi.set_attributes -->
#### `ccb.services.characters.set_attributes(character, values)` {#ccbcharactersapi-set_attributes}

将角色四维属性（力量、敏捷、智力、感知）的基础值或加成值直接设定为给定的目标整数。至少须提供一项属性字段，未在表中列出的属性保持原值不变。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `values`（[<code>CcbCharacterAttributeMutation</code>](#ccbcharacterattributemutation)）— 目标属性值表（CcbCharacterAttributeMutation），至少包含 strength_base、dexterity_base、intelligence_base、perception_base、strength_bonus、dexterity_bonus、intelligence_bonus、perception_bonus 中的一项整数值（每项范围 -1000000..1000000）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before（修改前属性快照）、after（修改后属性快照，各含有效值、_base 与 _bonus）以及 relative = false 的表。

<!-- ccb-lua-function:CcbCharactersApi.set_demographics -->
#### `ccb.services.characters.set_demographics(character, updates)` {#ccbcharactersapi-set_demographics}

更新角色的年龄、基础身高或性别标记中的一项或多项，并返回修改前后的人口学与体脂（BMI）状态快照。至少须提供其中一个更新字段。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `updates`（[<code>CcbCharacterDemographicsUpdate</code>](#ccbcharacterdemographicsupdate)）— 人口学更新表（CcbCharacterDemographicsUpdate），至少提供以下字段之一：age（目标有效年龄，整数，单位为岁，范围 0..10000）、height_cm（目标基础身高，整数，单位为厘米，范围 1..10000）、male（布尔值，true 表示男性，false 表示女性）。
- **返回值**
    - 返回 CcbResult；成功时 value 包含 before 与 after 两个人口学快照表（各含 age、base_age、height_cm、base_height_cm、male、bmi、fat_bmi、lean_bmi、bmi_permil、size_index）。

<!-- ccb-lua-function:CcbCharactersApi.set_faction_relationship -->
#### `ccb.services.characters.set_faction_relationship(source, target, relationship, enabled)` {#ccbcharactersapi-set_faction_relationship}

开启或关闭目标角色（target）所属阵营对来源角色（source）所属阵营的某项原生阵营关系规则标志。两个角色都必须拥有有效阵营，否则返回 unavailable 错误结果。

- **参数**
    - `source`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为关系指向对象的来源在场角色句柄（GameHandle）。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有该关系位表的目标在场角色句柄（GameHandle，即修改 target 阵营对待 source 阵营的规则）。
    - `relationship`（<code>string</code>）— 原生阵营关系规则名称，必须为以下 8 个合法字符串之一："kill on sight"、"watch your back"、"share my stuff"、"share public goods"、"guard your stuff"、"lets you in"、"defends your space" 或 "knows your voice"。
    - `enabled`（<code>boolean</code>）— 布尔值；true 表示启用该关系规则，false 表示停用。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 source_faction、target_faction、relationship、before（修改前布尔值）、after（修改后布尔值）与 changed（是否发生改变）的表。

<!-- ccb-lua-function:CcbCharactersApi.set_gender -->
#### `ccb.services.characters.set_gender(character, gender)` {#ccbcharactersapi-set_gender}

设置指定角色的生理性别，并仅在性别发生实际变更时通知同步观察者。若观察者回调在同步通知期间移除或销毁了该角色，则会安全返回句柄失效错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `gender`（<code>CcbCharacterGender</code>）— 目标性别字符串，仅接受 'male' 或 'female'。
- **返回值**
    - 返回 CcbCharacterSetGenderResult（CcbResult）；成功时 value 为包含 gender（观察者执行完毕后的性别字符串）与 changed（本次设置是否改变了原性别）的表。

<!-- ccb-lua-function:CcbCharactersApi.set_hp -->
#### `ccb.services.characters.set_hp(character, body_part, hp, native_fallback)` {#ccbcharactersapi-set_hp}

直接覆写角色指定身体部位的当前原始生命值（set_part_hp_cur），不走治疗流程、不清除伤病，也不会额外按最大生命值上限做钳制。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的身体部位 ID（GameId&lt;body_part&gt;）；当 native_fallback 为 false 或省略时，该部位必须实际存在于角色当前的解剖结构中。
    - `hp`（<code>integer</code>）— 要直接赋给该身体部位的原生有符号整数生命值。
    - `native_fallback`（<code>boolean</code>，可选）— 可选布尔值；设为 true 时允许在缺少精确部位的情况下使用引擎原生的最佳匹配解剖回退（含等效或次级部位），省略时默认为 false。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 body_part、before（修改前 HP）、after（修改后 HP）、maximum（该部位最大 HP）与 changed（数值是否改变）的表。

<!-- ccb-lua-function:CcbCharactersApi.set_hp_group -->
#### `ccb.services.characters.set_hp_group(character, group, hp)` {#ccbcharactersapi-set_hp_group}

将所选部位分组（全身、所有主要部位或所有次要部位）中每一个身体部位的当前原始生命值统一直接设为 hp（非叠加治疗增量，也不做最大生命值钳制）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `group`（<code>&#x27;ALL&#x27;|&#x27;ALL_MAJOR&#x27;|&#x27;ALL_MINOR&#x27;</code>）— 身体部位分组字符串，仅限 'ALL'（全身所有部位）、'ALL_MAJOR'（所有主要部位）或 'ALL_MINOR'（所有次要部位）。
    - `hp`（<code>integer</code>）— 统一赋给该分组内每个身体部位的原生有符号整数生命值。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 group、value_per_part（单部位设定值）、parts（受影响部位数）、before（修改前该组总 HP）与 after（修改后该组总 HP）的表。

<!-- ccb-lua-function:CcbCharactersApi.set_kill_xp -->
#### `ccb.services.characters.set_kill_xp(character, value)` {#ccbcharactersapi-set_kill_xp}

将角色当前的累积击杀经验值直接设为给定的整数值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `value`（<code>integer</code>）— 目标击杀经验值（32 位有符号整数范围内）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before（修改前经验）、requested（请求设定值）、after（修改后经验）与 relative = false 的表。

<!-- ccb-lua-function:CcbCharactersApi.set_movement_mode -->
#### `ccb.services.characters.set_movement_mode(character, mode)` {#ccbcharactersapi-set_movement_mode}

切换角色当前的移动模式（如步行、奔跑、蹲伏或匍匐）。若角色当前身体或骑乘状态不允许切换到目标模式（can_switch_to 为假），则返回 unavailable 错误结果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `mode`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标移动模式 ID（底层校验种类为 move_mode 的 GameId，如 walk、run、crouch）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before（切换前 GameId&lt;move_mode&gt;）、after（切换后 GameId&lt;move_mode&gt;）与 changed（是否发生改变）的表。

<!-- ccb-lua-function:CcbCharactersApi.snapshot -->
#### `ccb.services.characters.snapshot(character, body_part_limit)` {#ccbcharactersapi-snapshot}

读取角色的血量、部位与核心属性快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色 `GameHandle`。
    - `body_part_limit`（<code>integer</code>，可选）— 可选的身体部位返回数量上限。
- **返回值**
    - 返回 `CcbResult`，成功时 `value` 为角色快照表。
- **常见用法**（安全读取角色状态快照）

  ```lua
  local ccb = require("ccb")
  -- 先校验角色句柄有效，再读取快照并检查 snap.ok
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local snap = ccb.services.characters.snapshot(avatar)
  if snap.ok then
      ccb.services.message("角色：" .. tostring(snap.value.name))
  end
  ```

<!-- ccb-lua-function:CcbCharactersApi.training_offers -->
#### `ccb.services.characters.training_offers(trainer, student)` {#ccbcharactersapi-training_offers}

查询讲师角色 trainer 当前可向学员角色 student 传授的全部技能、专长、武术流派与法术清单。各类返回的 ID 数组最多截取前 256 项，但对应的 *_count 计数字段始终保留未截断的完整总数。

- **参数**
    - `trainer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为讲师的在场角色句柄（GameHandle）。
    - `student`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为学员的在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbCharacterTrainingOffersResult（CcbResult）；成功时 value 包含 skills、proficiencies、styles、spells 四个 GameId 数组（各最多 256 项），完整计数 skill_count、proficiency_count、style_count、spell_count 以及布尔值 truncated。

### `ccb.services.needs` {#ccbneedsapi}

<!-- ccb-lua-class:CcbNeedsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17034</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17034)

ccb.services.needs 生理需求与精神状态服务模块，用于读取和调整角色的饥饿、口渴、困倦、耐力、专注、氧气、辐射、储蓄热量、肠胃营养与维生素、士气、睡眠累计、健康度以及疼痛值。数值写入均遵循引擎原生的上下限钳制与每日代谢统计规则；其中底层基础疼痛接口（get_base_pain、set_base_pain、modify_base_pain）同时支持角色与怪物句柄，其余方法均作用于实时 Character 句柄，写操作仅限运行时写回调。

**函数与方法 (32):**

<!-- ccb-lua-function:CcbNeedsApi.add_morale -->
#### `ccb.services.needs.add_morale(character, type, bonus, options)` {#ccbneedsapi-add_morale}

为角色添加一条指定类型的士气加成或减值，并返回修改前后的士气快照。可通过 options 自定义叠加上限、总持续时间与开始衰减前的保持时长。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的士气类型 ID（GameId&lt;morale&gt;）。
    - `bonus`（<code>integer</code>）— 士气加值或减值整数（正数提升士气，负数降低士气，范围 -1000000..1000000）。
    - `options`（[<code>CcbNeedsMoraleOptions</code>](#ccbneedsmoraleoptions)，可选）— 可选的士气附加选项表（CcbNeedsMoraleOptions）：maximum_bonus（叠加封顶值，整数，范围 -1000000..1000000，默认 0 表示按原生规则处理）、duration（持续时长 TimeDuration，范围 0 回合..10000 天，默认 1 小时）、decay_start（开始衰减前的时长 TimeDuration，范围 0 回合..10000 天，默认 30 分钟）、capped（布尔值，叠加是否严格按上限封顶，默认 false）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 type、bonus、maximum_bonus、duration、decay_start、capped 以及 before / after 士气快照（各含 total、type 与 type_bonus）的表。

<!-- ccb-lua-function:CcbNeedsApi.clear_morale -->
#### `ccb.services.needs.clear_morale(character)` {#ccbneedsapi-clear_morale}

清除角色身上当前所有的临时士气条目，并返回清除前后的总士气快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before 与 after 两个总士气快照表（各含整数 total 字段）的表。

<!-- ccb-lua-function:CcbNeedsApi.daily_calories -->
#### `ccb.services.needs.daily_calories(character, day, kind)` {#ccbneedsapi-daily_calories}

读取玩家化身热量日记中指定回溯天数与统计分桶下的每日千卡数据。仅玩家化身拥有热量日记，对 NPC 角色使用会返回 wrong_subtype 错误结果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 拥有热量日记的玩家化身句柄（GameHandle）。
    - `day`（<code>integer</code>，可选）— 可选的回溯天数偏移整数（0 代表今天，1 代表昨天，范围 0..30）；省略时默认为 0。
    - `kind`（<code>string</code>，可选）— 可选的热量分桶名称字符串，支持 'spent'（消耗）、'gained'（获取）、'ingested'（摄入）或 'total'（净总计）；省略时默认为 'total'。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 day（查询的天数偏移）、type（生效的分桶名称）与 calories（对应千卡整数）的表。

<!-- ccb-lua-function:CcbNeedsApi.fall_asleep -->
#### `ccb.services.needs.fall_asleep(character, duration)` {#ccbneedsapi-fall_asleep}

触发原生 Character::fall_asleep 流程，令指定角色立即进入给定持续时长的睡眠状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 请求入睡的持续时间（TimeDuration）。
- **返回值**
    - 返回 CcbResult；成功使角色进入原生入睡流程时 value 为 true。

<!-- ccb-lua-function:CcbNeedsApi.fill_stomach -->
#### `ccb.services.needs.fill_stomach(character, capacity_fraction, calories_per_ml)` {#ccbneedsapi-fill_stomach}

按角色原生胃容量的目标比例补充胃内容积，并按实际新增毫升数乘以热量密度向胃中注入千卡。若角色胃内当前已有的容积已达到或超过目标比例，则不会增加任何容积或热量，并返回 0。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `capacity_fraction`（<code>number</code>）— 目标填充占原生胃容量的比例系数（非负浮点数，例如 1.0 表示填满整个胃容量）。
    - `calories_per_ml`（<code>number</code>）— 每实际补充 1 毫升胃内容物所增加的千卡数（非负浮点数）。
- **返回值**
    - 返回 CcbResult；成功时 value 为本次实际向胃内补充的毫升整数（若胃原本已够满则为 0）。

<!-- ccb-lua-function:CcbNeedsApi.get -->
#### `ccb.services.needs.get(character)` {#ccbneedsapi-get}

读取角色当前完整的生理需求、营养储蓄、氧气耐力、睡眠累计与健康度独立快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为生理需求快照表，包含 hunger、starvation、thirst、instant_thirst、sleepiness、sleep_deprivation、stamina、stamina_max、focus、effective_focus、radiation、painkiller、oxygen、oxygen_max、stimulant、stored_kcal、healthy_kcal、kcal_fraction、kcal_speed_penalty、daily_sleep、continuous_sleep、lifestyle、daily_health 与 health_tally。

<!-- ccb-lua-function:CcbNeedsApi.get_base_pain -->
#### `ccb.services.needs.get_base_pain(creature)` {#ccbneedsapi-get_base_pain}

读取生物的原生底层基础疼痛值（Creature::get_pain()），不包含各身体部位创伤附加的创伤疼痛。同时支持角色句柄与怪物句柄。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场生物句柄（GameHandle，可为角色或怪物）。
- **返回值**
    - 返回 CcbResult；成功时 value 为非负整数，表示该生物当前的底层基础疼痛值。

<!-- ccb-lua-function:CcbNeedsApi.get_gut_calories -->
#### `ccb.services.needs.get_gut_calories(character)` {#ccbneedsapi-get_gut_calories}

读取角色肠道（metabolism().guts，即已排空出胃、等待身体吸收阶段）中当前暂存的热量千卡数。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功时 value 为当前肠道内待吸收的整数千卡数。

<!-- ccb-lua-function:CcbNeedsApi.get_gut_vitamin -->
#### `ccb.services.needs.get_gut_vitamin(character, id)` {#ccbneedsapi-get_gut_vitamin}

读取角色肠道（metabolism().guts）中当前暂存待吸收的指定维生素含量快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 待查询的已注册维生素 ID（GameId&lt;vitamin&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 id（GameId&lt;vitamin&gt;）和 amount（肠道内该维生素整数含量）的表。

<!-- ccb-lua-function:CcbNeedsApi.get_vitamin -->
#### `ccb.services.needs.get_vitamin(character, id)` {#ccbneedsapi-get_vitamin}

读取角色体内当前已吸收生效的指定维生素水平数值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 待查询的已注册维生素 ID（GameId&lt;vitamin&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为该维生素在角色体内的当前整数水平。

<!-- ccb-lua-function:CcbNeedsApi.modify -->
#### `ccb.services.needs.modify(character, deltas)` {#ccbneedsapi-modify}

对角色的一项或多项核心生理需求应用有符号整数增量，并按原生上下限钳制（例如氧气会被钳制在 0 到当前最大氧气量之间）。至少须在增量表中提供一项字段。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `deltas`（[<code>CcbNeedsSetOptions</code>](#ccbneedssetoptions)）— 生理需求增量表（CcbNeedsSetOptions），至少包含 hunger、thirst、sleepiness、sleep_deprivation、stamina、focus、radiation、painkiller、oxygen、stimulant 中的一项整数增量（每项允许范围均为 -1000000..1000000）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before 与 after 两个完整生理需求快照表的表。

<!-- ccb-lua-function:CcbNeedsApi.modify_base_pain -->
#### `ccb.services.needs.modify_base_pain(creature, delta)` {#ccbneedsapi-modify_base_pain}

直接按有符号整数增减生物的底层基础疼痛值（Creature::get_pain()），不经过角色疼痛抗性折算，结果最低钳制为 0。同时支持角色句柄与怪物句柄。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场生物句柄（GameHandle，可为角色或怪物）。
    - `delta`（<code>integer</code>）— 要增减的底层基础疼痛有符号整数。
- **返回值**
    - 返回 CcbResult；成功时 value 为调整并钳制后的底层基础疼痛整数值。

<!-- ccb-lua-function:CcbNeedsApi.modify_calories -->
#### `ccb.services.needs.modify_calories(character, delta, ignore_weariness)` {#ccbneedsapi-modify_calories}

通过原生热量核算逻辑增减角色的体内储蓄热量（stored_kcal），默认会同步触发热量消耗关联的疲倦度（weariness）计算。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `delta`（<code>integer</code>）— 要增减的千卡有符号整数（乘以 1000 换算为卡路里后须在 32 位有符号整数范围内）。
    - `ignore_weariness`（<code>boolean</code>，可选）— 可选布尔值；设为 true 时跳过伴随热量变化的疲倦度调整，省略时默认为 false。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 requested_delta、applied_delta（实际生效的储蓄千卡差值）以及 before / after 生理需求快照的表。

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_calories -->
#### `ccb.services.needs.modify_gut_calories(character, delta)` {#ccbneedsapi-modify_gut_calories}

按有符号整数增量调整角色肠道（guts）中待吸收的暂存千卡数。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `delta`（<code>integer</code>）— 肠道暂存热量的有符号整数千卡变化量。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 requested_delta、applied_delta（实际变化千卡）、before（修改前肠道千卡）与 after（修改后肠道千卡）的表。

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_vitamin -->
#### `ccb.services.needs.modify_gut_vitamin(character, id, delta)` {#ccbneedsapi-modify_gut_vitamin}

按有符号整数增量调整角色肠道（guts）中待吸收的指定维生素含量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的维生素 ID（GameId&lt;vitamin&gt;）。
    - `delta`（<code>integer</code>）— 肠道内该维生素的有符号整数变化量。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 requested_delta、applied_delta 以及 before / after（各为含 id 与 amount 的肠道维生素快照表）的表。

<!-- ccb-lua-function:CcbNeedsApi.modify_health -->
#### `ccb.services.needs.modify_health(character, deltas)` {#ccbneedsapi-modify_health}

按相对增量修改角色的生活方式健康值（lifestyle）、每日健康度（daily_health）或健康累计分（health_tally）。至少须提供一项调整；其中 daily_health 与 daily_health_cap 必须成对同时提供，只传其中一个会抛出参数异常。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `deltas`（[<code>CcbHealthDeltas</code>](#ccbhealthdeltas)）— 健康增量配置表（CcbHealthDeltas）：可选 lifestyle（整数增量，范围 -200..200）、必须同时提供的 daily_health 与 daily_health_cap（每日健康增量与上限幅度，整数，范围均为 -200..200）、以及 health_tally（健康累计分增量，整数，范围 -1000000..1000000）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before 与 after 两个完整生理需求快照（内含 lifestyle、daily_health、health_tally 等字段）的表。

<!-- ccb-lua-function:CcbNeedsApi.modify_pain -->
#### `ccb.services.needs.modify_pain(character, delta)` {#ccbneedsapi-modify_pain}

通过原生 Character::mod_pain 对角色施加有符号疼痛变化，会正常计算角色的疼痛抗性、特性减免并触发疼痛反馈钩子。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `delta`（<code>integer</code>）— 原生有符号整数疼痛变化量（正数增加疼痛，负数减轻疼痛）。
- **返回值**
    - 返回 CcbResult；成功结算原生疼痛变化时 value 为 true。

<!-- ccb-lua-function:CcbNeedsApi.modify_raw_pain -->
#### `ccb.services.needs.modify_raw_pain(character, delta)` {#ccbneedsapi-modify_raw_pain}

忽略角色的疼痛抗性与减免规则，直接在当前疼痛值上加上 delta 并通过原生 set_pain 写入（最低钳制为 0）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `delta`（<code>integer</code>）— 直接增减的原始疼痛有符号整数。
- **返回值**
    - 返回 CcbResult；成功时 value 为写入后角色当前的整数疼痛值。

<!-- ccb-lua-function:CcbNeedsApi.modify_sleep -->
#### `ccb.services.needs.modify_sleep(character, adjustments)` {#ccbneedsapi-modify_sleep}

按时间增量调整角色的每日累计睡眠时长（daily）或当前连续睡眠时长（continuous），至少须提供其中一项。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `adjustments`（[<code>CcbNeedsSleepAdjustments</code>](#ccbneedssleepadjustments)）— 睡眠时长增量表（CcbNeedsSleepAdjustments），至少提供 daily（每日睡眠增量 TimeDuration）或 continuous（连续睡眠增量 TimeDuration）中的一项，单次调整幅度不得超过 366 天。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before 与 after 两个完整生理需求快照表（内含 daily_sleep 与 continuous_sleep）的表。

<!-- ccb-lua-function:CcbNeedsApi.modify_vitamin -->
#### `ccb.services.needs.modify_vitamin(character, id, delta)` {#ccbneedsapi-modify_vitamin}

按有符号整数增量调整角色体内已吸收的指定维生素水平，自动遵循该维生素定义的原生上下限钳制并更新每日统计。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的维生素 ID（GameId&lt;vitamin&gt;）。
    - `delta`（<code>integer</code>）— 要增减的维生素整数变化量，允许范围为 -1000000 到 1000000。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 id（GameId&lt;vitamin&gt;）、before（修改前水平）、after（修改后水平）和 requested_delta 的表。

<!-- ccb-lua-function:CcbNeedsApi.morale -->
#### `ccb.services.needs.morale(character, type)` {#ccbneedsapi-morale}

读取角色当前的总体士气水平；若传入了具体的士气类型 ID，还会一并返回该特定类型当前贡献的士气加值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的士气类型 ID（GameId&lt;morale&gt;）；省略时仅返回聚合后的总士气水平。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含整数 total（当前总士气值）的表，若指定了 type 则额外包含 type 与整数 type_bonus（该类型当前生效的加值）。

<!-- ccb-lua-function:CcbNeedsApi.relieve_pain -->
#### `ccb.services.needs.relieve_pain(character, amount, thermal_relief, duration)` {#ccbneedsapi-relieve_pain}

按给定止痛预算缓解角色疼痛：优先扣减底层基础疼痛（base_pain），若有剩余额度且所给效果具备热止痛标志（THERMAL_PAIN_RELIEF，或角色装有对应仿生插件时的 POWERED_THERMAL_PAIN_RELIEF），则将剩余预算叠加为该热止痛状态效果的强度。当 amount < 1 或 duration <= 0 时不产生实际状态改动，但仍正常返回成功。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `amount`（<code>integer</code>）— 非负止痛预算整数（至少为 1 时才会实际执行疼痛扣减）。
    - `thermal_relief`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 用于承接溢出止痛额度的热损伤止痛效果 ID（GameId&lt;effect&gt;）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 赋予或刷新热止痛状态效果时采用的持续时长（TimeDuration）。
- **返回值**
    - 返回 CcbResult；成功完成止痛结算时 value 为 true。

<!-- ccb-lua-function:CcbNeedsApi.remove_morale -->
#### `ccb.services.needs.remove_morale(character, type)` {#ccbneedsapi-remove_morale}

移除角色身上指定类型的全部士气加成或减值条目，并返回移除前后的士气快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移除的已注册士气类型 ID（GameId&lt;morale&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 type、before（移除前士气快照）与 after（移除后士气快照）的表。

<!-- ccb-lua-function:CcbNeedsApi.reset_sleep -->
#### `ccb.services.needs.reset_sleep(character, scope)` {#ccbneedsapi-reset_sleep}

将角色的每日累计睡眠计时器、连续睡眠计时器或两者一并清零重置。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `scope`（<code>string</code>）— 要重置的睡眠计时器范围字符串，仅支持 'daily'（每日睡眠）、'continuous'（连续睡眠）或 'all'（全部重置）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 scope、before（重置前生理需求快照）与 after（重置后生理需求快照）的表。

<!-- ccb-lua-function:CcbNeedsApi.set -->
#### `ccb.services.needs.set(character, values)` {#ccbneedsapi-set}

通过各生理指标的原生设置器直接设定一项或多项生理需求目标值（至少须提供一项，且受各属性原生上下限钳制：例如 focus 会保留角色当前的小数专注池，oxygen 会被钳制在 0 到最大氧气量之间）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `values`（[<code>CcbNeedsSetOptions</code>](#ccbneedssetoptions)）— 目标生理需求表（CcbNeedsSetOptions），至少包含 hunger、thirst、sleepiness、sleep_deprivation、stamina、focus（范围 -1000000..1000000）、radiation、painkiller、oxygen、stimulant 中的一项整数设定值。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before 与 after 两个完整生理需求快照表的表。

<!-- ccb-lua-function:CcbNeedsApi.set_base_pain -->
#### `ccb.services.needs.set_base_pain(creature, amount)` {#ccbneedsapi-set_base_pain}

通过原生 Creature::set_pain() 直接覆写生物的底层基础疼痛值（小于 0 的值会被自动钳制为 0），不改动各部位创伤疼痛。同时支持角色句柄与怪物句柄。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场生物句柄（GameHandle，可为角色或怪物）。
    - `amount`（<code>integer</code>）— 目标底层基础疼痛整数值（负数按 0 处理）。
- **返回值**
    - 返回 CcbResult；成功时 value 为设定后的底层基础疼痛整数值。

<!-- ccb-lua-function:CcbNeedsApi.set_calories -->
#### `ccb.services.needs.set_calories(character, kcal)` {#ccbneedsapi-set_calories}

直接设定角色体内储存的热量千卡数（stored_kcal）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `kcal`（<code>integer</code>）— 目标体内储蓄热量整数，单位为千卡（kcal），允许范围为 0 到 2000000。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 requested（请求千卡数）、before（修改前生理需求快照）与 after（修改后生理需求快照）的表。

<!-- ccb-lua-function:CcbNeedsApi.set_gut_calories -->
#### `ccb.services.needs.set_gut_calories(character, kcal)` {#ccbneedsapi-set_gut_calories}

直接将角色肠道（guts）中待吸收的暂存热量设定为给定的非负千卡数。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `kcal`（<code>integer</code>）— 目标肠道暂存热量非负整数（单位：千卡；传负数会抛出参数异常）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 requested、before（修改前肠道千卡）与 after（修改后肠道千卡）的表。

<!-- ccb-lua-function:CcbNeedsApi.set_gut_vitamin -->
#### `ccb.services.needs.set_gut_vitamin(character, id, amount)` {#ccbneedsapi-set_gut_vitamin}

直接将角色肠道（guts）中待吸收的指定维生素含量设定为给定的非负整数。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的维生素 ID（GameId&lt;vitamin&gt;）。
    - `amount`（<code>integer</code>）— 目标肠道维生素含量非负整数（传负数会抛出参数异常）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 requested 以及 before / after（各为含 id 与 amount 的肠道维生素快照表）的表。

<!-- ccb-lua-function:CcbNeedsApi.set_health -->
#### `ccb.services.needs.set_health(character, adjustments)` {#ccbneedsapi-set_health}

直接设定角色的生活方式健康值（lifestyle）与/或每日健康度（daily_health），至少须提供其中一个字段。若需按相对增量调整健康度或修改 health_tally，请改用 modify_health。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `adjustments`（[<code>CcbNeedsHealthAdjustments</code>](#ccbneedshealthadjustments)）— 健康度直接设定表，底层仅接受 lifestyle（目标生活方式健康整数，范围 -200..200）和 daily_health（目标每日健康度整数，范围 -200..200），且至少须提供其中一项。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 before 与 after 两个完整生理需求快照表的表。

<!-- ccb-lua-function:CcbNeedsApi.set_vitamin -->
#### `ccb.services.needs.set_vitamin(character, id, amount)` {#ccbneedsapi-set_vitamin}

直接设定角色体内已吸收生效的指定维生素水平，底层仍会按该维生素定义的原生上下限进行钳制。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的维生素 ID（GameId&lt;vitamin&gt;）。
    - `amount`（<code>integer</code>）— 请求设定的维生素水平整数，允许传入范围为 -1000000 到 1000000。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 id（GameId&lt;vitamin&gt;）、before（修改前水平）和 after（原生钳制后的新水平）的表。

<!-- ccb-lua-function:CcbNeedsApi.vomit -->
#### `ccb.services.needs.vomit(character)` {#ccbneedsapi-vomit}

触发原生 Character::vomit() 令指定角色立即呕吐，按引擎规则排空胃部内容物并产生相应的生理变化与呕吐物场地效果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
- **返回值**
    - 返回 CcbResult；成功执行原生呕吐流程时 value 为 true。

### `ccb.services.wounds` {#ccbplatformwoundsapi}

<!-- ccb-lua-class:CcbPlatformWoundsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18817</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18817)

ccb.services.wounds 创伤与热损伤快照服务模块，用于按身体部位查询、施加、加重或移除具名创伤（GameId&lt;wound&gt;），并提供热损伤状态的命名槽位回滚与最近一次受击记录的撤销能力。模块区分严格解剖部位操作（如 snapshot、add、remove，不做部位回退且自动同步感知疼痛）与底层直写操作（如 add_unbounded、remove_all_direct，支持次优部位回退并跳过常规上限或疼痛重算），所有写方法仅可在运行时写回调中执行。

**函数与方法 (11):**

<!-- ccb-lua-function:CcbPlatformWoundsApi.add -->
#### `ccb.services.wounds.add(character, body_part, wound)` {#ccbplatformwoundsapi-add}

在角色当前解剖结构中精确匹配的身体部位上新增或加重一处指定类型的创伤（仅限运行时写回调）。严格遵守该创伤定义的单部位数量上限（已达上限时不产生变化且 changed = false），同时绕过自然受击时的部位资格筛选；只要创伤列表发生变化，便会立即重算并同步角色的感知疼痛（perceived_pain）。角色缺少该精确部位时返回 missing_part 错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色当前精确拥有的身体部位 ID（GameId&lt;body_part&gt;），不执行近似部位回退。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要施加或加重的已注册创伤类型 ID（GameId&lt;wound&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为 CcbPlatformWoundMutation 表，包含布尔值 changed 以及按原生顺序排列的 before 与 after 创伤快照数组（CcbPlatformWoundSnapshot[]）。

<!-- ccb-lua-function:CcbPlatformWoundsApi.add_unbounded -->
#### `ccb.services.wounds.add_unbounded(character, body_part, wound)` {#ccbplatformwoundsapi-add_unbounded}

按原生次优身体部位回退规则定位部位，并直接执行底层创伤添加或恶化操作（仅限运行时写回调）。对于常规非热损伤创伤，此方法刻意绕过单部位创伤数量上限，且不经过 Character::apply_wound，因此不会触发感知疼痛重算（热损伤类型仍按热损伤归并逻辑处理）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的身体部位 ID（GameId&lt;body_part&gt;）；若角色无此精确部位，会自动使用原生次优部位回退。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要直接施加的已注册创伤类型 ID（GameId&lt;wound&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为 CcbPlatformWoundMutation 表，包含布尔值 changed 以及修改前后的 before 与 after 创伤快照数组。

<!-- ccb-lua-function:CcbPlatformWoundsApi.count -->
#### `ccb.services.wounds.count(character, wound, body_part)` {#ccbplatformwoundsapi-count}

统计角色全身或单个精确身体部位上某种特定创伤类型的实例总数。若指定了角色当前解剖结构中不存在的身体部位，会安全返回 0 而不会报错。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 待统计的已注册创伤类型 ID（GameId&lt;wound&gt;）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的精确身体部位 ID（GameId&lt;body_part&gt;），传入时仅统计该部位上的匹配创伤；省略时汇总角色全身所有部位的匹配数量。
- **返回值**
    - 返回 CcbResult；成功时 value 为匹配的创伤实例整数总数。

<!-- ccb-lua-function:CcbPlatformWoundsApi.record_last_damage -->
#### `ccb.services.wounds.record_last_damage(character, body_part, amount, pain)` {#ccbplatformwoundsapi-record_last_damage}

为角色手动登记一条脚本触发的最近受击记录（含按次优回退解析的实际承受部位、肢体代数标识、非负伤害量与疼痛增量），供后续 revert_last_damage 消费和撤销参考。写入新记录前会自动清除此前尚未消费的旧受击记录。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 受击的身体部位 ID（GameId&lt;body_part&gt;，内部会按次优部位回退解析实际承受伤害的部位）。
    - `amount`（<code>integer</code>）— 记录的受击伤害整数值（小于 0 时按 0 记录）。
    - `pain`（<code>integer</code>，可选）— 可选的本次受击附加疼痛整数值（小于 0 时按 0 记录）；省略时默认为 0。
- **返回值**
    - 返回 CcbResult；成功时 value 为实际解析出的承受身体部位字符串 ID（若部位无效则为空部位 ID 字符串）。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove -->
#### `ccb.services.wounds.remove(character, body_part, wound)` {#ccbplatformwoundsapi-remove}

从角色当前解剖结构中精确匹配的身体部位上移除指定类型的全部创伤实例（仅限运行时写回调）。若确实移除了至少一处创伤，会立即同步更新角色的感知疼痛（perceived_pain）；若原本不存在该创伤，则返回 changed = false。当角色缺少该精确部位时返回 missing_part 错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色当前精确拥有的身体部位 ID（GameId&lt;body_part&gt;），不执行近似部位回退。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移除的已注册创伤类型 ID（GameId&lt;wound&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为 CcbPlatformWoundMutation 表，包含布尔值 changed 以及移除前后的 before 与 after 创伤快照数组。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_direct -->
#### `ccb.services.wounds.remove_all_direct(character, body_part, wound)` {#ccbplatformwoundsapi-remove_all_direct}

按原生次优身体部位回退规则定位部位，并直接从底层移除该部位上所有匹配的创伤实例（仅限运行时写回调）。对于常规非热损伤创伤，此方法刻意跳过 Character::on_stat_change 与感知疼痛重算（仅热损伤在发生移除时仍会通知感知疼痛更新）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的身体部位 ID（GameId&lt;body_part&gt;）；若角色无此精确部位，会自动使用原生次优部位回退。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要直接移除的已注册创伤类型 ID（GameId&lt;wound&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为 CcbPlatformWoundMutation 表，包含布尔值 changed 以及移除前后的 before 与 after 创伤快照数组。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_parts -->
#### `ccb.services.wounds.remove_all_parts(character, wound, body_part)` {#ccbplatformwoundsapi-remove_all_parts}

从角色全身所有身体部位（或指定的单个身体部位）批量移除某种创伤类型的全部实例。若实际移除了热损伤（thermal wound），会自动同步刷新角色的感知疼痛状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要清除的已注册创伤类型 ID（GameId&lt;wound&gt;）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的身体部位 ID（GameId&lt;body_part&gt;）；省略时遍历并清除角色全身所有部位上的该类创伤。
- **返回值**
    - 返回 CcbResult；成功时 value 为布尔值：至少移除了一处创伤时为 true，未发现匹配创伤时为 false。

<!-- ccb-lua-function:CcbPlatformWoundsApi.restore_thermal_snapshot -->
#### `ccb.services.wounds.restore_thermal_snapshot(character, slot, options)` {#ccbplatformwoundsapi-restore_thermal_snapshot}

从命名回滚槽位恢复角色此前保存的各部位热损伤状态、最近受击记录以及（若保存时已采集）各部位生命值基线，并同步感知疼痛。默认在成功恢复后立即消费并删除该快照槽位。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `slot`（<code>string</code>）— 保存热损伤快照时使用的命名槽位字符串标识符。
    - `options`（[<code>CcbThermalSnapshotRestoreOptions</code>](#ccbthermalsnapshotrestoreoptions)，可选）— 可选的快照恢复配置表（CcbThermalSnapshotRestoreOptions）：keep_snapshot（布尔值，恢复后是否保留该快照槽位而不删除，默认 false）、discard_last_damage_if_missing（布尔值，当槽位缺失或快照无效导致未恢复时是否顺带清除最近受击记录，默认 false）、fallback_hit（当快照内不含最近受击记录时注入的兜底受击表 { part: string, amount: integer, pain?: integer }）。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含两个布尔字段的表：restored（快照是否存在且成功恢复）和 has_hp_baseline（本次恢复是否包含并还原了各部位 HP 基线）。

<!-- ccb-lua-function:CcbPlatformWoundsApi.revert_last_damage -->
#### `ccb.services.wounds.revert_last_damage(character, revert)` {#ccbplatformwoundsapi-revert_last_damage}

消费并处理角色身上记录的最近一次受击信息。当 revert 为 true 时，会取出并清空该记录，自动撤销其中带可逆接触标记的灼伤创伤（如有则还原先前的水疱愈合进度并更新感知疼痛），同时返回记录的受击部位、伤害值与疼痛值供脚本补偿；当 revert 为 false 时，仅遗忘并清空该记录，同时取消对应接触灼伤的可逆标记。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `revert`（<code>boolean</code>）— 布尔值；true 表示消费记录、撤销可逆接触灼伤并返回受击数值详情，false 表示仅丢弃并遗忘该条记录。
- **返回值**
    - 返回 CcbResult；成功时 value 为包含 recorded（是否存在有效受击记录；revert 为 false 时恒为 false）、amount（记录的整数伤害量）、pain（记录的整数疼痛量）、body_part（受击部位字符串 ID，无记录或肢体已更替时为空部位 ID）与 burn_reverted（布尔值，是否实际撤销了可逆接触灼伤）的表。

<!-- ccb-lua-function:CcbPlatformWoundsApi.save_thermal_snapshot -->
#### `ccb.services.wounds.save_thermal_snapshot(character, slot, include_hp)` {#ccbplatformwoundsapi-save_thermal_snapshot}

将角色当前全身各部位的回滚代数标识、热损伤状态与最近受击记录序列化存入指定的命名回滚槽位，可选同时记录各部位当前的生命值基线。写入同名槽位会覆盖旧快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `slot`（<code>string</code>）— 命名快照槽位字符串标识符，供后续 restore_thermal_snapshot 按同名槽位读取恢复。
    - `include_hp`（<code>boolean</code>，可选）— 可选布尔值；设为 true 时会一并保存全身各部位当前的生命值以便回滚时恢复 HP 基线，省略时默认为 false。
- **返回值**
    - 返回 CcbResult；快照成功保存至角色命名槽位时 value 为 true。

<!-- ccb-lua-function:CcbPlatformWoundsApi.snapshot -->
#### `ccb.services.wounds.snapshot(character, body_part)` {#ccbplatformwoundsapi-snapshot}

读取角色当前解剖结构中精确匹配的单个身体部位上的全部创伤独立快照数组。不做近似或次优部位回退；传入错误种类的 GameId 或未知 ID 会抛出参数异常，句柄失效或角色缺少该精确部位则通过返回的 CcbResult 报告错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标在场角色句柄（GameHandle）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色当前精确拥有的身体部位 ID（GameId&lt;body_part&gt;）。
- **返回值**
    - 返回 CcbResult；成功时 value 为按原生顺序排列的稠密创伤快照数组（CcbPlatformWoundSnapshot[]，每项包含 id、base_pain、current_pain、healing_time、healing_progress 与 0..1 范围的 healing_fraction）。

### `ccb.services.vitamins` {#ccbvitaminsapi}

<!-- ccb-lua-class:CcbVitaminsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20777</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20777)

角色维生素与微量营养素服务模块（通过 `services.vitamins` 访问），用于查询已注册的维生素静态定义，以及读取或调整指定角色体内的维生素储量与每日摄入统计。所有针对角色的读写接口都必须传入明确存活的 `Character` 句柄（不会隐式回退到当前玩家），且修改储量或重置每日统计仅限在允许写入的运行时回调阶段执行。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbVitaminsApi.definition -->
#### `ccb.services.vitamins.definition(id)` {#ccbvitaminsapi-definition}

读取指定维生素的独立静态定义快照，包含本地化名称、维生素类别（`type`）、储量上下限（`minimum` / `maximum`）、自然代谢间隔（`rate`）、每日吸收单位数（`absorption_per_day`）、缺乏与过量关联的状态效果以及衰减转化列表（`decays_into`）。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册维生素 ID（`GameId<vitamin>`）；传入非 `vitamin` 类别或未注册 ID 会抛出参数错误。
- **返回值**
    - 返回独立的维生素定义快照表，包含 `id`、`name`、`type`、`minimum`、`maximum`、`rate`（`TimeDuration`）、`absorption_per_day`（当 `rate <= 0` 时为 `nil`）、`deficiency_effect`、`excess_effect` 与 `decays_into`。

<!-- ccb-lua-function:CcbVitaminsApi.definitions -->
#### `ccb.services.vitamins.definitions(options)` {#ccbvitaminsapi-definitions}

分页查询已注册的维生素静态定义列表，支持按维生素 ID 或本地化名称进行不区分大小写的子串过滤，并可选择按 ID 升序或注册表原始加载顺序排列。

- **参数**
    - `options`（[<code>CcbVitaminDefinitionQuery</code>](#ccbvitamindefinitionquery)，可选）— 可选的分页与过滤表（`CcbVitaminDefinitionQuery`）：`offset` 为起始偏移量（`0..1000000`，默认 `0`）；`limit` 为单页最大条数（默认 `64`，上限 `256`）；`query` 为不超过 128 字节的子串过滤词；`order` 为排序方式，可选 `"id"`（默认，按 ID 字典序）或 `"native"`（保留注册表加载顺序）。省略时按默认分页返回前 64 条。
- **返回值**
    - 返回分页结果表，包含 `items`（维生素定义快照数组，每项的 `id` 为 `GameId<vitamin>`）、`offset`、`limit`、`total`、`returned` 与布尔值 `has_more`。

<!-- ccb-lua-function:CcbVitaminsApi.get -->
#### `ccb.services.vitamins.get(character, id)` {#ccbvitaminsapi-get}

读取指定存活角色体内某一种维生素的当前状态快照，包括当前储量、上下限、缺乏/过量严重度（`severity`）、当日实际与预估摄入量（`daily_actual` / `daily_estimated`）以及该角色当前的实际代谢速率。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`（玩家或 NPC）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册维生素 ID（`GameId<vitamin>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为独立的维生素状态快照表（包含 `id`、`name`、`amount`、`minimum`、`maximum`、`severity`、`daily_actual`、`daily_estimated` 以及 `TimeDuration` 类型的 `rate`）。

<!-- ccb-lua-function:CcbVitaminsApi.list -->
#### `ccb.services.vitamins.list(character, options)` {#ccbvitaminsapi-list}

按维生素 ID 字典序分页读取指定存活角色体内所有已注册维生素的当前状态快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`（玩家或 NPC）。
    - `options`（[<code>CcbVitaminStateQueryOptions</code>](#ccbvitaminstatequeryoptions)，可选）— 可选的分页配置表（`CcbVitaminStateQueryOptions`）：支持 `offset`（`0..1000000`，默认 `0`）和 `limit`（默认 `128`，上限 `256`）。省略时从头返回最多 128 条维生素状态快照。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为分页表，包含 `items`（维生素状态快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbVitaminsApi.modify -->
#### `ccb.services.vitamins.modify(character, id, delta)` {#ccbvitaminsapi-modify}

在指定角色当前维生素储量基础上按有符号增量 `delta` 进行增减，并自动遵循该维生素定义的上下限截断与原生生理效果更新。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`（玩家或 NPC）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要调整的已注册维生素 ID（`GameId<vitamin>`）。
    - `delta`（<code>integer</code>）— 有符号储量变化值（整数，允许范围 `-1000000000..1000000000`，正数为补充、负数为消耗）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含 `requested_delta`（请求增量）、`applied_delta`（实际生效增量）、`clamped`（是否因触及上下限被截断）以及修改前后的状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbVitaminsApi.reset_daily -->
#### `ccb.services.vitamins.reset_daily(character, id)` {#ccbvitaminsapi-reset_daily}

清零并重置指定角色某一种维生素的当日摄入统计计数（不影响角色体内当前已有的维生素储量 `amount`）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`（玩家或 NPC）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要重置每日摄入统计的已注册维生素 ID（`GameId<vitamin>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含重置前后的维生素状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbVitaminsApi.set -->
#### `ccb.services.vitamins.set(character, id, amount)` {#ccbvitaminsapi-set}

将指定角色体内某一种维生素的储量直接设为目标值 `amount`（若超出该维生素定义的 `minimum..maximum` 区间则由底层自动截断）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`（玩家或 NPC）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要设置的已注册维生素 ID（`GameId<vitamin>`）。
    - `amount`（<code>integer</code>）— 目标维生素储量整数（允许传入范围 `-1000000000..1000000000`，最终写入值受维生素定义上下限约束）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含 `requested`（请求值）、`clamped`（实际写入值是否被上下限截断）以及修改前后的状态快照 `before` 与 `after`。

### `ccb.services.addictions` {#ccbaddictionsapi}

<!-- ccb-lua-class:CcbAddictionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16229)

角色成瘾与戒断状态服务模块（通过 `services.addictions` 访问），用于检索成瘾类型静态定义，以及检查、接触累积、精确设定、清除或立即结算指定角色身上的成瘾与戒断效果。所有针对角色的操作均须传入明确存活的 `Character` 句柄，且状态变更接口只能在可写运行时回调中使用。

**函数与方法 (8):**

<!-- ccb-lua-function:CcbAddictionsApi.definition -->
#### `ccb.services.addictions.definition(id)` {#ccbaddictionsapi-definition}

读取指定成瘾类型的独立静态定义快照，包含本地化名称（`name`）、物质类别名称（`type_name`）、描述（`description`）、犯瘾关联士气类型（`craving_morale`）以及内置效果标识（`builtin`）。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册成瘾类型 ID（`GameId<addiction>`）。
- **返回值**
    - 返回独立的成瘾定义快照表，包含 `id`、`name`、`type_name`、`description`、`craving_morale`（无关联士气时为 `nil`）、`effect` 与 `builtin`。

<!-- ccb-lua-function:CcbAddictionsApi.definitions -->
#### `ccb.services.addictions.definitions(options)` {#ccbaddictionsapi-definitions}

按 ID 字典序分页查询所有已注册的成瘾定义，支持对 ID、成瘾名称或物质类别名进行不区分大小写的子串检索。

- **参数**
    - `options`（[<code>CcbAddictionQueryOptions</code>](#ccbaddictionqueryoptions)，可选）— 可选的分页与检索表（`CcbAddictionQueryOptions`）：`offset` 为起始偏移量（`0..1000000`，默认 `0`）；`limit` 为单页最大条数（默认 `64`，上限 `256`）；`query` 为不超过 128 字节的子串过滤词。省略时返回前 64 条定义。
- **返回值**
    - 返回分页结果表，包含 `items`（成瘾定义快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbAddictionsApi.expose -->
#### `ccb.services.addictions.expose(character, id, strength)` {#ccbaddictionsapi-expose}

按原生成瘾概率与叠加规则让指定角色接触一次成瘾源（对应底层 `add_addiction`），可能诱发新成瘾、提升成瘾强度或刷新满足时长（`sated`）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 接触的已注册成瘾类型 ID（`GameId<addiction>`）。
    - `strength`（<code>integer</code>）— 接触强度整数（取值范围 `0..100000`），数值越高越容易形成或加深成瘾。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed`（成瘾强度或满足时长是否改变）以及接触前后的成瘾状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbAddictionsApi.get -->
#### `ccb.services.addictions.get(character, id)` {#ccbaddictionsapi-get}

查询指定角色在某一种成瘾类型上的当前状态快照；即使角色当前未患该成瘾也会正常返回成功结果（此时 `present = false`、`intensity = 0`、`sated = nil`）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册成瘾类型 ID（`GameId<addiction>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为成瘾状态快照表（包含 `id`、`name`、`present`、`intensity`、`active`、`minimum_active_intensity`、`maximum_intensity`、`sated` 与 `withdrawing`；患病时 `sated` 为 `TimeDuration`，负时长表示处于戒断期 `withdrawing = true`）。

<!-- ccb-lua-function:CcbAddictionsApi.list -->
#### `ccb.services.addictions.list(character, options)` {#ccbaddictionsapi-list}

按成瘾 ID 字典序分页列出指定角色当前身上已存在的所有成瘾条目快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `options`（[<code>CcbAddictionQueryOptions</code>](#ccbaddictionqueryoptions)，可选）— 可选的分页配置表（`CcbAddictionQueryOptions`）：支持 `offset`（`0..1000000`，默认 `0`）和 `limit`（默认 `64`，上限 `256`）。省略时返回前 64 条现有成瘾快照。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为分页表，包含 `items`（现有成瘾状态快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbAddictionsApi.remove -->
#### `ccb.services.addictions.remove(character, id)` {#ccbaddictionsapi-remove}

直接清除指定角色身上的某一种成瘾状态；若角色原本未患该成瘾则无副作用且 `changed` 为 `false`。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要清除的已注册成瘾类型 ID（`GameId<addiction>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed`（是否实际移除了该成瘾）以及移除前后的状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbAddictionsApi.run_effect -->
#### `ccb.services.addictions.run_effect(character, id)` {#ccbaddictionsapi-run_effect}

立即在指定角色身上结算一次某项现有成瘾的原生发作或戒断效果（`addiction::run_effect`）。角色当前必须已持有该成瘾条目，否则会直接抛出参数错误。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要结算发作效果的已注册成瘾类型 ID（`GameId<addiction>`，角色当前必须存在该成瘾）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `applied`（底层发作效果返回值）以及结算前后的成瘾状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbAddictionsApi.set -->
#### `ccb.services.addictions.set(character, id, adjustments)` {#ccbaddictionsapi-set}

精确设定角色某项成瘾的强度（`intensity`）与/或满足时长（`sated`）：将 `intensity` 设为 `0` 会直接移除成瘾；若角色尚未患该成瘾，则必须提供正数 `intensity` 以创建条目（不能单独为不存在的成瘾设置 `sated`）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要修改的已注册成瘾类型 ID（`GameId<addiction>`）。
    - `adjustments`（[<code>CcbAddictionSetAdjustments</code>](#ccbaddictionsetadjustments)）— 成瘾调整表（`CcbAddictionSetAdjustments`），至少指定一项：`intensity` 为目标成瘾强度整数（`0..20`，设为 `0` 移除成瘾）；`sated` 为目标满足剩余时长（运行时要求传入 `TimeDuration` 对象，负值代表处于戒断期）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含修改前后的成瘾状态快照 `before` 与 `after`。

### `ccb.services.morale` {#ccbplatformmoraleapi}

<!-- ccb-lua-class:CcbPlatformMoraleApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20075</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20075)

角色士气与心情修正服务模块（通过 `services.morale` 访问），用于在可写运行时回调中按原生叠加、上限与衰减规则为角色添加或清除特定类型的士气修正。每次增删操作都会返回该士气类型在修改前后的净加成数值，便于脚本精确追踪角色情绪变化。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformMoraleApi.add -->
#### `ccb.services.morale.add(character, id, bonus, max_bonus, options)` {#ccbplatformmoraleapi-add}

按原生士气叠加、上限与衰减规则为指定角色添加或合并一条特定类型的士气修正。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的士气类型 ID（`GameId<morale>`）。
    - `bonus`（<code>integer</code>）— 单次施加的士气加减值（32 位有符号整数，正数提升士气，负数降低士气）。
    - `max_bonus`（<code>integer</code>）— 该士气多次叠加时的封顶值（32 位有符号整数，`0` 遵循原生无额外封顶/默认叠加语义）。
    - `options`（[<code>CcbPlatformMoraleOptions</code>](#ccbplatformmoraleoptions)，可选）— 可选的持续与衰减表（`CcbPlatformMoraleOptions`）：`duration` 为非负 `TimeDuration` 总持续时长（默认 1 小时）；`decay_start` 为非负 `TimeDuration` 开始衰减时间（默认 30 分钟）；`capped` 为布尔值，控制是否强制按上限截断（默认 `false`）。省略时采用上述默认时长与叠加行为。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含该士气类型在修改前后的净加成整数 `before`、`after` 以及布尔值 `changed`。

<!-- ccb-lua-function:CcbPlatformMoraleApi.remove -->
#### `ccb.services.morale.remove(character, id)` {#ccbplatformmoraleapi-remove}

移除指定角色身上某一种士气类型的所有实例（包括绑定到具体物品种类的士气变体）；若角色原本没有该士气则无副作用且 `changed` 为 `false`。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移除的已注册士气类型 ID（`GameId<morale>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含移除前后该士气类型的净加成整数 `before`、`after` 以及布尔值 `changed`（两者是否不同）。

### `ccb.services.skills` {#ccbskillsapi}

<!-- ccb-lua-class:CcbSkillsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18967)

角色技能与训练服务模块（通过 `services.skills` 访问），提供技能静态定义检索、角色实践等级与理论知识等级读取、计入专注度的技能练习、日常训练开关控制以及师徒可教授技能查询。所有角色相关接口均要求传入明确存活的 `Character` 句柄，绝不隐式回退到当前玩家。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbSkillsApi.definition -->
#### `ccb.services.skills.definition(id)` {#ccbskillsapi-definition}

读取单个已注册技能的独立静态定义快照，包含本地化名称、描述、显示分类（`display_type`）、排序权重（`sort_rank`）以及是否可传授、是否废弃、是否属于战斗或情境技能、训练是否消耗专注度等标记。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册技能 ID（`GameId<skill>`）。
- **返回值**
    - 返回独立的技能定义快照表，包含 `id`、`name`、`description`、`display_type`、`sort_rank`、`teachable`、`obsolete`、`combat`、`contextual` 与 `consumes_focus`。

<!-- ccb-lua-function:CcbSkillsApi.definitions -->
#### `ccb.services.skills.definitions(options)` {#ccbskillsapi-definitions}

按技能 ID 字典序分页查询所有已注册的技能静态定义（含已废弃或情境技能），支持按 ID 或本地化名称进行不区分大小写的子串检索。

- **参数**
    - `options`（[<code>CcbSkillQueryOptions</code>](#ccbskillqueryoptions)，可选）— 可选的分页与检索表（`CcbSkillQueryOptions`）：`offset` 为起始偏移量（`0..1000000`，默认 `0`）；`limit` 为单页最大条数（默认 `64`，上限 `256`）；`query` 为不超过 128 字节的子串过滤词。省略时返回前 64 条技能定义。
- **返回值**
    - 返回分页结果表，包含 `items`（技能定义快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbSkillsApi.get -->
#### `ccb.services.skills.get(character, id)` {#ccbskillsapi-get}

读取指定角色在某一项已注册技能上的完整状态快照，包含实践等级、计入修正后的有效等级、理论知识等级、实践与理论经验进度、生疏度（rust）以及当前是否允许或启用了训练。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册技能 ID（`GameId<skill>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为独立的 `CcbSkillState` 快照表（包含 `id`、`name`、`practical`、`practical_effective`、`practical_exercise_percent`、`practical_exercise_raw`、`knowledge`、`knowledge_experience_percent`、`knowledge_experience_raw`、`rust_accumulator`、`rusty`、`training`、`can_train`、`available`、`practical_description`、`knowledge_description` 与 `maximum_level`）。

<!-- ccb-lua-function:CcbSkillsApi.level -->
#### `ccb.services.skills.level(character, id)` {#ccbskillsapi-level}

按原生 `Character::get_skill_level` 语义直接读取指定角色某项技能的有效数值等级（含状态与装备修正的浮点数）。传入原始技能 ID 字符串而不做注册表校验；若该 ID 未注册，则以基础等级 `0` 叠加角色全局技能修正返回。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`（绝不隐式回退到玩家）。
    - `id`（<code>string</code>）— 原始技能 ID 字符串（不设长度或注册表存在性限制，直接按原生 `skill_id` 查找）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为数值型的有效技能等级（`number`）。

<!-- ccb-lua-function:CcbSkillsApi.list -->
#### `ccb.services.skills.list(character, options)` {#ccbskillsapi-list}

按技能 ID 字典序分页读取指定角色的技能状态快照列表；默认过滤掉已废弃（`obsolete`）和情境专用（`contextual`）技能，可通过选项显式纳入。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `options`（[<code>CcbSkillQueryOptions</code>](#ccbskillqueryoptions)，可选）— 可选的分页与筛选表（`CcbSkillQueryOptions`）：支持 `offset`（`0..1000000`，默认 `0`）、`limit`（默认 `128`，上限 `256`）、`include_obsolete`（是否包含已废弃技能，默认 `false`）以及 `include_contextual`（是否包含情境技能，默认 `false`）。省略时返回最多 128 条常规技能状态。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为分页表，包含 `items`（`CcbSkillState` 快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbSkillsApi.offered -->
#### `ccb.services.skills.offered(teacher, student)` {#ccbskillsapi-offered}

结合学生角色当前的理论知识等级，查询老师角色按照原生教学规则能够向该学生传授的所有技能 ID（最多返回前 256 项）。

- **参数**
    - `teacher`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 担任授课者的存活角色 `GameHandle`。
    - `student`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接受授课的存活学生角色 `GameHandle`（绝不隐式回退到当前玩家）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbOfferedSkills` 表（含 `GameId<skill>` 数组 `items`、总可教数 `total`、实际返回数 `returned` 与布尔值 `truncated`）；任一句柄失效时返回错误。

<!-- ccb-lua-function:CcbSkillsApi.practice -->
#### `ccb.services.skills.practice(character, id, amount, options)` {#ccbskillsapi-practice}

让指定角色按原生练习规则（自动折算并消耗专注度）练习一次某项技能。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要练习的已注册技能 ID（`GameId<skill>`）。
    - `amount`（<code>integer</code>）— 投入的基础练习量整数（取值范围 `1..1000`）。
    - `options`（[<code>CcbSkillPracticeOptions</code>](#ccbskillpracticeoptions)，可选）— 可选的练习控制表（`CcbSkillPracticeOptions`）：运行时接受 `cap`（本次练习允许达到的最高等级，整数 `0..10`，默认 `10`）与 `allow_multilevel`（单次经验充足时是否允许连升多级，布尔值，默认 `false`）。省略时上限为 10 级且单次最多升 1 级。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `level_up`（本次是否升级）、练习前后的专注度 `focus_before` 与 `focus_after`，以及练习前后的技能状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbSkillsApi.set -->
#### `ccb.services.skills.set(character, id, adjustments)` {#ccbskillsapi-set}

精确设定角色某项技能的实践等级、理论知识等级或实践经验进度。理论等级 `knowledge` 不得低于实践等级 `practical`（省略 `knowledge` 时会自动保持不低于新的 `practical`），且 `exercise_percent` 与 `exercise_raw` 不可同时传入。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要修改的已注册技能 ID（`GameId<skill>`）。
    - `adjustments`（[<code>CcbSkillSetOptions</code>](#ccbskillsetoptions)）— 技能调整表（`CcbSkillSetOptions`），至少包含一项：`practical` 为实践等级（`0..10`）；`knowledge` 为理论等级（`0..10`，须 `>= practical`）；`exercise_percent` 为实践经验百分比（`0..99`）；`exercise_raw` 为原生有符号整数实践经验值（会触发原生满额进位，不受训练开关或专注度影响，与 `exercise_percent` 互斥）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含修改前后的 `CcbSkillState` 快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbSkillsApi.set_level -->
#### `ccb.services.skills.set_level(character, id, level)` {#ccbskillsapi-set_level}

直接通过原生 `Character::set_skill_level` 设定角色某项技能的等级，自动更新实践/理论账本并执行原生边界截断（平台层不额外施加 `0..10` 限制）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要设定的已注册技能 ID（`GameId<skill>`）。
    - `level`（<code>integer</code>）— 目标等级整数（32 位有符号整数范围内均可传入，由原生逻辑负责截断与同步）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为赋值后该角色此技能的有效数值等级（`number`）。

<!-- ccb-lua-function:CcbSkillsApi.set_training -->
#### `ccb.services.skills.set_training(character, id, training)` {#ccbskillsapi-set_training}

开启或暂停指定角色在某项技能上的日常训练经验获取状态。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标已注册技能 ID（`GameId<skill>`）。
    - `training`（<code>boolean</code>）— `true` 为开启该技能的训练经验获取，`false` 为暂停训练。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed`（训练开关状态是否改变）以及修改前后的技能状态快照 `before` 与 `after`。

### `ccb.services.proficiencies` {#ccbproficienciesapi}

<!-- ccb-lua-class:CcbProficienciesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19432</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19432)

角色专长（Proficiency）服务模块（通过 `services.proficiencies` 访问），用于查询专长及其分类的静态定义，以及读取、练习、授予、移除或直接修改指定角色的专长学习进度。所有角色接口均要求明确存活的 `Character` 句柄，且累计练习时长与剩余学成时长统一使用 `TimeDuration` 表示。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbProficienciesApi.categories -->
#### `ccb.services.proficiencies.categories(options)` {#ccbproficienciesapi-categories}

按分类 ID 字典序分页查询已注册的专长分类静态定义，支持按分类 ID 或本地化名称进行不区分大小写的子串过滤。

- **参数**
    - `options`（[<code>CcbProficiencyQueryOptions</code>](#ccbproficiencyqueryoptions)，可选）— 可选的分页与过滤表（`CcbProficiencyQueryOptions`）：`offset` 为起始偏移量（`0..1000000`，默认 `0`）；`limit` 为单页最大条数（默认 `64`，上限 `256`）；`query` 为不超过 128 字节的子串过滤词。省略时返回前 64 个专长分类。
- **返回值**
    - 返回分页结果表，包含 `items`（专长分类快照数组，每项含 `id`、`name`、`description`）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbProficienciesApi.category -->
#### `ccb.services.proficiencies.category(id)` {#ccbproficienciesapi-category}

读取单个已注册专长分类的独立静态定义快照（包含分类 ID、本地化名称与描述文本）。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册专长分类 ID（`GameId<proficiency_category>`）。
- **返回值**
    - 返回独立的专长分类快照表，包含 `id`（`GameId<proficiency_category>`）、`name` 与 `description`。

<!-- ccb-lua-function:CcbProficienciesApi.definition -->
#### `ccb.services.proficiencies.definition(id)` {#ccbproficienciesapi-definition}

读取单个已注册专长的独立静态定义快照，包含所属分类、是否可学、是否无视专注度、是否可传授、学成所需总时长（`time_to_learn`）、默认耗时与技能惩罚系数、弱点加成/惩罚以及前置专长列表（`required`）。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册专长 ID（`GameId<proficiency>`）。
- **返回值**
    - 返回独立的专长定义快照表，包含 `id`、`name`、`description`、`category`、`can_learn`、`ignore_focus`、`teachable`、`time_to_learn`（`TimeDuration`）、`time_multiplier`、`skill_penalty`、`weakpoint_bonus`、`weakpoint_penalty` 与 `required`。

<!-- ccb-lua-function:CcbProficienciesApi.definitions -->
#### `ccb.services.proficiencies.definitions(options)` {#ccbproficienciesapi-definitions}

按专长 ID 字典序分页查询所有已注册的专长静态定义，支持按专长 ID 或本地化名称进行不区分大小写的子串过滤。

- **参数**
    - `options`（[<code>CcbProficiencyQueryOptions</code>](#ccbproficiencyqueryoptions)，可选）— 可选的分页与过滤表（`CcbProficiencyQueryOptions`）：`offset` 为起始偏移量（`0..1000000`，默认 `0`）；`limit` 为单页最大条数（默认 `64`，上限 `256`）；`query` 为不超过 128 字节的子串过滤词。省略时返回前 64 条专长定义。
- **返回值**
    - 返回分页结果表，包含 `items`（专长定义快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbProficienciesApi.get -->
#### `ccb.services.proficiencies.get(character, id)` {#ccbproficienciesapi-get}

读取指定角色在某一项专长上的当前掌握与学习进度快照，包含是否已掌握（`known`）、是否正在学习（`learning`）、累计练习时长（`practiced`）、剩余所需时长（`remaining`）以及前置专长是否满足。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册专长 ID（`GameId<proficiency>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为专长状态快照表，包含 `id`、`name`、`known`、`learning`、进度比例 `practice`、`TimeDuration` 类型的 `practiced` 与 `remaining`、`prerequisites_met`、`can_practice` 及 `ignore_focus`。

<!-- ccb-lua-function:CcbProficienciesApi.grant -->
#### `ccb.services.proficiencies.grant(character, id, options)` {#ccbproficienciesapi-grant}

向指定角色授予某项专长，成功掌握后会自动将练习时长同步填满至 `time_to_learn`。默认遵循前置专长要求，若前置未满足则不会被接受（`accepted = false`），可通过选项跳过前置检查或递归补齐前置专长。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要授予的已注册专长 ID（`GameId<proficiency>`）。
    - `options`（[<code>CcbProficiencyGrantOptions</code>](#ccbproficiencygrantoptions)，可选）— 可选的授予配置表（`CcbProficiencyGrantOptions`）：`ignore_requirements` 为 `true` 时跳过前置专长检查（默认 `false`）；底层亦支持布尔字段 `recursive`（为 `true` 时自动递归授予缺失的前置专长，默认 `false`）。省略时按原生前置规则校验。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含 `changed`（掌握状态是否改变）、`accepted`（最终是否已掌握该专长）以及前后的状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbProficienciesApi.has_id_text -->
#### `ccb.services.proficiencies.has_id_text(character, id_text)` {#ccbproficienciesapi-has_id_text}

使用原始专长 ID 字符串查询角色是否已掌握该专长，行为与原生 `Character::has_proficiency` 一致。无需校验注册表或构造 `GameId`；未注册的未知字符串会安全返回 `false`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id_text`（<code>string</code>）— 原始专长 ID 字符串（不施加 `GameId` 格式或注册表存在性校验）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，表示角色是否已掌握该专长。

<!-- ccb-lua-function:CcbProficienciesApi.list -->
#### `ccb.services.proficiencies.list(character, options)` {#ccbproficienciesapi-list}

按专长 ID 字典序分页读取指定角色的专长状态快照列表，支持按“已掌握”“学习中”“未开始”三种学习阶段过滤。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `options`（[<code>CcbProficiencyStateOptions</code>](#ccbproficiencystateoptions)，可选）— 可选的分页与筛选表（`CcbProficiencyStateOptions`）：`offset`（`0..1000000`，默认 `0`）、`limit`（默认 `128`，上限 `256`）、`include_known`（包含已掌握，默认 `true`）、`include_learning`（包含学习中，默认 `true`）、`include_unstarted`（包含未开始，默认 `true`）。省略时包含全部阶段并返回前 128 条。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为分页表，包含 `items`（专长状态快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbProficienciesApi.practice -->
#### `ccb.services.proficiencies.practice(character, id, amount)` {#ccbproficienciesapi-practice}

按原生前置条件、专注度折算与学成判定规则让指定角色练习某项专长一段正数时长。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要练习的已注册专长 ID（`GameId<proficiency>`）。
    - `amount`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 本次练习投入的正数时长（`TimeDuration`，换算为游戏回合数必须 `> 0`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `learned`（本次练习是否达成习得）、练习前后的专注度 `focus_before` 与 `focus_after`，以及前后的专长状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbProficienciesApi.remove -->
#### `ccb.services.proficiencies.remove(character, id)` {#ccbproficienciesapi-remove}

移除指定角色已掌握或半途学习中的某项专长（对应原生 `lose_proficiency`）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移除的已注册专长 ID（`GameId<proficiency>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed`（掌握或学习中状态是否改变）以及移除前后的专长状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbProficienciesApi.set_practiced_time -->
#### `ccb.services.proficiencies.set_practiced_time(character, id, progress)` {#ccbproficienciesapi-set_practiced_time}

直接向底层写入某项专长的原生累计练习时长，不做非负或上限前置拦截：传入负时长会直接移除该专长；达到或超过学成阈值时，引擎会清除半途进度并按原生前置要求尝试习得。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标已注册专长 ID（`GameId<proficiency>`）。
    - `progress`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 要直接写入的有符号时长（`TimeDuration`，允许负数或超出 `time_to_learn`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含写入前后的专长状态快照 `before` 与 `after`。

<!-- ccb-lua-function:CcbProficienciesApi.set_progress -->
#### `ccb.services.proficiencies.set_progress(character, id, progress)` {#ccbproficienciesapi-set_progress}

在严格校验合法边界的前提下设置角色某项专长的已练习时长：`progress` 不可为负、不可超过该专长的 `time_to_learn`，且当设为满额 `time_to_learn` 时角色必须已满足全部前置专长（否则抛出参数错误）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标已注册专长 ID（`GameId<proficiency>`）。
    - `progress`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 目标累计练习时长（`TimeDuration`，须处于 `0..time_to_learn` 范围内）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含修改前后的专长状态快照 `before` 与 `after`。

### `ccb.services.mutations` {#ccbmutationsapi}

<!-- ccb-lua-class:CcbMutationsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19498)

角色变异与特质（Mutation / Trait）服务模块（通过 `services.mutations` 访问），覆盖变异静态定义查询、角色当前特质与外观变体检测、观察者可见性与可净化性判定、精确授予/替换/擦除/移除以及原生随机变异演化。所有角色接口均要求传入明确的玩家或 NPC 句柄，且所有写操作仅限在可写运行时回调中执行。

**函数与方法 (23):**

<!-- ccb-lua-function:CcbMutationsApi.category_count -->
#### `ccb.services.mutations.category_count(character, category, count_type, owned_only)` {#ccbmutationsapi-category_count}

统计指定变异路线分类下的变异数量：默认统计该分类定义中的匹配变异总数，将 `owned_only` 设为 `true` 时则统计目标角色当前实际持有的该分类变异数。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要统计的已注册变异分类 ID（`GameId<mutation_category>`）。
    - `count_type`（<code>&quot;POSITIVE&quot;|&quot;NEGATIVE&quot;|&quot;ALL&quot;</code>，可选）— 可选的正负面筛选类型：支持 `"POSITIVE"`（正面）、`"NEGATIVE"`（负面）或 `"ALL"`（全部）。省略时默认为 `"ALL"`。
    - `owned_only`（<code>boolean</code>，可选）— 可选布尔值；`true` 表示仅统计该角色当前已拥有的变异，`false` 表示统计该分类下的全部条目。省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为对应的原生变异计数整数。

<!-- ccb-lua-function:CcbMutationsApi.definition -->
#### `ccb.services.mutations.definition(id)` {#ccbmutationsapi-definition}

读取单个已注册变异的完整静态定义快照，包含可用性与净化属性（`availability`）、主动激活与消耗配置（`activation`）、点数与体温统计（`statistics`）、装备限制与内置护甲（`equipment`）、前置/冲突/升级/分类关系（`relations`）、外观变体（`variants`）、习得法术与附魔列表。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册变异 ID（`GameId<mutation>`）。
- **返回值**
    - 返回独立的变异定义快照表，包含 `id`、`name`、`description`、`availability`、`activation`、`statistics`、`equipment`、`spawn_item`、`ranged_mutation_item`、`relations`、`variants`、`learned_spells` 与 `enchantments`。

<!-- ccb-lua-function:CcbMutationsApi.definitions -->
#### `ccb.services.mutations.definitions(options)` {#ccbmutationsapi-definitions}

分页读取所有已注册的变异静态定义快照，可选择按变异 ID 字典序或原生注册表加载顺序排列。

- **参数**
    - `options`（[<code>CcbMutationDefinitionQuery</code>](#ccbmutationdefinitionquery)，可选）— 可选的分页查询表（`CcbMutationDefinitionQuery`）：`offset` 为起始偏移量（`0..1000000`，默认 `0`）；`limit` 为单页条数上限（默认 `64`，最大 `256`）；`order` 为排序方式，可选 `"id"`（默认，按 ID 升序）或 `"native"`（保留注册表顺序）。省略时按 ID 升序返回前 64 条定义。
- **返回值**
    - 返回分页结果表，包含 `items`（变异定义快照数组，每项的 `id` 为 `GameId<mutation>`）、`total`、`offset`、`limit`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbMutationsApi.erase -->
#### `ccb.services.mutations.erase(character, mutation)` {#ccbmutationsapi-erase}

按底层 `unset_mutation` 语义直接擦除角色的某项变异状态：保留初始特质（`base_trait`）账本，且不会派发失去变异事件（`loses_mutation`），但仍会运行原生卸载钩子与缓存刷新。若角色原本没有该变异也会安全成功。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要擦除的已注册变异 ID（`GameId<mutation>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含三个布尔字段：`existed`（擦除前是否持有该永久变异）、`present`（擦除后是否仍持有）与 `base_trait`（是否为角色初始特质）。

<!-- ccb-lua-function:CcbMutationsApi.get -->
#### `ccb.services.mutations.get(character, id)` {#ccbmutationsapi-get}

读取指定角色身上某一项当前生效变异的状态快照（含当前变体、是否永久、是否为初始特质、是否可激活、激活状态与消耗计时器）；若角色当前未持有该生效变异，则返回 `not_found` 错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的已注册变异 ID（`GameId<mutation>`）。
- **返回值**
    - 返回 `CcbResult`；当角色持有该变异时，`value` 为独立的变异状态快照表（包含 `id`、`name`、`description`、`functioning`、`permanent`、`base_trait`、`activatable`、`active`、`can_activate`、`TimeDuration` 类型的 `cost_timer` 及可选的 `variant`）；未持有时返回 `not_found` 错误。

<!-- ccb-lua-function:CcbMutationsApi.grant -->
#### `ccb.services.mutations.grant(character, mutation, variant)` {#ccbmutationsapi-grant}

向指定角色授予一项新的永久变异，不会自动清除同互斥类型（`types`）的其他变异，成功后会派发 `gains_mutation` 事件。若角色已拥有该变异则返回 `already_present` 错误；注意当该变异定义包含外观变体时，必须显式传入合法的 `variant` 以保证确定性。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要授予的已注册变异 ID（`GameId<mutation>`）。
    - `variant`（<code>string</code>，可选）— 可选的外观变体 ID 字符串：当目标变异定义含有 `variants` 时必须显式传入已知的非空变体 ID（省略会抛出参数错误）；当目标变异定义不含任何变体时必须省略（传入反而会抛出参数错误）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为授予后的变异状态快照表；已拥有时返回 `already_present` 错误，被引擎拒绝时返回 `rejected` 错误。

<!-- ccb-lua-function:CcbMutationsApi.has -->
#### `ccb.services.mutations.has(character, mutation)` {#ccbmutationsapi-has}

检查指定玩家或 NPC 当前是否拥有某项已注册变异（含附魔赋予的生效特质）；需要组合多项判断时可在 Lua 中配合 `or` / `and` 使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要检测的已注册变异 ID（`GameId<mutation>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，表示角色当前是否拥有该变异。

<!-- ccb-lua-function:CcbMutationsApi.has_id_text -->
#### `ccb.services.mutations.has_id_text(character, id_text)` {#ccbmutationsapi-has_id_text}

使用原始字符串 ID 直接查询角色的变异缓存，行为与原生 `Character::has_trait` 完全一致。不执行 `GameId` 长度、字符集或注册表存在性校验；未注册的未知文本直接返回 `false`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `id_text`（<code>string</code>）— 原始变异 ID 字符串（超长或包含特殊字符的字符串均按原样透传给原生查找）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，表示角色变异缓存中是否存在该特质。

<!-- ccb-lua-function:CcbMutationsApi.invoke_activation -->
#### `ccb.services.mutations.invoke_activation(character, mutation, active)` {#ccbmutationsapi-invoke_activation}

直接触发原生 `activate_mutation` 或 `deactivate_mutation` 动作，完整执行重复消耗、形态转换与回调。不要求角色预先永久持有该特质或该特质声明为可激活，且原生动作可能会在角色身上创建缓存变异状态。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要触发动作的已注册变异 ID（`GameId<mutation>`）。
    - `active`（<code>boolean</code>）— `true` 执行原生激活动作，`false` 执行原生关闭动作。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含执行后该变异是否为永久持有的布尔值 `present` 以及是否处于开启状态的布尔值 `active`。

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable -->
#### `ccb.services.mutations.is_purifiable(character, mutation)` {#ccbmutationsapi-is_purifiable}

查询指定角色身上的某项变异当前是否可被净化（综合变异静态定义的 `purifiable` 标记与该角色自身的固有不可净化覆盖状态 `my_intrinsic_mutations`）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要检查的已注册变异 ID（`GameId<mutation>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，表示该变异对该角色而言当前是否可被净化；句柄过期时返回错误结果。

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable_id_text -->
#### `ccb.services.mutations.is_purifiable_id_text(character, id_text)` {#ccbmutationsapi-is_purifiable_id_text}

使用原始变异 ID 字符串查询角色某项变异的当前可净化性（同时考虑静态定义与角色固有不可净化覆盖）。不进行 `GameId` 注册表预校验，未知 ID 字符串与原生条件判定一致返回 `false`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `id_text`（<code>string</code>）— 原始变异 ID 字符串（不做 `GameId` 校验，原样透传查找）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值；角色句柄失效时返回错误结果。

<!-- ccb-lua-function:CcbMutationsApi.is_visible_to -->
#### `ccb.services.mutations.is_visible_to(observed, observer, mutation)` {#ccbmutationsapi-is_visible_to}

根据目标变异的可见度数值以及观察者对被观察者的原生感知阈值（`get_mutation_visibility_cap`），判定被观察者身上的某项变异对观察者是否可见。

- **参数**
    - `observed`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被审视变异的存活角色 `GameHandle`。
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行观察的存活角色 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要判定可见性的已注册变异 ID（`GameId<mutation>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值（仅当被观察者拥有该变异、变异 `visibility > 0` 且达到观察阈值时为 `true`）。

<!-- ccb-lua-function:CcbMutationsApi.list -->
#### `ccb.services.mutations.list(character, options)` {#ccbmutationsapi-list}

按变异 ID 字典序分页列出指定角色当前身上激活持有的变异状态快照，支持控制是否包含隐藏特质及附魔赋予的特质。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `options`（[<code>CcbMutationStateQueryOptions</code>](#ccbmutationstatequeryoptions)，可选）— 可选的分页与筛选表（`CcbMutationStateQueryOptions`）：运行时支持 `offset`（`0..1000000`，默认 `0`）、`limit`（默认 `128`，上限 `256`）、`include_hidden`（是否包含隐藏变异，布尔值，默认 `true`）与 `include_enchantment`（是否包含附魔赋予的特质，布尔值，默认 `true`）。省略时包含全部并返回前 128 条。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为分页表，包含 `items`（变异状态快照数组）、`total`、`offset`、`limit`、`returned`、`has_more`、`include_hidden` 与 `include_enchantment`。

<!-- ccb-lua-function:CcbMutationsApi.mutate -->
#### `ccb.services.mutations.mutate(character, true_random_chance, use_vitamins)` {#ccbmutationsapi-mutate}

按角色当前的基因/分类倾向触发一次原生随机变异选择（`Character::mutate`）。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `true_random_chance`（<code>integer</code>，可选）— 可选的非负整数（`0..1000000`），控制完全无视已有路线纯随机抽取的概率权重参数；省略时默认为 `0`。
    - `use_vitamins`（<code>boolean</code>，可选）— 可选布尔值，决定变异演化是否检查并消耗角色的诱变剂维生素池；省略时默认为 `true`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed`（变异集合或变体是否变化）以及演化前后的变异数量 `before_count` 与 `after_count`。

<!-- ccb-lua-function:CcbMutationsApi.mutate_category -->
#### `ccb.services.mutations.mutate_category(character, category, use_vitamins, true_random)` {#ccbmutationsapi-mutate_category}

在指定的变异路线分类（或全部分类）中为角色触发一次原生分类变异演化。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的变异分类 ID（`GameId<mutation_category>`）；传入 `nil` 或省略时代表从任意分类（`ANY`）中抽取。
    - `use_vitamins`（<code>boolean</code>，可选）— 可选布尔值，决定是否检查并消耗诱变剂维生素池；省略时默认为 `true`。
    - `true_random`（<code>boolean</code>，可选）— 可选布尔值，为 `true` 时忽略常规前置权重做纯随机分类抽取；省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed` 以及演化前后的变异总数 `before_count` 与 `after_count`。

<!-- ccb-lua-function:CcbMutationsApi.mutate_towards -->
#### `ccb.services.mutations.mutate_towards(character, mutation, category, use_vitamins)` {#ccbmutationsapi-mutate_towards}

按原生前置升级与冲突替换规则，引导指定角色向某一项目标永久变异推进演化一步（`Character::mutate_towards`）。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标已注册变异 ID（`GameId<mutation>`）。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的变异分类 ID（`GameId<mutation_category>`）；传入 `nil` 或省略时使用原生默认分类选择逻辑。
    - `use_vitamins`（<code>boolean</code>，可选）— 可选布尔值，决定是否检查并消耗诱变剂维生素池；省略时默认为 `true`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed`、演化前后的变异总数 `before_count` 与 `after_count`，以及原生 `mutate_towards` 返回的布尔值 `accepted`。

<!-- ccb-lua-function:CcbMutationsApi.remove -->
#### `ccb.services.mutations.remove(character, mutation)` {#ccbmutationsapi-remove}

移除角色身上的一项永久变异，同步处理初始特质（`base_trait`）翻转或派发 `loses_mutation` 事件。与直接擦除状态的 `erase` 不同，若角色并未永久持有该变异，会返回 `not_permanent` 错误。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移除的已注册永久变异 ID（`GameId<mutation>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含移除前捕获的变异状态快照 `removed` 以及移除后是否仍永久持有的布尔值 `present`；未永久持有时返回 `not_permanent` 错误。

<!-- ccb-lua-function:CcbMutationsApi.remove_category -->
#### `ccb.services.mutations.remove_category(character, category)` {#ccbmutationsapi-remove_category}

移除指定角色身上所有隶属于给定变异分类（`category`）的变异，采用原生 `unset_mutation` 语义直接卸载，不会触发净化剂式的退化降级。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要清空的已注册变异分类 ID（`GameId<mutation_category>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含 `category`、被移除的 `GameId<mutation>` 数组 `removed` 以及移除数量 `removed_count`。

<!-- ccb-lua-function:CcbMutationsApi.remove_type -->
#### `ccb.services.mutations.remove_type(character, mutation_type)` {#ccbmutationsapi-remove_type}

移除指定角色身上所有隶属于给定互斥类型（变异定义 `types` 集合成员，而非变异路线 `category`）的变异，采用原生 `unset_mutation` 直接卸载，不触发净化降级也不恢复前置特质。未知的类型名会安全返回空结果。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation_type`（<code>string</code>）— 非空且不含 NUL 字节的变异互斥类型字符串（长度不超过 256 字节，例如肤质、眼部等互斥槽位名）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbMutationTypeRemoval` 表（包含 `type`、被移除的 `GameId<mutation>` 数组 `removed` 与整数 `removed_count`）。

<!-- ccb-lua-function:CcbMutationsApi.replace -->
#### `ccb.services.mutations.replace(character, mutation, variant)` {#ccbmutationsapi-replace}

先以 `unset_mutation` 卸载角色身上与目标变异共享任一互斥类型（`types`）的其他现有变异，再以原生 `set_mutation` 施加目标变异。保留初始特质账本且不派发获得/失去变异事件，但原生变异钩子仍会正常执行。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要替换应用的已注册变异 ID（`GameId<mutation>`）。
    - `variant`（<code>string</code>，可选）— 可选的外观变体 ID 字符串；省略或传入未知变体名时按原生回退规则处理。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `present`（目标永久变异是否已生效）和字符串 `variant`（最终生效的变体 ID，无变体时为空字符串）。

<!-- ccb-lua-function:CcbMutationsApi.set_active -->
#### `ccb.services.mutations.set_active(character, mutation, active, retrigger)` {#ccbmutationsapi-set_active}

将角色已永久拥有的某项可激活变异设为开启或关闭状态；默认在当前状态已满足请求时直接跳过，避免重复扣费。若角色未永久持有该变异或该变异不支持主动激活，会分别返回 `not_permanent` 或 `not_activatable` 错误。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标已注册可激活变异 ID（`GameId<mutation>`）。
    - `active`（<code>boolean</code>）— `true` 请求开启变异，`false` 请求关闭变异。
    - `retrigger`（<code>boolean</code>，可选）— 可选布尔值；设为 `true` 时即使当前已处于目标状态也会再次触发激活/关闭逻辑（可能再次消耗资源或触发回调）；省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含操作前快照 `before`、操作后快照 `after`（若动作导致变异消失则为 `nil`）、`requested`（请求状态）、`accepted`（最终激活状态是否与请求一致）及 `present`（是否仍永久持有）。

<!-- ccb-lua-function:CcbMutationsApi.set_purifiable -->
#### `ccb.services.mutations.set_purifiable(character, mutation, purifiable)` {#ccbmutationsapi-set_purifiable}

修改角色当前已拥有变异的固有可净化性覆盖标记（`my_intrinsic_mutations`）：设为 `false` 可锁定该变异使净化剂无法洗掉它，设为 `true` 则解除角色级锁定。若角色当前未持有该变异则不做任何修改；若变异静态定义本身已声明不可净化，解除角色级锁定后依然不可净化。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标已注册变异 ID（`GameId<mutation>`）。
    - `purifiable`（<code>boolean</code>）— `true` 为移除角色级不可净化锁定，`false` 为将该变异标记为角色固有不可净化。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含四个布尔值：`present`（角色当前是否持有该变异）、`before`（修改前可净化性）、`after`（修改后可净化性）与 `changed`（是否改变）。

<!-- ccb-lua-function:CcbMutationsApi.set_variant -->
#### `ccb.services.mutations.set_variant(character, id, variant)` {#ccbmutationsapi-set_variant}

更换角色已永久持有的某项变异的外观变体（`variant`）。若角色未永久拥有该变异则返回 `not_permanent` 错误；若该变异本身没有定义任何变体或传入的变体 ID 未知，则抛出参数错误。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标玩家或 NPC 的存活 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标已注册变异 ID（`GameId<mutation>`）。
    - `variant`（<code>string</code>）— 该变异定义中已注册的非空变体 ID 字符串。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含更换变体前后的变异状态快照 `before` 与 `after`。

### `ccb.services.bionics` {#ccbplatformbionicsapi}

<!-- ccb-lua-class:CcbPlatformBionicsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19679</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19679) · **继承:** [<code>CcbBionicsApi</code>](#ccbbionicsapi)

角色仿生插件（CBM / Bionics）服务模块（通过 `services.bionics` 访问），支持查询已注册的仿生定义、读取角色体内已安装插件实例与总电能概况、按实例 `uid` 或类型安装/移除/开启/关闭/配置插件，以及估算或执行仿生义肢维修。所有角色接口均须传入明确存活的 `Character` 句柄，电能读写统一采用 `energy` 类别的 `UnitValue`。

**函数与方法 (14):**

<!-- ccb-lua-function:CcbPlatformBionicsApi.activate -->
#### `ccb.services.bionics.activate(character, uid)` {#ccbplatformbionicsapi-activate}

按已安装实例的唯一编号 `uid` 启动角色体内的某项主动仿生插件。被动插件会返回 `not_activatable` 错误，激活后自毁移除类的插件（`activate_remove_cbm`）为保证脚本安全会返回 `unsafe_activation` 错误。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `uid`（<code>integer</code>）— 角色体内已安装仿生插件实例的唯一编号（正整数 `uid`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `accepted`（引擎是否成功启动）、操作前后实例快照 `before` 与 `after`（若实例被移除则为 `nil`），以及操作前后的角色电能 `power_before` 与 `power_after`（`energy` 类型的 `UnitValue`）。

<!-- ccb-lua-function:CcbPlatformBionicsApi.configure -->
#### `ccb.services.bionics.configure(character, uid, options)` {#ccbplatformbionicsapi-configure}

按实例 `uid` 修改角色体内某项已安装仿生插件的运行配置（低电量自动关机、外观贴图显示及安全燃料阈值）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `uid`（<code>integer</code>）— 角色体内已安装仿生插件实例的唯一编号（正整数 `uid`）。
    - `options`（[<code>CcbBionicConfigureOptions</code>](#ccbbionicconfigureoptions)）— 仿生配置表（`CcbBionicConfigureOptions`），可按需指定：`auto_shutdown`（布尔值，电量耗尽或过低时是否自动关闭）、`show_sprite`（布尔值，是否在角色外观上渲染该插件贴图）、`safe_fuel_threshold`（`[-1.0, 1.0]` 范围内的浮点数安全燃料比例阈值）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含修改配置前后的仿生插件实例快照 `before` 与 `after`；未找到对应 `uid` 时返回 `not_found` 错误。

<!-- ccb-lua-function:CcbPlatformBionicsApi.deactivate -->
#### `ccb.services.bionics.deactivate(character, uid)` {#ccbplatformbionicsapi-deactivate}

按已安装实例的唯一编号 `uid` 关闭角色体内正在运行的某项仿生插件。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `uid`（<code>integer</code>）— 角色体内已安装仿生插件实例的唯一编号（正整数 `uid`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `accepted`（是否成功关闭）、操作前后实例快照 `before` 与 `after`，以及操作前后的角色电能 `power_before` 与 `power_after`（`energy` 类型的 `UnitValue`）。

<!-- ccb-lua-function:CcbPlatformBionicsApi.definitions -->
#### `ccb.services.bionics.definitions(options)` {#ccbplatformbionicsapi-definitions}

按仿生插件 ID 字典序分页读取所有已注册的仿生插件静态定义快照（含能耗参数、身体部位占用、防护抗性、关联法术与升级关系）。

- **参数**
    - `options`（[<code>CcbBionicDefinitionQueryOptions</code>](#ccbbionicdefinitionqueryoptions)，可选）— 可选的分页选项表（`CcbBionicDefinitionQueryOptions`）：运行时支持非负整数 `offset`（`0..1000000`，默认 `0`）与 `limit`（默认 `64`，上限 `256`）。省略时返回前 64 条仿生定义。
- **返回值**
    - 返回分页结果表，包含 `items`（仿生插件静态定义快照数组）、`total`、`offset`、`limit`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.get -->
#### `ccb.services.bionics.get(character, uid)` {#ccbplatformbionicsapi-get}

按实例 `uid` 读取指定角色体内单个已安装仿生插件的独立状态快照；若该 `uid` 不存在则返回 `not_found` 错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `uid`（<code>integer</code>）— 角色体内已安装仿生插件实例的唯一编号（正整数 `uid`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为仿生实例快照表（包含 `uid`、`parent_uid`、`id`、`name`、`description`、`invlet`、`powered`、`active`、`activatable`、`included`、`show_sprite`、`auto_shutdown`、`charge_timer`、`incapacitated_time`、`safe_fuel_threshold`、`safe_fuel_enabled` 与 `has_weapon`）。

<!-- ccb-lua-function:CcbPlatformBionicsApi.grant -->
#### `ccb.services.bionics.grant(character, id)` {#ccbplatformbionicsapi-grant}

直接按原生游戏规则（`Character::add_bionic`）为角色授予指定类型的仿生插件，不受 `install` 接口的 256 个脚本实例上限拦截，并自动处理储能上限扩展与附带子插件。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要授予的已注册仿生插件 ID（`GameId<bionic>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed`（角色已安装插件总数是否增加）、新实例编号 `uid` 以及当前已安装总数 `count`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.install -->
#### `ccb.services.bionics.install(character, id)` {#ccbplatformbionicsapi-install}

向指定角色体内安装一项仿生插件并返回新实例的完整快照。会检查脚本层 256 个实例上限（超限返回 `limit_reached`）以及重复安装限制（不允许重复时返回 `duplicate`，被角色拒绝时返回 `rejected`）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要安装的已注册仿生插件 ID（`GameId<bionic>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为新安装的仿生插件实例完整快照表（内含分配的 `uid`）。

<!-- ccb-lua-function:CcbPlatformBionicsApi.list -->
#### `ccb.services.bionics.list(character, limit)` {#ccbplatformbionicsapi-list}

列出指定角色体内当前已安装的仿生插件实例快照（有数量上限保护），并附带角色当前储存电能与最大电能容量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `limit`（<code>integer</code>，可选）— 可选的返回实例最大条数（非负整数，默认 `128`，上限 `256`）；省略时最多返回前 128 个已安装实例。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含 `items`（仿生实例快照数组）、`total`、`returned`、`limit`、`truncated`，以及 `energy` `UnitValue` 类型的 `power` 与 `maximum_power`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.quote_limb_repairs -->
#### `ccb.services.bionics.quote_limb_repairs(character)` {#ccbplatformbionicsapi-quote_limb_repairs}

只读检查并估算指定角色全身所有主仿生义肢（带有 `BIONIC_LIMB` 或 `PARTIAL_BIONIC_LIMB` 标记的身体部位）的受损血量、咬伤/流血状态及维修参考报价（每缺失 1 点 HP 计价 20），不会实际修改角色状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含每个仿生部位明细数组 `items`（每项含 `body_part`、`before`、`after`、`maximum`、`missing`、`had_bite`、`had_bleed`）、仿生肢体总数 `limbs`、总缺失血量 `missing_hp`、参考总价 `price`、是否需要维修 `needed` 以及固定为 `false` 的 `repaired`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove -->
#### `ccb.services.bionics.remove(character, uid)` {#ccbplatformbionicsapi-remove}

按实例 `uid` 从指定角色体内卸载并移除某项仿生插件。由父插件附带生成的子插件不可单独直接移除（会返回 `included_bionic` 错误，须移除其父插件）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `uid`（<code>integer</code>）— 要移除的已安装仿生插件实例唯一编号（正整数 `uid`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含被移除实例的快照 `removed` 以及移除后角色剩余的仿生插件总数 `remaining`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove_type -->
#### `ccb.services.bionics.remove_type(character, id)` {#ccbplatformbionicsapi-remove_type}

按仿生类型 ID 查找并按原生游戏规则移除角色体内第一个匹配的仿生插件实例；若角色未安装该类型则无副作用且 `changed` 为 `false`。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移除的已注册仿生插件 ID（`GameId<bionic>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `changed`（是否实际移除了实例）以及移除后角色剩余的仿生插件总数 `count`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.repair_limbs -->
#### `ccb.services.bionics.repair_limbs(character)` {#ccbplatformbionicsapi-repair_limbs}

当角色存在受损的主仿生义肢（带有 `BIONIC_LIMB` 或 `PARTIAL_BIONIC_LIMB` 标记且缺失 HP）时，将其全部恢复至满血并一并清除这些义肢上的咬伤（`bite`）与流血（`bleed`）效果。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 结构与 `quote_limb_repairs` 相同，包含 `items`、`limbs`、`missing_hp`、`price`、`needed` 以及表示是否实际执行了修复的布尔值 `repaired`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.set_power -->
#### `ccb.services.bionics.set_power(character, power)` {#ccbplatformbionicsapi-set_power}

将指定角色当前储存的仿生电能直接设定为目标 `energy` 单位值（超过角色最大电容时由底层自动截断）。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `power`（[<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)）— 目标仿生储能量（必须是通过 `services.units.new('energy', ...)` 构造的 `energy` 类别非负 `UnitValue`，上限 `10^15` 毫焦）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含修改前电能 `before`、修改后电能 `after`、最大容量 `maximum`（均为 `energy` `UnitValue`）以及布尔值 `clamped`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.summary -->
#### `ccb.services.bionics.summary(character)` {#ccbplatformbionicsapi-summary}

无需分页遍历实例列表，快速读取指定角色已安装仿生插件的总数量、当前储存电能、最大电能容量以及是否具备储电上限。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbPlatformBionicSummary` 表（包含整数 `installed_count`、`energy` `UnitValue` 类型的 `power` 与 `maximum_power`，以及布尔值 `has_capacity`）。

### `ccb.services.activities` {#ccbplatformactivitiesapi}

<!-- ccb-lua-class:CcbPlatformActivitiesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16497</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16497)

角色持续活动与 NPC 作业调度服务模块（通过 `services.activities` 访问），用于读取角色当前活动与挂起队列（backlog）快照、指派普通计时活动或阅读/社交/教学/拾取/丢弃等专用活动、挂起与恢复活动，以及为 NPC 指派或还原日常作业。除 `snapshot` 为只读查询外，其余调度与打断接口均须在可写阶段执行，且单件物品拾取/丢弃接口会在活动入队前自动使传入的旧物品句柄失效。

**函数与方法 (20):**

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_npc_job -->
#### `ccb.services.activities.assign_npc_job(handle, job)` {#ccbplatformactivitiesapi-assign_npc_job}

为指定存活 NPC 指派一项原生日常作业或寻找坐骑任务。当 `job` 为 `"find_mount"` 且周围无可用坐骑时返回 `no_match` 错误，并在该 NPC 原本处于玩家指派活动时自动还原其任务与态度状态。仅可在可写回调阶段使用。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的 `GameHandle`（必须为 NPC，传入玩家句柄会返回错误）。
    - `job`（<code>string</code>）— 原生 NPC 作业名称字符串（1..64 字节），支持：`"find_mount"`、`"sort_loot"`、`"construction"`、`"mining"`、`"mopping"`、`"read"`、`"read_ebook"`、`"read_repeatedly"`、`"study"`、`"butcher"`、`"chop_planks"`、`"vehicle_deconstruct"`、`"vehicle_repair"`、`"chop_trees"`、`"farming"`、`"fishing"`、`"craft"`、`"disassembly"`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含 `job`、指派前后的活动快照 `before` 与 `after`、NPC 当前职责枚举字符串 `mission` 以及态度标识 `attitude`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_timed -->
#### `ccb.services.activities.assign_timed(character, id, duration, options)` {#ccbplatformactivitiesapi-assign_timed}

按原生角色规则指派一项纯时间预算型（`based_on == TIME`）的简单持续活动。若该活动需要专用原生 `activity_actor`、属于多阶段工作流（`multi_activity`），或启用了自动生理需求但未通过 `options.allow_auto_needs` 显式授权，将返回 `specialized_activity` / `not_timed_activity` 错误。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的纯时间型活动 ID（`GameId<activity>`）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 正数活动持续时长（`TimeDuration`，换算为回合数须在 `1..21474836` 范围内，以适配原生整数移动点预算）。
    - `options`（[<code>CcbTimedActivityOptions</code>](#ccbtimedactivityoptions)，可选）— 可选配置表（`CcbTimedActivityOptions`）：`allow_auto_needs` 为 `true` 时允许指派定义中开启了原生自动饮食/需求处理的活动；省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbPlatformActivityMutation` 表（包含 `changed = true` 与新活动快照 `activity`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.cancel -->
#### `ccb.services.activities.cancel(character)` {#ccbplatformactivitiesapi-cancel}

按原生清理、挂起队列（backlog）与自动恢复规则取消指定角色当前正在进行的活动。仅可在可写回调阶段使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbPlatformActivityCancellation` 表（包含布尔值 `changed` 以及包含当前活动与剩余 `backlog` 的 `CcbPlatformCharacterActivitySnapshot` 字段 `activity`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.clear_backlog -->
#### `ccb.services.activities.clear_backlog(character_handle)` {#ccbplatformactivitiesapi-clear_backlog}

清空指定角色所有已挂起等待恢复的活动队列（`backlog`），不会中断角色当前正在执行的主活动。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含被清除的挂起活动条数 `removed` 以及清空后的角色活动与队列快照 `state`（`CcbPlatformCharacterActivitySnapshot`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.dismount -->
#### `ccb.services.activities.dismount(npc_handle)` {#ccbplatformactivitiesapi-dismount}

令指定存活 NPC 从当前骑乘的坐骑上下马；若该 NPC 原本未处于骑乘状态则无副作用且 `accepted` / `changed` 均为 `false`。仅可在可写回调阶段使用。

- **参数**
    - `npc_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的 `GameHandle`（必须为 NPC）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含四个布尔字段：`accepted`（调用前是否在骑乘）、`changed`（是否成功下马）、`mounted_before` 与 `mounted_after`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_item -->
#### `ccb.services.activities.drop_item(character_handle, item_handle, quantity, placement, force_ground)` {#ccbplatformactivitiesapi-drop_item}

为指定角色调度一次将自身所持物品按指定数量丢弃到相对地图格偏移位置的活动。为防止悬垂引用，传入的 `item_handle` 会在活动正式入队前立即被标记淘汰失效。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行丢弃动作且拥有该物品的存活角色 `GameHandle`。
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 该角色身上持有的目标物品 `GameHandle`（调用成功后此句柄即被淘汰失效）。
    - `quantity`（<code>integer</code>）— 要丢弃的正整数数量（不得超过该物品当前堆叠/充能计数）。
    - `placement`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 必填的相对地图方格坐标（`origin` 为 `relative`、`scale` 为 `map_square` 的 `TripointCoord`），如脚下为相对 `(0, 0, 0)`。
    - `force_ground`（<code>boolean</code>，可选）— 可选布尔值；为 `true` 时强制丢到地面而不放入目标格的家具/载具货仓；省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbItemActivityResult` 表（包含 `quantity`、`item_uid`、固定为 `true` 的 `input_handle_retired` 以及新调度的活动快照 `activity`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_nonfavorite_items -->
#### `ccb.services.activities.drop_nonfavorite_items(npc_handle)` {#ccbplatformactivitiesapi-drop_nonfavorite_items}

扫描指定存活 NPC 身上直接穿戴/携带容器内所有未标记为收藏（`!is_favorite`）的物品，并为其指派一次原地（相对偏移 `(0, 0, 0)`）丢弃活动。若没有符合条件的非收藏物品，则不指派活动且 `accepted` 为 `false`。仅可在可写回调阶段使用。

- **参数**
    - `npc_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的 `GameHandle`（必须为 NPC）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `accepted`（是否有物品被选中入队）、选中条目数 `selected` 以及当前活动快照 `activity`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_interruption -->
#### `ccb.services.activities.offer_interruption(reason)` {#ccbplatformactivitiesapi-offer_interruption}

向当前玩家发起一次脚本干扰打断询问（原生 `cancel_activity_or_ignore_query`，干扰类型为 `eoc`）：若玩家正在远距自动移动或执行未忽略此类干扰的活动，会弹出提示供玩家选择停止活动、继续或忽略后续干扰。仅可在有活跃游戏世界的可写阶段使用。

- **参数**
    - `reason`（<code>string</code>）— 展示给玩家的打断原因提示文本（不含 NUL 字节，长度不超过 8192 字节）。
- **返回值**
    - 返回布尔值：当玩家的自动移动或当前持续活动因本次询问被实际取消时返回 `true`；若玩家当前无活动、已忽略此类干扰或选择继续活动则返回 `false`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_portal_storm_interruption -->
#### `ccb.services.activities.offer_portal_storm_interruption(message)` {#ccbplatformactivitiesapi-offer_portal_storm_interruption}

向当前玩家发起一次传送门风暴幻觉弹窗打断（原生 `portal_storm_query`）：若玩家正在远距自动移动则询问是否终止自动移动；若正在执行未忽略传送门风暴弹窗的活动，则弹出三项“是”选项的诡异提示框，并将当前活动与挂起队列标记为本轮活动不再重复弹出。仅可在有活跃游戏世界的可写阶段使用。

- **参数**
    - `message`（<code>string</code>）— 非空的传送门风暴弹窗文本（1..8192 字节且不含 NUL 字节）。
- **返回值**
    - 返回布尔值：仅当本次弹窗取消了玩家的远距自动移动时返回 `true`；普通持续活动展示弹窗并标记忽略后（或无需弹窗时）返回 `false`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_at -->
#### `ccb.services.activities.pickup_at(character_handle, target, options)` {#ccbplatformactivitiesapi-pickup_at}

在可写且存在活跃脚本回调的上下文中，打开原生拾取选择器展示目标绝对地图格上的地面与载具物品，并用选中的物品批次为指定角色调度一次拾取活动。若未选中任何物品或取消了选择，角色原有活动保持不变。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收拾取活动的玩家或 NPC 存活 `GameHandle`。
    - `target`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 传给原生拾取选择器的绝对地图方格坐标（`origin` 为 `abs`、`scale` 为 `map_square` 的 `TripointCoord`）。
    - `options`（[<code>CcbPickupAtOptions</code>](services-items.md#ccbpickupatoptions)，可选）— 可选的选择器约束表（`CcbPickupAtOptions`）：支持整数 `extra_moves_per_item`（每件额外移动点耗时，默认 `0`）、数值 `max_volume_ml`（最大可选体积毫升数，默认不限）和数值 `max_mass_g`（最大可选质量克数，默认不限）。这些选项仅约束本次选择器界面；省略时无额外容量与耗时限制。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbPickupAtResult` 表（包含布尔值 `scheduled`、选中的条目数量 `selected_count` 以及角色当前活动快照 `activity`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_item -->
#### `ccb.services.activities.pickup_item(character_handle, item_handle, quantity, autopickup)` {#ccbplatformactivitiesapi-pickup_item}

为指定角色直接调度一次拾取地图顶层单个物品（按给定数量）的活动，无需弹出交互菜单。目标物品必须位于当前活跃地图地面顶层（不能是容器内部子物品），且传入的 `item_handle` 会在活动入队前被立即淘汰失效。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行拾取动作的存活角色 `GameHandle`。
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 位于活跃地图地面顶层的物品 `GameHandle`（调用成功后此句柄即被淘汰失效）。
    - `quantity`（<code>integer</code>）— 拾取数量正整数：按充能计数的物品须在 `1..charges` 范围内，普通非充能单件物品必须为 `1`。
    - `autopickup`（<code>boolean</code>，可选）— 可选布尔值，标记该拾取活动是否按自动拾取模式运行；省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbItemActivityResult` 表（包含 `quantity`、`item_uid`、固定为 `true` 的 `input_handle_retired` 以及新调度的活动快照 `activity`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.read -->
#### `ccb.services.activities.read(character_handle, book_handle, duration, ereader_handle, continuous, learner_handle)` {#ccbplatformactivitiesapi-read}

为指定角色调度一次阅读所持书籍的活动，可选指定所使用的电子书阅读器、是否连续阅读以及实际受益的学习者角色。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行阅读动作且持有该书（及可选电子阅读器）的存活角色 `GameHandle`。
    - `book_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 该角色所持有的可读图书物品 `GameHandle`（非书籍物品会返回 `wrong_item` 错误）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 正数阅读持续时长（`TimeDuration`，换算回合数须在 `1..21474836` 范围内）。
    - `ereader_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的该角色所持电子阅读器物品 `GameHandle`；省略时不使用电子阅读器。
    - `continuous`（<code>boolean</code>，可选）— 可选布尔值，控制是否持续循环阅读直至达成学习阶段；省略时默认为 `false`。
    - `learner_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的指定学习受益者存活角色 `GameHandle`；省略时 `learner_id` 记为 `-1`（按原生默认阅读者结算）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含书籍唯一编号 `book_uid`、布尔值 `continuous`、学习者角色 ID `learner_id` 以及阅读活动快照 `activity`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.resume -->
#### `ccb.services.activities.resume(character_handle)` {#ccbplatformactivitiesapi-resume}

恢复指定角色挂起队列（`backlog`）队首的活动。要求角色当前没有正在进行的活动（否则返回 `activity_active` 错误）且挂起队列非空（否则返回 `empty_backlog` 错误）。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含布尔值 `resumed`（队首活动是否成功恢复为当前活跃活动）以及包含当前活动与剩余队列的 `state`（`CcbPlatformCharacterActivitySnapshot`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.revert_npc_job -->
#### `ccb.services.activities.revert_npc_job(handle)` {#ccbplatformactivitiesapi-revert_npc_job}

调用原生 `npc::revert_after_activity` 无条件还原指定 NPC 的职责（mission）与态度，并清空其当前活动、挂起队列（backlog）及移动目的地。即使 NPC 当前没有活跃作业也会执行完整状态复位。仅可在可写回调阶段使用。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活 NPC 的 `GameHandle`（必须为 NPC）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含固定为 `true` 的 `restored`、表示复位前是否存在活跃作业的 `changed`、复位前后活动快照 `before` 与 `after`，以及还原后的 `mission` 与 `attitude`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.snapshot -->
#### `ccb.services.activities.snapshot(character)` {#ccbplatformactivitiesapi-snapshot}

只读获取指定角色当前活动及挂起活动队列（`backlog`，最多截取前 128 项）的完整独立快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbPlatformCharacterActivitySnapshot` 表（包含 `active`、可选 `id`、`verb`、`moves_total`、`moves_left`、`interruptible`、`interruptible_with_keyboard`、`auto_resume`、`rooted`、`resumable`、`progress`、`backlog_size`、`backlog` 数组与 `backlog_truncated`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.socialize -->
#### `ccb.services.activities.socialize(character_handle, partner_handle, duration)` {#ccbplatformactivitiesapi-socialize}

为当前玩家角色（Avatar）与一名指定存活 NPC 指派一次持续社交聊天活动。原生社交活动目前要求发起者必须是玩家角色（传入 NPC 作为发起者会返回 `wrong_target` 错误）。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发起社交的玩家角色存活 `GameHandle`（必须为 Avatar）。
    - `partner_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 参与聊天的目标存活 NPC `GameHandle`（必须为 NPC）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 正数社交持续时长（`TimeDuration`，换算回合数须在 `1..21474836` 范围内）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含社交对象 NPC 的数值编号 `partner_id` 以及新指派的活动快照 `activity`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.start_training -->
#### `ccb.services.activities.start_training(teacher_handle, trainee_handles, subject_id, duration)` {#ccbplatformactivitiesapi-start_training}

同时为一名老师角色与 1..64 名互不重复的学生角色指派教学与受训活动，支持传授技能、武术流派、法术或专长。若同步回调在指派过程中篡改了老师的教学活动，会返回 `assignment_rejected` 错误。仅可在可写回调阶段使用。

- **参数**
    - `teacher_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 担任授课老师的存活角色 `GameHandle`。
    - `trainee_handles`（<code>table</code>）— 由 `1..64` 个存活角色 `GameHandle` 组成的稠密数组；所有学生句柄必须互不重复且不能包含老师本人。
    - `subject_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要传授的已注册科目 `GameId`，其类别必须为 `"skill"`、`"martial_art"`、`"spell"` 或 `"proficiency"` 之一。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 正数教学持续时长（`TimeDuration`，换算回合数须在 `1..21474836` 范围内）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含 `subject`（科目 `GameId`）、老师的 `CcbPlatformCharacterActivitySnapshot` 快照 `teacher` 以及按入参顺序排列的学生 `CcbPlatformCharacterActivitySnapshot` 数组 `trainees`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.suspend -->
#### `ccb.services.activities.suspend(character_handle)` {#ccbplatformactivitiesapi-suspend}

将指定角色当前正在进行的可恢复活动挂起到 `backlog` 队列中。若角色当前没有活动则返回 `no_activity` 错误；若当前活动不支持恢复（`!can_resume()`）则返回 `not_resumable` 错误。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含被挂起活动的 `GameId<activity>` 字段 `suspended` 以及挂起后的角色活动与队列快照 `state`（`CcbPlatformCharacterActivitySnapshot`）。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.target_practice -->
#### `ccb.services.activities.target_practice(character_handle)` {#ccbplatformactivitiesapi-target_practice}

为指定存活角色指派一次原生射击打靶练习活动（`target_practice_activity_actor`）。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为指派后的当前活动快照 `CcbPlatformActivitySnapshot`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.wait_for_npc -->
#### `ccb.services.activities.wait_for_npc(character_handle, npc_handle, duration)` {#ccbplatformactivitiesapi-wait_for_npc}

为指定存活角色指派一次原地等待特定 NPC 持续给定时间的活动（`wait_npc_activity_actor`）。仅可在可写回调阶段使用。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行等待动作的存活角色 `GameHandle`。
    - `npc_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被等待的目标存活 NPC `GameHandle`（必须为 NPC）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 正数等待持续时长（`TimeDuration`，换算回合数须在 `1..21474836` 范围内）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 包含被等待 NPC 的数值编号 `npc_id` 以及新指派的活动快照 `activity`。

### `ccb.services.progression` {#ccbplatformprogressionapi}

<!-- ccb-lua-class:CcbPlatformProgressionApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20111)

角色随机缺失成长项抽取与授予服务模块（通过 `services.progression` 访问），用于从给定的同类型候选池（变异、法术、配方或仿生插件）中筛出角色尚未拥有的条目，并消耗原生全局游戏随机数抽取其中一项立即授予角色。常用于任务盲盒奖励、随机奇遇解锁等脚本逻辑，仅可在可写运行时回调中使用。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformProgressionApi.grant_random_missing -->
#### `ccb.services.progression.grant_random_missing(character, kind, ids)` {#ccbplatformprogressionapi-grant_random_missing}

按原生对话 `talker` 的拥有判定从候选列表中筛出角色尚未持有的成长项（对于 `"recipe"` 仅检查已永久习得的配方，忽略仅靠身边书籍临时可做的配方），使用原生全局游戏 RNG 等权重随机抽取其中一项并立即授予（变异调用 `set_mutation`，法术设为 1 级，配方调用 `learn_recipe`，仿生调用 `add_bionic`）。若全部候选均已拥有，则不消耗随机数并返回 `granted = false`；否则即使只剩 1 个缺失项也会固定消耗一次原生随机抽取。仅可在可写运行时回调中使用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收成长奖励的存活角色 `GameHandle`。
    - `kind`（<code>CcbProgressionKind</code>）— 成长项类别字符串（`CcbProgressionKind`），必须为 `"mutation"`、`"spell"`、`"recipe"` 或 `"bionic"` 之一。
    - `ids`（<code>GameId[]</code>）— 由 `1..64` 个与 `kind` 同类别的已注册 `GameId` 组成的稠密有序数组（每个 ID 值不超过 256 字节）；数组中重复出现的同一 ID 会作为独立候选行保留，从而获得成倍的抽取权重。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbProgressionGrantMissingResult` 表：当成功抽取并授予缺失项时 `granted` 为 `true`，且附带被选中的 `id`（`GameId`）与本地化显示名 `name`；当候选全部已拥有时 `granted` 为 `false`（`id` 与 `name` 为 `nil`）。

### `ccb.services.achievements` {#ccbplatformachievementsapi}

<!-- ccb-lua-class:CcbPlatformAchievementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18749</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18749) · **继承:** [<code>CcbAchievementsApi</code>](#ccbachievementsapi)

平台成就追踪扩展服务模块（通过 `services.achievements` 访问，继承基础成就定义查询与手动上报能力），提供在当前存档中按原生游戏奖励语义直接完成任意待达成成就的快捷接口。仅可在已有活跃游戏世界的可写运行时回调中使用。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformAchievementsApi.complete -->
#### `ccb.services.achievements.complete(id)` {#ccbplatformachievementsapi-complete}

按原生游戏内达成奖励语义，将当前存档中处于有效追踪且待完成（`pending`）状态的指定成就直接标记为已完成（不局限于 `is_manually_given` 手动成就）。若该成就不在本局有效成就列表中，或此前已完成/已失败，则不会重复变更状态。仅可在有活跃游戏世界的可写运行时回调中使用。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要标记完成的已注册成就 ID（`GameId<achievement>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，仅当本次调用实际将该成就从 `pending` 推进为 `completed` 时为 `true`，否则为 `false`。

### `ccb.services.statistics` {#ccbstatisticsapi}

<!-- ccb-lua-class:CcbStatisticsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16366)

提供对游戏统计追踪器（`stats_tracker`）的只读查询接口，涵盖事件统计定义与实时累计值、事件变换（`event_transformation`）、原生事件类型历史分桶以及得分项（`score`）。Mod 作者在读取玩家击杀数、存活指标、特定原生事件发生次数或自定义统计进度时使用本模块。静态定义与事件类型目录可在任意允许读取的阶段查询，而实时统计值、事件历史分桶与得分快照则要求当前存在活跃世界。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbStatisticsApi.definition -->
#### `ccb.services.statistics.definition(id)` {#ccbstatisticsapi-definition}

读取单个已注册事件统计项的静态定义快照，包含本地化描述、值类型、单调性（`constant`/`increasing`/`decreasing`/`unknown`）及来源 Mod 列表。无需活跃世界即可在只读阶段安全查询；若传入的 ID 类型或注册项无效会直接抛出参数异常。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标事件统计项的强类型 ID。注意底层注册表校验的 `GameId` 种类名为 `event_statistic`（即通过 `services.types.id('event_statistic', ...)` 构造的有效 ID，而非 `'statistic'`）。
- **返回值**
    - 返回脱离底层引用的统计定义快照表，包含 `id`、`description`、`type`、`monotonicity`、`loaded` 与 `sources`。

<!-- ccb-lua-function:CcbStatisticsApi.definitions -->
#### `ccb.services.statistics.definitions(options)` {#ccbstatisticsapi-definitions}

按 ID 字典序分页列出所有已注册的事件统计项静态定义。支持按子串不区分大小写地同时匹配统计项 ID 或当前语言的本地化描述文本。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 可选的分页与筛选表 `CcbStatisticsQueryOptions`：`offset` 为非负起始偏移（`0..1000000`，默认 `0`）；`limit` 为单页条数上限（默认 `64`，最大截断至 `256`）；`query` 为最多 128 字节的关键词子串，省略时返回全部定义。
- **返回值**
    - 返回分页结果表，包含 `items`（统计定义快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbStatisticsApi.event -->
#### `ccb.services.statistics.event(name, options)` {#ccbstatisticsapi-event}

读取当前活跃世界中某一种原生事件类型的完整分桶历史统计，包括每组不同事件参数组合的发生次数、首次时间点与最近时间点。注意本接口不支持 `options.query` 子串过滤（传入非空 `query` 会抛出参数异常），且要求存在活跃世界。

- **参数**
    - `name`（<code>string</code>）— 已注册的原生 `event_type` 枚举名称字符串（未识别的事件名会抛出参数异常）。
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 可选的分页配置表，仅支持用 `offset`（`0..1000000`，默认 `0`）和 `limit`（默认 `64`，最大 `256`）对返回的事件参数分桶列表分页；不可传入非空 `query`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `name`、`fields`、`count` 以及分桶历史页 `events`（含 `event_count` 与每桶的 `count`、`first`、`last`、`data`）。

<!-- ccb-lua-function:CcbStatisticsApi.event_types -->
#### `ccb.services.statistics.event_types(options)` {#ccbstatisticsapi-event_types}

分页列出引擎内置的所有原生事件类型（`event_type`）描述符及其携带的参数结构。若当前存在活跃世界，每个条目还会附带本局已记录的该类事件总发生次数 `count`（无活跃世界时 `count` 为 `0`）。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 可选的分页与筛选表 `CcbStatisticsQueryOptions`：支持 `offset`（默认 `0`）、`limit`（默认 `64`，最大 `256`）以及按原生事件类型名称子串不区分大小写筛选的 `query`（最多 128 字节）；省略时从头列出。
- **返回值**
    - 返回分页结果表，包含 `items`、`offset`、`limit`、`total`、`returned` 与 `has_more`；每项含事件名 `name`、参数规格数组 `fields`（`{ name, type }`）及累计次数 `count`。

<!-- ccb-lua-function:CcbStatisticsApi.score -->
#### `ccb.services.statistics.score(id)` {#ccbstatisticsapi-score}

读取当前活跃世界中单个指定得分项（`score`）的实时描述、计算值与有效性快照。要求当前存在活跃世界，否则返回 `unavailable` 错误结果。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<score>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为脱离底层引用的得分快照表（含 `id`、`description`、`value`、`valid`、`loaded` 与 `sources`）。

<!-- ccb-lua-function:CcbStatisticsApi.scores -->
#### `ccb.services.statistics.scores(options)` {#ccbstatisticsapi-scores}

按 ID 字典序分页读取当前活跃世界中所有已注册得分项（`score`）的实时描述、数值及当前有效性状态。要求当前存在活跃世界，否则返回 `unavailable` 错误结果。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 可选的分页与筛选表 `CcbStatisticsQueryOptions`：支持 `offset`（默认 `0`）、`limit`（默认 `64`，最大 `256`）以及按得分项 ID 子串不区分大小写过滤的 `query`（最多 128 字节）；省略时返回默认首屏。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为分页表，其中 `items` 每项包含 `id`、格式化后的 `description`、变体值 `value`、在当前对局是否有效的布尔值 `valid`、`loaded` 与 `sources`。

<!-- ccb-lua-function:CcbStatisticsApi.transformation -->
#### `ccb.services.statistics.transformation(id, options)` {#ccbstatisticsapi-transformation}

查询当前活跃世界中单个事件变换的定义详情及其变换后产生的事件多重集（分桶计数与首末发生时间）。要求当前存在活跃世界，否则返回 `unavailable` 错误结果。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<event_transformation>`。
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 可选的分页表 `CcbStatisticsQueryOptions`，用于控制返回快照内 `events` 分桶列表的 `offset`（默认 `0`）与 `limit`（默认 `64`，最大 `256`）；省略时使用默认分页。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为事件变换快照表，除定义信息外还包含 `events`（含总计 `event_count` 及每个分桶的 `count`、`first`、`last` 时间点与 `data` 键值表）。

<!-- ccb-lua-function:CcbStatisticsApi.transformations -->
#### `ccb.services.statistics.transformations(options)` {#ccbstatisticsapi-transformations}

按 ID 字典序分页查询已注册的事件变换（`event_transformation`）静态定义，包括其输出结构、单调性与来源 Mod。可在无活跃世界的只读阶段安全使用。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 可选的分页与筛选表 `CcbStatisticsQueryOptions`：支持 `offset`（`0..1000000`，默认 `0`）、`limit`（默认 `64`，最大 `256`）以及按事件变换 ID 子串不区分大小写匹配的 `query`（最多 128 字节）；省略时返回默认首屏。
- **返回值**
    - 返回分页结果表，包含 `items`、`offset`、`limit`、`total`、`returned` 与 `has_more`；每个条目包含 `id`、`monotonicity`、`loaded`、`sources` 与输出列描述页 `fields`。

<!-- ccb-lua-function:CcbStatisticsApi.value -->
#### `ccb.services.statistics.value(id)` {#ccbstatisticsapi-value}

查询当前活跃世界中指定单个事件统计项的定义及其最新实时值快照。要求当前存在活跃世界，否则返回 `unavailable` 错误结果。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标事件统计项的有效强类型 ID（运行时底层种类名为 `event_statistic`，即 `GameId<event_statistic>`）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为脱离底层引用的统计快照表，包含定义属性及封装了实时数值/文本/坐标的 `value` 变体表。

<!-- ccb-lua-function:CcbStatisticsApi.values -->
#### `ccb.services.statistics.values(options)` {#ccbstatisticsapi-values}

按 ID 字典序分页查询当前活跃世界中各事件统计项的定义及其最新累计值。若当前不存在活跃世界，不会抛出异常，而是返回错误码为 `unavailable` 的 `CcbResult`。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 可选的分页与筛选表 `CcbStatisticsQueryOptions`：支持 `offset`（默认 `0`）、`limit`（默认 `64`，最大 `256`）以及匹配统计项 ID 或本地化描述的 `query` 子串（最多 128 字节）；省略时从头按默认页大小返回。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为分页表（含 `items`、`offset`、`limit`、`total`、`returned`、`has_more`），其中每项除定义信息外还带有含 `type`、`raw`、`valid`、`value` 的变体值快照。

### `CcbAchievementsApi` {#ccbachievementsapi}

<!-- ccb-lua-class:CcbAchievementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18717</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18717)

管理成就与行为准则（conduct）的静态定义检索、存档实时完成状态读取，以及手动成就的上报与重置。Mod 作者可用它查询玩家当前的成就进度、全局开关本局游戏的成就追踪，或在自定义剧情节点触发标记为手动授予（`manually_given`）的成就。注意 `report` 与 `reset` 仅对手动授予型成就生效，普通由事件统计自动判定的成就会返回 `not_manual` 错误。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbAchievementsApi.definition -->
#### `CcbAchievementsApi.definition(id)` {#ccbachievementsapi-definition}

读取单个已注册成就或行为准则的静态定义快照，包含本地化名称与说明、是否为行为准则（`conduct`）、是否为手动授予（`manually_given`）、条件数量、前置隐藏依赖及时间限制。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<achievement>`。
- **返回值**
    - 返回脱离底层引用的成就定义快照表，包含 `id`、`name`、`description`、`conduct`、`manually_given`、`requirements`、`loaded`、`hidden_by`、`sources` 与可选的 `time_constraint`。

<!-- ccb-lua-function:CcbAchievementsApi.definitions -->
#### `CcbAchievementsApi.definitions(options)` {#ccbachievementsapi-definitions}

按 ID 字典序分页查询已注册的成就静态定义目录。注意静态定义查询仅支持静态属性筛选，不能传入依赖实时存档的 `completion` 或 `valid` 过滤项，否则会抛出参数异常。

- **参数**
    - `options`（[<code>CcbAchievementQueryOptions</code>](#ccbachievementqueryoptions)，可选）— 可选的查询表 `CcbAchievementQueryOptions`：支持 `offset`（`0..1000000`，默认 `0`）、`limit`（默认 `64`，最大 `256`）、同时匹配 ID 或本地化名称的 `query`（最多 128 字节）、按行为准则筛选的 `conduct`（布尔值）以及按手动授予筛选的 `manually_given`（布尔值）；请勿在此接口传入 `completion` 或 `valid`。
- **返回值**
    - 返回分页结果表，包含 `items`（成就定义快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbAchievementsApi.get -->
#### `CcbAchievementsApi.get(id)` {#ccbachievementsapi-get}

读取当前活跃世界中单个成就的实时完成状态、隐藏状态与界面进度文本快照。要求当前存在活跃世界，否则返回 `unavailable` 错误结果。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<achievement>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为脱离底层引用的实时成就状态快照表（含定义信息及 `valid`、`completion`、`pending`、`completed`、`failed`、`hidden`、`ui_text`）。

<!-- ccb-lua-function:CcbAchievementsApi.list -->
#### `CcbAchievementsApi.list(options)` {#ccbachievementsapi-list}

按 ID 字典序分页读取当前活跃世界中所有成就的实时追踪状态，并附带当前存档的成就追踪总开关状态。支持按实时完成度（`pending`/`completed`/`failed`）以及在当前存档是否有效（`valid`）进行过滤。

- **参数**
    - `options`（[<code>CcbAchievementQueryOptions</code>](#ccbachievementqueryoptions)，可选）— 可选的查询表 `CcbAchievementQueryOptions`：支持 `offset`（默认 `0`）、`limit`（默认 `64`，最大 `256`）、`query`（匹配 ID 或名称）、`conduct`（布尔值）、`manually_given`（布尔值）、`completion`（`'pending'`/`'completed'`/`'failed'`）与 `valid`（布尔值）；省略时不过滤并返回首屏。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为包含 `enabled`（当前是否开启成就追踪）、`items`、`offset`、`limit`、`total`、`returned`、`has_more` 的分页表，每项包含定义信息与 `valid`、`completion`、`pending`、`completed`、`failed`、`hidden`、`ui_text`。

<!-- ccb-lua-function:CcbAchievementsApi.report -->
#### `CcbAchievementsApi.report(id, completion)` {#ccbachievementsapi-report}

上报一个手动授予型（`manually_given`）成就为已完成或已失败。若目标成就并非手动授予型、开局时不存在于本存档，或当前已不处于 `pending` 待定状态，会分别返回 `not_manual`、`not_active` 或 `not_pending` 错误。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册且标记为手动授予的有效 `GameId<achievement>`。
    - `completion`（<code>string</code>）— 要上报的结算状态字符串，仅接受 `'completed'`（完成）或 `'failed'`（失败），传入其他字符串会抛出参数异常。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为更新后的该成就实时状态快照表。

<!-- ccb-lua-function:CcbAchievementsApi.reset -->
#### `CcbAchievementsApi.reset(id)` {#ccbachievementsapi-reset}

将当前活跃世界中一个手动授予型（`manually_given`）成就重置回未结算的初始追踪状态。非手动授予型成就会返回 `not_manual` 错误，未在本局生效的成就会返回 `reset_failed` 错误。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册且标记为手动授予的有效 `GameId<achievement>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `before`（旧状态字符串）、`after`（新状态字符串）、`changed`（是否变化）以及更新后的实时状态快照 `achievement`。

<!-- ccb-lua-function:CcbAchievementsApi.set_enabled -->
#### `CcbAchievementsApi.set_enabled(enabled)` {#ccbachievementsapi-set_enabled}

启用或禁用当前活跃世界的成就追踪系统。只能在允许写入的运行时回调中调用，并返回修改前后的启用状态。

- **参数**
    - `enabled`（<code>boolean</code>）— `true` 表示启用本局成就追踪，`false` 表示停用成就追踪。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为包含 `before`（修改前布尔状态）、`after`（修改后布尔状态）和 `changed`（状态是否改变）的表。

### `CcbBionicsApi` {#ccbbionicsapi}

<!-- ccb-lua-class:CcbBionicsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19051</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19051)

提供生化插件（CBM）的静态定义快照查询、角色插件数量与能量池概览，以及按插件类型检查、直接授予和移除的能力。Mod 作者在发放改造奖励、检查角色是否装有特定插件、读取储电容量或按类型卸载首个匹配插件时使用本模块。所有针对角色实例的接口都必须传入精确的存活角色句柄（玩家化身或 NPC），不会隐式回退到当前玩家。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbBionicsApi.definition -->
#### `CcbBionicsApi.definition(bionic)` {#ccbbionicsapi-definition}

读取单个已注册生化插件（CBM）的完整静态定义快照，包括本地化名称与描述、激活/维持/触发能耗、储电容量、占用部位、累赘度、抗性防护、冲突变异以及附带习得的武术或法术。

- **参数**
    - `bionic`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<bionic>`。
- **返回值**
    - 返回脱离底层引用的 `CcbBionicDefinition` 快照表（含 `id`、`name`、`description`、`power`、各类激活标志位、关联关系分页与部位防护表）。

<!-- ccb-lua-function:CcbBionicsApi.grant -->
#### `CcbBionicsApi.grant(character, bionic)` {#ccbbionicsapi-grant}

直接按引擎原生 `Character::add_bionic` 规则向指定角色授予一个生化插件，自动处理纯扩容电池插件、随附子插件以及重复安装限制。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收插件的精确存活角色句柄（玩家化身或 NPC）。
    - `bionic`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要授予的有效已注册 `GameId<bionic>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `changed`（已安装插件实例总数是否发生改变）、`uid`（新插件实例的无符号整数 UID；仅增加电量上限等未生成独立槽位的情形为 `0`）以及 `count`（操作后的插件总实例数）。

<!-- ccb-lua-function:CcbBionicsApi.has -->
#### `CcbBionicsApi.has(character, bionic)` {#ccbbionicsapi-has}

检查指定角色当前是否已安装某一种具体的生化插件类型。必须传入具体已注册的插件 ID（不支持 `'ANY'` 通配符；若只想判断是否装有任何插件，请改查 `summary` 的 `installed_count`）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确的存活角色句柄（玩家化身或 NPC）。
    - `bionic`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要检查的具体已注册 `GameId<bionic>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，已安装该类型插件时为 `true`。

<!-- ccb-lua-function:CcbBionicsApi.remove_type -->
#### `CcbBionicsApi.remove_type(character, bionic)` {#ccbbionicsapi-remove_type}

按插件类型查找并移除指定角色身上第一个匹配的已安装生化插件实例。若角色当前并未安装该类型的插件，调用仍会安全成功并将 `changed` 置为 `false`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要移除插件的精确存活角色句柄（玩家化身或 NPC）。
    - `bionic`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移除的有效已注册 `GameId<bionic>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含布尔值 `changed`（是否实际移除了实例）和整数 `count`（移除后剩余的插件总实例数）。

<!-- ccb-lua-function:CcbBionicsApi.summary -->
#### `CcbBionicsApi.summary(character)` {#ccbbionicsapi-summary}

独立读取指定角色当前的已安装插件总数、当前储电量、储电上限以及是否拥有任何储电容量，无需拉取完整的已安装实例分页。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确的存活角色句柄（玩家化身或 NPC）；传入怪物或失效句柄会返回错误结果。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含整数 `installed_count`、能量单位值 `power` 与 `maximum_power`（`UnitValue`，底层基准为毫焦 `millijoule`）以及布尔值 `has_capacity`。

### `CcbMoraleApi` {#ccbmoraleapi}

<!-- ccb-lua-class:CcbMoraleApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19028)

用于向指定角色添加或移除士气（心情）修正条目，完整保留引擎原生的同类型叠加、上限截断与随时间衰减机制。Mod 作者在编写剧情奖惩、对话情绪反馈、环境氛围影响或自定义交互引起的心情变化时使用本模块。调用时必须显式传入存活角色句柄（玩家化身或 NPC）与有效的 `GameId<morale>`。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbMoraleApi.add -->
#### `CcbMoraleApi.add(character, morale, bonus, max_bonus, options)` {#ccbmoraleapi-add}

按引擎原生的叠加、上限与衰减规则为指定角色添加一条士气（心情）修正。正数提升士气，负数降低士气，返回该士气类型在本次操作前后的净加成值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色句柄（玩家化身或 NPC）。
    - `morale`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效士气类型 `GameId<morale>`。
    - `bonus`（<code>integer</code>）— 单次施加的士气加减值（32 位有符号整数，正为增益、负为减益）。
    - `max_bonus`（<code>integer</code>）— 同类型多次叠加时的士气封顶值（32 位有符号整数；传 `0` 时遵循引擎原生无额外封顶或默认叠加规则）。
    - `options`（[<code>CcbMoraleAddOptions</code>](#ccbmoraleaddoptions)，可选）— 可选的时间与封顶配置表 `CcbMoraleAddOptions`：`duration` 为总持续时长（非负 `TimeDuration`，默认 1 小时）；`decay_start` 为开始衰减前的满额保持时长（非负 `TimeDuration`，默认 30 分钟）；`capped` 为是否严格按上限截断单次加成（布尔值，默认 `false`）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含该士气类型修改前的净值 `before`、修改后的净值 `after` 以及两者是否不同的布尔值 `changed`。

<!-- ccb-lua-function:CcbMoraleApi.remove -->
#### `CcbMoraleApi.remove(character, morale)` {#ccbmoraleapi-remove}

移除指定角色身上某一种士气类型的全部修正条目。若角色当前不存在该类型的士气修正，重复移除不会报错，仅返回 `changed = false`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色句柄（玩家化身或 NPC）。
    - `morale`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要清除的有效已注册士气类型 `GameId<morale>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含移除前该类型的净士气值 `before`、移除后的净士气值 `after` 以及是否发生变化的 `changed`。

## 参数与返回值结构表 (89)

#### `CcbAchievementQueryOptions` {#ccbachievementqueryoptions}

<!-- ccb-lua-class:CcbAchievementQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18708</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18708)

配置ccb 成就查询时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |
| <code>conduct?</code> | <code>boolean</code> | 是否开启行为准则。 |
| <code>manually_given?</code> | <code>boolean</code> | 是否开启`manually_given`。 |
| <code>completion?</code> | <code>string</code> | `completion`的名称或 ID。 |
| <code>valid?</code> | <code>boolean</code> | 控制是否有效。 |

#### `CcbAddictionQueryOptions` {#ccbaddictionqueryoptions}

<!-- ccb-lua-class:CcbAddictionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16220</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16220)

配置ccb 成瘾查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbAddictionSetAdjustments` {#ccbaddictionsetadjustments}

<!-- ccb-lua-class:CcbAddictionSetAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16225</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16225)

用于描述成瘾设置调整的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>intensity?</code> | <code>integer</code> | 强度的数值。 |
| <code>sated?</code> | <code>integer</code> | `sated`的数值。 |

#### `CcbBionicConfigureOptions` {#ccbbionicconfigureoptions}

<!-- ccb-lua-class:CcbBionicConfigureOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19674</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19674)

配置ccb 仿生插件 configure时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>auto_shutdown?</code> | <code>boolean</code> | 是否开启自动 shutdown。 |
| <code>safe_fuel_threshold?</code> | <code>number</code> | 安全燃料阈值（数值）。 |
| <code>show_sprite?</code> | <code>boolean</code> | 是否开启show 贴图。 |

#### `CcbBionicDefinition` {#ccbbionicdefinition}

<!-- ccb-lua-class:CcbBionicDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19048)

ccb 仿生插件构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

#### `CcbBionicDefinitionQueryOptions` {#ccbbionicdefinitionqueryoptions}

<!-- ccb-lua-class:CcbBionicDefinitionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19669)

配置ccb 仿生插件定义查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbBodyPartIdResult` {#ccbbodypartidresult}

<!-- ccb-lua-class:CcbBodyPartIdResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14578</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14578) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 身体部件 ID的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>GameId&#124;nil</code> | 操作成功时返回的具体结果数据。 |

#### `CcbBodyPartsResult` {#ccbbodypartsresult}

<!-- ccb-lua-class:CcbBodyPartsResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14581) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 身体部件的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>GameId[]&#124;nil</code> | 操作成功时返回的具体结果数据。 |

#### `CcbCharacterActivityStateSnapshot` {#ccbcharacteractivitystatesnapshot}

<!-- ccb-lua-class:CcbCharacterActivityStateSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20354)

ccb 角色活动状态的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | 当前是否处于启用状态。 |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>level_index</code> | <code>integer</code> | 等级索引的数值。 |

#### `CcbCharacterAdjustmentResult` {#ccbcharacteradjustmentresult}

<!-- ccb-lua-class:CcbCharacterAdjustmentResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14648) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色调整的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterAdjustmentValue</code>](#ccbcharacteradjustmentvalue) | 操作成功时返回的具体结果数据。 |

#### `CcbCharacterAdjustmentValue` {#ccbcharacteradjustmentvalue}

<!-- ccb-lua-class:CcbCharacterAdjustmentValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14644)

用于描述角色调整值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before</code> | [<code>CcbCharacterMutableState</code>](#ccbcharactermutablestate) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbCharacterMutableState</code>](#ccbcharactermutablestate) | 对应之后的配置项。 |

#### `CcbCharacterAdjustments` {#ccbcharacteradjustments}

<!-- ccb-lua-class:CcbCharacterAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14631)

用于描述角色调整的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>moves?</code> | <code>integer</code> | 耗时的数值。 |
| <code>pain?</code> | <code>integer</code> | 疼痛的数值。 |
| <code>stamina?</code> | <code>integer</code> | 耐力的数值。 |
| <code>hunger?</code> | <code>integer</code> | 饥饿的数值。 |
| <code>thirst?</code> | <code>integer</code> | 口渴的数值。 |
| <code>sleepiness?</code> | <code>integer</code> | 困倦度的数值。 |
| <code>focus?</code> | <code>integer</code> | 专注的数值。 |
| <code>radiation?</code> | <code>integer</code> | 辐射的数值。 |
| <code>painkiller?</code> | <code>integer</code> | `painkiller`的数值。 |
| <code>stored_kcal?</code> | <code>integer</code> | stored 千卡的数值。 |
| <code>cash?</code> | <code>integer</code> | `cash`的数值。 |

#### `CcbCharacterAttackOptions` {#ccbcharacterattackoptions}

<!-- ccb-lua-class:CcbCharacterAttackOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14921)

配置ccb 角色攻击时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allow_special?</code> | <code>boolean</code> | 控制允许特殊。 |
| <code>allow_unarmed?</code> | <code>boolean</code> | 控制允许 unarmed。 |
| <code>forced_movecost?</code> | <code>integer</code> | `forced_movecost`的数值。 |

#### `CcbCharacterAttributeMutation` {#ccbcharacterattributemutation}

<!-- ccb-lua-class:CcbCharacterAttributeMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14961</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14961)

用于描述角色属性突变的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strength_base?</code> | <code>integer</code> | 强度基础的数值。 |
| <code>dexterity_base?</code> | <code>integer</code> | 敏捷基础的数值。 |
| <code>intelligence_base?</code> | <code>integer</code> | 智力基础的数值。 |
| <code>perception_base?</code> | <code>integer</code> | 感知基础的数值。 |
| <code>strength_bonus?</code> | <code>integer</code> | 强度加成的数值。 |
| <code>dexterity_bonus?</code> | <code>integer</code> | 敏捷加成的数值。 |
| <code>intelligence_bonus?</code> | <code>integer</code> | 智力加成的数值。 |
| <code>perception_bonus?</code> | <code>integer</code> | 感知加成的数值。 |

#### `CcbCharacterAttributesSnapshot` {#ccbcharacterattributessnapshot}

<!-- ccb-lua-class:CcbCharacterAttributesSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20454</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20454)

ccb 角色属性的只读状态快照。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strength</code> | <code>integer</code> | 强度的数值。 |
| <code>dexterity</code> | <code>integer</code> | 敏捷的数值。 |
| <code>perception</code> | <code>integer</code> | 感知的数值。 |
| <code>intelligence</code> | <code>integer</code> | 智力的数值。 |
| <code>strength_base</code> | <code>integer</code> | 强度基础的数值。 |
| <code>dexterity_base</code> | <code>integer</code> | 敏捷基础的数值。 |
| <code>perception_base</code> | <code>integer</code> | 感知基础的数值。 |
| <code>intelligence_base</code> | <code>integer</code> | 智力基础的数值。 |
| <code>strength_bonus</code> | <code>integer</code> | 强度加成的数值。 |
| <code>dexterity_bonus</code> | <code>integer</code> | 敏捷加成的数值。 |
| <code>perception_bonus</code> | <code>integer</code> | 感知加成的数值。 |
| <code>intelligence_bonus</code> | <code>integer</code> | 智力加成的数值。 |

#### `CcbCharacterBodyPartChoiceOptions` {#ccbcharacterbodypartchoiceoptions}

<!-- ccb-lua-class:CcbCharacterBodyPartChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14951)

配置ccb 角色身体部件选项时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | 标题的名称或 ID。 |
| <code>source?</code> | <code>string</code> | 来源的名称或 ID。 |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 目标身体部位 ID。 |
| <code>wounded?</code> | <code>boolean</code> | 是否开启`wounded`。 |
| <code>types?</code> | <code>string[]</code> | 类型列表。 |
| <code>exclude_types?</code> | <code>string[]</code> | exclude 类型列表。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |
| <code>exclude_flags?</code> | <code>string[]</code> | exclude 标记列表。 |

#### `CcbCharacterBodyPartPickOptions` {#ccbcharacterbodypartpickoptions}

<!-- ccb-lua-class:CcbCharacterBodyPartPickOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14754</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14754)

配置ccb 角色身体部件 pick时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>wounded?</code> | <code>boolean</code> | 是否开启`wounded`。 |
| <code>types?</code> | <code>string[]</code> | 类型列表。 |
| <code>exclude_types?</code> | <code>string[]</code> | exclude 类型列表。 |
| <code>flags?</code> | <code>string[]</code> | 标志列表。 |
| <code>exclude_flags?</code> | <code>string[]</code> | exclude 标记列表。 |
| <code>title?</code> | <code>string</code> | 标题的名称或 ID。 |
| <code>allow_cancel?</code> | <code>boolean</code> | 控制允许取消。 |

#### `CcbCharacterCarryingSnapshot` {#ccbcharactercarryingsnapshot}

<!-- ccb-lua-class:CcbCharacterCarryingSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20400)

ccb 角色 carrying的只读状态快照。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>weight_grams</code> | <code>integer</code> | 重量 grams的数值。 |
| <code>weight_capacity_grams</code> | <code>integer</code> | 重量容量 grams的数值。 |
| <code>free_weight_capacity_grams</code> | <code>integer</code> | free 重量容量 grams的数值。 |
| <code>volume_ml</code> | <code>integer</code> | 体积毫升的数值。 |

#### `CcbCharacterCastSpellOptions` {#ccbcharactercastspelloptions}

<!-- ccb-lua-class:CcbCharacterCastSpellOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15087</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15087)

配置ccb 角色施放法术时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hit_self?</code> | <code>boolean</code> | 是否开启命中 self。 |
| <code>min_level?</code> | <code>integer</code> | 最小等级的数值。 |
| <code>max_level?</code> | <code>integer</code> | 最大等级的数值。 |
| <code>message?</code> | <code>string</code> | 面向读者的说明文字。 |
| <code>npc_message?</code> | <code>string</code> | NPC 消息的名称或 ID。 |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |
| <code>targeted?</code> | <code>boolean</code> | 是否开启`targeted`。 |

#### `CcbCharacterCombatSnapshot` {#ccbcharactercombatsnapshot}

<!-- ccb-lua-class:CcbCharacterCombatSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20362</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20362)

ccb 角色战斗的只读状态快照。

**字段 (13):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>dodge</code> | <code>number</code> | 闪避的数值。 |
| <code>dodge_base</code> | <code>number</code> | 闪避基础的数值。 |
| <code>hit</code> | <code>number</code> | 命中的数值。 |
| <code>hit_base</code> | <code>number</code> | 命中基础的数值。 |
| <code>melee</code> | <code>number</code> | 近战的数值。 |
| <code>blocks_left</code> | <code>integer</code> | `blocks_left`的数值。 |
| <code>dodges_left</code> | <code>integer</code> | `dodges_left`的数值。 |
| <code>working_arms</code> | <code>integer</code> | `working_arms`的数值。 |
| <code>working_legs</code> | <code>integer</code> | `working_legs`的数值。 |
| <code>attack_speed</code> | <code>integer</code> | 攻击速度的数值。 |
| <code>artifact_resonance</code> | <code>number</code> | 神器 resonance的数值。 |
| <code>ugliness</code> | <code>integer</code> | `ugliness`的数值。 |
| <code>vision_range</code> | <code>integer</code> | 视野范围的数值。 |

#### `CcbCharacterCountNearbyOptions` {#ccbcharactercountnearbyoptions}

<!-- ccb-lua-class:CcbCharacterCountNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14946</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14946)

配置ccb 角色数量附近时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;allies&#x27;&#124;&#x27;enemies&#x27;</code> | 对应态度的配置项。 |
| <code>allow_hallucinations?</code> | <code>boolean</code> | 控制允许幻觉。 |

#### `CcbCharacterDamageOptions` {#ccbcharacterdamageoptions}

<!-- ccb-lua-class:CcbCharacterDamageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14656</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14656)

配置ccb 角色伤害时传入的选项表。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 目标身体部位 ID。 |
| <code>armor_penetration?</code> | <code>number</code> | 护甲 penetration的数值。 |
| <code>armor_penetration_multiplier?</code> | <code>number</code> | 护甲 penetration 倍率的数值。 |
| <code>damage_multiplier?</code> | <code>number</code> | 伤害倍率的数值。 |
| <code>min_hit?</code> | <code>integer</code> | 最小命中的数值。 |
| <code>max_hit?</code> | <code>integer</code> | 最大命中的数值。 |
| <code>hit_roll?</code> | <code>integer</code> | 命中掷骰的数值。 |
| <code>can_attack_high?</code> | <code>boolean</code> | 控制是否能攻击 high。 |

#### `CcbCharacterDemographicsUpdate` {#ccbcharacterdemographicsupdate}

<!-- ccb-lua-class:CcbCharacterDemographicsUpdate -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14806)

用于描述角色 demographics 更新的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>age?</code> | <code>integer</code> | 年龄的数值。 |
| <code>height_cm?</code> | <code>integer</code> | 高度 cm的数值。 |
| <code>male?</code> | <code>boolean</code> | 是否开启男性。 |

#### `CcbCharacterDieOptions` {#ccbcharacterdieoptions}

<!-- ccb-lua-class:CcbCharacterDieOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15102)

配置ccb 角色死亡时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | 是否开启移除 corpse。 |
| <code>suppress_message?</code> | <code>boolean</code> | 是否开启suppress 消息。 |
| <code>final_effect?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | final 状态效果的游戏 ID。 |

#### `CcbCharacterEnvironmentSnapshot` {#ccbcharacterenvironmentsnapshot}

<!-- ccb-lua-class:CcbCharacterEnvironmentSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20468</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20468)

ccb 角色环境的只读状态快照。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>outside</code> | <code>boolean</code> | 是否开启室外。 |
| <code>safe_space</code> | <code>boolean</code> | 是否开启安全空间。 |
| <code>climate_control_heat</code> | <code>integer</code> | 气候控制 heat的数值。 |
| <code>climate_control_chill</code> | <code>integer</code> | 气候控制 chill的数值。 |

#### `CcbCharacterExplosionOptions` {#ccbcharacterexplosionoptions}

<!-- ccb-lua-class:CcbCharacterExplosionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14933)

配置ccb 角色爆炸时传入的选项表。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>power?</code> | <code>number</code> | 威力的数值。 |
| <code>distance_factor?</code> | <code>number</code> | 距离系数（数值）。 |
| <code>max_noise?</code> | <code>integer</code> | 最大 noise的数值。 |
| <code>fire?</code> | <code>boolean</code> | 是否开启火焰。 |
| <code>flashbang?</code> | <code>boolean</code> | 是否开启`flashbang`。 |
| <code>flashbang_radius?</code> | <code>integer</code> | flashbang 半径的数值。 |
| <code>flashbang_avatar_is_immune?</code> | <code>boolean</code> | 是否开启flashbang 主角是否 immune。 |
| <code>emp_blast?</code> | <code>boolean</code> | 是否开启`emp_blast`。 |
| <code>scrambler_blast?</code> | <code>boolean</code> | 是否开启`scrambler_blast`。 |
| <code>shrapnel?</code> | <code>table&lt;string, any&gt;</code> | `shrapnel`键值表。 |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |

#### `CcbCharacterGenderResult` {#ccbcharactergenderresult}

<!-- ccb-lua-class:CcbCharacterGenderResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14858) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色性别的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterGender</code> | 操作成功时返回的具体结果数据。 |

#### `CcbCharacterKnockbackOptions` {#ccbcharacterknockbackoptions}

<!-- ccb-lua-class:CcbCharacterKnockbackOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14926</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14926)

配置ccb 角色击退时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>integer</code> | 强制的数值。 |
| <code>stun?</code> | <code>integer</code> | `stun`的数值。 |
| <code>dam_mult?</code> | <code>integer</code> | `dam_mult`的数值。 |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |
| <code>direction?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 方向的地图坐标。 |

#### `CcbCharacterMovementSnapshot` {#ccbcharactermovementsnapshot}

<!-- ccb-lua-class:CcbCharacterMovementSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20336</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20336)

ccb 角色移动的只读状态快照。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>speed</code> | <code>integer</code> | 速度的数值。 |
| <code>speed_base</code> | <code>integer</code> | 速度基础的数值。 |
| <code>speed_bonus</code> | <code>integer</code> | 速度加成的数值。 |
| <code>mounted</code> | <code>boolean</code> | 是否开启骑乘中。 |
| <code>driving</code> | <code>boolean</code> | 是否开启`driving`。 |
| <code>in_vehicle</code> | <code>boolean</code> | 是否开启内载具。 |
| <code>controlling_vehicle</code> | <code>boolean</code> | 是否开启controlling 载具。 |

#### `CcbCharacterMutableState` {#ccbcharactermutablestate}

<!-- ccb-lua-class:CcbCharacterMutableState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14616</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14616)

用于描述角色 mutable 状态的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>moves</code> | <code>integer</code> | 耗时的数值。 |
| <code>pain</code> | <code>integer</code> | 疼痛的数值。 |
| <code>stamina</code> | <code>integer</code> | 耐力的数值。 |
| <code>hunger</code> | <code>integer</code> | 饥饿的数值。 |
| <code>thirst</code> | <code>integer</code> | 口渴的数值。 |
| <code>sleepiness</code> | <code>integer</code> | 困倦度的数值。 |
| <code>focus</code> | <code>integer</code> | 专注的数值。 |
| <code>radiation</code> | <code>integer</code> | 辐射的数值。 |
| <code>painkiller</code> | <code>integer</code> | `painkiller`的数值。 |
| <code>stored_kcal</code> | <code>integer</code> | stored 千卡的数值。 |
| <code>cash</code> | <code>integer</code> | `cash`的数值。 |

#### `CcbCharacterNearbyOptions` {#ccbcharacternearbyoptions}

<!-- ccb-lua-class:CcbCharacterNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:425</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L425)

配置ccb 角色附近时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>visible_only?</code> | <code>boolean</code> | 是否开启可见仅。 |
| <code>include_avatar?</code> | <code>boolean</code> | 是否开启包含主角。 |
| <code>include_hallucinations?</code> | <code>boolean</code> | 是否开启包含幻觉。 |
| <code>kind?</code> | <code>&#x27;any&#x27;&#124;&#x27;character&#x27;&#124;&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;</code> | 对应类型的配置项。 |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;</code> | 对应态度的配置项。 |
| <code>origin?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 原点的地图坐标。 |

#### `CcbCharacterNearbyPage` {#ccbcharacternearbypage}

<!-- ccb-lua-class:CcbCharacterNearbyPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14905)

ccb 角色附近的分页查询结果。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>radius</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>kind</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>attitude</code> | <code>string</code> | 态度的名称或 ID。 |
| <code>origin</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 原点的地图坐标。 |
| <code>visible_only</code> | <code>boolean</code> | 是否开启可见仅。 |
| <code>include_avatar</code> | <code>boolean</code> | 是否开启包含主角。 |
| <code>include_hallucinations</code> | <code>boolean</code> | 是否开启包含幻觉。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

#### `CcbCharacterNeedsSnapshot` {#ccbcharacterneedssnapshot}

<!-- ccb-lua-class:CcbCharacterNeedsSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20377)

ccb 角色生理需求的只读状态快照。

**字段 (21):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>stamina</code> | <code>integer</code> | 耐力的数值。 |
| <code>stamina_max</code> | <code>integer</code> | 耐力最大的数值。 |
| <code>hunger</code> | <code>integer</code> | 饥饿的数值。 |
| <code>thirst</code> | <code>integer</code> | 口渴的数值。 |
| <code>sleepiness</code> | <code>integer</code> | 困倦度的数值。 |
| <code>sleep_deprivation</code> | <code>integer</code> | 睡眠 deprivation的数值。 |
| <code>instant_thirst</code> | <code>integer</code> | instant 口渴的数值。 |
| <code>oxygen</code> | <code>integer</code> | `oxygen`的数值。 |
| <code>oxygen_max</code> | <code>integer</code> | oxygen 最大的数值。 |
| <code>stimulant</code> | <code>integer</code> | `stimulant`的数值。 |
| <code>stored_kcal</code> | <code>integer</code> | stored 千卡的数值。 |
| <code>healthy_kcal</code> | <code>integer</code> | 健康千卡的数值。 |
| <code>kcal_percent</code> | <code>number</code> | 千卡百分比的数值。 |
| <code>focus</code> | <code>integer</code> | 专注的数值。 |
| <code>effective_focus</code> | <code>integer</code> | effective 专注的数值。 |
| <code>morale</code> | <code>integer</code> | 士气的数值。 |
| <code>radiation</code> | <code>integer</code> | 辐射的数值。 |
| <code>painkiller</code> | <code>integer</code> | `painkiller`的数值。 |
| <code>lifestyle</code> | <code>integer</code> | `lifestyle`的数值。 |
| <code>daily_health</code> | <code>integer</code> | daily 健康的数值。 |
| <code>health_tally</code> | <code>integer</code> | 健康 tally的数值。 |

#### `CcbCharacterNpcStateSnapshot` {#ccbcharacternpcstatesnapshot}

<!-- ccb-lua-class:CcbCharacterNpcStateSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20347</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20347)

ccb 角色 NPC 状态的只读状态快照。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>present</code> | <code>boolean</code> | 是否开启`present`。 |
| <code>enemy?</code> | <code>boolean</code> | 是否开启敌人。 |
| <code>following?</code> | <code>boolean</code> | 是否开启`following`。 |
| <code>player_ally?</code> | <code>boolean</code> | 是否开启玩家盟友。 |
| <code>marked_for_death?</code> | <code>boolean</code> | 是否开启marked 对应死亡。 |

#### `CcbCharacterSensesSnapshot` {#ccbcharactersensessnapshot}

<!-- ccb-lua-class:CcbCharacterSensesSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20324</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20324)

ccb 角色 senses的只读状态快照。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>blind</code> | <code>boolean</code> | 是否开启`blind`。 |
| <code>deaf</code> | <code>boolean</code> | 是否开启`deaf`。 |
| <code>invisible</code> | <code>boolean</code> | 是否开启`invisible`。 |
| <code>quiet</code> | <code>boolean</code> | 是否开启`quiet`。 |
| <code>stealthy</code> | <code>boolean</code> | 是否开启`stealthy`。 |
| <code>can_see</code> | <code>boolean</code> | 控制是否能看见。 |
| <code>has_watch</code> | <code>boolean</code> | 控制是否拥有 watch。 |
| <code>has_alarm_clock</code> | <code>boolean</code> | 控制是否拥有 alarm clock。 |
| <code>fine_detail_vision_modifier</code> | <code>number</code> | fine detail 视野修正值（数值）。 |
| <code>fine_detail_vision_legacy</code> | <code>integer</code> | fine detail 视野旧版的数值。 |

#### `CcbCharacterSetGenderResult` {#ccbcharactersetgenderresult}

<!-- ccb-lua-class:CcbCharacterSetGenderResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14865) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色设置性别的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterSetGenderValue</code>](#ccbcharactersetgendervalue) | 操作成功时返回的具体结果数据。 |

#### `CcbCharacterSetGenderValue` {#ccbcharactersetgendervalue}

<!-- ccb-lua-class:CcbCharacterSetGenderValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14861</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14861)

用于描述角色设置性别值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>gender</code> | <code>CcbCharacterGender</code> | 对应性别的配置项。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |

#### `CcbCharacterSnapshot` {#ccbcharactersnapshot}

<!-- ccb-lua-class:CcbCharacterSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20406</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20406)

ccb 角色的只读状态快照。

**字段 (46):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>creature?</code> | [<code>CcbCreatureSnapshot</code>](services-combat.md#ccbcreaturesnapshot) | 对应生物的配置项。 |
| <code>id?</code> | <code>integer</code> | 唯一标识 ID。 |
| <code>avatar?</code> | <code>boolean</code> | 是否开启主角。 |
| <code>npc?</code> | <code>boolean</code> | 是否开启`npc`。 |
| <code>male?</code> | <code>boolean</code> | 是否开启男性。 |
| <code>cash?</code> | <code>integer</code> | `cash`的数值。 |
| <code>faction_id?</code> | <code>string</code> | 派系 ID。 |
| <code>demographics?</code> | <code>table&lt;string, any&gt;</code> | `demographics`键值表。 |
| <code>progression?</code> | <code>{ kill_xp: integer }</code> | 对应进度的配置项。 |
| <code>needs?</code> | [<code>CcbCharacterNeedsSnapshot</code>](#ccbcharacterneedssnapshot) | 对应生理需求的配置项。 |
| <code>carrying?</code> | [<code>CcbCharacterCarryingSnapshot</code>](#ccbcharactercarryingsnapshot) | 对应`carrying`的配置项。 |
| <code>temperature?</code> | <code>table&lt;string, any&gt;</code> | 温度键值表。 |
| <code>body_parts?</code> | <code>table[]</code> | 身体部件列表。 |
| <code>combat</code> | [<code>CcbCharacterCombatSnapshot</code>](#ccbcharactercombatsnapshot) | 对应战斗的配置项。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>x</code> | <code>integer</code> | 横坐标。 |
| <code>y</code> | <code>integer</code> | 纵坐标。 |
| <code>z</code> | <code>integer</code> | 楼层/高度坐标（地表为 `0`，负数为地下）。 |
| <code>moves</code> | <code>integer</code> | 耗时的数值。 |
| <code>stamina</code> | <code>integer</code> | 耐力的数值。 |
| <code>stamina_max</code> | <code>integer</code> | 耐力最大的数值。 |
| <code>pain</code> | <code>integer</code> | 疼痛的数值。 |
| <code>focus</code> | <code>integer</code> | 专注的数值。 |
| <code>speed</code> | <code>integer</code> | 速度的数值。 |
| <code>hunger</code> | <code>integer</code> | 饥饿的数值。 |
| <code>thirst</code> | <code>integer</code> | 口渴的数值。 |
| <code>sleepiness</code> | <code>integer</code> | 困倦度的数值。 |
| <code>morale?</code> | <code>integer</code> | 士气的数值。 |
| <code>stored_kcal?</code> | <code>integer</code> | stored 千卡的数值。 |
| <code>healthy_kcal?</code> | <code>integer</code> | 健康千卡的数值。 |
| <code>kcal_percent?</code> | <code>number</code> | 千卡百分比的数值。 |
| <code>radiation?</code> | <code>integer</code> | 辐射的数值。 |
| <code>bionic_power_kj?</code> | <code>number</code> | 仿生插件威力 kj的数值。 |
| <code>bionic_power_max_kj?</code> | <code>number</code> | 仿生插件威力最大 kj的数值。 |
| <code>movement_mode_id?</code> | <code>string</code> | 移动模式 ID。 |
| <code>movement_mode_name?</code> | <code>string</code> | 移动模式名称。 |
| <code>desired_movement_mode_id?</code> | <code>string</code> | desired 移动模式 ID。 |
| <code>desired_movement_mode_name?</code> | <code>string</code> | desired 移动模式名称。 |
| <code>movement_mode_pending?</code> | <code>boolean</code> | 是否开启移动模式待定。 |
| <code>stats</code> | [<code>CcbCharacterAttributesSnapshot</code>](#ccbcharacterattributessnapshot) | 对应属性的配置项。 |
| <code>senses</code> | [<code>CcbCharacterSensesSnapshot</code>](#ccbcharactersensessnapshot) | 对应`senses`的配置项。 |
| <code>environment</code> | [<code>CcbCharacterEnvironmentSnapshot</code>](#ccbcharacterenvironmentsnapshot) | 对应环境的配置项。 |
| <code>movement</code> | [<code>CcbCharacterMovementSnapshot</code>](#ccbcharactermovementsnapshot) | 对应移动的配置项。 |
| <code>npc_state</code> | [<code>CcbCharacterNpcStateSnapshot</code>](#ccbcharacternpcstatesnapshot) | 对应NPC 状态的配置项。 |
| <code>activity</code> | [<code>CcbCharacterActivityStateSnapshot</code>](#ccbcharacteractivitystatesnapshot) | 对应活动的配置项。 |
| <code>travel</code> | [<code>CcbCharacterTravelSnapshot</code>](#ccbcharactertravelsnapshot) | 对应`travel`的配置项。 |

#### `CcbCharacterTeleportOptions` {#ccbcharacterteleportoptions}

<!-- ccb-lua-class:CcbCharacterTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15375</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15375) · **继承:** [<code>CcbAvatarTeleportOptions</code>](services-world.md#ccbavatarteleportoptions)

配置ccb 角色 teleport时传入的选项表。

#### `CcbCharacterTeleportResult` {#ccbcharacterteleportresult}

<!-- ccb-lua-class:CcbCharacterTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15385</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15385) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色 teleport的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterTeleportValue</code>](#ccbcharacterteleportvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbCharacterTeleportValue` {#ccbcharacterteleportvalue}

<!-- ccb-lua-class:CcbCharacterTeleportValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15377</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15377)

用于描述角色 teleport 值的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;</code> | 对应作用域的配置项。 |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>overmap_terrain</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 大地图地形的地图坐标。 |

#### `CcbCharacterTrainingOffers` {#ccbcharactertrainingoffers}

<!-- ccb-lua-class:CcbCharacterTrainingOffers -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14602</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14602)

用于描述角色训练 offers的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>skills</code> | <code>GameId[]</code> | 技能列表。 |
| <code>proficiencies</code> | <code>GameId[]</code> | 专长列表。 |
| <code>styles</code> | <code>GameId[]</code> | `styles`列表。 |
| <code>spells</code> | <code>GameId[]</code> | 法术列表。 |
| <code>skill_count</code> | <code>integer</code> | 技能数量（数值）。 |
| <code>proficiency_count</code> | <code>integer</code> | 专长数量（数值）。 |
| <code>style_count</code> | <code>integer</code> | style 数量（数值）。 |
| <code>spell_count</code> | <code>integer</code> | 法术数量（数值）。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

#### `CcbCharacterTrainingOffersResult` {#ccbcharactertrainingoffersresult}

<!-- ccb-lua-class:CcbCharacterTrainingOffersResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14613) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色训练 offers的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterTrainingOffers</code>](#ccbcharactertrainingoffers) | 操作成功时返回的具体结果数据。 |

#### `CcbCharacterTravelSnapshot` {#ccbcharactertravelsnapshot}

<!-- ccb-lua-class:CcbCharacterTravelSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20359)

ccb 角色 travel的只读状态快照。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>has_path</code> | <code>boolean</code> | 控制是否拥有路径。 |

#### `CcbHealingResult` {#ccbhealingresult}

<!-- ccb-lua-class:CcbHealingResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14691) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 治疗的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbHealingValue</code>](#ccbhealingvalue) | 操作成功时返回的具体结果数据。 |

#### `CcbHealingValue` {#ccbhealingvalue}

<!-- ccb-lua-class:CcbHealingValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14683</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14683)

用于描述治疗值的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 目标身体部位 ID。 |
| <code>requested</code> | <code>integer</code> | 请求的的数值。 |
| <code>before</code> | <code>integer</code> | 之前的数值。 |
| <code>after</code> | <code>integer</code> | 之后的数值。 |
| <code>maximum</code> | <code>integer</code> | 最大的数值。 |
| <code>healed</code> | <code>integer</code> | `healed`的数值。 |

#### `CcbHealthDeltas` {#ccbhealthdeltas}

<!-- ccb-lua-class:CcbHealthDeltas -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17166</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17166)

用于描述健康变化量的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | `lifestyle`的数值。 |
| <code>daily_health?</code> | <code>integer</code> | daily 健康的数值。 |
| <code>daily_health_cap?</code> | <code>integer</code> | daily 健康 cap的数值。 |
| <code>health_tally?</code> | <code>integer</code> | 健康 tally的数值。 |

#### `CcbMoraleAddOptions` {#ccbmoraleaddoptions}

<!-- ccb-lua-class:CcbMoraleAddOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18929)

配置ccb 士气添加时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>decay_start?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | decay 开始的持续时长。 |
| <code>capped?</code> | <code>boolean</code> | 是否开启`capped`。 |

#### `CcbMovementModesSnapshot` {#ccbmovementmodessnapshot}

<!-- ccb-lua-class:CcbMovementModesSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20474)

ccb 移动模式的只读状态快照。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | 当前页返回的结果数组。 |
| <code>count</code> | <code>integer</code> | 数量。 |
| <code>current_id</code> | <code>string</code> | 当前 ID。 |
| <code>desired_id</code> | <code>string</code> | `desired_id`的名称或 ID。 |

#### `CcbMutationAttackOptions` {#ccbmutationattackoptions}

<!-- ccb-lua-class:CcbMutationAttackOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7459</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7459)

配置ccb 突变攻击时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>player_message?</code> | <code>string&#124;LocalizedText</code> | 玩家消息（支持多语言翻译）。 |
| <code>attack_text_u?</code> | <code>string&#124;LocalizedText</code> | 攻击文本 u（支持多语言翻译）。 |
| <code>npc_message?</code> | <code>string&#124;LocalizedText</code> | NPC 消息（支持多语言翻译）。 |
| <code>attack_text_npc?</code> | <code>string&#124;LocalizedText</code> | 攻击文本 NPC（支持多语言翻译）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

#### `CcbMutationComfortOptions` {#ccbmutationcomfortoptions}

<!-- ccb-lua-class:CcbMutationComfortOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7474</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7474)

配置ccb 突变舒适度时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>try_message?</code> | <code>string&#124;LocalizedText</code> | try 消息（支持多语言翻译）。 |
| <code>hint_message?</code> | <code>string&#124;LocalizedText</code> | hint 消息（支持多语言翻译）。 |
| <code>sleep_message?</code> | <code>string&#124;LocalizedText</code> | 睡眠消息（支持多语言翻译）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

#### `CcbMutationDefinitionQuery` {#ccbmutationdefinitionquery}

<!-- ccb-lua-class:CcbMutationDefinitionQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19521</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19521)

用于描述突变定义查询的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 对应顺序的配置项。 |

#### `CcbMutationReflexCondition` {#ccbmutationreflexcondition}

<!-- ccb-lua-class:CcbMutationReflexCondition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7466</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7466)

用于描述突变 reflex 条件的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handler?</code> | <code>string</code> | 回调的名称或 ID。 |
| <code>message_on?</code> | <code>string&#124;LocalizedText</code> | 消息在（支持多语言翻译）。 |
| <code>msg_on?</code> | <code>string&#124;LocalizedText</code> | 消息在（支持多语言翻译）。 |
| <code>message_off?</code> | <code>string&#124;LocalizedText</code> | 消息 off（支持多语言翻译）。 |
| <code>msg_off?</code> | <code>string&#124;LocalizedText</code> | 消息 off（支持多语言翻译）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

#### `CcbMutationReflexOptions` {#ccbmutationreflexoptions}

<!-- ccb-lua-class:CcbMutationReflexOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7480)

配置ccb 突变 reflex时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>conditions</code> | <code>CcbMutationReflexCondition[]</code> | 条件列表。 |

#### `CcbMutationStateQueryOptions` {#ccbmutationstatequeryoptions}

<!-- ccb-lua-class:CcbMutationStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19493)

配置ccb 突变状态查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbMutationTransformOptions` {#ccbmutationtransformoptions}

<!-- ccb-lua-class:CcbMutationTransformOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7453</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7453)

配置ccb 突变变形时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target</code> | <code>string</code> | 目标的名称或 ID。 |
| <code>message?</code> | <code>string&#124;LocalizedText</code> | 面向读者的说明文字。 |
| <code>msg_transform?</code> | <code>string&#124;LocalizedText</code> | 消息变形（支持多语言翻译）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

#### `CcbMutationTypeRemoval` {#ccbmutationtyperemoval}

<!-- ccb-lua-class:CcbMutationTypeRemoval -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18916)

用于描述突变类型 removal的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>removed</code> | <code>GameId[]</code> | 已移除列表。 |
| <code>removed_count</code> | <code>integer</code> | 已移除数量（数值）。 |

#### `CcbMutationVariantOptions` {#ccbmutationvariantoptions}

<!-- ccb-lua-class:CcbMutationVariantOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7447</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7447)

配置ccb 突变变体时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | <code>string</code> | 唯一标识 ID。 |
| <code>name</code> | <code>string&#124;LocalizedText</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string&#124;LocalizedText</code> | 可读说明文字。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

#### `CcbNeedsHealthAdjustments` {#ccbneedshealthadjustments}

<!-- ccb-lua-class:CcbNeedsHealthAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17028)

用于描述生理需求健康调整的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>lifestyle?</code> | <code>integer</code> | `lifestyle`的数值。 |
| <code>daily_health?</code> | <code>integer</code> | daily 健康的数值。 |
| <code>daily_health_cap?</code> | <code>integer</code> | daily 健康 cap的数值。 |
| <code>health_tally?</code> | <code>integer</code> | 健康 tally的数值。 |

#### `CcbNeedsMoraleOptions` {#ccbneedsmoraleoptions}

<!-- ccb-lua-class:CcbNeedsMoraleOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17018</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17018)

配置ccb 生理需求士气时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>maximum_bonus?</code> | <code>integer</code> | 最大加成的数值。 |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>decay_start?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | decay 开始的持续时长。 |
| <code>capped?</code> | <code>boolean</code> | 是否开启`capped`。 |

#### `CcbNeedsSetOptions` {#ccbneedssetoptions}

<!-- ccb-lua-class:CcbNeedsSetOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17124)

配置ccb 生理需求设置时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>hunger?</code> | <code>integer</code> | 饥饿的数值。 |
| <code>thirst?</code> | <code>integer</code> | 口渴的数值。 |
| <code>sleepiness?</code> | <code>integer</code> | 困倦度的数值。 |
| <code>sleep_deprivation?</code> | <code>integer</code> | 睡眠 deprivation的数值。 |
| <code>stamina?</code> | <code>integer</code> | 耐力的数值。 |
| <code>focus?</code> | <code>integer</code> | 专注的数值。 |
| <code>radiation?</code> | <code>integer</code> | 辐射的数值。 |
| <code>painkiller?</code> | <code>integer</code> | `painkiller`的数值。 |
| <code>oxygen?</code> | <code>integer</code> | `oxygen`的数值。 |
| <code>stimulant?</code> | <code>integer</code> | `stimulant`的数值。 |

#### `CcbNeedsSleepAdjustments` {#ccbneedssleepadjustments}

<!-- ccb-lua-class:CcbNeedsSleepAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17024)

用于描述生理需求睡眠调整的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>daily?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | `daily`的持续时长。 |
| <code>continuous?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | `continuous`的持续时长。 |

#### `CcbPlatformActivityCancellation` {#ccbplatformactivitycancellation}

<!-- ccb-lua-class:CcbPlatformActivityCancellation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18779</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18779) · **继承:** [<code>CcbPlatformActivityMutation</code>](#ccbplatformactivitymutation)

用于描述平台活动 cancellation的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activity</code> | [<code>CcbPlatformCharacterActivitySnapshot</code>](#ccbplatformcharacteractivitysnapshot) | 对应活动的配置项。 |

#### `CcbPlatformActivityMutation` {#ccbplatformactivitymutation}

<!-- ccb-lua-class:CcbPlatformActivityMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18775</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18775)

用于描述平台活动突变的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>activity</code> | [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot) | 对应活动的配置项。 |

#### `CcbPlatformActivitySnapshot` {#ccbplatformactivitysnapshot}

<!-- ccb-lua-class:CcbPlatformActivitySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18757</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18757)

ccb 平台活动的只读状态快照。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | 当前是否处于启用状态。 |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>verb</code> | <code>string</code> | `verb`的名称或 ID。 |
| <code>moves_total</code> | <code>integer</code> | 耗时总数（数值）。 |
| <code>moves_left</code> | <code>integer</code> | 耗时 left的数值。 |
| <code>interruptible</code> | <code>boolean</code> | 是否开启`interruptible`。 |
| <code>interruptible_with_keyboard</code> | <code>boolean</code> | 是否开启interruptible 带 keyboard。 |
| <code>auto_resume</code> | <code>boolean</code> | 是否开启自动 resume。 |
| <code>rooted</code> | <code>boolean</code> | 是否开启`rooted`。 |
| <code>resumable</code> | <code>boolean</code> | 是否开启`resumable`。 |
| <code>progress</code> | <code>number</code> | 进度的数值。 |

#### `CcbPlatformBeforInstallsCbmActors` {#ccbplatformbeforinstallscbmactors}

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmActors -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12627</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12627)

用于描述平台 befor installs cbm 角色的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>installer</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `installer`的临时句柄。 |

#### `CcbPlatformBeforInstallsCbmData` {#ccbplatformbeforinstallscbmdata}

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmData -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12621</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12621)

用于描述平台 befor installs cbm 数据的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | 角色的数值。 |
| <code>installer</code> | <code>integer</code> | `installer`的数值。 |
| <code>bionic</code> | <code>string</code> | 仿生插件的名称或 ID。 |
| <code>autodoc</code> | <code>boolean</code> | 是否开启`autodoc`。 |

#### `CcbPlatformBeforInstallsCbmEvent` {#ccbplatformbeforinstallscbmevent}

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmEvent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12631) · **继承:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

用于描述平台 befor installs cbm 事件的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;befor_installs_cbm&#x27;</code> | 对应类型的配置项。 |
| <code>data</code> | [<code>CcbPlatformBeforInstallsCbmData</code>](#ccbplatformbeforinstallscbmdata) | 对应数据的配置项。 |
| <code>actors</code> | [<code>CcbPlatformBeforInstallsCbmActors</code>](#ccbplatformbeforinstallscbmactors) | 对应角色的配置项。 |

#### `CcbPlatformBionicSummary` {#ccbplatformbionicsummary}

<!-- ccb-lua-class:CcbPlatformBionicSummary -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19735</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19735)

用于描述平台仿生插件 summary的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>installed_count</code> | <code>integer</code> | installed 数量（数值）。 |
| <code>power</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | 对应威力的配置项。 |
| <code>maximum_power</code> | [<code>UnitValue</code>](entrypoint-and-core.md#unitvalue) | 对应最大威力的配置项。 |
| <code>has_capacity</code> | <code>boolean</code> | 控制是否拥有容量。 |

#### `CcbPlatformCharacterActivitySnapshot` {#ccbplatformcharacteractivitysnapshot}

<!-- ccb-lua-class:CcbPlatformCharacterActivitySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18770</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18770) · **继承:** [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot)

ccb 平台角色活动的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>backlog_size</code> | <code>integer</code> | backlog 大小的数值。 |
| <code>backlog</code> | <code>CcbPlatformActivitySnapshot[]</code> | `backlog`列表。 |
| <code>backlog_truncated</code> | <code>boolean</code> | 是否开启backlog 已截断。 |

#### `CcbPlatformCharacterGenderChangedActors` {#ccbplatformcharactergenderchangedactors}

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedActors -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12641</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12641)

用于描述平台角色性别变更角色的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |

#### `CcbPlatformCharacterGenderChangedData` {#ccbplatformcharactergenderchangeddata}

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedData -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12636</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12636)

用于描述平台角色性别变更数据的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | 角色的数值。 |
| <code>old_male</code> | <code>boolean</code> | 是否开启旧男性。 |
| <code>new_male</code> | <code>boolean</code> | 是否开启新男性。 |

#### `CcbPlatformCharacterGenderChangedEvent` {#ccbplatformcharactergenderchangedevent}

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedEvent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12644) · **继承:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

用于描述平台角色性别变更事件的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;character_gender_changed&#x27;</code> | 对应类型的配置项。 |
| <code>data</code> | [<code>CcbPlatformCharacterGenderChangedData</code>](#ccbplatformcharactergenderchangeddata) | 对应数据的配置项。 |
| <code>actors</code> | [<code>CcbPlatformCharacterGenderChangedActors</code>](#ccbplatformcharactergenderchangedactors) | 对应角色的配置项。 |

#### `CcbPlatformMoraleOptions` {#ccbplatformmoraleoptions}

<!-- ccb-lua-class:CcbPlatformMoraleOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20070)

配置ccb 平台士气时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>decay_start?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | decay 开始的持续时长。 |
| <code>capped?</code> | <code>boolean</code> | 是否开启`capped`。 |

#### `CcbPlatformWoundMutation` {#ccbplatformwoundmutation}

<!-- ccb-lua-class:CcbPlatformWoundMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18812)

用于描述平台伤口突变的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>before</code> | <code>CcbPlatformWoundSnapshot[]</code> | 之前列表。 |
| <code>after</code> | <code>CcbPlatformWoundSnapshot[]</code> | 之后列表。 |

#### `CcbPlatformWoundSnapshot` {#ccbplatformwoundsnapshot}

<!-- ccb-lua-class:CcbPlatformWoundSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18804</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18804)

ccb 平台伤口的只读状态快照。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>base_pain</code> | <code>integer</code> | 基础疼痛的数值。 |
| <code>current_pain</code> | <code>integer</code> | 当前疼痛的数值。 |
| <code>healing_time</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 治疗时间。 |
| <code>healing_progress</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 治疗进度的持续时长。 |
| <code>healing_fraction</code> | <code>number</code> | 治疗 fraction的数值。 |

#### `CcbProficiencyGrantOptions` {#ccbproficiencygrantoptions}

<!-- ccb-lua-class:CcbProficiencyGrantOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19429</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19429)

配置ccb 专长授予时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ignore_requirements?</code> | <code>boolean</code> | 是否开启ignore 材料需求。 |

#### `CcbProficiencyQueryOptions` {#ccbproficiencyqueryoptions}

<!-- ccb-lua-class:CcbProficiencyQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19417</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19417)

配置ccb 专长查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbProficiencyStateOptions` {#ccbproficiencystateoptions}

<!-- ccb-lua-class:CcbProficiencyStateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19422</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19422)

配置ccb 专长状态时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>include_known?</code> | <code>boolean</code> | 是否开启包含已知。 |
| <code>include_learning?</code> | <code>boolean</code> | 是否开启包含 learning。 |
| <code>include_unstarted?</code> | <code>boolean</code> | 是否开启包含 unstarted。 |

#### `CcbProgressionGrantMissingResult` {#ccbprogressiongrantmissingresult}

<!-- ccb-lua-class:CcbProgressionGrantMissingResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20106)

ccb 进度授予 missing的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>granted</code> | <code>boolean</code> | 是否开启`granted`。 |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |

#### `CcbSkillPracticeOptions` {#ccbskillpracticeoptions}

<!-- ccb-lua-class:CcbSkillPracticeOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18960</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18960)

配置ccb 技能练习时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cap?</code> | <code>integer</code> | `cap`的数值。 |
| <code>practical?</code> | <code>boolean</code> | 是否开启实战。 |
| <code>allow_multilevel?</code> | <code>boolean</code> | 控制允许 multilevel。 |
| <code>exercise_percent?</code> | <code>integer</code> | 锻炼百分比的数值。 |
| <code>exercise_raw?</code> | <code>integer</code> | 锻炼 raw的数值。 |

#### `CcbSkillQueryOptions` {#ccbskillqueryoptions}

<!-- ccb-lua-class:CcbSkillQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18953</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18953)

配置ccb 技能查询时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |
| <code>include_obsolete?</code> | <code>boolean</code> | 是否开启包含已弃用。 |
| <code>include_contextual?</code> | <code>boolean</code> | 是否开启包含 contextual。 |

#### `CcbSkillSetOptions` {#ccbskillsetoptions}

<!-- ccb-lua-class:CcbSkillSetOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18947</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18947)

配置ccb 技能设置时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>practical?</code> | <code>integer</code> | 实战的数值。 |
| <code>knowledge?</code> | <code>integer</code> | `knowledge`的数值。 |
| <code>exercise_percent?</code> | <code>integer</code> | 锻炼百分比的数值。 |
| <code>exercise_raw?</code> | <code>integer</code> | 锻炼 raw的数值。 |

#### `CcbSkillState` {#ccbskillstate}

<!-- ccb-lua-class:CcbSkillState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18940</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18940)

用于描述技能状态的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>practical</code> | <code>integer</code> | 实战的数值。 |
| <code>practical_effective</code> | <code>integer</code> | 实战 effective的数值。 |
| <code>practical_exercise_percent</code> | <code>integer</code> | 实战锻炼百分比的数值。 |
| <code>practical_exercise_raw</code> | <code>integer</code> | 实战锻炼 raw的数值。 |
| <code>knowledge</code> | <code>integer</code> | `knowledge`的数值。 |

#### `CcbStatisticsQueryOptions` {#ccbstatisticsqueryoptions}

<!-- ccb-lua-class:CcbStatisticsQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16361)

配置ccb 统计查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbThermalSnapshotRestoreOptions` {#ccbthermalsnapshotrestoreoptions}

<!-- ccb-lua-class:CcbThermalSnapshotRestoreOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18890)

配置ccb 热损伤快照 restore时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>keep_snapshot?</code> | <code>boolean</code> | 是否开启keep 快照。 |
| <code>discard_last_damage_if_missing?</code> | <code>boolean</code> | 是否开启discard 最后伤害如果 missing。 |
| <code>fallback_hit?</code> | <code>table</code> | 默认值命中键值表。 |

#### `CcbTimedActivityOptions` {#ccbtimedactivityoptions}

<!-- ccb-lua-class:CcbTimedActivityOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18787)

配置ccb timed 活动时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allow_auto_needs?</code> | <code>boolean</code> | 控制允许自动生理需求。 |

#### `CcbVitaminDefinitionQuery` {#ccbvitamindefinitionquery}

<!-- ccb-lua-class:CcbVitaminDefinitionQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20766</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20766)

用于描述维生素定义查询的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 对应顺序的配置项。 |

#### `CcbVitaminStateQueryOptions` {#ccbvitaminstatequeryoptions}

<!-- ccb-lua-class:CcbVitaminStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20772</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20772)

配置ccb 维生素状态查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |
