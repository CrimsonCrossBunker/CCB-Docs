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
translation_source_fingerprint: 7c918c321be5364286a2b3ce34d84820897ac2714f3261b7de78e0c2335e521c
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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [给游戏写逻辑](../../../../mods/scripting-and-services.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=106 volume_functions=225 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**检查并提高主角的某个技能等级**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar then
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

## 类型与函数详情

### CcbCharactersApi

<!-- ccb-lua-class:CcbCharactersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14653</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14653)

操作角色（主角或 NPC）的服务：读写血量、受伤、治疗、身体部位、属性快照与技能交互。

**函数与方法 (60):**

<!-- ccb-lua-function:CcbCharactersApi.add_faction_trust -->
#### `ccb.services.characters.add_faction_trust(character, amount)` {#ccbcharactersapi-add_faction_trust}

添加派系信任度。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.add_memorial -->
#### `ccb.services.characters.add_memorial(character, male, female)` {#ccbcharactersapi-add_memorial}

添加纪念记录。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `male`（<code>string</code>）— 男性的名称或 ID。
    - `female`（<code>string</code>）— `female`的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.add_msg_if_player -->
#### `ccb.services.characters.add_msg_if_player(character, translated_format, argument)` {#ccbcharactersapi-add_msg_if_player}

添加消息如果玩家。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `translated_format`（<code>string</code>）— 已翻译格式化的名称或 ID。
    - `argument`（<code>string</code>）— 参数的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.add_wet -->
#### `ccb.services.characters.add_wet(character, amount)` {#ccbcharactersapi-add_wet}

添加潮湿。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.adjust -->
#### `ccb.services.characters.adjust(character, adjustments)` {#ccbcharactersapi-adjust}

