---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-combat
title: 战斗、怪物与法术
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
translation_source_fingerprint: a9743341c431c276d83106aecbdfda9695afa17cd4ae34e42ea1a559b6988bc2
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-combat/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-combat/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-combat/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-combat/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-combat%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-combat%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 战斗、怪物与法术

查询周围生物和怪物、处理伤害与状态效果、施放法术、切换武术流派、刷怪与尸潮。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [给游戏写逻辑](../../../../mods/scripting-and-services.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=75 volume_functions=122 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**给主角添加 30 回合的状态效果**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar then
    ccb.services.effects.add(avatar, "stim", ccb.services.time.turns(30))
end
```

## 本页包含的子模块

| 子模块 | 用途说明 | 函数数 |
| --- | --- | --- |
| [<code>ccb.services.creatures</code>](#ccbcreaturesapi) | 查询附近生物、视野、属性并处理伤害治疗 | 17 |
| [<code>ccb.services.monsters</code>](#ccbmonstersapi) | 查找附近怪物、改血量、放法术与调整敌友态度 | 13 |
| [<code>ccb.services.effects</code>](#ccbeffectsapi) | 添加、查询、调整和移除 Buff/负面效果 | 9 |
| [<code>ccb.services.spells</code>](#ccbspellsapi) | 查询、学习法术并调整法术经验与等级 | 31 |
| [<code>ccb.services.martial_arts</code>](#ccbplatformmartialartsapi) | 查询、切换武术流派与招式信息 | 15 |
| [<code>ccb.services.targeting</code>](#ccbtargetingapi) | 让玩家在地图上点选格、方向或区域 | 10 |
| [<code>ccb.services.spawns</code>](#ccbspawnsapi) | 从怪物组或配置表在地图上刷出怪物与 NPC | 9 |
| [<code>ccb.services.hordes</code>](#ccbhordesapi) | 查询、生成和警戒大地图尸潮 | 17 |

## 类型与函数详情

### CcbCreaturesApi

<!-- ccb-lua-class:CcbCreaturesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20542)

面向所有生物（玩家、NPC、怪物）的通用服务：查找附近目标、判断视野、伤害、治疗与标签检测。

**函数与方法 (17):**

<!-- ccb-lua-function:CcbCreaturesApi.at -->
#### `ccb.services.creatures.at(position, allow_hallucination)` {#ccbcreaturesapi-at}

查找指定地图格上的生物（角色、NPC 或怪物）。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `allow_hallucination`（<code>boolean</code>，可选）— 控制允许幻觉。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.avatar -->
#### `ccb.services.creatures.avatar()` {#ccbcreaturesapi-avatar}

获取当前玩家主角的句柄。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)。

<!-- ccb-lua-function:CcbCreaturesApi.can_see -->
#### `ccb.services.creatures.can_see(observer, target)` {#ccbcreaturesapi-can_see}

判断是否允许看见。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 观察者的临时句柄。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.damage -->
#### `ccb.services.creatures.damage(target, damage_type, amount, options)` {#ccbcreaturesapi-damage}

对任意生物（玩家、NPC 或怪物）造成伤害。

- **参数**
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标生物 `GameHandle`。
    - `damage_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 伤害类型 `GameId`。
    - `amount`（<code>number</code>）— 伤害数值。
    - `options`（[<code>CcbCreatureDamageOptions</code>](#ccbcreaturedamageoptions)，可选）— 可选参数。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbCreaturesApi.get_color_grading_mask -->
#### `ccb.services.creatures.get_color_grading_mask(handle)` {#ccbcreaturesapi-get_color_grading_mask}

读取颜色分级遮罩。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_body_type -->
#### `ccb.services.creatures.has_body_type(creature, body_type)` {#ccbcreaturesapi-has_body_type}

判断是否拥有身体类型。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `body_type`（<code>string</code>）— 身体类型的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_flag -->
#### `ccb.services.creatures.has_flag(creature, flag)` {#ccbcreaturesapi-has_flag}

判断是否拥有标记。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_flag_text -->
#### `ccb.services.creatures.has_flag_text(creature, flag)` {#ccbcreaturesapi-has_flag_text}

判断是否拥有标记文本。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_line_of_sight -->
#### `ccb.services.creatures.has_line_of_sight(observer, target)` {#ccbcreaturesapi-has_line_of_sight}

判断是否拥有连线的视线。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 观察者的临时句柄。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.has_species -->
#### `ccb.services.creatures.has_species(creature, species)` {#ccbcreaturesapi-has_species}

判断是否拥有物种。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `species`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物种的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.heal -->
#### `ccb.services.creatures.heal(target, body_part, amount)` {#ccbcreaturesapi-heal}

调用治疗。

- **参数**
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 指定作用的身体部位 ID，不填则作用于全身。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回 [<code>CcbHealingResult</code>](services-characters.md#ccbhealingresult)。

<!-- ccb-lua-function:CcbCreaturesApi.nearby -->
#### `ccb.services.creatures.nearby(observer, options)` {#ccbcreaturesapi-nearby}

查询某只生物周围一定半径内的其他生物列表。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为中心点的生物 `GameHandle`。
    - `options`（[<code>CcbCreatureNearbyOptions</code>](#ccbcreaturenearbyoptions)，可选）— 筛选条件（`radius`、`kind` 等）。
- **返回值**
    - 注意：成功时直接返回含 `items` 的列表表；仅出错时返回 `{ ok = false, error = ... }`。
- **常见用法**（查找主角周围 12 格内的怪物）

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
  if page.ok == false then return end
  for _, entry in ipairs(page.items) do
      -- entry.handle 是该生物的临时引用编号
  end
  ```

<!-- ccb-lua-function:CcbCreaturesApi.player_can_see -->
#### `ccb.services.creatures.player_can_see(target)` {#ccbcreaturesapi-player_can_see}

调用玩家是否能看见。

- **参数**
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象或位置。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.set_color_grading_mask -->
#### `ccb.services.creatures.set_color_grading_mask(handle, mask)` {#ccbcreaturesapi-set_color_grading_mask}

设置颜色分级遮罩。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `mask`（[<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask)，可选）— 指定遮罩。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.snapshot -->
#### `ccb.services.creatures.snapshot(handle)` {#ccbcreaturesapi-snapshot}

读取当前状态快照。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbCreaturesApi.visible_monsters -->
#### `ccb.services.creatures.visible_monsters(observer, direction)` {#ccbcreaturesapi-visible_monsters}

调用可见怪物。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 观察者的临时句柄。
    - `direction`（<code>string</code>）— 方向的名称或 ID。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbCreaturesApi.volume_ml -->
#### `ccb.services.creatures.volume_ml(creature)` {#ccbcreaturesapi-volume_ml}

调用体积毫升。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMonstersApi

<!-- ccb-lua-class:CcbMonstersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20997)

专门操作怪物的服务：查附近怪物、统计数量、施法、调整敌友态度与击杀。

**函数与方法 (13):**

<!-- ccb-lua-function:CcbMonstersApi.cast_spell -->
#### `ccb.services.monsters.cast_spell(monster, spell, options)` {#ccbmonstersapi-cast_spell}

调用施放法术。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标怪物句柄。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 法术 ID。
    - `options`（[<code>CcbCharacterCastSpellOptions</code>](services-characters.md#ccbcharactercastspelloptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.count_groups_nearby -->
#### `ccb.services.monsters.count_groups_nearby(origin, groups, options)` {#ccbmonstersapi-count_groups_nearby}

统计分组附近数量。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `groups`（<code>GameId|GameId[]</code>）— 分组列表。
    - `options`（[<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.count_nearby -->
#### `ccb.services.monsters.count_nearby(origin, ids, options)` {#ccbmonstersapi-count_nearby}

统计附近数量。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `ids`（<code>GameId[]</code>，可选）— ID 列表。
    - `options`（[<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.count_species_nearby -->
#### `ccb.services.monsters.count_species_nearby(origin, species, options)` {#ccbmonstersapi-count_species_nearby}

统计物种附近数量。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `species`（<code>GameId|GameId[]</code>）— 物种列表。
    - `options`（[<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.die -->
#### `ccb.services.monsters.die(monster, options)` {#ccbmonstersapi-die}

调用死亡。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标怪物句柄。
    - `options`（[<code>CcbMonsterDeathOptions</code>](#ccbmonsterdeathoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.modify_disposition -->
#### `ccb.services.monsters.modify_disposition(monster, deltas)` {#ccbmonstersapi-modify_disposition}

调整倾向。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标怪物句柄。
    - `deltas`（[<code>CcbMonsterDispositionOptions</code>](#ccbmonsterdispositionoptions)）— 指定变化量。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.nearby -->
#### `ccb.services.monsters.nearby(origin, radius, ids)` {#ccbmonstersapi-nearby}

调用附近。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 起点坐标。
    - `radius`（<code>integer</code>）— 作用或搜索半径（格数）。
    - `ids`（<code>GameId[]</code>，可选）— ID 列表。
- **返回值**
    - 返回 [<code>CcbNearbyMonstersResult</code>](#ccbnearbymonstersresult)。

<!-- ccb-lua-function:CcbMonstersApi.seeing_position -->
#### `ccb.services.monsters.seeing_position(position, radius)` {#ccbmonstersapi-seeing_position}

调用视野内坐标。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `radius`（<code>integer</code>）— 作用或搜索半径（格数）。
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbMonstersApi.set_disposition -->
#### `ccb.services.monsters.set_disposition(monster, values)` {#ccbmonstersapi-set_disposition}

设置倾向。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标怪物句柄。
    - `values`（[<code>CcbMonsterDispositionOptions</code>](#ccbmonsterdispositionoptions)）— 指定数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.set_friendly -->
#### `ccb.services.monsters.set_friendly(monster, friendly)` {#ccbmonstersapi-set_friendly}

设置友好。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标怪物句柄。
    - `friendly`（<code>boolean</code>）— 是否开启友好。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.set_hp -->
#### `ccb.services.monsters.set_hp(monster, hp)` {#ccbmonstersapi-set_hp}

设置生命值。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标怪物句柄。
    - `hp`（<code>integer</code>）— 生命值（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.set_summon -->
#### `ccb.services.monsters.set_summon(monster, lifespan, summoner, temporary_drop_items)` {#ccbmonstersapi-set_summon}

设置`summon`。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标怪物句柄。
    - `lifespan`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 寿命的持续时长。
    - `summoner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— `summoner`的临时句柄。
    - `temporary_drop_items`（<code>boolean</code>，可选）— 是否开启temporary 丢弃物品。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbMonstersApi.type_has_flag -->
#### `ccb.services.monsters.type_has_flag(monster_type, flag)` {#ccbmonstersapi-type_has_flag}

调用类型是否拥有标记。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 怪物类型的游戏 ID。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
- **返回值**
    - 返回布尔值（`true` / `false`）。

### CcbEffectsApi

<!-- ccb-lua-class:CcbEffectsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19345</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19345)

管理角色或怪物状态效果（Buff/负面状态）的服务：添加、查询、改强度、更新与移除。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbEffectsApi.add -->
#### `ccb.services.effects.add(creature, effect, duration, options)` {#ccbeffectsapi-add}

给角色或怪物添加一个状态效果（Buff 或负面效果）。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标生物 `GameHandle`。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 效果类型 `GameId`。
    - `duration`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 持续时间 `TimeDuration`（可用 `services.time.duration_from_turns` 生成）。
    - `options`（[<code>CcbEffectAddOptions</code>](#ccbeffectaddoptions)，可选）— 可选配置（如 `intensity` 强度、部位 `body_part`）。
- **返回值**
    - 返回 `CcbResult`。
- **常见用法**（给主角加一个持续 30 回合的状态效果）

  ```lua
  local ccb = require("ccb")
  local avatar = ccb.services.handles.avatar()
  if not avatar:is_valid() then return end
  local eff = ccb.services.types.id("effect_type", "my_boost")
  local dur = ccb.services.time.duration_from_turns(30)
  ccb.services.effects.add(avatar, eff, dur, { intensity = 1 })
  ```

<!-- ccb-lua-function:CcbEffectsApi.adjust_intensity -->
#### `ccb.services.effects.adjust_intensity(creature, effect, delta, body_part)` {#ccbeffectsapi-adjust_intensity}

调整强度。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 状态效果 ID（例如 `"bleed"`、`"stim"`）。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbEffectsApi.exact_intensity -->
#### `ccb.services.effects.exact_intensity(creature, effect, body_part)` {#ccbeffectsapi-exact_intensity}

调用精确强度。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 状态效果 ID（例如 `"bleed"`、`"stim"`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbEffectsApi.get -->
#### `ccb.services.effects.get(creature, effect, body_part)` {#ccbeffectsapi-get}

调用读取。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 状态效果 ID（例如 `"bleed"`、`"stim"`）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回 [<code>CcbEffectSnapshotResult</code>](#ccbeffectsnapshotresult)。

<!-- ccb-lua-function:CcbEffectsApi.has -->
#### `ccb.services.effects.has(creature, effect, body_part, intensity)` {#ccbeffectsapi-has}

判断目标生物当前是否带着指定状态效果（可限定部位和最低强度）。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标生物 `GameHandle`。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 效果类型 `GameId`。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选部位筛选。
    - `intensity`（<code>number</code>，可选）— 可选最低强度。
- **返回值**
    - 返回 `CcbResult`（`value` 为布尔值）。

<!-- ccb-lua-function:CcbEffectsApi.list -->
#### `ccb.services.effects.list(creature, limit)` {#ccbeffectsapi-list}

列出当前条目。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `limit`（<code>integer</code>，可选）— 单次最多返回的条数，不填则用默认值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbEffectsApi.remove -->
#### `ccb.services.effects.remove(creature, effect, body_part)` {#ccbeffectsapi-remove}

移除目标生物身上的指定状态效果。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标生物 `GameHandle`。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 效果类型 `GameId`。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选部位筛选。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbEffectsApi.remove_with_pain_delta -->
#### `ccb.services.effects.remove_with_pain_delta(character, effect, delta, options)` {#ccbeffectsapi-remove_with_pain_delta}

移除或清除带疼痛变化量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 状态效果 ID（例如 `"bleed"`、`"stim"`）。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
    - `options`（[<code>CcbEffectRemovePainDeltaOptions</code>](#ccbeffectremovepaindeltaoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbEffectsApi.update -->
#### `ccb.services.effects.update(creature, effect, options)` {#ccbeffectsapi-update}

调用更新。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色或怪物的句柄。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 状态效果 ID（例如 `"bleed"`、`"stim"`）。
    - `options`（[<code>CcbEffectUpdateOptions</code>](#ccbeffectupdateoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbSpellsApi

<!-- ccb-lua-class:CcbSpellsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15137)

法术相关接口集合。

**函数与方法 (31):**

<!-- ccb-lua-function:CcbSpellsApi.adjust_casting -->
#### `ccb.services.spells.adjust_casting(character, property, amount, options)` {#ccbspellsapi-adjust_casting}

调整`casting`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `property`（<code>&#x27;caster_level&#x27;|&#x27;casting_time&#x27;|&#x27;damage&#x27;|&#x27;cost&#x27;|&#x27;aoe&#x27;|&#x27;range&#x27;|&#x27;duration&#x27;|&#x27;difficulty&#x27;|&#x27;somatic_difficulty&#x27;|&#x27;sound&#x27;|&#x27;concentration&#x27;</code>）— 指定`property`。
    - `amount`（<code>number</code>）— 数量或数值。
    - `options`（[<code>CcbSpellCastingAdjustmentOptions</code>](#ccbspellcastingadjustmentoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.adjust_school_levels -->
#### `ccb.services.spells.adjust_school_levels(character, school, amount)` {#ccbspellsapi-adjust_school_levels}

调整学派等级。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 学派的游戏 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.can_learn -->
#### `ccb.services.spells.can_learn(character, id)` {#ccbspellsapi-can_learn}

判断是否允许学习。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.count -->
#### `ccb.services.spells.count(character, school)` {#ccbspellsapi-count}

调用数量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 学派的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.definition -->
#### `ccb.services.spells.definition(id)` {#ccbspellsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbSpellsApi.definitions -->
#### `ccb.services.spells.definitions(options)` {#ccbspellsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbSpellQueryOptions</code>](#ccbspellqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbSpellsApi.difficulty -->
#### `ccb.services.spells.difficulty(character, spell, baseline)` {#ccbspellsapi-difficulty}

调用难度。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 法术 ID。
    - `baseline`（<code>boolean</code>，可选）— 是否开启`baseline`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.effective_level -->
#### `ccb.services.spells.effective_level(character, raw_spell_id)` {#ccbspellsapi-effective_level}

调用effective 等级。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `raw_spell_id`（<code>string</code>）— raw 法术 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.experience_for_level -->
#### `ccb.services.spells.experience_for_level(spell, level)` {#ccbspellsapi-experience_for_level}

调用经验对应等级。

- **参数**
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 法术 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbSpellsApi.forget -->
#### `ccb.services.spells.forget(character, spell)` {#ccbspellsapi-forget}

调用遗忘。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 法术 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.gain_experience -->
#### `ccb.services.spells.gain_experience(character, id, amount)` {#ccbspellsapi-gain_experience}

调用gain 经验。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.gain_levels -->
#### `ccb.services.spells.gain_levels(character, id, amount)` {#ccbspellsapi-gain_levels}

调用gain 等级。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.get -->
#### `ccb.services.spells.get(character, spell)` {#ccbspellsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 法术 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.knows -->
#### `ccb.services.spells.knows(character, id)` {#ccbspellsapi-knows}

调用`knows`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.learn -->
#### `ccb.services.spells.learn(character, id, options)` {#ccbspellsapi-learn}

调用学习。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `options`（[<code>CcbSpellLearnOptions</code>](#ccbspelllearnoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.level_adjustment -->
#### `ccb.services.spells.level_adjustment(character, spell_id)` {#ccbspellsapi-level_adjustment}

调用等级调整。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `spell_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 法术 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.level_sum -->
#### `ccb.services.spells.level_sum(character, school, minimum_level)` {#ccbspellsapi-level_sum}

调用等级合计。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 学派的游戏 ID。
    - `minimum_level`（<code>integer</code>，可选）— 最小等级的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.list -->
#### `ccb.services.spells.list(character, options)` {#ccbspellsapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbSpellQueryOptions</code>](#ccbspellqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.mana -->
#### `ccb.services.spells.mana(character)` {#ccbspellsapi-mana}

调用法力。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.modify_mana -->
#### `ccb.services.spells.modify_mana(character, amount)` {#ccbspellsapi-modify_mana}

调整法力。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.queue_cast -->
#### `ccb.services.spells.queue_cast(character, id, target)` {#ccbspellsapi-queue_cast}

调用queue 施放。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `target`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标对象或位置。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.school_level -->
#### `ccb.services.spells.school_level(character, school)` {#ccbspellsapi-school_level}

调用学派等级。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 学派的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.school_level_adjustment -->
#### `ccb.services.spells.school_level_adjustment(character, school)` {#ccbspellsapi-school_level_adjustment}

调用学派等级调整。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 学派的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_casting_ignore -->
#### `ccb.services.spells.set_casting_ignore(character, enabled)` {#ccbspellsapi-set_casting_ignore}

设置`casting_ignore`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_experience -->
#### `ccb.services.spells.set_experience(character, spell, experience, native_assignment)` {#ccbspellsapi-set_experience}

设置经验。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 法术 ID。
    - `experience`（<code>integer</code>）— 经验的数值。
    - `native_assignment`（<code>boolean</code>，可选）— 是否开启原生 assignment。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_favorite -->
#### `ccb.services.spells.set_favorite(character, id, favorite)` {#ccbspellsapi-set_favorite}

设置`favorite`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `favorite`（<code>boolean</code>）— 是否开启`favorite`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_level -->
#### `ccb.services.spells.set_level(character, spell, level)` {#ccbspellsapi-set_level}

设置等级。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 法术 ID。
    - `level`（<code>integer</code>）— 等级的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_level_adjustment -->
#### `ccb.services.spells.set_level_adjustment(character, amount, spell_id)` {#ccbspellsapi-set_level_adjustment}

设置等级调整。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `amount`（<code>number</code>）— 数量或数值。
    - `spell_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 法术 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_mana -->
#### `ccb.services.spells.set_mana(character, amount)` {#ccbspellsapi-set_mana}

设置法力。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_mana_raw -->
#### `ccb.services.spells.set_mana_raw(character, amount)` {#ccbspellsapi-set_mana_raw}

设置法力 raw。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `amount`（<code>integer</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpellsApi.set_school_level_adjustment -->
#### `ccb.services.spells.set_school_level_adjustment(character, school, amount)` {#ccbspellsapi-set_school_level_adjustment}

设置学派等级调整。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 学派的游戏 ID。
    - `amount`（<code>number</code>）— 数量或数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformMartialArtsApi

<!-- ccb-lua-class:CcbPlatformMartialArtsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19973) · **继承:** [<code>CcbMartialArtsApi</code>](#ccbmartialartsapi)

平台武术流派相关接口集合。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definition -->
#### `ccb.services.martial_arts.definition(id)` {#ccbplatformmartialartsapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definitions -->
#### `ccb.services.martial_arts.definitions(options)` {#ccbplatformmartialartsapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbMartialArtQueryOptions</code>](#ccbmartialartqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.forget -->
#### `ccb.services.martial_arts.forget(character, id)` {#ccbplatformmartialartsapi-forget}

调用遗忘。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.get -->
#### `ccb.services.martial_arts.get(character, id)` {#ccbplatformmartialartsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.learn -->
#### `ccb.services.martial_arts.learn(character, id)` {#ccbplatformmartialartsapi-learn}

调用学习。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.list -->
#### `ccb.services.martial_arts.list(character, options)` {#ccbplatformmartialartsapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbMartialArtStateQueryOptions</code>](#ccbmartialartstatequeryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.remove -->
#### `ccb.services.martial_arts.remove(character, id)` {#ccbplatformmartialartsapi-remove}

调用移除。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.select -->
#### `ccb.services.martial_arts.select(character, id)` {#ccbplatformmartialartsapi-select}

调用`select`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.set_hands_free -->
#### `ccb.services.martial_arts.set_hands_free(character, keep_hands_free)` {#ccbplatformmartialartsapi-set_hands_free}

设置`hands_free`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `keep_hands_free`（<code>boolean</code>）— 是否开启`keep_hands_free`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definition -->
#### `ccb.services.martial_arts.technique_definition(id)` {#ccbplatformmartialartsapi-technique_definition}

调用招式定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回 [<code>CcbTechniqueDefinitionSnapshot</code>](#ccbtechniquedefinitionsnapshot)。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definitions -->
#### `ccb.services.martial_arts.technique_definitions(options)` {#ccbplatformmartialartsapi-technique_definitions}

调用招式定义。

- **参数**
    - `options`（[<code>CcbMartialArtQueryOptions</code>](#ccbmartialartqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_description -->
#### `ccb.services.martial_arts.technique_description(id)` {#ccbplatformmartialartsapi-technique_description}

调用招式说明。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_name -->
#### `ccb.services.martial_arts.technique_name(id)` {#ccbplatformmartialartsapi-technique_name}

调用招式名称。

- **参数**
    - `id`（<code>string</code>）— 唯一 ID。
- **返回值**
    - 返回字符串。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_state -->
#### `ccb.services.martial_arts.technique_state(character, id)` {#ccbplatformmartialartsapi-technique_state}

调用招式状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.trigger -->
#### `ccb.services.martial_arts.trigger(character, trigger)` {#ccbplatformmartialartsapi-trigger}

调用触发。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `trigger`（<code>string</code>）— 触发的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbTargetingApi

<!-- ccb-lua-class:CcbTargetingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13400)

选点与瞄准相关接口集合。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent -->
#### `ccb.services.targeting.choose_adjacent(message, allow_vertical)` {#ccbtargetingapi-choose_adjacent}

调用选择相邻。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `allow_vertical`（<code>boolean</code>，可选）— 控制允许 vertical。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_for_action -->
#### `ccb.services.targeting.choose_adjacent_for_action(message, failure_message, action, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_for_action}

调用选择相邻对应动作。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `failure_message`（<code>string</code>）— 失败消息的名称或 ID。
    - `action`（<code>string</code>）— 动作的名称或 ID。
    - `allow_vertical`（<code>boolean</code>，可选）— 控制允许 vertical。
    - `allow_autoselect`（<code>boolean</code>，可选）— 控制允许 autoselect。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where -->
#### `ccb.services.targeting.choose_adjacent_where(message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where}

调用选择相邻条件。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `failure_message`（<code>string</code>）— 失败消息的名称或 ID。
    - `candidates`（<code>TripointCoord[]</code>）— 候选列表。
    - `allow_vertical`（<code>boolean</code>，可选）— 控制允许 vertical。
    - `allow_autoselect`（<code>boolean</code>，可选）— 控制允许 autoselect。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where_at -->
#### `ccb.services.targeting.choose_adjacent_where_at(center, message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where_at}

调用选择相邻条件位置。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `message`（<code>string</code>）— 提示文本。
    - `failure_message`（<code>string</code>）— 失败消息的名称或 ID。
    - `candidates`（<code>TripointCoord[]</code>，可选）— 候选列表。
    - `allow_vertical`（<code>boolean</code>，可选）— 控制允许 vertical。
    - `allow_autoselect`（<code>boolean</code>，可选）— 控制允许 autoselect。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_area -->
#### `ccb.services.targeting.choose_area(message, start, allow_vertical)` {#ccbtargetingapi-choose_area}

调用选择区域。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `start`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)，可选）— 开始的地图坐标。
    - `allow_vertical`（<code>boolean</code>，可选）— 控制允许 vertical。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbTargetingApi.choose_direction -->
#### `ccb.services.targeting.choose_direction(message, allow_vertical)` {#ccbtargetingapi-choose_direction}

调用选择方向。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `allow_vertical`（<code>boolean</code>，可选）— 控制允许 vertical。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_map_square -->
#### `ccb.services.targeting.choose_map_square(message, center, allow_vertical)` {#ccbtargetingapi-choose_map_square}

调用选择地图方格。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)，可选）— 中心点坐标。
    - `allow_vertical`（<code>boolean</code>，可选）— 控制允许 vertical。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_overmap_point -->
#### `ccb.services.targeting.choose_overmap_point(message, center, distance)` {#ccbtargetingapi-choose_overmap_point}

调用选择大地图点。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)，可选）— 中心点坐标。
    - `distance`（<code>integer</code>，可选）— 距离的数值。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbTargetingApi.choose_visible_map_square -->
#### `ccb.services.targeting.choose_visible_map_square(message, range)` {#ccbtargetingapi-choose_visible_map_square}

调用选择可见地图方格。

- **参数**
    - `message`（<code>string</code>）— 提示文本。
    - `range`（<code>integer</code>）— 范围的数值。
- **返回值**
    - 返回 枚举取值。

<!-- ccb-lua-function:CcbTargetingApi.look_around -->
#### `ccb.services.targeting.look_around()` {#ccbtargetingapi-look_around}

调用`look_around`。

- **参数**
    - 无需传参
- **返回值**
    - 返回 枚举取值。

### CcbSpawnsApi

<!-- ccb-lua-class:CcbSpawnsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20914)

刷怪相关接口集合。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbSpawnsApi.choose_monster_from_group -->
#### `ccb.services.spawns.choose_monster_from_group(group)` {#ccbspawnsapi-choose_monster_from_group}

调用选择怪物起始分组。

- **参数**
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分组的游戏 ID。
- **返回值**
    - 返回 [<code>GameId</code>](entrypoint-and-core.md#gameid)。

<!-- ccb-lua-function:CcbSpawnsApi.group_members -->
#### `ccb.services.spawns.group_members(monster_group)` {#ccbspawnsapi-group_members}

调用分组成员。

- **参数**
    - `monster_group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 怪物分组的游戏 ID。
- **返回值**
    - 返回 列表（数组）。

<!-- ccb-lua-function:CcbSpawnsApi.hallucination -->
#### `ccb.services.spawns.hallucination(position, options)` {#ccbspawnsapi-hallucination}

调用幻觉。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbHallucinationSpawnOptions</code>](#ccbhallucinationspawnoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.hostile_hallucination -->
#### `ccb.services.spawns.hostile_hallucination(position, target_range, lifespan)` {#ccbspawnsapi-hostile_hallucination}

调用敌对幻觉。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `target_range`（<code>integer</code>）— 目标范围的数值。
    - `lifespan`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 寿命的持续时长。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbSpawnsApi.monster -->
#### `ccb.services.spawns.monster(monster_type, position, radius, upgrade)` {#ccbspawnsapi-monster}

调用怪物。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 怪物类型的游戏 ID。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `radius`（<code>integer</code>，可选）— 作用或搜索半径（格数）。
    - `upgrade`（<code>boolean</code>，可选）— 是否开启升级。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.monster_configured -->
#### `ccb.services.spawns.monster_configured(monster_type, position, options)` {#ccbspawnsapi-monster_configured}

调用怪物 configured。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 怪物类型的游戏 ID。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbMonsterSpawnOptions</code>](#ccbmonsterspawnoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.monster_from_group -->
#### `ccb.services.spawns.monster_from_group(monster_group, position, options)` {#ccbspawnsapi-monster_from_group}

调用怪物起始分组。

- **参数**
    - `monster_group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 怪物分组的游戏 ID。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbMonsterSpawnOptions</code>](#ccbmonsterspawnoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.npc -->
#### `ccb.services.spawns.npc(template, position, options)` {#ccbspawnsapi-npc}

调用`npc`。

- **参数**
    - `template`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 模板的游戏 ID。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbNpcSpawnOptions</code>](services-npcs.md#ccbnpcspawnoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbSpawnsApi.population -->
#### `ccb.services.spawns.population(monster_type, position, options)` {#ccbspawnsapi-population}

调用种群数量。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 怪物类型的游戏 ID。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `options`（[<code>CcbMonsterPopulationOptions</code>](#ccbmonsterpopulationoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbHordesApi

<!-- ccb-lua-class:CcbHordesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16134)

尸潮相关接口集合。

**函数与方法 (17):**

<!-- ccb-lua-function:CcbHordesApi.alert_entity -->
#### `ccb.services.hordes.alert_entity(token, destination, intensity)` {#ccbhordesapi-alert_entity}

调用警戒实体。

- **参数**
    - `token`（[<code>HordeEntityToken</code>](#hordeentitytoken)）— 指定令牌。
    - `destination`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 目标位置的地图坐标。
    - `intensity`（<code>integer</code>）— 强度的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.broadcast_signal -->
#### `ccb.services.hordes.broadcast_signal(center, signal_power)` {#ccbhordesapi-broadcast_signal}

调用`broadcast_signal`。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `signal_power`（<code>integer</code>）— signal 威力的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.contains -->
#### `ccb.services.hordes.contains(group, monster)` {#ccbhordesapi-contains}

调用包含。

- **参数**
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分组的游戏 ID。
    - `monster`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标怪物句柄。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbHordesApi.definition -->
#### `ccb.services.hordes.definition(id, options)` {#ccbhordesapi-definition}

调用定义。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `options`（[<code>CcbHordePageOptions</code>](#ccbhordepageoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbHordeDefinition</code>](#ccbhordedefinition) 构建器，可继续链式设置属性。

<!-- ccb-lua-function:CcbHordesApi.definitions -->
#### `ccb.services.hordes.definitions(options)` {#ccbhordesapi-definitions}

调用定义。

- **参数**
    - `options`（[<code>CcbHordePageOptions</code>](#ccbhordepageoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbHordeDefinitionPage</code>](#ccbhordedefinitionpage)。

<!-- ccb-lua-function:CcbHordesApi.entities -->
#### `ccb.services.hordes.entities(center, options)` {#ccbhordesapi-entities}

调用`entities`。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `options`（[<code>CcbHordeEntityQueryOptions</code>](#ccbhordeentityqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbHordeEntityPage</code>](#ccbhordeentitypage)。

<!-- ccb-lua-function:CcbHordesApi.entity -->
#### `ccb.services.hordes.entity(token)` {#ccbhordesapi-entity}

调用实体。

- **参数**
    - `token`（[<code>HordeEntityToken</code>](#hordeentitytoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.legacy_group -->
#### `ccb.services.hordes.legacy_group(token)` {#ccbhordesapi-legacy_group}

调用旧版分组。

- **参数**
    - `token`（[<code>LegacyHordeToken</code>](#legacyhordetoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.legacy_groups -->
#### `ccb.services.hordes.legacy_groups(center, options)` {#ccbhordesapi-legacy_groups}

调用旧版分组。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `options`（[<code>CcbHordeLegacyQueryOptions</code>](#ccbhordelegacyqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbHordeLegacyGroupPage</code>](#ccbhordelegacygrouppage)。

<!-- ccb-lua-function:CcbHordesApi.limits -->
#### `ccb.services.hordes.limits()` {#ccbhordesapi-limits}

调用上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 [<code>CcbHordeLimits</code>](#ccbhordelimits)。

<!-- ccb-lua-function:CcbHordesApi.monsters -->
#### `ccb.services.hordes.monsters(id, recursive, options)` {#ccbhordesapi-monsters}

调用怪物。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `recursive`（<code>boolean</code>，可选）— 是否开启`recursive`。
    - `options`（[<code>CcbHordeMonsterQuery</code>](#ccbhordemonsterquery)，可选）— 配置选项表。
- **返回值**
    - 返回 [<code>CcbHordeMonsterPage</code>](#ccbhordemonsterpage)。

<!-- ccb-lua-function:CcbHordesApi.remove_entity -->
#### `ccb.services.hordes.remove_entity(token)` {#ccbhordesapi-remove_entity}

移除或清除实体。

- **参数**
    - `token`（[<code>HordeEntityToken</code>](#hordeentitytoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.remove_legacy_group -->
#### `ccb.services.hordes.remove_legacy_group(token)` {#ccbhordesapi-remove_legacy_group}

移除或清除旧版分组。

- **参数**
    - `token`（[<code>LegacyHordeToken</code>](#legacyhordetoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.spawn_entity -->
#### `ccb.services.hordes.spawn_entity(position, monster)` {#ccbhordesapi-spawn_entity}

调用生成实体。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
    - `monster`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标怪物句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.spawn_legacy_group -->
#### `ccb.services.hordes.spawn_legacy_group(options)` {#ccbhordesapi-spawn_legacy_group}

调用生成旧版分组。

- **参数**
    - `options`（[<code>CcbHordeLegacyGroupOptions</code>](#ccbhordelegacygroupoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbHordesApi.summary -->
#### `ccb.services.hordes.summary(position)` {#ccbhordesapi-summary}

调用`summary`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 坐标。
- **返回值**
    - 返回 [<code>CcbHordeSummary</code>](#ccbhordesummary)。

<!-- ccb-lua-function:CcbHordesApi.update_legacy_group -->
#### `ccb.services.hordes.update_legacy_group(token, options)` {#ccbhordesapi-update_legacy_group}

调用更新旧版分组。

- **参数**
    - `token`（[<code>LegacyHordeToken</code>](#legacyhordetoken)）— 指定令牌。
    - `options`（[<code>CcbHordeLegacyGroupUpdateOptions</code>](#ccbhordelegacygroupupdateoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbMartialArtsApi

<!-- ccb-lua-class:CcbMartialArtsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19955</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19955)

武术流派相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbMartialArtsApi.current -->
#### `CcbMartialArtsApi.current(character)` {#ccbmartialartsapi-current}

调用当前。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbCreatureDamageOptions

<!-- ccb-lua-class:CcbCreatureDamageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14666</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14666) · **继承:** [<code>CcbCharacterDamageOptions</code>](services-characters.md#ccbcharacterdamageoptions)

配置ccb 生物伤害时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 来源的临时句柄。 |

### CcbCreatureNearbyOptions

<!-- ccb-lua-class:CcbCreatureNearbyOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:489</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L489)

配置ccb 生物附近时传入的选项表。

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

### CcbCreatureNearbyPage

<!-- ccb-lua-class:CcbCreatureNearbyPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20526</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20526)

ccb 生物附近的分页查询结果。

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

### CcbCreatureSnapshot

<!-- ccb-lua-class:CcbCreatureSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20487)

ccb 生物的只读状态快照。

**字段 (37):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>color_grading_mask?</code> | [<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask) | 对应颜色分级遮罩的配置项。 |
| <code>kind</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 对应类型的配置项。 |
| <code>size</code> | <code>&#x27;tiny&#x27;&#124;&#x27;small&#x27;&#124;&#x27;medium&#x27;&#124;&#x27;large&#x27;&#124;&#x27;huge&#x27;&#124;&#x27;unknown&#x27;</code> | 对应大小的配置项。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>display_name</code> | <code>string</code> | 显示名称。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>outside</code> | <code>boolean</code> | 是否开启室外。 |
| <code>visible?</code> | <code>boolean</code> | 是否开启可见。 |
| <code>distance?</code> | <code>integer</code> | 距离的数值。 |
| <code>attitude?</code> | <code>string</code> | 态度的名称或 ID。 |
| <code>dead</code> | <code>boolean</code> | 是否开启`dead`。 |
| <code>hallucination</code> | <code>boolean</code> | 是否开启幻觉。 |
| <code>hp</code> | <code>integer</code> | 生命值（数值）。 |
| <code>hp_max</code> | <code>integer</code> | 生命值最大的数值。 |
| <code>hp_percent</code> | <code>integer</code> | 生命值百分比的数值。 |
| <code>moves</code> | <code>integer</code> | 耗时的数值。 |
| <code>pain</code> | <code>integer</code> | 疼痛的数值。 |
| <code>perceived_pain</code> | <code>integer</code> | perceived 疼痛的数值。 |
| <code>speed</code> | <code>integer</code> | 速度的数值。 |
| <code>power_rating</code> | <code>number</code> | 威力评分的数值。 |
| <code>speed_rating</code> | <code>number</code> | 速度评分的数值。 |
| <code>ranged_target_size</code> | <code>number</code> | ranged 目标大小的数值。 |
| <code>underwater</code> | <code>boolean</code> | 是否开启`underwater`。 |
| <code>on_ground</code> | <code>boolean</code> | 是否开启在 ground。 |
| <code>digging</code> | <code>boolean</code> | 是否开启`digging`。 |
| <code>warm</code> | <code>boolean</code> | 是否开启`warm`。 |
| <code>has_weapon</code> | <code>boolean</code> | 控制是否拥有武器。 |
| <code>effect_count</code> | <code>integer</code> | 状态效果数量（数值）。 |
| <code>type_id</code> | <code>string</code> | 类型 ID。 |
| <code>friendly?</code> | <code>boolean</code> | 是否开启友好。 |
| <code>friendly_value?</code> | <code>integer</code> | 友好值（数值）。 |
| <code>anger?</code> | <code>integer</code> | 愤怒的数值。 |
| <code>morale?</code> | <code>integer</code> | 士气的数值。 |
| <code>difficulty?</code> | <code>number</code> | 难度的数值。 |
| <code>grab_strength?</code> | <code>integer</code> | grab 强度的数值。 |
| <code>size_index?</code> | <code>integer</code> | 大小索引的数值。 |
| <code>vision_range?</code> | <code>integer</code> | 视野范围的数值。 |

### CcbCreatureTeleportResult

<!-- ccb-lua-class:CcbCreatureTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15411) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 生物 teleport的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCreatureTeleportValue</code>](#ccbcreatureteleportvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbCreatureTeleportValue

<!-- ccb-lua-class:CcbCreatureTeleportValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15403</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15403)

用于描述生物 teleport 值的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>scope</code> | <code>&#x27;avatar&#x27;&#124;&#x27;npc&#x27;&#124;&#x27;monster&#x27;&#124;&#x27;creature&#x27;</code> | 对应作用域的配置项。 |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>overmap_terrain</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 大地图地形的地图坐标。 |

### CcbDamageResult

<!-- ccb-lua-class:CcbDamageResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14680) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 伤害的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbDamageValue</code>](#ccbdamagevalue) | 操作成功时返回的具体结果数据。 |

### CcbDamageValue

<!-- ccb-lua-class:CcbDamageValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14669</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14669)

用于描述伤害值的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>damage_type</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 伤害类型的游戏 ID。 |
| <code>body_part</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 目标身体部位 ID。 |
| <code>requested</code> | <code>number</code> | 请求的的数值。 |
| <code>before</code> | <code>integer</code> | 之前的数值。 |
| <code>after</code> | <code>integer</code> | 之后的数值。 |
| <code>dealt</code> | <code>integer</code> | `dealt`的数值。 |
| <code>total_dealt</code> | <code>integer</code> | 总数 dealt的数值。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>source?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 来源的临时句柄。 |

### CcbEffectAddOptions

<!-- ccb-lua-class:CcbEffectAddOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18921</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18921)

配置ccb 状态效果添加时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 目标身体部位 ID。 |
| <code>permanent?</code> | <code>boolean</code> | 是否开启永久。 |
| <code>intensity?</code> | <code>integer</code> | 强度的数值。 |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |

### CcbEffectRelatedIdPage

<!-- ccb-lua-class:CcbEffectRelatedIdPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19300</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19300)

ccb 状态效果 related ID的分页查询结果。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbEffectRemovePainDeltaOptions

<!-- ccb-lua-class:CcbEffectRemovePainDeltaOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19405</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19405)

配置ccb 状态效果移除疼痛变化量时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId&#124;string</code> | 目标身体部位 ID。 |
| <code>exact_base?</code> | <code>boolean</code> | 是否开启精确基础。 |

### CcbEffectResistanceIds

<!-- ccb-lua-class:CcbEffectResistanceIds -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19306</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19306)

用于描述状态效果抗性ID 列表的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mutations</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | 对应突变的配置项。 |
| <code>effects</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | 对应状态效果的配置项。 |

### CcbEffectSnapshot

<!-- ccb-lua-class:CcbEffectSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19310</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19310)

ccb 状态效果的只读状态快照。

**字段 (23):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>short_description</code> | <code>string</code> | short 说明的名称或 ID。 |
| <code>mod_source</code> | <code>string</code> | Mod 来源的名称或 ID。 |
| <code>uses_body_part_description</code> | <code>boolean</code> | 是否开启uses 身体部件说明。 |
| <code>duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>maximum_duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 最大时长。 |
| <code>start_time</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 开始时间的游戏时刻。 |
| <code>intensity</code> | <code>integer</code> | 强度的数值。 |
| <code>maximum_intensity</code> | <code>integer</code> | 最大强度的数值。 |
| <code>maximum_effective_intensity</code> | <code>integer</code> | 最大 effective 强度的数值。 |
| <code>effective_intensity</code> | <code>integer</code> | effective 强度的数值。 |
| <code>permanent</code> | <code>boolean</code> | 是否开启永久。 |
| <code>impairs_movement</code> | <code>boolean</code> | 是否开启impairs 移动。 |
| <code>harmful_cough</code> | <code>boolean</code> | 是否开启`harmful_cough`。 |
| <code>duration_add_percent</code> | <code>integer</code> | 时长添加百分比的数值。 |
| <code>intensity_add</code> | <code>integer</code> | 强度添加的数值。 |
| <code>intensity_duration</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 强度时长。 |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 目标身体部位 ID。 |
| <code>resisted_by</code> | [<code>CcbEffectResistanceIds</code>](#ccbeffectresistanceids) | 对应resisted 按的配置项。 |
| <code>blocks_effects</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | 对应blocks 状态效果的配置项。 |
| <code>removes_effects</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | 对应removes 状态效果的配置项。 |

### CcbEffectSnapshotResult

<!-- ccb-lua-class:CcbEffectSnapshotResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19342) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 状态效果快照的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEffectSnapshot</code>](#ccbeffectsnapshot) | 操作成功时返回的具体结果数据。 |

### CcbEffectUpdateOptions

<!-- ccb-lua-class:CcbEffectUpdateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19335</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19335)

配置ccb 状态效果更新时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 目标身体部位 ID。 |
| <code>duration?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | 持续时长。 |
| <code>intensity?</code> | <code>integer</code> | 强度的数值。 |
| <code>permanent?</code> | <code>boolean</code> | 是否开启永久。 |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |

### CcbFakeSpellOptions

<!-- ccb-lua-class:CcbFakeSpellOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:7350</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L7350)

配置ccb fake 法术时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id?</code> | <code>string</code> | 唯一标识 ID。 |
| <code>spell?</code> | <code>string</code> | 法术的名称或 ID。 |
| <code>trigger_message?</code> | <code>string&#124;LocalizedText</code> | 触发消息（支持多语言翻译）。 |
| <code>npc_trigger_message?</code> | <code>string&#124;LocalizedText</code> | NPC 触发消息（支持多语言翻译）。 |
| <code>[string]</code> | <code>any</code> | 允许附带的其他扩展键值。 |

### CcbHallucinationSpawnOptions

<!-- ccb-lua-class:CcbHallucinationSpawnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20905</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20905)

配置ccb 幻觉生成时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>monster?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 怪物的游戏 ID。 |
| <code>min_radius?</code> | <code>integer</code> | 最小半径的数值。 |
| <code>max_radius?</code> | <code>integer</code> | 最大半径的数值。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 是否开启outdoor 仅。 |
| <code>indoor_only?</code> | <code>boolean</code> | 是否开启indoor 仅。 |
| <code>open_air_allowed?</code> | <code>boolean</code> | 是否开启打开 air 允许。 |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | 寿命的持续时长。 |

### CcbHordeAlertResult

<!-- ccb-lua-class:CcbHordeAlertResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16041)

ccb 尸潮警戒的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |
| <code>before</code> | [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot) | 对应之后的配置项。 |

### CcbHordeDefinition

<!-- ccb-lua-class:CcbHordeDefinition -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16113</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16113)

ccb 尸潮构建器，可继续链式设置属性。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>default_monster</code> | <code>GameId&#124;nil</code> | 对应默认怪物的配置项。 |
| <code>is_animal</code> | <code>boolean</code> | 控制是否 animal。 |
| <code>replace_monster_group</code> | <code>boolean</code> | 是否开启替换怪物分组。 |
| <code>new_monster_group</code> | <code>GameId&#124;nil</code> | 对应新怪物分组的配置项。 |
| <code>replacement_time</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | replacement 时间。 |
| <code>safe</code> | <code>boolean</code> | 是否开启安全。 |
| <code>frequency_total</code> | <code>integer</code> | 频率总数（数值）。 |
| <code>entries</code> | [<code>CcbHordeDefinitionEntryPage</code>](#ccbhordedefinitionentrypage) | 本页返回的记录列表。 |

### CcbHordeDefinitionEntry

<!-- ccb-lua-class:CcbHordeDefinitionEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16084</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16084)

用于描述尸潮定义条目的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&quot;group&quot;&#124;&quot;monster&quot;</code> | 对应类型的配置项。 |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>frequency</code> | <code>integer</code> | 频率的数值。 |
| <code>cost_multiplier</code> | <code>number</code> | 消耗倍率的数值。 |
| <code>pack_minimum</code> | <code>integer</code> | 包最小的数值。 |
| <code>pack_maximum</code> | <code>integer</code> | 包最大的数值。 |
| <code>starts</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | `starts`的持续时长。 |
| <code>ends</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | `ends`的持续时长。 |
| <code>lasts_forever</code> | <code>boolean</code> | 是否开启`lasts_forever`。 |
| <code>event</code> | <code>string</code> | 事件的名称或 ID。 |
| <code>conditions</code> | [<code>CcbHordeStringPage</code>](#ccbhordestringpage) | 对应条件的配置项。 |

### CcbHordeDefinitionEntryPage

<!-- ccb-lua-class:CcbHordeDefinitionEntryPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16097</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16097)

ccb 尸潮定义条目的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionEntry[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbHordeDefinitionPage

<!-- ccb-lua-class:CcbHordeDefinitionPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16105</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16105)

ccb 尸潮定义的分页查询结果。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeDefinitionSummary[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbHordeDefinitionSummary

<!-- ccb-lua-class:CcbHordeDefinitionSummary -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16070</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16070)

用于描述尸潮定义 summary的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>default_monster</code> | <code>GameId&#124;nil</code> | 对应默认怪物的配置项。 |
| <code>entries</code> | <code>integer</code> | 本页返回的记录列表。 |
| <code>is_animal</code> | <code>boolean</code> | 控制是否 animal。 |
| <code>safe</code> | <code>boolean</code> | 是否开启安全。 |

### CcbHordeEntityCreateResult

<!-- ccb-lua-class:CcbHordeEntityCreateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16046) · **继承:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

ccb 尸潮实体创建的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |

### CcbHordeEntityPage

<!-- ccb-lua-class:CcbHordeEntityPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15972</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15972)

ccb 尸潮实体的分页查询结果。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeEntitySnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |
| <code>radius</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>radius_z</code> | <code>integer</code> | 半径楼层 Z的数值。 |
| <code>existing_overmaps</code> | <code>integer</code> | 已有大地图的数值。 |
| <code>existing_only</code> | <code>boolean</code> | 是否开启已有仅。 |
| <code>flavors</code> | <code>integer</code> | `flavors`的数值。 |

### CcbHordeEntityQueryOptions

<!-- ccb-lua-class:CcbHordeEntityQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15927</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15927) · **继承:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

配置ccb 尸潮实体查询时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>radius_z?</code> | <code>integer</code> | 半径楼层 Z的数值。 |
| <code>flavors?</code> | <code>string[]</code> | `flavors`列表。 |
| <code>monster?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 怪物的游戏 ID。 |

### CcbHordeEntityRemoveResult

<!-- ccb-lua-class:CcbHordeEntityRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16057) · **继承:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