调用调整。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `adjustments`（[<code>CcbCharacterAdjustments</code>](#ccbcharacteradjustments)）— 指定调整。
- **返回值**
    - 返回 [<code>CcbCharacterAdjustmentResult</code>](#ccbcharacteradjustmentresult)。

<!-- ccb-lua-function:CcbCharactersApi.armor -->
#### `ccb.services.characters.armor(character, damage_type, body_part)` {#ccbcharactersapi-armor}

调用护甲。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `damage_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤害类型的游戏 ID。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.attack -->
#### `ccb.services.characters.attack(attacker, target, technique, options)` {#ccbcharactersapi-attack}

调用攻击。

- **参数**
    - `attacker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 攻击者的临时句柄。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
    - `technique`（<code>string</code>）— 招式的名称或 ID。
    - `options`（[<code>CcbCharacterAttackOptions</code>](#ccbcharacterattackoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.avatar -->
#### `ccb.services.characters.avatar()` {#ccbcharactersapi-avatar}

获取当前玩家主角的 `GameHandle`（等价于 `ccb.services.handles.avatar()`）。

- **参数**
    - 无需传参
- **返回值**
    - 返回主角句柄。

<!-- ccb-lua-function:CcbCharactersApi.body_parts -->
#### `ccb.services.characters.body_parts(character)` {#ccbcharactersapi-body_parts}

调用身体部件。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回 [<code>CcbBodyPartsResult</code>](#ccbbodypartsresult)。

<!-- ccb-lua-function:CcbCharactersApi.by_id -->
#### `ccb.services.characters.by_id(id)` {#ccbcharactersapi-by_id}

调用按 ID。

- **参数**
    - `id`（<code>integer</code>）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.can_see_location -->
#### `ccb.services.characters.can_see_location(observer, position)` {#ccbcharactersapi-can_see_location}

判断是否允许看见位置。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 观察者的临时句柄。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.cast_spell -->
#### `ccb.services.characters.cast_spell(character, spell, options)` {#ccbcharactersapi-cast_spell}

调用施放法术。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 法术 ID。
    - `options`（[<code>CcbCharacterCastSpellOptions</code>](#ccbcharactercastspelloptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.choose_body_part -->
#### `ccb.services.characters.choose_body_part(character, options)` {#ccbcharactersapi-choose_body_part}

调用选择身体部件。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbCharacterBodyPartChoiceOptions</code>](#ccbcharacterbodypartchoiceoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.choose_technique -->
#### `ccb.services.characters.choose_technique(attacker, target, options)` {#ccbcharactersapi-choose_technique}

调用选择招式。

- **参数**
    - `attacker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 攻击者的临时句柄。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
    - `options`（[<code>CcbTechniqueChoiceOptions</code>](services-combat.md#ccbtechniquechoiceoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbTechniqueChoiceResult</code>](services-combat.md#ccbtechniquechoiceresult)。

<!-- ccb-lua-function:CcbCharactersApi.consumption_count -->
#### `ccb.services.characters.consumption_count(character, item, window)` {#ccbcharactersapi-consumption_count}

调用consumption 数量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 目标物品或物品 ID。
    - `window`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)，可选）— `window`的持续时长。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.count_nearby -->
#### `ccb.services.characters.count_nearby(origin, observer, options)` {#ccbcharactersapi-count_nearby}

统计附近数量。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 观察者的临时句柄。
    - `options`（[<code>CcbCharacterCountNearbyOptions</code>](#ccbcharactercountnearbyoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.coverage -->
#### `ccb.services.characters.coverage(character, body_part)` {#ccbcharactersapi-coverage}

调用覆盖率。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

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

调用死亡。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbCharacterDieOptions</code>](#ccbcharacterdieoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.drop_weapon -->
#### `ccb.services.characters.drop_weapon(character)` {#ccbcharactersapi-drop_weapon}

调用丢弃武器。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.emit -->
#### `ccb.services.characters.emit(character, emission, chance)` {#ccbcharactersapi-emit}

调用释放。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `emission`（<code>string</code>）— 释放物的名称或 ID。
    - `chance`（<code>number</code>，可选）— 概率的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.enchantment_value -->
#### `ccb.services.characters.enchantment_value(character, key, base)` {#ccbcharactersapi-enchantment_value}

调用附魔值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `key`（<code>string</code>）— 键名。
    - `base`（<code>number</code>，可选）— 基础的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.explosion -->
#### `ccb.services.characters.explosion(character, options)` {#ccbcharactersapi-explosion}

调用爆炸。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbCharacterExplosionOptions</code>](#ccbcharacterexplosionoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.get_gender -->
#### `ccb.services.characters.get_gender(character)` {#ccbcharactersapi-get_gender}

读取性别。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回 [<code>CcbCharacterGenderResult</code>](#ccbcharactergenderresult)。

<!-- ccb-lua-function:CcbCharactersApi.has_flag -->
#### `ccb.services.characters.has_flag(character, flag)` {#ccbcharactersapi-has_flag}

判断是否拥有标记。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.has_part_temp -->
#### `ccb.services.characters.has_part_temp(character, body_part, minimum)` {#ccbcharactersapi-has_part_temp}

判断是否拥有部件温度。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `minimum`（<code>number</code>）— 最小的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.has_profession -->
#### `ccb.services.characters.has_profession(character, profession_id)` {#ccbcharactersapi-has_profession}

判断是否拥有职业。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `profession_id`（<code>string</code>）— 职业 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.heal -->
#### `ccb.services.characters.heal(character, body_part, amount)` {#ccbcharactersapi-heal}

调用治疗。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>CcbHealingResult</code>](#ccbhealingresult)。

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
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local res = ccb.services.characters.heal_all(avatar, 10)
  if res.ok then ccb.services.message("感觉精神多了！") end
  ```

<!-- ccb-lua-function:CcbCharactersApi.hp -->
#### `ccb.services.characters.hp(character, body_part)` {#ccbcharactersapi-hp}

调用生命值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.hp_group -->
#### `ccb.services.characters.hp_group(character, group)` {#ccbcharactersapi-hp_group}

调用生命值分组。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `group`（<code>&#x27;ALL&#x27;|&#x27;ALL_MAJOR&#x27;|&#x27;ALL_MINOR&#x27;</code>）— 指定分组。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.hp_max -->
#### `ccb.services.characters.hp_max(character, body_part)` {#ccbcharactersapi-hp_max}

调用生命值最大。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.hurt_all -->
#### `ccb.services.characters.hurt_all(character, amount)` {#ccbcharactersapi-hurt_all}

调用hurt 全部。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.intimidation -->
#### `ccb.services.characters.intimidation(character)` {#ccbcharactersapi-intimidation}

调用`intimidation`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.is_alive -->
#### `ccb.services.characters.is_alive(character)` {#ccbcharactersapi-is_alive}

检查是否处于`alive`状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.is_in_vehicle -->
#### `ccb.services.characters.is_in_vehicle(character)` {#ccbcharactersapi-is_in_vehicle}

检查是否处于内载具状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.is_safe -->
#### `ccb.services.characters.is_safe(character)` {#ccbcharactersapi-is_safe}

检查是否处于安全状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.is_underwater -->
#### `ccb.services.characters.is_underwater(character)` {#ccbcharactersapi-is_underwater}

检查是否处于`underwater`状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.kill_experience -->
#### `ccb.services.characters.kill_experience(character)` {#ccbcharactersapi-kill_experience}

调用击杀经验。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.knockback -->
#### `ccb.services.characters.knockback(creature, options)` {#ccbcharactersapi-knockback}

调用击退。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `options`（[<code>CcbCharacterKnockbackOptions</code>](#ccbcharacterknockbackoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.limb_score -->
#### `ccb.services.characters.limb_score(character, score, body_part_type)` {#ccbcharactersapi-limb_score}

调用limb 得分。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `score`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 得分的游戏 ID。
    - `body_part_type`（<code>string</code>，可选）— 身体部件类型的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.modify_attributes -->
#### `ccb.services.characters.modify_attributes(character, deltas)` {#ccbcharactersapi-modify_attributes}

调整属性。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `deltas`（[<code>CcbCharacterAttributeMutation</code>](#ccbcharacterattributemutation)）— 指定变化量。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.modify_kill_xp -->
#### `ccb.services.characters.modify_kill_xp(character, delta)` {#ccbcharactersapi-modify_kill_xp}

调整击杀 xp。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.nearby -->
#### `ccb.services.characters.nearby(observer, options)` {#ccbcharactersapi-nearby}

调用附近。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 观察者的临时句柄。
    - `options`（[<code>CcbCharacterNearbyOptions</code>](#ccbcharacternearbyoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbCharactersApi.open_topic -->
#### `ccb.services.characters.open_topic(character, topic)` {#ccbcharactersapi-open_topic}

调用打开对话主题。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `topic`（<code>string</code>）— 对话主题的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.pick_body_part -->
#### `ccb.services.characters.pick_body_part(character, options)` {#ccbcharactersapi-pick_body_part}

调用pick 身体部件。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbCharacterBodyPartPickOptions</code>](#ccbcharacterbodypartpickoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.prevent_death -->
#### `ccb.services.characters.prevent_death(character)` {#ccbcharactersapi-prevent_death}

调用prevent 死亡。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.random_body_part -->
#### `ccb.services.characters.random_body_part(character, main_parts_only)` {#ccbcharactersapi-random_body_part}

调用随机身体部件。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `main_parts_only`（<code>boolean</code>，可选）— 是否开启main 部件仅。
- **返回值**
    - 返回 [<code>CcbBodyPartIdResult</code>](#ccbbodypartidresult)。

<!-- ccb-lua-function:CcbCharactersApi.ranged_attack -->
#### `ccb.services.characters.ranged_attack(attacker, target)` {#ccbcharactersapi-ranged_attack}

调用ranged 攻击。

- **参数**
    - `attacker`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 攻击者的临时句柄。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.recalculate_enchantments -->
#### `ccb.services.characters.recalculate_enchantments(character)` {#ccbcharactersapi-recalculate_enchantments}

调用`recalculate_enchantments`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_attributes -->
#### `ccb.services.characters.set_attributes(character, values)` {#ccbcharactersapi-set_attributes}

设置属性。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `values`（[<code>CcbCharacterAttributeMutation</code>](#ccbcharacterattributemutation)）— 指定数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_demographics -->
#### `ccb.services.characters.set_demographics(character, updates)` {#ccbcharactersapi-set_demographics}

设置`demographics`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `updates`（[<code>CcbCharacterDemographicsUpdate</code>](#ccbcharacterdemographicsupdate)）— 指定`updates`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_faction_relationship -->
#### `ccb.services.characters.set_faction_relationship(source, target, relationship, enabled)` {#ccbcharactersapi-set_faction_relationship}

设置派系关系。

- **参数**
    - `source`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 来源的临时句柄。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
    - `relationship`（<code>string</code>）— 关系的名称或 ID。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_gender -->
#### `ccb.services.characters.set_gender(character, gender)` {#ccbcharactersapi-set_gender}

设置性别。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `gender`（<code>CcbCharacterGender</code>）— 指定性别。
- **返回值**
    - 返回 [<code>CcbCharacterSetGenderResult</code>](#ccbcharactersetgenderresult)。

<!-- ccb-lua-function:CcbCharactersApi.set_hp -->
#### `ccb.services.characters.set_hp(character, body_part, hp, native_fallback)` {#ccbcharactersapi-set_hp}

设置生命值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `hp`（<code>integer</code>）— 生命值（数值）。
    - `native_fallback`（<code>boolean</code>，可选）— 是否开启原生默认值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_hp_group -->
#### `ccb.services.characters.set_hp_group(character, group, hp)` {#ccbcharactersapi-set_hp_group}

设置生命值分组。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `group`（<code>&#x27;ALL&#x27;|&#x27;ALL_MAJOR&#x27;|&#x27;ALL_MINOR&#x27;</code>）— 指定分组。
    - `hp`（<code>integer</code>）— 生命值（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_kill_xp -->
#### `ccb.services.characters.set_kill_xp(character, value)` {#ccbcharactersapi-set_kill_xp}

设置击杀 xp。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `value`（<code>integer</code>）— 要写入的值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCharactersApi.set_movement_mode -->
#### `ccb.services.characters.set_movement_mode(character, mode)` {#ccbcharactersapi-set_movement_mode}

设置移动模式。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mode`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 模式的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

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
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local snap = ccb.services.characters.snapshot(avatar)
  if snap.ok then
      ccb.services.message("角色：" .. tostring(snap.value.name))
  end
  ```

<!-- ccb-lua-function:CcbCharactersApi.training_offers -->
#### `ccb.services.characters.training_offers(trainer, student)` {#ccbcharactersapi-training_offers}

调用训练 offers。

- **参数**
    - `trainer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `trainer`的临时句柄。
    - `student`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 学员的临时句柄。
- **返回值**
    - 返回 [<code>CcbCharacterTrainingOffersResult</code>](#ccbcharactertrainingoffersresult)。

### CcbNeedsApi

<!-- ccb-lua-class:CcbNeedsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17034</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17034)

生理需求相关接口集合。

**函数与方法 (32):**

<!-- ccb-lua-function:CcbNeedsApi.add_morale -->
#### `ccb.services.needs.add_morale(character, type, bonus, options)` {#ccbneedsapi-add_morale}

添加士气。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 类型的游戏 ID。
    - `bonus`（<code>integer</code>）— 加成的数值。
    - `options`（[<code>CcbNeedsMoraleOptions</code>](#ccbneedsmoraleoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.clear_morale -->
#### `ccb.services.needs.clear_morale(character)` {#ccbneedsapi-clear_morale}

移除或清除士气。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.daily_calories -->
#### `ccb.services.needs.daily_calories(character, day, kind)` {#ccbneedsapi-daily_calories}

调用daily 热量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `day`（<code>integer</code>，可选）— 白天的数值。
    - `kind`（<code>string</code>，可选）— 类型的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.fall_asleep -->
#### `ccb.services.needs.fall_asleep(character, duration)` {#ccbneedsapi-fall_asleep}

调用`fall_asleep`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.fill_stomach -->
#### `ccb.services.needs.fill_stomach(character, capacity_fraction, calories_per_ml)` {#ccbneedsapi-fill_stomach}

调用`fill_stomach`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `capacity_fraction`（<code>number</code>）— 容量 fraction的数值。
    - `calories_per_ml`（<code>number</code>）— 热量 per 毫升的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get -->
#### `ccb.services.needs.get(character)` {#ccbneedsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get_base_pain -->
#### `ccb.services.needs.get_base_pain(creature)` {#ccbneedsapi-get_base_pain}

读取基础疼痛。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get_gut_calories -->
#### `ccb.services.needs.get_gut_calories(character)` {#ccbneedsapi-get_gut_calories}

读取gut 热量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get_gut_vitamin -->
#### `ccb.services.needs.get_gut_vitamin(character, id)` {#ccbneedsapi-get_gut_vitamin}

读取gut 维生素。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.get_vitamin -->
#### `ccb.services.needs.get_vitamin(character, id)` {#ccbneedsapi-get_vitamin}

读取维生素。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify -->
#### `ccb.services.needs.modify(character, deltas)` {#ccbneedsapi-modify}

调用修改。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `deltas`（[<code>CcbNeedsSetOptions</code>](#ccbneedssetoptions)）— 指定变化量。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_base_pain -->
#### `ccb.services.needs.modify_base_pain(creature, delta)` {#ccbneedsapi-modify_base_pain}

调整基础疼痛。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_calories -->
#### `ccb.services.needs.modify_calories(character, delta, ignore_weariness)` {#ccbneedsapi-modify_calories}

调整热量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
    - `ignore_weariness`（<code>boolean</code>，可选）— 是否开启`ignore_weariness`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_calories -->
#### `ccb.services.needs.modify_gut_calories(character, delta)` {#ccbneedsapi-modify_gut_calories}

调整gut 热量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_gut_vitamin -->
#### `ccb.services.needs.modify_gut_vitamin(character, id, delta)` {#ccbneedsapi-modify_gut_vitamin}

调整gut 维生素。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_health -->
#### `ccb.services.needs.modify_health(character, deltas)` {#ccbneedsapi-modify_health}

调整健康。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `deltas`（[<code>CcbHealthDeltas</code>](#ccbhealthdeltas)）— 指定变化量。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_pain -->
#### `ccb.services.needs.modify_pain(character, delta)` {#ccbneedsapi-modify_pain}

调整疼痛。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_raw_pain -->
#### `ccb.services.needs.modify_raw_pain(character, delta)` {#ccbneedsapi-modify_raw_pain}

调整raw 疼痛。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_sleep -->
#### `ccb.services.needs.modify_sleep(character, adjustments)` {#ccbneedsapi-modify_sleep}

调整睡眠。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `adjustments`（[<code>CcbNeedsSleepAdjustments</code>](#ccbneedssleepadjustments)）— 指定调整。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.modify_vitamin -->
#### `ccb.services.needs.modify_vitamin(character, id, delta)` {#ccbneedsapi-modify_vitamin}

调整维生素。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.morale -->
#### `ccb.services.needs.morale(character, type)` {#ccbneedsapi-morale}

调用士气。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 类型的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.relieve_pain -->
#### `ccb.services.needs.relieve_pain(character, amount, thermal_relief, duration)` {#ccbneedsapi-relieve_pain}

调用relieve 疼痛。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `amount`（<code>integer</code>）— 数量或数值。
    - `thermal_relief`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 热损伤 relief的游戏 ID。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.remove_morale -->
#### `ccb.services.needs.remove_morale(character, type)` {#ccbneedsapi-remove_morale}

移除或清除士气。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 类型的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.reset_sleep -->
#### `ccb.services.needs.reset_sleep(character, scope)` {#ccbneedsapi-reset_sleep}

重置睡眠。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `scope`（<code>string</code>）— 作用域的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set -->
#### `ccb.services.needs.set(character, values)` {#ccbneedsapi-set}

调用设置。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `values`（[<code>CcbNeedsSetOptions</code>](#ccbneedssetoptions)）— 指定数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_base_pain -->
#### `ccb.services.needs.set_base_pain(creature, amount)` {#ccbneedsapi-set_base_pain}

设置基础疼痛。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_calories -->
#### `ccb.services.needs.set_calories(character, kcal)` {#ccbneedsapi-set_calories}

设置热量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `kcal`（<code>integer</code>）— 千卡的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_gut_calories -->
#### `ccb.services.needs.set_gut_calories(character, kcal)` {#ccbneedsapi-set_gut_calories}

设置gut 热量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `kcal`（<code>integer</code>）— 千卡的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_gut_vitamin -->
#### `ccb.services.needs.set_gut_vitamin(character, id, amount)` {#ccbneedsapi-set_gut_vitamin}

设置gut 维生素。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_health -->
#### `ccb.services.needs.set_health(character, adjustments)` {#ccbneedsapi-set_health}

设置健康。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `adjustments`（[<code>CcbNeedsHealthAdjustments</code>](#ccbneedshealthadjustments)）— 指定调整。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.set_vitamin -->
#### `ccb.services.needs.set_vitamin(character, id, amount)` {#ccbneedsapi-set_vitamin}

设置维生素。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbNeedsApi.vomit -->
#### `ccb.services.needs.vomit(character)` {#ccbneedsapi-vomit}

调用`vomit`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformWoundsApi

<!-- ccb-lua-class:CcbPlatformWoundsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18817</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18817)

平台伤口相关接口集合。

**函数与方法 (11):**

<!-- ccb-lua-function:CcbPlatformWoundsApi.add -->
#### `ccb.services.wounds.add(character, body_part, wound)` {#ccbplatformwoundsapi-add}

调用添加。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤口的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.add_unbounded -->
#### `ccb.services.wounds.add_unbounded(character, body_part, wound)` {#ccbplatformwoundsapi-add_unbounded}

添加`unbounded`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤口的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.count -->
#### `ccb.services.wounds.count(character, wound, body_part)` {#ccbplatformwoundsapi-count}

调用数量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤口的游戏 ID。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.record_last_damage -->
#### `ccb.services.wounds.record_last_damage(character, body_part, amount, pain)` {#ccbplatformwoundsapi-record_last_damage}

调用记录最后伤害。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `amount`（<code>integer</code>）— 数量或数值。
    - `pain`（<code>integer</code>，可选）— 疼痛的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove -->
#### `ccb.services.wounds.remove(character, body_part, wound)` {#ccbplatformwoundsapi-remove}

调用移除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤口的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_direct -->
#### `ccb.services.wounds.remove_all_direct(character, body_part, wound)` {#ccbplatformwoundsapi-remove_all_direct}

移除或清除全部 direct。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤口的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.remove_all_parts -->
#### `ccb.services.wounds.remove_all_parts(character, wound, body_part)` {#ccbplatformwoundsapi-remove_all_parts}

移除或清除全部部件。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `wound`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤口的游戏 ID。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.restore_thermal_snapshot -->
#### `ccb.services.wounds.restore_thermal_snapshot(character, slot, options)` {#ccbplatformwoundsapi-restore_thermal_snapshot}

读取restore 热损伤的当前状态快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `slot`（<code>string</code>）— 槽位的名称或 ID。
    - `options`（[<code>CcbThermalSnapshotRestoreOptions</code>](#ccbthermalsnapshotrestoreoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.revert_last_damage -->
#### `ccb.services.wounds.revert_last_damage(character, revert)` {#ccbplatformwoundsapi-revert_last_damage}

调用revert 最后伤害。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `revert`（<code>boolean</code>）— 是否开启`revert`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.save_thermal_snapshot -->
#### `ccb.services.wounds.save_thermal_snapshot(character, slot, include_hp)` {#ccbplatformwoundsapi-save_thermal_snapshot}

读取保存热损伤的当前状态快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `slot`（<code>string</code>）— 槽位的名称或 ID。
    - `include_hp`（<code>boolean</code>，可选）— 是否开启包含生命值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformWoundsApi.snapshot -->
#### `ccb.services.wounds.snapshot(character, body_part)` {#ccbplatformwoundsapi-snapshot}

读取当前状态快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbVitaminsApi

<!-- ccb-lua-class:CcbVitaminsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20777</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20777)

维生素相关接口集合。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbVitaminsApi.definition -->
#### `ccb.services.vitamins.definition(id)` {#ccbvitaminsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbVitaminsApi.definitions -->
#### `ccb.services.vitamins.definitions(options)` {#ccbvitaminsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbVitaminDefinitionQuery</code>](#ccbvitamindefinitionquery)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbVitaminsApi.get -->
#### `ccb.services.vitamins.get(character, id)` {#ccbvitaminsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVitaminsApi.list -->
#### `ccb.services.vitamins.list(character, options)` {#ccbvitaminsapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbVitaminStateQueryOptions</code>](#ccbvitaminstatequeryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVitaminsApi.modify -->
#### `ccb.services.vitamins.modify(character, id, delta)` {#ccbvitaminsapi-modify}

调用修改。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVitaminsApi.reset_daily -->
#### `ccb.services.vitamins.reset_daily(character, id)` {#ccbvitaminsapi-reset_daily}

重置`daily`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbVitaminsApi.set -->
#### `ccb.services.vitamins.set(character, id, amount)` {#ccbvitaminsapi-set}

调用设置。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbAddictionsApi

<!-- ccb-lua-class:CcbAddictionsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16229</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16229)

成瘾相关接口集合。

**函数与方法 (8):**

<!-- ccb-lua-function:CcbAddictionsApi.definition -->
#### `ccb.services.addictions.definition(id)` {#ccbaddictionsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbAddictionsApi.definitions -->
#### `ccb.services.addictions.definitions(options)` {#ccbaddictionsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbAddictionQueryOptions</code>](#ccbaddictionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbAddictionsApi.expose -->
#### `ccb.services.addictions.expose(character, id, strength)` {#ccbaddictionsapi-expose}

调用`expose`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `strength`（<code>integer</code>）— 强度的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.get -->
#### `ccb.services.addictions.get(character, id)` {#ccbaddictionsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.list -->
#### `ccb.services.addictions.list(character, options)` {#ccbaddictionsapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbAddictionQueryOptions</code>](#ccbaddictionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.remove -->
#### `ccb.services.addictions.remove(character, id)` {#ccbaddictionsapi-remove}

调用移除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.run_effect -->
#### `ccb.services.addictions.run_effect(character, id)` {#ccbaddictionsapi-run_effect}

调用运行状态效果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAddictionsApi.set -->
#### `ccb.services.addictions.set(character, id, adjustments)` {#ccbaddictionsapi-set}

调用设置。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `adjustments`（[<code>CcbAddictionSetAdjustments</code>](#ccbaddictionsetadjustments)）— 指定调整。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformMoraleApi

<!-- ccb-lua-class:CcbPlatformMoraleApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20075</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20075)

平台士气相关接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformMoraleApi.add -->
#### `ccb.services.morale.add(character, id, bonus, max_bonus, options)` {#ccbplatformmoraleapi-add}

调用添加。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `bonus`（<code>integer</code>）— 加成的数值。
    - `max_bonus`（<code>integer</code>）— 最大加成的数值。
    - `options`（[<code>CcbPlatformMoraleOptions</code>](#ccbplatformmoraleoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMoraleApi.remove -->
#### `ccb.services.morale.remove(character, id)` {#ccbplatformmoraleapi-remove}

调用移除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbSkillsApi

<!-- ccb-lua-class:CcbSkillsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18967</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18967)

技能相关接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbSkillsApi.definition -->
#### `ccb.services.skills.definition(id)` {#ccbskillsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbSkillsApi.definitions -->
#### `ccb.services.skills.definitions(options)` {#ccbskillsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbSkillQueryOptions</code>](#ccbskillqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbSkillsApi.get -->
#### `ccb.services.skills.get(character, id)` {#ccbskillsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.level -->
#### `ccb.services.skills.level(character, id)` {#ccbskillsapi-level}

调用等级。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.list -->
#### `ccb.services.skills.list(character, options)` {#ccbskillsapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbSkillQueryOptions</code>](#ccbskillqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.offered -->
#### `ccb.services.skills.offered(teacher, student)` {#ccbskillsapi-offered}

调用`offered`。

- **参数**
    - `teacher`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `teacher`的临时句柄。
    - `student`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 学员的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.practice -->
#### `ccb.services.skills.practice(character, id, amount, options)` {#ccbskillsapi-practice}

调用练习。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
    - `options`（[<code>CcbSkillPracticeOptions</code>](#ccbskillpracticeoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.set -->
#### `ccb.services.skills.set(character, id, adjustments)` {#ccbskillsapi-set}

调用设置。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `adjustments`（[<code>CcbSkillSetOptions</code>](#ccbskillsetoptions)）— 指定调整。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.set_level -->
#### `ccb.services.skills.set_level(character, id, level)` {#ccbskillsapi-set_level}

设置等级。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSkillsApi.set_training -->
#### `ccb.services.skills.set_training(character, id, training)` {#ccbskillsapi-set_training}

设置训练。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `training`（<code>boolean</code>）— 是否开启训练。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbProficienciesApi

<!-- ccb-lua-class:CcbProficienciesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19432</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19432)

专长相关接口集合。

**函数与方法 (12):**

<!-- ccb-lua-function:CcbProficienciesApi.categories -->
#### `ccb.services.proficiencies.categories(options)` {#ccbproficienciesapi-categories}

调用分类。

- **参数**
    - `options`（[<code>CcbProficiencyQueryOptions</code>](#ccbproficiencyqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbProficienciesApi.category -->
#### `ccb.services.proficiencies.category(id)` {#ccbproficienciesapi-category}

调用分类。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbProficienciesApi.definition -->
#### `ccb.services.proficiencies.definition(id)` {#ccbproficienciesapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbProficienciesApi.definitions -->
#### `ccb.services.proficiencies.definitions(options)` {#ccbproficienciesapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbProficiencyQueryOptions</code>](#ccbproficiencyqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbProficienciesApi.get -->
#### `ccb.services.proficiencies.get(character, id)` {#ccbproficienciesapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.grant -->
#### `ccb.services.proficiencies.grant(character, id, options)` {#ccbproficienciesapi-grant}

调用授予。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `options`（[<code>CcbProficiencyGrantOptions</code>](#ccbproficiencygrantoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.has_id_text -->
#### `ccb.services.proficiencies.has_id_text(character, id_text)` {#ccbproficienciesapi-has_id_text}

判断是否拥有ID 文本。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id_text`（<code>string</code>）— ID 文本。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.list -->
#### `ccb.services.proficiencies.list(character, options)` {#ccbproficienciesapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbProficiencyStateOptions</code>](#ccbproficiencystateoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.practice -->
#### `ccb.services.proficiencies.practice(character, id, amount)` {#ccbproficienciesapi-practice}

调用练习。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `amount`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.remove -->
#### `ccb.services.proficiencies.remove(character, id)` {#ccbproficienciesapi-remove}

调用移除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.set_practiced_time -->
#### `ccb.services.proficiencies.set_practiced_time(character, id, progress)` {#ccbproficienciesapi-set_practiced_time}

设置practiced 时间。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `progress`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 进度的持续时长。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbProficienciesApi.set_progress -->
#### `ccb.services.proficiencies.set_progress(character, id, progress)` {#ccbproficienciesapi-set_progress}

设置进度。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `progress`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 进度的持续时长。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMutationsApi

<!-- ccb-lua-class:CcbMutationsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19498)

突变相关接口集合。

**函数与方法 (23):**

<!-- ccb-lua-function:CcbMutationsApi.category_count -->
#### `ccb.services.mutations.category_count(character, category, count_type, owned_only)` {#ccbmutationsapi-category_count}

调用分类数量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分类的游戏 ID。
    - `count_type`（<code>&quot;POSITIVE&quot;|&quot;NEGATIVE&quot;|&quot;ALL&quot;</code>，可选）— 指定数量类型。
    - `owned_only`（<code>boolean</code>，可选）— 是否开启owned 仅。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.definition -->
#### `ccb.services.mutations.definition(id)` {#ccbmutationsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbMutationsApi.definitions -->
#### `ccb.services.mutations.definitions(options)` {#ccbmutationsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbMutationDefinitionQuery</code>](#ccbmutationdefinitionquery)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbMutationsApi.erase -->
#### `ccb.services.mutations.erase(character, mutation)` {#ccbmutationsapi-erase}

调用清除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.get -->
#### `ccb.services.mutations.get(character, id)` {#ccbmutationsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.grant -->
#### `ccb.services.mutations.grant(character, mutation, variant)` {#ccbmutationsapi-grant}

调用授予。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
    - `variant`（<code>string</code>，可选）— 变体的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.has -->
#### `ccb.services.mutations.has(character, mutation)` {#ccbmutationsapi-has}

调用是否拥有。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.has_id_text -->
#### `ccb.services.mutations.has_id_text(character, id_text)` {#ccbmutationsapi-has_id_text}

判断是否拥有ID 文本。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id_text`（<code>string</code>）— ID 文本。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.invoke_activation -->
#### `ccb.services.mutations.invoke_activation(character, mutation, active)` {#ccbmutationsapi-invoke_activation}

调用invoke 激活。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
    - `active`（<code>boolean</code>）— 控制启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable -->
#### `ccb.services.mutations.is_purifiable(character, mutation)` {#ccbmutationsapi-is_purifiable}

检查是否处于`purifiable`状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.is_purifiable_id_text -->
#### `ccb.services.mutations.is_purifiable_id_text(character, id_text)` {#ccbmutationsapi-is_purifiable_id_text}

检查是否处于purifiable ID 文本状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id_text`（<code>string</code>）— ID 文本。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.is_visible_to -->
#### `ccb.services.mutations.is_visible_to(observed, observer, mutation)` {#ccbmutationsapi-is_visible_to}

检查是否处于可见到状态。

- **参数**
    - `observed`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `observed`的临时句柄。
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 观察者的临时句柄。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.list -->
#### `ccb.services.mutations.list(character, options)` {#ccbmutationsapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbMutationStateQueryOptions</code>](#ccbmutationstatequeryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.mutate -->
#### `ccb.services.mutations.mutate(character, true_random_chance, use_vitamins)` {#ccbmutationsapi-mutate}

调用`mutate`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `true_random_chance`（<code>integer</code>，可选）— true 随机概率的数值。
    - `use_vitamins`（<code>boolean</code>，可选）— 是否开启使用维生素。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.mutate_category -->
#### `ccb.services.mutations.mutate_category(character, category, use_vitamins, true_random)` {#ccbmutationsapi-mutate_category}

调用mutate 分类。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 分类的游戏 ID。
    - `use_vitamins`（<code>boolean</code>，可选）— 是否开启使用维生素。
    - `true_random`（<code>boolean</code>，可选）— 是否开启true 随机。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.mutate_towards -->
#### `ccb.services.mutations.mutate_towards(character, mutation, category, use_vitamins)` {#ccbmutationsapi-mutate_towards}

调用`mutate_towards`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 分类的游戏 ID。
    - `use_vitamins`（<code>boolean</code>，可选）— 是否开启使用维生素。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.remove -->
#### `ccb.services.mutations.remove(character, mutation)` {#ccbmutationsapi-remove}

调用移除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.remove_category -->
#### `ccb.services.mutations.remove_category(character, category)` {#ccbmutationsapi-remove_category}

移除或清除分类。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分类的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.remove_type -->
#### `ccb.services.mutations.remove_type(character, mutation_type)` {#ccbmutationsapi-remove_type}

移除或清除类型。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation_type`（<code>string</code>）— 突变类型的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.replace -->
#### `ccb.services.mutations.replace(character, mutation, variant)` {#ccbmutationsapi-replace}

调用替换。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
    - `variant`（<code>string</code>，可选）— 变体的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.set_active -->
#### `ccb.services.mutations.set_active(character, mutation, active, retrigger)` {#ccbmutationsapi-set_active}

设置启用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
    - `active`（<code>boolean</code>）— 控制启用。
    - `retrigger`（<code>boolean</code>，可选）— 是否开启`retrigger`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.set_purifiable -->
#### `ccb.services.mutations.set_purifiable(character, mutation, purifiable)` {#ccbmutationsapi-set_purifiable}

设置`purifiable`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `mutation`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 突变或特性 ID。
    - `purifiable`（<code>boolean</code>）— 是否开启`purifiable`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMutationsApi.set_variant -->
#### `ccb.services.mutations.set_variant(character, id, variant)` {#ccbmutationsapi-set_variant}

设置变体。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `variant`（<code>string</code>）— 变体的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformBionicsApi

<!-- ccb-lua-class:CcbPlatformBionicsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19679</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19679) · **继承:** [<code>CcbBionicsApi</code>](#ccbbionicsapi)

平台仿生插件相关接口集合。

**函数与方法 (14):**

<!-- ccb-lua-function:CcbPlatformBionicsApi.activate -->
#### `ccb.services.bionics.activate(character, uid)` {#ccbplatformbionicsapi-activate}

调用激活。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `uid`（<code>integer</code>）— 唯一编号的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.configure -->
#### `ccb.services.bionics.configure(character, uid, options)` {#ccbplatformbionicsapi-configure}

调用`configure`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `uid`（<code>integer</code>）— 唯一编号的数值。
    - `options`（[<code>CcbBionicConfigureOptions</code>](#ccbbionicconfigureoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.deactivate -->
#### `ccb.services.bionics.deactivate(character, uid)` {#ccbplatformbionicsapi-deactivate}

调用停用。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `uid`（<code>integer</code>）— 唯一编号的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.definitions -->
#### `ccb.services.bionics.definitions(options)` {#ccbplatformbionicsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbBionicDefinitionQueryOptions</code>](#ccbbionicdefinitionqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbPlatformBionicsApi.get -->
#### `ccb.services.bionics.get(character, uid)` {#ccbplatformbionicsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `uid`（<code>integer</code>）— 唯一编号的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.grant -->
#### `ccb.services.bionics.grant(character, id)` {#ccbplatformbionicsapi-grant}

调用授予。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.install -->
#### `ccb.services.bionics.install(character, id)` {#ccbplatformbionicsapi-install}

调用安装。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.list -->
#### `ccb.services.bionics.list(character, limit)` {#ccbplatformbionicsapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `limit`（<code>integer</code>，可选）— 单次最多返回的条数，不填则用默认值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.quote_limb_repairs -->
#### `ccb.services.bionics.quote_limb_repairs(character)` {#ccbplatformbionicsapi-quote_limb_repairs}

调用询价 limb repairs。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove -->
#### `ccb.services.bionics.remove(character, uid)` {#ccbplatformbionicsapi-remove}

调用移除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `uid`（<code>integer</code>）— 唯一编号的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.remove_type -->
#### `ccb.services.bionics.remove_type(character, id)` {#ccbplatformbionicsapi-remove_type}

移除或清除类型。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.repair_limbs -->
#### `ccb.services.bionics.repair_limbs(character)` {#ccbplatformbionicsapi-repair_limbs}

调用修理 limbs。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.set_power -->
#### `ccb.services.bionics.set_power(character, power)` {#ccbplatformbionicsapi-set_power}

设置威力。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `power`（[<code>UnitValue</code>](entrypoint-and-core.md#unitvalue)）— 指定威力。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformBionicsApi.summary -->
#### `ccb.services.bionics.summary(character)` {#ccbplatformbionicsapi-summary}

调用`summary`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformActivitiesApi

<!-- ccb-lua-class:CcbPlatformActivitiesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16497</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16497)

平台活动相关接口集合。

**函数与方法 (20):**

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_npc_job -->
#### `ccb.services.activities.assign_npc_job(handle, job)` {#ccbplatformactivitiesapi-assign_npc_job}

调用分配 NPC job。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `job`（<code>string</code>）— `job`的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.assign_timed -->
#### `ccb.services.activities.assign_timed(character, id, duration, options)` {#ccbplatformactivitiesapi-assign_timed}

调用分配 timed。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
    - `options`（[<code>CcbTimedActivityOptions</code>](#ccbtimedactivityoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.cancel -->
#### `ccb.services.activities.cancel(character)` {#ccbplatformactivitiesapi-cancel}

调用取消。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.clear_backlog -->
#### `ccb.services.activities.clear_backlog(character_handle)` {#ccbplatformactivitiesapi-clear_backlog}

移除或清除`backlog`。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.dismount -->
#### `ccb.services.activities.dismount(npc_handle)` {#ccbplatformactivitiesapi-dismount}

调用`dismount`。

- **参数**
    - `npc_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_item -->
#### `ccb.services.activities.drop_item(character_handle, item_handle, quantity, placement, force_ground)` {#ccbplatformactivitiesapi-drop_item}

调用丢弃物品。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品的临时句柄。
    - `quantity`（<code>integer</code>）— 数量（数值）。
    - `placement`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— `placement`的地图坐标。
    - `force_ground`（<code>boolean</code>，可选）— 是否开启强制 ground。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.drop_nonfavorite_items -->
#### `ccb.services.activities.drop_nonfavorite_items(npc_handle)` {#ccbplatformactivitiesapi-drop_nonfavorite_items}

调用丢弃 nonfavorite 物品。

- **参数**
    - `npc_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_interruption -->
#### `ccb.services.activities.offer_interruption(reason)` {#ccbplatformactivitiesapi-offer_interruption}

调用提供 interruption。

- **参数**
    - `reason`（<code>string</code>）— 原因的名称或 ID。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.offer_portal_storm_interruption -->
#### `ccb.services.activities.offer_portal_storm_interruption(message)` {#ccbplatformactivitiesapi-offer_portal_storm_interruption}

调用提供 portal storm interruption。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
- **返回值**
    - 返回 `any` 对象。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_at -->
#### `ccb.services.activities.pickup_at(character_handle, target, options)` {#ccbplatformactivitiesapi-pickup_at}

调用拾取位置。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `target`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标对象或位置。
    - `options`（[<code>CcbPickupAtOptions</code>](services-items.md#ccbpickupatoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.pickup_item -->
#### `ccb.services.activities.pickup_item(character_handle, item_handle, quantity, autopickup)` {#ccbplatformactivitiesapi-pickup_item}

调用拾取物品。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品的临时句柄。
    - `quantity`（<code>integer</code>）— 数量（数值）。
    - `autopickup`（<code>boolean</code>，可选）— 是否开启`autopickup`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.read -->
#### `ccb.services.activities.read(character_handle, book_handle, duration, ereader_handle, continuous, learner_handle)` {#ccbplatformactivitiesapi-read}

调用读取。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `book_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
    - `ereader_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 目标对象的临时句柄。
    - `continuous`（<code>boolean</code>，可选）— 是否开启`continuous`。
    - `learner_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.resume -->
#### `ccb.services.activities.resume(character_handle)` {#ccbplatformactivitiesapi-resume}

调用`resume`。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.revert_npc_job -->
#### `ccb.services.activities.revert_npc_job(handle)` {#ccbplatformactivitiesapi-revert_npc_job}

调用`revert_npc_job`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.snapshot -->
#### `ccb.services.activities.snapshot(character)` {#ccbplatformactivitiesapi-snapshot}

读取当前状态快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.socialize -->
#### `ccb.services.activities.socialize(character_handle, partner_handle, duration)` {#ccbplatformactivitiesapi-socialize}

调用`socialize`。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `partner_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.start_training -->
#### `ccb.services.activities.start_training(teacher_handle, trainee_handles, subject_id, duration)` {#ccbplatformactivitiesapi-start_training}

调用开始训练。

- **参数**
    - `teacher_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `trainee_handles`（<code>table</code>）— trainee 句柄键值表。
    - `subject_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— `subject_id`的游戏 ID。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.suspend -->
#### `ccb.services.activities.suspend(character_handle)` {#ccbplatformactivitiesapi-suspend}

调用`suspend`。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.target_practice -->
#### `ccb.services.activities.target_practice(character_handle)` {#ccbplatformactivitiesapi-target_practice}

调用目标练习。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformActivitiesApi.wait_for_npc -->
#### `ccb.services.activities.wait_for_npc(character_handle, npc_handle, duration)` {#ccbplatformactivitiesapi-wait_for_npc}

调用wait 对应 NPC。

- **参数**
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `npc_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时长（可用 `ccb.services.time.turns(...)` 生成）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformProgressionApi

<!-- ccb-lua-class:CcbPlatformProgressionApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20111</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20111)

平台进度相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformProgressionApi.grant_random_missing -->
#### `ccb.services.progression.grant_random_missing(character, kind, ids)` {#ccbplatformprogressionapi-grant_random_missing}

调用授予随机 missing。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `kind`（<code>CcbProgressionKind</code>）— 指定类型。
    - `ids`（<code>GameId[]</code>）— ID 列表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformAchievementsApi

<!-- ccb-lua-class:CcbPlatformAchievementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18749</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18749) · **继承:** [<code>CcbAchievementsApi</code>](#ccbachievementsapi)

平台成就相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbPlatformAchievementsApi.complete -->
#### `ccb.services.achievements.complete(id)` {#ccbplatformachievementsapi-complete}

调用完成。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbStatisticsApi

<!-- ccb-lua-class:CcbStatisticsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16366</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16366)

统计相关接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbStatisticsApi.definition -->
#### `ccb.services.statistics.definition(id)` {#ccbstatisticsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbStatisticsApi.definitions -->
#### `ccb.services.statistics.definitions(options)` {#ccbstatisticsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbStatisticsApi.event -->
#### `ccb.services.statistics.event(name, options)` {#ccbstatisticsapi-event}

调用事件。

- **参数**
    - `name`（<code>string</code>）— 名称。
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.event_types -->
#### `ccb.services.statistics.event_types(options)` {#ccbstatisticsapi-event_types}

调用事件类型。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbStatisticsApi.score -->
#### `ccb.services.statistics.score(id)` {#ccbstatisticsapi-score}

调用得分。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.scores -->
#### `ccb.services.statistics.scores(options)` {#ccbstatisticsapi-scores}

调用`scores`。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.transformation -->
#### `ccb.services.statistics.transformation(id, options)` {#ccbstatisticsapi-transformation}

调用变形。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.transformations -->
#### `ccb.services.statistics.transformations(options)` {#ccbstatisticsapi-transformations}

调用`transformations`。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbStatisticsApi.value -->
#### `ccb.services.statistics.value(id)` {#ccbstatisticsapi-value}

调用值。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbStatisticsApi.values -->
#### `ccb.services.statistics.values(options)` {#ccbstatisticsapi-values}

调用数值。

- **参数**
    - `options`（[<code>CcbStatisticsQueryOptions</code>](#ccbstatisticsqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbAchievementsApi

<!-- ccb-lua-class:CcbAchievementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18717</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18717)

成就相关接口集合。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbAchievementsApi.definition -->
#### `CcbAchievementsApi.definition(id)` {#ccbachievementsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbAchievementsApi.definitions -->
#### `CcbAchievementsApi.definitions(options)` {#ccbachievementsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbAchievementQueryOptions</code>](#ccbachievementqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbAchievementsApi.get -->
#### `CcbAchievementsApi.get(id)` {#ccbachievementsapi-get}

调用读取。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAchievementsApi.list -->
#### `CcbAchievementsApi.list(options)` {#ccbachievementsapi-list}

列出当前条目。

- **参数**
    - `options`（[<code>CcbAchievementQueryOptions</code>](#ccbachievementqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAchievementsApi.report -->
#### `CcbAchievementsApi.report(id, completion)` {#ccbachievementsapi-report}

调用`report`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `completion`（<code>string</code>）— `completion`的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAchievementsApi.reset -->
#### `CcbAchievementsApi.reset(id)` {#ccbachievementsapi-reset}

调用重置。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbAchievementsApi.set_enabled -->
#### `CcbAchievementsApi.set_enabled(enabled)` {#ccbachievementsapi-set_enabled}

设置已启用。

- **参数**
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbBionicsApi

<!-- ccb-lua-class:CcbBionicsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19051</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19051)

仿生插件相关接口集合。

**函数与方法 (5):**

<!-- ccb-lua-function:CcbBionicsApi.definition -->
#### `CcbBionicsApi.definition(bionic)` {#ccbbionicsapi-definition}

调用定义。

- **参数**
    - `bionic`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 仿生插件（CBM）ID。
- **返回值**
    - 返回 [<code>CcbBionicDefinition</code>](#ccbbionicdefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:CcbBionicsApi.grant -->
#### `CcbBionicsApi.grant(character, bionic)` {#ccbbionicsapi-grant}

调用授予。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `bionic`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 仿生插件（CBM）ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbBionicsApi.has -->
#### `CcbBionicsApi.has(character, bionic)` {#ccbbionicsapi-has}

调用是否拥有。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `bionic`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 仿生插件（CBM）ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbBionicsApi.remove_type -->
#### `CcbBionicsApi.remove_type(character, bionic)` {#ccbbionicsapi-remove_type}

移除或清除类型。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `bionic`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 仿生插件（CBM）ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbBionicsApi.summary -->
#### `CcbBionicsApi.summary(character)` {#ccbbionicsapi-summary}

调用`summary`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMoraleApi

<!-- ccb-lua-class:CcbMoraleApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19028)

士气相关接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbMoraleApi.add -->
#### `CcbMoraleApi.add(character, morale, bonus, max_bonus, options)` {#ccbmoraleapi-add}

调用添加。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `morale`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 士气的游戏 ID。
    - `bonus`（<code>integer</code>）— 加成的数值。
    - `max_bonus`（<code>integer</code>）— 最大加成的数值。
    - `options`（[<code>CcbMoraleAddOptions</code>](#ccbmoraleaddoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMoraleApi.remove -->
#### `CcbMoraleApi.remove(character, morale)` {#ccbmoraleapi-remove}

调用移除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `morale`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 士气的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbAchievementQueryOptions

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

### CcbAddictionQueryOptions

<!-- ccb-lua-class:CcbAddictionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16220</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16220)

配置ccb 成瘾查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbAddictionSetAdjustments

<!-- ccb-lua-class:CcbAddictionSetAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16225</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16225)

用于描述成瘾设置调整的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>intensity?</code> | <code>integer</code> | 强度的数值。 |
| <code>sated?</code> | <code>integer</code> | `sated`的数值。 |

### CcbBionicConfigureOptions

<!-- ccb-lua-class:CcbBionicConfigureOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19674</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19674)

配置ccb 仿生插件 configure时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>auto_shutdown?</code> | <code>boolean</code> | 是否开启自动 shutdown。 |
| <code>safe_fuel_threshold?</code> | <code>number</code> | 安全燃料阈值（数值）。 |
| <code>show_sprite?</code> | <code>boolean</code> | 是否开启show 贴图。 |

### CcbBionicDefinition

<!-- ccb-lua-class:CcbBionicDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19048</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19048)

ccb 仿生插件构建器，可继续链式设置属性。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### CcbBionicDefinitionQueryOptions

<!-- ccb-lua-class:CcbBionicDefinitionQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19669)

配置ccb 仿生插件定义查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbBodyPartIdResult

<!-- ccb-lua-class:CcbBodyPartIdResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14578</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14578) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 身体部件 ID的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>GameId&#124;nil</code> | 操作成功时返回的具体结果数据。 |

### CcbBodyPartsResult

<!-- ccb-lua-class:CcbBodyPartsResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14581</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14581) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 身体部件的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>GameId[]&#124;nil</code> | 操作成功时返回的具体结果数据。 |

### CcbCharacterActivityStateSnapshot

<!-- ccb-lua-class:CcbCharacterActivityStateSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20354)

ccb 角色活动状态的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>active</code> | <code>boolean</code> | 当前是否处于启用状态。 |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>level_index</code> | <code>integer</code> | 等级索引的数值。 |

### CcbCharacterAdjustmentResult

<!-- ccb-lua-class:CcbCharacterAdjustmentResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14648</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14648) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色调整的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterAdjustmentValue</code>](#ccbcharacteradjustmentvalue) | 操作成功时返回的具体结果数据。 |

### CcbCharacterAdjustmentValue

<!-- ccb-lua-class:CcbCharacterAdjustmentValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14644)

用于描述角色调整值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before</code> | [<code>CcbCharacterMutableState</code>](#ccbcharactermutablestate) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbCharacterMutableState</code>](#ccbcharactermutablestate) | 对应之后的配置项。 |

### CcbCharacterAdjustments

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

### CcbCharacterAttackOptions

<!-- ccb-lua-class:CcbCharacterAttackOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14921)

配置ccb 角色攻击时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allow_special?</code> | <code>boolean</code> | 控制允许特殊。 |
| <code>allow_unarmed?</code> | <code>boolean</code> | 控制允许 unarmed。 |
| <code>forced_movecost?</code> | <code>integer</code> | `forced_movecost`的数值。 |

### CcbCharacterAttributeMutation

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

### CcbCharacterAttributesSnapshot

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

### CcbCharacterBodyPartChoiceOptions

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

### CcbCharacterBodyPartPickOptions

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

### CcbCharacterCarryingSnapshot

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

### CcbCharacterCastSpellOptions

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

### CcbCharacterCombatSnapshot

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

### CcbCharacterCountNearbyOptions

<!-- ccb-lua-class:CcbCharacterCountNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14946</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14946)

配置ccb 角色数量附近时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>attitude?</code> | <code>&#x27;any&#x27;&#124;&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;allies&#x27;&#124;&#x27;enemies&#x27;</code> | 对应态度的配置项。 |
| <code>allow_hallucinations?</code> | <code>boolean</code> | 控制允许幻觉。 |