ccb 尸潮实体移除的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |
| <code>removed</code> | <code>boolean</code> | 是否开启已移除。 |

### CcbHordeEntitySnapshot

<!-- ccb-lua-class:CcbHordeEntitySnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15958</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15958)

ccb 尸潮实体的只读状态快照。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | [<code>HordeEntityToken</code>](#hordeentitytoken) | 对应令牌的配置项。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>overmap_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 大地图坐标。 |
| <code>monster</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 怪物的游戏 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>flavor</code> | <code>&quot;active&quot;&#124;&quot;idle&quot;&#124;&quot;dormant&quot;&#124;&quot;immobile&quot;</code> | 对应`flavor`的配置项。 |
| <code>active</code> | <code>boolean</code> | 当前是否处于启用状态。 |
| <code>heavy</code> | <code>boolean</code> | 是否开启`heavy`。 |
| <code>destination</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标位置的地图坐标。 |
| <code>tracking_intensity</code> | <code>integer</code> | tracking 强度的数值。 |
| <code>moves</code> | <code>integer</code> | 耗时的数值。 |
| <code>last_processed</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | 最后结算的游戏时刻。 |

### CcbHordeLegacyGroupCreateResult

<!-- ccb-lua-class:CcbHordeLegacyGroupCreateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16054) · **继承:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