### CcbCharacterDamageOptions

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

### CcbCharacterDemographicsUpdate

<!-- ccb-lua-class:CcbCharacterDemographicsUpdate -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14806)

用于描述角色 demographics 更新的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>age?</code> | <code>integer</code> | 年龄的数值。 |
| <code>height_cm?</code> | <code>integer</code> | 高度 cm的数值。 |
| <code>male?</code> | <code>boolean</code> | 是否开启男性。 |

### CcbCharacterDieOptions

<!-- ccb-lua-class:CcbCharacterDieOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15102</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15102)

配置ccb 角色死亡时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | 是否开启移除 corpse。 |
| <code>suppress_message?</code> | <code>boolean</code> | 是否开启suppress 消息。 |
| <code>final_effect?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | final 状态效果的游戏 ID。 |

### CcbCharacterEnvironmentSnapshot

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

### CcbCharacterExplosionOptions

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

### CcbCharacterGenderResult

<!-- ccb-lua-class:CcbCharacterGenderResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14858</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14858) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色性别的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>CcbCharacterGender</code> | 操作成功时返回的具体结果数据。 |

### CcbCharacterKnockbackOptions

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

### CcbCharacterMovementSnapshot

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

### CcbCharacterMutableState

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

### CcbCharacterNearbyOptions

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