ccb 尸潮旧版分组创建的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |

### CcbHordeLegacyGroupOptions

<!-- ccb-lua-class:CcbHordeLegacyGroupOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15938</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15938)

配置ccb 尸潮旧版分组时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>group</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 分组的游戏 ID。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>population?</code> | <code>integer</code> | 种群数量（数值）。 |
| <code>interest?</code> | <code>integer</code> | `interest`的数值。 |
| <code>dying?</code> | <code>boolean</code> | 是否开启`dying`。 |
| <code>horde?</code> | <code>boolean</code> | 是否开启尸潮。 |
| <code>behavior?</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | 对应行为的配置项。 |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |
| <code>nemesis_target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | nemesis 目标的地图坐标。 |

### CcbHordeLegacyGroupPage

<!-- ccb-lua-class:CcbHordeLegacyGroupPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16015</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16015)

ccb 尸潮旧版分组的分页查询结果。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyGroupSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |
| <code>radius</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>radius_z</code> | <code>integer</code> | 半径楼层 Z的数值。 |
| <code>horde_only</code> | <code>boolean</code> | 是否开启尸潮仅。 |
| <code>existing_overmaps</code> | <code>integer</code> | 已有大地图的数值。 |
| <code>existing_only</code> | <code>boolean</code> | 是否开启已有仅。 |

### CcbHordeLegacyGroupRemoveResult

<!-- ccb-lua-class:CcbHordeLegacyGroupRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16066</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16066) · **继承:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

ccb 尸潮旧版分组移除的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |
| <code>removed</code> | <code>boolean</code> | 是否开启已移除。 |

### CcbHordeLegacyGroupSnapshot

<!-- ccb-lua-class:CcbHordeLegacyGroupSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15997)

ccb 尸潮旧版分组的只读状态快照。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | [<code>LegacyHordeToken</code>](#legacyhordetoken) | 对应令牌的配置项。 |
| <code>group</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 分组的游戏 ID。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>overmap_position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 大地图坐标。 |
| <code>target</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |
| <code>nemesis_target</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | nemesis 目标的地图坐标。 |
| <code>population</code> | <code>integer</code> | 种群数量（数值）。 |
| <code>tracked_monsters</code> | <code>integer</code> | tracked 怪物的数值。 |
| <code>interest</code> | <code>integer</code> | `interest`的数值。 |
| <code>dying</code> | <code>boolean</code> | 是否开启`dying`。 |
| <code>horde</code> | <code>boolean</code> | 是否开启尸潮。 |
| <code>behavior</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | 对应行为的配置项。 |
| <code>empty</code> | <code>boolean</code> | 是否开启空。 |
| <code>safe</code> | <code>boolean</code> | 是否开启安全。 |
| <code>average_speed</code> | <code>number</code> | average 速度的数值。 |
| <code>monsters</code> | [<code>CcbHordeLegacyMonsterPage</code>](#ccbhordelegacymonsterpage) | 对应怪物的配置项。 |

### CcbHordeLegacyGroupUpdateOptions

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15949</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15949)

配置ccb 尸潮旧版分组更新时传入的选项表。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>population?</code> | <code>integer</code> | 种群数量（数值）。 |
| <code>interest?</code> | <code>integer</code> | `interest`的数值。 |
| <code>dying?</code> | <code>boolean</code> | 是否开启`dying`。 |
| <code>horde?</code> | <code>boolean</code> | 是否开启尸潮。 |
| <code>behavior?</code> | <code>&quot;none&quot;&#124;&quot;city&quot;&#124;&quot;roam&quot;&#124;&quot;nemesis&quot;</code> | 对应行为的配置项。 |
| <code>target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |
| <code>nemesis_target?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | nemesis 目标的地图坐标。 |

### CcbHordeLegacyGroupUpdateResult

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16049)