### CcbCharacterNearbyPage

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

### CcbCharacterNeedsSnapshot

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

### CcbCharacterNpcStateSnapshot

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

### CcbCharacterSensesSnapshot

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

### CcbCharacterSetGenderResult

<!-- ccb-lua-class:CcbCharacterSetGenderResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14865</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14865) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色设置性别的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterSetGenderValue</code>](#ccbcharactersetgendervalue) | 操作成功时返回的具体结果数据。 |

### CcbCharacterSetGenderValue

<!-- ccb-lua-class:CcbCharacterSetGenderValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14861</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14861)

用于描述角色设置性别值的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>gender</code> | <code>CcbCharacterGender</code> | 对应性别的配置项。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |

### CcbCharacterSnapshot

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

### CcbCharacterTeleportOptions

<!-- ccb-lua-class:CcbCharacterTeleportOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15375</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15375) · **继承:** [<code>CcbAvatarTeleportOptions</code>](services-world.md#ccbavatarteleportoptions)

配置ccb 角色 teleport时传入的选项表。

### CcbCharacterTeleportResult

<!-- ccb-lua-class:CcbCharacterTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15385</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15385) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色 teleport的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterTeleportValue</code>](#ccbcharacterteleportvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbCharacterTeleportValue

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

### CcbCharacterTrainingOffers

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

### CcbCharacterTrainingOffersResult

<!-- ccb-lua-class:CcbCharacterTrainingOffersResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14613</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14613) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 角色训练 offers的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCharacterTrainingOffers</code>](#ccbcharactertrainingoffers) | 操作成功时返回的具体结果数据。 |

### CcbCharacterTravelSnapshot

<!-- ccb-lua-class:CcbCharacterTravelSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20359</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20359)