ccb 尸潮旧版分组更新的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |
| <code>before</code> | [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot) | 对应之后的配置项。 |

### CcbHordeLegacyMonsterPage

<!-- ccb-lua-class:CcbHordeLegacyMonsterPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15990</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15990)

ccb 尸潮旧版怪物的分页查询结果。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbHordeLegacyMonsterSnapshot[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbHordeLegacyMonsterSnapshot

<!-- ccb-lua-class:CcbHordeLegacyMonsterSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15985</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15985)

ccb 尸潮旧版怪物的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |

### CcbHordeLegacyQueryOptions

<!-- ccb-lua-class:CcbHordeLegacyQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15933) · **继承:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

配置ccb 尸潮旧版查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>radius_z?</code> | <code>integer</code> | 半径楼层 Z的数值。 |
| <code>horde_only?</code> | <code>boolean</code> | 是否开启尸潮仅。 |

### CcbHordeLimits

<!-- ccb-lua-class:CcbHordeLimits -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15890</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15890)

用于描述尸潮上限的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>maximum_radius</code> | <code>integer</code> | 最大半径的数值。 |
| <code>maximum_radius_z</code> | <code>integer</code> | 最大半径楼层 Z的数值。 |
| <code>maximum_limit</code> | <code>integer</code> | 最大上限（数值）。 |
| <code>maximum_offset</code> | <code>integer</code> | 最大偏移的数值。 |
| <code>maximum_tracking_intensity</code> | <code>integer</code> | 最大 tracking 强度的数值。 |
| <code>maximum_signal_power</code> | <code>integer</code> | 最大 signal 威力的数值。 |
| <code>maximum_legacy_population</code> | <code>integer</code> | 最大旧版种群数量（数值）。 |
| <code>flavors</code> | <code>string[]</code> | `flavors`列表。 |
| <code>existing_only</code> | <code>boolean</code> | 是否开启已有仅。 |

### CcbHordeMonsterPage

<!-- ccb-lua-class:CcbHordeMonsterPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16124</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16124)

ccb 尸潮怪物的分页查询结果。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>group</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 分组的游戏 ID。 |
| <code>recursive</code> | <code>boolean</code> | 是否开启`recursive`。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |

### CcbHordeMonsterQuery

<!-- ccb-lua-class:CcbHordeMonsterQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16149</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16149) · **继承:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

用于描述尸潮怪物查询的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 对应顺序的配置项。 |

### CcbHordePageOptions

<!-- ccb-lua-class:CcbHordePageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15923</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15923)

配置ccb 尸潮分页时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

### CcbHordeSignalResult

<!-- ccb-lua-class:CcbHordeSignalResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16061)

ccb 尸潮 signal的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;broadcast&quot;</code> | 对应状态的配置项。 |
| <code>center</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 中心的地图坐标。 |
| <code>signal_power</code> | <code>integer</code> | signal 威力的数值。 |

### CcbHordeStringPage

<!-- ccb-lua-class:CcbHordeStringPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16077</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16077)

ccb 尸潮字符串的分页查询结果。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbHordeSummary

<!-- ccb-lua-class:CcbHordeSummary -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16028</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16028)

用于描述尸潮 summary的平台接口或数据结构。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>entities</code> | <code>integer</code> | `entities`的数值。 |
| <code>active</code> | <code>integer</code> | 当前是否处于启用状态。 |
| <code>idle</code> | <code>integer</code> | `idle`的数值。 |
| <code>dormant</code> | <code>integer</code> | `dormant`的数值。 |
| <code>immobile</code> | <code>integer</code> | `immobile`的数值。 |
| <code>legacy_hordes</code> | <code>integer</code> | 旧版尸潮的数值。 |
| <code>legacy_population</code> | <code>integer</code> | 旧版种群数量（数值）。 |
| <code>estimated_size</code> | <code>integer</code> | estimated 大小的数值。 |
| <code>has_horde</code> | <code>boolean</code> | 控制是否拥有尸潮。 |
| <code>existing_only</code> | <code>boolean</code> | 是否开启已有仅。 |