ccb 角色 travel的只读状态快照。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>has_path</code> | <code>boolean</code> | 控制是否拥有路径。 |

### CcbHealingResult

<!-- ccb-lua-class:CcbHealingResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14691</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14691) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 治疗的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbHealingValue</code>](#ccbhealingvalue) | 操作成功时返回的具体结果数据。 |

### CcbHealingValue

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

### CcbHealthDeltas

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

### CcbMoraleAddOptions

<!-- ccb-lua-class:CcbMoraleAddOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18929</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18929)

配置ccb 士气添加时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>decay_start?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | decay 开始的持续时长。 |
| <code>capped?</code> | <code>boolean</code> | 是否开启`capped`。 |

### CcbMovementModesSnapshot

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

### CcbMutationAttackOptions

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

### CcbMutationComfortOptions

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

### CcbMutationDefinitionQuery

<!-- ccb-lua-class:CcbMutationDefinitionQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19521</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19521)

用于描述突变定义查询的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 对应顺序的配置项。 |

### CcbMutationReflexCondition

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

### CcbMutationReflexOptions

<!-- ccb-lua-class:CcbMutationReflexOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7480)

配置ccb 突变 reflex时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>conditions</code> | <code>CcbMutationReflexCondition[]</code> | 条件列表。 |

### CcbMutationStateQueryOptions

<!-- ccb-lua-class:CcbMutationStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19493</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19493)

配置ccb 突变状态查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbMutationTransformOptions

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

### CcbMutationTypeRemoval

<!-- ccb-lua-class:CcbMutationTypeRemoval -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18916</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18916)

用于描述突变类型 removal的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>string</code> | 类型的名称或 ID。 |
| <code>removed</code> | <code>GameId[]</code> | 已移除列表。 |
| <code>removed_count</code> | <code>integer</code> | 已移除数量（数值）。 |

### CcbMutationVariantOptions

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

### CcbNeedsHealthAdjustments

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

### CcbNeedsMoraleOptions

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

### CcbNeedsSetOptions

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

### CcbNeedsSleepAdjustments

<!-- ccb-lua-class:CcbNeedsSleepAdjustments -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17024</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17024)

用于描述生理需求睡眠调整的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>daily?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | `daily`的持续时长。 |
| <code>continuous?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | `continuous`的持续时长。 |

### CcbPlatformActivityCancellation

<!-- ccb-lua-class:CcbPlatformActivityCancellation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18779</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18779) · **继承:** [<code>CcbPlatformActivityMutation</code>](#ccbplatformactivitymutation)

用于描述平台活动 cancellation的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>activity</code> | [<code>CcbPlatformCharacterActivitySnapshot</code>](#ccbplatformcharacteractivitysnapshot) | 对应活动的配置项。 |

### CcbPlatformActivityMutation

<!-- ccb-lua-class:CcbPlatformActivityMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18775</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18775)

用于描述平台活动突变的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>activity</code> | [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot) | 对应活动的配置项。 |

### CcbPlatformActivitySnapshot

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

### CcbPlatformBeforInstallsCbmActors

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmActors -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12627</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12627)