### CcbMartialArtQueryOptions

<!-- ccb-lua-class:CcbMartialArtQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19963)

配置ccb 武术艺术查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbMartialArtStateQueryOptions

<!-- ccb-lua-class:CcbMartialArtStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19968)

配置ccb 武术艺术状态查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>teachable_only?</code> | <code>boolean</code> | 是否开启可传授仅。 |

### CcbMonsterDeathOptions

<!-- ccb-lua-class:CcbMonsterDeathOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21040</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21040)

配置ccb 怪物死亡时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | 是否开启移除 corpse。 |
| <code>suppress_message?</code> | <code>boolean</code> | 是否开启suppress 消息。 |

### CcbMonsterDispositionOptions

<!-- ccb-lua-class:CcbMonsterDispositionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21061)

配置ccb 怪物倾向时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>anger?</code> | <code>integer</code> | 愤怒的数值。 |
| <code>morale?</code> | <code>integer</code> | 士气的数值。 |
| <code>friendly?</code> | <code>integer</code> | 友好的数值。 |

### CcbMonsterPopulationOptions

<!-- ccb-lua-class:CcbMonsterPopulationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20951</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20951)

配置ccb 怪物种群数量时传入的选项表。

**字段 (10):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>count?</code> | <code>integer&#124;fun():integer</code> | 数量。 |
| <code>hallucinations?</code> | <code>integer</code> | 幻觉的数值。 |
| <code>min_radius?</code> | <code>integer</code> | 最小半径的数值。 |
| <code>max_radius?</code> | <code>integer</code> | 最大半径的数值。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 是否开启outdoor 仅。 |
| <code>indoor_only?</code> | <code>boolean</code> | 是否开启indoor 仅。 |
| <code>open_air_allowed?</code> | <code>boolean</code> | 是否开启打开 air 允许。 |
| <code>friendly?</code> | <code>boolean</code> | 是否开启友好。 |
| <code>temporary_drop_items?</code> | <code>boolean</code> | 是否开启temporary 丢弃物品。 |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | 寿命的持续时长。 |

### CcbMonsterSpawnOptions

<!-- ccb-lua-class:CcbMonsterSpawnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20889</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20889)

配置ccb 怪物生成时传入的选项表。

**字段 (14):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>min_radius?</code> | <code>integer</code> | 最小半径的数值。 |
| <code>max_radius?</code> | <code>integer</code> | 最大半径的数值。 |
| <code>outdoor_only?</code> | <code>boolean</code> | 是否开启outdoor 仅。 |
| <code>indoor_only?</code> | <code>boolean</code> | 是否开启indoor 仅。 |
| <code>open_air_allowed?</code> | <code>boolean</code> | 是否开启打开 air 允许。 |
| <code>upgrade?</code> | <code>boolean</code> | 是否开启升级。 |
| <code>friendly?</code> | <code>boolean</code> | 是否开启友好。 |
| <code>pet?</code> | <code>boolean</code> | 是否开启宠物。 |
| <code>pacified?</code> | <code>boolean</code> | 是否开启`pacified`。 |
| <code>hallucination?</code> | <code>boolean</code> | 是否开启幻觉。 |
| <code>temporary_drop_items?</code> | <code>boolean</code> | 是否开启temporary 丢弃物品。 |
| <code>name?</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>summoner?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `summoner`的临时句柄。 |
| <code>lifespan?</code> | <code>TimeDuration&#124;{minimum:TimeDuration,maximum:TimeDuration}</code> | 寿命的持续时长。 |

### CcbNearbyMonsterCountOptions

<!-- ccb-lua-class:CcbNearbyMonsterCountOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21029</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21029)

配置ccb 附近怪物数量时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>attitude?</code> | <code>&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;both&#x27;</code> | 对应态度的配置项。 |

### CcbNearbyMonstersResult

<!-- ccb-lua-class:CcbNearbyMonstersResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21000) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 附近怪物的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>GameHandle[]</code> | 操作成功时返回的具体结果数据。 |

### CcbSpellCastingAdjustmentOptions

<!-- ccb-lua-class:CcbSpellCastingAdjustmentOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21119</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21119)

配置ccb 法术 casting 调整时传入的选项表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>spell?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 法术的游戏 ID。 |
| <code>school?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 学派的游戏 ID。 |
| <code>mod?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | `mod`的游戏 ID。 |
| <code>flag_whitelist?</code> | <code>string</code> | 标记白名单的名称或 ID。 |
| <code>flag_blacklist?</code> | <code>string</code> | 标记黑名单的名称或 ID。 |

### CcbSpellLearnOptions

<!-- ccb-lua-class:CcbSpellLearnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15132</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15132)

配置ccb 法术学习时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |
| <code>level?</code> | <code>integer</code> | 等级的数值。 |
| <code>experience?</code> | <code>integer</code> | 经验的数值。 |

### CcbSpellQueryOptions

<!-- ccb-lua-class:CcbSpellQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15127)

配置ccb 法术查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

### CcbTechniqueChoice

<!-- ccb-lua-class:CcbTechniqueChoice -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14590</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14590)

用于描述招式选项的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>found</code> | <code>boolean</code> | 是否开启`found`。 |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>technique</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 招式的游戏 ID。 |
| <code>attack_vector</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 攻击向量的游戏 ID。 |
| <code>contact_area</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 接触区域的游戏 ID。 |
| <code>attacker</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 攻击者的临时句柄。 |
| <code>target</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标的临时句柄。 |

### CcbTechniqueChoiceOptions

<!-- ccb-lua-class:CcbTechniqueChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14584</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14584)

配置ccb 招式选项时传入的选项表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>critical?</code> | <code>boolean</code> | 是否开启`critical`。 |
| <code>dodge_counter?</code> | <code>boolean</code> | 是否开启闪避 counter。 |
| <code>block_counter?</code> | <code>boolean</code> | 是否开启格挡 counter。 |
| <code>blacklist?</code> | <code>(string&#124;GameId)[]</code> | 黑名单列表。 |

### CcbTechniqueChoiceResult

<!-- ccb-lua-class:CcbTechniqueChoiceResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14599</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14599) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 招式选项的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>CcbTechniqueChoice&#124;nil</code> | 操作成功时返回的具体结果数据。 |

### CcbTechniqueDefinitionSnapshot

<!-- ccb-lua-class:CcbTechniqueDefinitionSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19909</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19909)

ccb 招式定义的只读状态快照。

**字段 (45):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>cooldown_seconds</code> | <code>number</code> | 冷却 seconds的数值。 |
| <code>dynamic_cooldown</code> | <code>boolean</code> | 是否开启动态冷却。 |
| <code>target_mode</code> | <code>&#x27;creature&#x27;&#124;&#x27;position&#x27;</code> | 对应目标模式的配置项。 |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>description</code> | <code>string</code> | 可读说明文字。 |
| <code>flavor_description</code> | <code>string</code> | flavor 说明的名称或 ID。 |
| <code>goal</code> | <code>string</code> | 目标的名称或 ID。 |
| <code>avatar_message</code> | <code>string</code> | 主角消息的名称或 ID。 |
| <code>npc_message</code> | <code>string</code> | NPC 消息的名称或 ID。 |
| <code>defensive</code> | <code>boolean</code> | 是否开启`defensive`。 |
| <code>side_switch</code> | <code>boolean</code> | 是否开启`side_switch`。 |
| <code>dummy</code> | <code>boolean</code> | 是否开启`dummy`。 |
| <code>critical_only</code> | <code>boolean</code> | 是否开启critical 仅。 |
| <code>critical_compatible</code> | <code>boolean</code> | 是否开启`critical_compatible`。 |
| <code>reach_only</code> | <code>boolean</code> | 是否开启reach 仅。 |
| <code>reach_compatible</code> | <code>boolean</code> | 是否开启`reach_compatible`。 |
| <code>dodge_counter</code> | <code>boolean</code> | 是否开启闪避 counter。 |
| <code>block_counter</code> | <code>boolean</code> | 是否开启格挡 counter。 |
| <code>miss_recovery</code> | <code>boolean</code> | 是否开启`miss_recovery`。 |
| <code>grab_break</code> | <code>boolean</code> | 是否开启`grab_break`。 |
| <code>disarms</code> | <code>boolean</code> | 是否开启`disarms`。 |
| <code>take_weapon</code> | <code>boolean</code> | 是否开启take 武器。 |
| <code>needs_ammo</code> | <code>boolean</code> | 是否开启生理需求弹药。 |
| <code>wall_adjacent</code> | <code>boolean</code> | 是否开启墙体相邻。 |
| <code>weight</code> | <code>integer</code> | 重量。 |
| <code>repeat_min</code> | <code>integer</code> | repeat 最小的数值。 |
| <code>repeat_max</code> | <code>integer</code> | repeat 最大的数值。 |
| <code>down_duration</code> | <code>integer</code> | down 时长的数值。 |
| <code>stun_duration</code> | <code>integer</code> | stun 时长的数值。 |
| <code>knockback_distance</code> | <code>integer</code> | 击退距离的数值。 |
| <code>knockback_spread</code> | <code>number</code> | 击退扩散的数值。 |
| <code>knockback_follow</code> | <code>boolean</code> | 是否开启击退跟随。 |
| <code>area</code> | <code>string</code> | 区域的名称或 ID。 |
| <code>flags</code> | [<code>CcbTechniqueFlagPage</code>](#ccbtechniqueflagpage) | 标志列表。 |
| <code>attack_vectors</code> | [<code>CcbTechniqueIdPage</code>](#ccbtechniqueidpage) | 对应攻击 vectors的配置项。 |
| <code>eocs</code> | [<code>CcbTechniqueIdPage</code>](#ccbtechniqueidpage) | 对应`eocs`的配置项。 |
| <code>manual_activation</code> | <code>boolean</code> | 是否开启manual 激活。 |
| <code>cooldown_turns</code> | <code>integer</code> | 冷却回合数（数值）。 |
| <code>conditional_activation</code> | <code>boolean</code> | 是否开启条件激活。 |
| <code>grapple_action</code> | <code>string</code> | 擒抱动作的名称或 ID。 |
| <code>grapple_power</code> | <code>integer</code> | 擒抱威力的数值。 |
| <code>grapple_stamina</code> | <code>integer</code> | 擒抱耐力的数值。 |
| <code>grapple_cooldown_turns</code> | <code>integer</code> | 擒抱冷却回合数（数值）。 |
| <code>scripted_grapple</code> | <code>boolean</code> | 是否开启scripted 擒抱。 |

### CcbTechniqueFlagPage

<!-- ccb-lua-class:CcbTechniqueFlagPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19903</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19903)

ccb 招式标记的分页查询结果。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>string[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbTechniqueIdPage

<!-- ccb-lua-class:CcbTechniqueIdPage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19897</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19897)

ccb 招式 ID的分页查询结果。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>GameId[]</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbTechniqueState

<!-- ccb-lua-class:CcbTechniqueState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20025</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20025)

用于描述招式状态的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>available</code> | <code>boolean</code> | 是否开启可用。 |
| <code>reason</code> | <code>string</code> | 原因的名称或 ID。 |
| <code>base_cooldown_seconds</code> | <code>number</code> | 基础冷却 seconds的数值。 |
| <code>remaining_seconds</code> | <code>number</code> | 剩余 seconds的数值。 |

### CcbVisibleMonsterSummary

<!-- ccb-lua-class:CcbVisibleMonsterSummary -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20611</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20611)

用于描述可见怪物 summary的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>direction</code> | <code>string</code> | 方向的名称或 ID。 |
| <code>count</code> | <code>integer</code> | 数量。 |
| <code>type_count</code> | <code>integer</code> | 类型数量（数值）。 |
| <code>present</code> | <code>boolean</code> | 是否开启`present`。 |
| <code>dangerous</code> | <code>boolean</code> | 是否开启危险。 |

### HordeEntityToken

<!-- ccb-lua-class:HordeEntityToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15901</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15901)

尸潮实体令牌相关数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>monster</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 怪物的游戏 ID。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>owner_generation</code> | <code>integer</code> | 所属方世代的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>is_valid</code> | <code>fun(self: HordeEntityToken): boolean</code> | 是否是否有效回调函数。 |
| <code>__tostring</code> | <code>fun(self: HordeEntityToken): string</code> | `__tostring`回调函数。 |

**运算符:** <code>eq(HordeEntityToken): boolean Equality compares position, monster, runtime, world, and native identity.</code>

### LegacyHordeToken

<!-- ccb-lua-class:LegacyHordeToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15912</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15912)

旧版尸潮令牌相关数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |
| <code>group</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 分组的游戏 ID。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>owner_generation</code> | <code>integer</code> | 所属方世代的数值。 |
| <code>identity_generation</code> | <code>integer</code> | identity 世代的数值。 |
| <code>is_valid</code> | <code>fun(self: LegacyHordeToken): boolean</code> | 是否是否有效回调函数。 |
| <code>__tostring</code> | <code>fun(self: LegacyHordeToken): string</code> | `__tostring`回调函数。 |

**运算符:** <code>eq(LegacyHordeToken): boolean Equality compares position, group, runtime, world, and native identity.</code>