用于描述平台 befor installs cbm 角色的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>installer</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `installer`的临时句柄。 |

### CcbPlatformBeforInstallsCbmData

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

### CcbPlatformBeforInstallsCbmEvent

<!-- ccb-lua-class:CcbPlatformBeforInstallsCbmEvent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12631</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12631) · **继承:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

用于描述平台 befor installs cbm 事件的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;befor_installs_cbm&#x27;</code> | 对应类型的配置项。 |
| <code>data</code> | [<code>CcbPlatformBeforInstallsCbmData</code>](#ccbplatformbeforinstallscbmdata) | 对应数据的配置项。 |
| <code>actors</code> | [<code>CcbPlatformBeforInstallsCbmActors</code>](#ccbplatformbeforinstallscbmactors) | 对应角色的配置项。 |

### CcbPlatformBionicSummary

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

### CcbPlatformCharacterActivitySnapshot

<!-- ccb-lua-class:CcbPlatformCharacterActivitySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18770</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18770) · **继承:** [<code>CcbPlatformActivitySnapshot</code>](#ccbplatformactivitysnapshot)

ccb 平台角色活动的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>backlog_size</code> | <code>integer</code> | backlog 大小的数值。 |
| <code>backlog</code> | <code>CcbPlatformActivitySnapshot[]</code> | `backlog`列表。 |
| <code>backlog_truncated</code> | <code>boolean</code> | 是否开启backlog 已截断。 |

### CcbPlatformCharacterGenderChangedActors

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedActors -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12641</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12641)

用于描述平台角色性别变更角色的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |

### CcbPlatformCharacterGenderChangedData

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedData -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12636</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12636)

用于描述平台角色性别变更数据的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>character</code> | <code>integer</code> | 角色的数值。 |
| <code>old_male</code> | <code>boolean</code> | 是否开启旧男性。 |
| <code>new_male</code> | <code>boolean</code> | 是否开启新男性。 |

### CcbPlatformCharacterGenderChangedEvent

<!-- ccb-lua-class:CcbPlatformCharacterGenderChangedEvent -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:12644</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L12644) · **继承:** [<code>CcbPlatformNativeEvent</code>](runtime-and-events.md#ccbplatformnativeevent)

用于描述平台角色性别变更事件的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>type</code> | <code>&#x27;character_gender_changed&#x27;</code> | 对应类型的配置项。 |
| <code>data</code> | [<code>CcbPlatformCharacterGenderChangedData</code>](#ccbplatformcharactergenderchangeddata) | 对应数据的配置项。 |
| <code>actors</code> | [<code>CcbPlatformCharacterGenderChangedActors</code>](#ccbplatformcharactergenderchangedactors) | 对应角色的配置项。 |

### CcbPlatformMoraleOptions

<!-- ccb-lua-class:CcbPlatformMoraleOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20070)

配置ccb 平台士气时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>decay_start?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | decay 开始的持续时长。 |
| <code>capped?</code> | <code>boolean</code> | 是否开启`capped`。 |

### CcbPlatformWoundMutation

<!-- ccb-lua-class:CcbPlatformWoundMutation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18812)

用于描述平台伤口突变的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>before</code> | <code>CcbPlatformWoundSnapshot[]</code> | 之前列表。 |
| <code>after</code> | <code>CcbPlatformWoundSnapshot[]</code> | 之后列表。 |

### CcbPlatformWoundSnapshot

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

### CcbProficiencyGrantOptions

<!-- ccb-lua-class:CcbProficiencyGrantOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19429</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19429)

配置ccb 专长授予时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>ignore_requirements?</code> | <code>boolean</code> | 是否开启ignore 材料需求。 |

### CcbProficiencyQueryOptions

<!-- ccb-lua-class:CcbProficiencyQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19417</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19417)

配置ccb 专长查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbProficiencyStateOptions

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

### CcbProgressionGrantMissingResult

<!-- ccb-lua-class:CcbProgressionGrantMissingResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20106</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20106)

ccb 进度授予 missing的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>granted</code> | <code>boolean</code> | 是否开启`granted`。 |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |

### CcbSkillPracticeOptions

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

### CcbSkillQueryOptions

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

### CcbSkillSetOptions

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

### CcbSkillState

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

### CcbStatisticsQueryOptions

<!-- ccb-lua-class:CcbStatisticsQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16361</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16361)

配置ccb 统计查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbThermalSnapshotRestoreOptions

<!-- ccb-lua-class:CcbThermalSnapshotRestoreOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18890)

配置ccb 热损伤快照 restore时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>keep_snapshot?</code> | <code>boolean</code> | 是否开启keep 快照。 |
| <code>discard_last_damage_if_missing?</code> | <code>boolean</code> | 是否开启discard 最后伤害如果 missing。 |
| <code>fallback_hit?</code> | <code>table</code> | 默认值命中键值表。 |

### CcbTimedActivityOptions

<!-- ccb-lua-class:CcbTimedActivityOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18787</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18787)

配置ccb timed 活动时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>allow_auto_needs?</code> | <code>boolean</code> | 控制允许自动生理需求。 |

### CcbVitaminDefinitionQuery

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

### CcbVitaminStateQueryOptions

<!-- ccb-lua-class:CcbVitaminStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20772</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20772)

配置ccb 维生素状态查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |
