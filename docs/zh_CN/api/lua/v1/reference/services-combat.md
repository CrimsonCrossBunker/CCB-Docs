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
translation_source_fingerprint: f9ec28c4d9e7fbff7be5f53e7db454a6dc7e4f0e3bfc12378c8f4674e2c1b8ed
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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [法术系统、附魔与武术流派](../../../../mods/spells-and-martial-arts.md) · [怪物、掉落表与大地图尸潮](../../../../mods/monsters-loot-and-hordes.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=75 volume_functions=122 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**给主角添加 30 回合的状态效果**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- 用 time.turns(30) 构造 30 回合时长，挂上兴奋剂（stim）增益效果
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

## 模块与函数详解

### `ccb.services.creatures` {#ccbcreaturesapi}

<!-- ccb-lua-class:CcbCreaturesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20542</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20542)

面向所有生物（玩家、NPC、怪物）的通用服务：查找附近目标、判断视野、伤害、治疗与标签检测。

**函数与方法 (17):**

<!-- ccb-lua-function:CcbCreaturesApi.at -->
#### `ccb.services.creatures.at(position, allow_hallucination)` {#ccbcreaturesapi-at}

查询指定绝对地图格坐标上当前站立的存活生物句柄。若该格没有存活生物，返回 `ok = false` 且 `error.code = 'not_found'` 的结果。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要查询的绝对地图格三维坐标 `TripointCoord`（必须为 `abs` 原点、`map_square` 尺度，否则抛出参数异常）。
    - `allow_hallucination`（<code>boolean</code>，可选）— 可选布尔值，是否允许匹配幻觉生物；省略时默认为 `true`。
- **返回值**
    - 返回 `CcbResult`；当目标格存在匹配存活生物（`ok == true`）时，`value` 为该生物的实时 `GameHandle`。

<!-- ccb-lua-function:CcbCreaturesApi.avatar -->
#### `ccb.services.creatures.avatar()` {#ccbcreaturesapi-avatar}

获取当前活跃世界中主控玩家化身（Avatar）的精确句柄。若在尚未加载活跃世界或不存在主控玩家化身的阶段调用，会抛出运行时错误。

- **参数**
    - 无需传参
- **返回值**
    - 直接返回指向当前主控玩家化身的精确 `GameHandle`。

<!-- ccb-lua-function:CcbCreaturesApi.can_see -->
#### `ccb.services.creatures.can_see(observer, target)` {#ccbcreaturesapi-can_see}

使用观察者自身的原生生物视觉规则（`Creature::sees`，综合照明、失明、视野距离、隐身与遮挡物）判断 `observer` 当前能否看见 `target`。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为观察者的存活生物句柄（玩家化身、NPC 或怪物）。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被观察的目标存活生物句柄。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，观察者能够看见目标时为 `true`。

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

读取指定生物（玩家化身、NPC 或怪物）当前生效的精灵色彩分级遮罩（包含实例覆盖或物种默认遮罩）。若该生物既无实例级调色覆盖也无物种默认遮罩，则 `value` 为 `nil`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活玩家化身、NPC 或怪物的精确 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为 `CcbColorGradingMask` 表（含十六进制 `color`、`intensity`、`opacity`）或 `nil`。

<!-- ccb-lua-function:CcbCreaturesApi.has_body_type -->
#### `ccb.services.creatures.has_body_type(creature, body_type)` {#ccbcreaturesapi-has_body_type}

检查指定生物的原生解剖体型标识（`creature_bodytype()`，例如 `'human'`、`'blob'`、`'insect'`）是否与给定字符串完全一致。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确 `GameHandle`。
    - `body_type`（<code>string</code>）— 要匹配的原生体型标识字符串（长度须为 1..128 字节且不含 ASCII 控制字符）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，体型完全匹配时为 `true`。

<!-- ccb-lua-function:CcbCreaturesApi.has_flag -->
#### `ccb.services.creatures.has_flag(creature, flag)` {#ccbcreaturesapi-has_flag}

使用已注册的强类型标志位 ID 检查生物是否具有指定标志。支持通用 `json_flag` 与怪物专属 `monster_flag`；对人类角色查询 `monster_flag` 会安全返回 `false`。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确 `GameHandle`。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<json_flag>` 或 `GameId<monster_flag>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，表示该生物当前是否拥有该标志位。

<!-- ccb-lua-function:CcbCreaturesApi.has_flag_text -->
#### `ccb.services.creatures.has_flag_text(creature, flag)` {#ccbcreaturesapi-has_flag_text}

直接用原始标志位字符串查询生物是否拥有某标志，无需该标志预先注册在单一 `GameId` 目录中。对角色走 `Character::has_flag` 虚标志路由，对怪物保留效果附加标志与怪物虚标志语义；未知标志名会平缓返回 `false`。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确 `GameHandle`。
    - `flag`（<code>string</code>）— 原始原生标志位 ID 字符串。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，拥有该标志时为 `true`。

<!-- ccb-lua-function:CcbCreaturesApi.has_line_of_sight -->
#### `ccb.services.creatures.has_line_of_sight(observer, target)` {#ccbcreaturesapi-has_line_of_sight}

仅基于双方所在地图格坐标测试最大视野距离（`MAX_VIEW_DISTANCE`）内是否存在无遮挡几何视线（`map::sees`）。与 `can_see` 不同，此检查完全忽略观察者是否失明、环境光照强弱、潜行或生物自身的视野半径上限。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供起点位置的存活生物句柄。
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供终点位置的存活生物句柄。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，两点间存在几何通视时为 `true`。

<!-- ccb-lua-function:CcbCreaturesApi.has_species -->
#### `ccb.services.creatures.has_species(creature, species)` {#ccbcreaturesapi-has_species}

检查指定生物是否隶属于给定的已注册种族（`Creature::in_species`）。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确 `GameHandle`。
    - `species`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效种族 `GameId<species>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，属于该种族时为 `true`。

<!-- ccb-lua-function:CcbCreaturesApi.heal -->
#### `ccb.services.creatures.heal(target, body_part, amount)` {#ccbcreaturesapi-heal}

通过原生部位治疗逻辑（`heal_bp`）为指定生物的某个身体部位恢复生命值。对人类角色会恢复对应肢体生命值，对怪物则会作用于怪物的总体聚合生命值。

- **参数**
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接受治疗的存活玩家化身、NPC 或怪物句柄。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标生物当前拥有的有效身体部位 `GameId<body_part>`。
    - `amount`（<code>integer</code>）— 请求恢复的生命值点数，必须为 `1..10000` 范围内的正整数。
- **返回值**
    - 返回 `CcbHealingResult`（`CcbResult`）；成功（`ok == true`）时 `value` 包含 `body_part`、`requested`、`before`（治疗前 HP）、`after`（治疗后 HP）、`maximum`（上限 HP）与实际恢复量 `healed`。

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
  -- nearby 成功时直接返回分页表（出错时 page.ok == false）
  local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
  if page.ok == false then return end
  for _, entry in ipairs(page.items) do
      -- entry.handle 是该怪物的临时句柄
  end
  ```

<!-- ccb-lua-function:CcbCreaturesApi.player_can_see -->
#### `ccb.services.creatures.player_can_see(target)` {#ccbcreaturesapi-player_can_see}

通过当前活跃玩家视图（`viewer::sees`）判断玩家视角是否能看见目标生物。当存在远程镜头、千里眼或特殊视角状态时，其结果可能与玩家化身自身的 `can_see` 生物视觉不同。

- **参数**
    - `target`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被检查的目标存活生物句柄。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，当前玩家视图可见该目标时为 `true`。

<!-- ccb-lua-function:CcbCreaturesApi.set_color_grading_mask -->
#### `ccb.services.creatures.set_color_grading_mask(handle, mask)` {#ccbcreaturesapi-set_color_grading_mask}

更新并持久化指定生物实例上的精灵色彩分级遮罩覆盖。传入 `nil` 会清除实例覆盖并恢复物种默认调色，传入空表 `{}` 则安装恒等覆盖（屏蔽物种默认调色）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活玩家化身、NPC 或怪物的精确 `GameHandle`。
    - `mask`（[<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask)，可选）— 可选的 `CcbColorGradingMask` 表：`color` 可为不透明十六进制/具名 RGB 颜色字符串或三通道 `0..255` 整数数组（拒绝随机色与终端调色板名）；`intensity` 为 `0..1` 染色混合强度（默认 `1`）；`opacity` 为 `0..1` 精灵不透明度倍率（默认 `1`）；传 `nil` 恢复物种默认。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为更新后实际生效的 `CcbColorGradingMask` 表（其中 `color` 统一序列化为十六进制字符串）或 `nil`。

<!-- ccb-lua-function:CcbCreaturesApi.snapshot -->
#### `ccb.services.creatures.snapshot(handle)` {#ccbcreaturesapi-snapshot}

采集指定存活生物的脱离引用状态快照，涵盖种类、名称、绝对坐标、室内外状态、生命值、行动点、疼痛、速度、体型、水下/倒地/持武标志，以及怪物的敌意、士气、难度和视野距离。已死亡或失效的句柄会按失败闭合返回错误结果。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为脱离底层指针的 `CcbCreatureSnapshot` 表。

<!-- ccb-lua-function:CcbCreaturesApi.visible_monsters -->
#### `ccb.services.creatures.visible_monsters(observer, direction)` {#ccbcreaturesapi-visible_monsters}

读取玩家化身在指定罗盘方位扇区内的可见怪物汇总与安全模式危险判定。注意本接口在传入有效玩家化身句柄时直接返回裸 `CcbVisibleMonsterSummary` 表，仅在句柄无效或非玩家化身（如 NPC/怪物）时返回 `ok = false` 的 `CcbResult` 错误包络。

- **参数**
    - `observer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 必须为拥有活跃玩家会话的存活玩家化身（Avatar）句柄；传入 NPC 或怪物句柄会失败并返回 `wrong_subtype`/`wrong_target` 错误。
    - `direction`（<code>string</code>）— 罗盘方位标识字符串，必须为 `'N'`、`'NE'`、`'E'`、`'SE'`、`'S'`、`'SW'`、`'W'`、`'NW'` 或 `'L'`（近身局部区域）之一，其他值会抛出参数异常。
- **返回值**
    - 成功时直接返回裸 `CcbVisibleMonsterSummary` 表（含 `direction`、可见怪物总数 `count`、不同怪物种类数 `type_count`、布尔值 `present` 与安全模式威胁标志 `dangerous`）；句柄不合法时返回 `ok = false` 的 `CcbResult`。

<!-- ccb-lua-function:CcbCreaturesApi.volume_ml -->
#### `ccb.services.creatures.volume_ml(creature)` {#ccbcreaturesapi-volume_ml}

读取指定生物当前的总体积（单位：毫升）。对人类角色与 NPC，引擎原生 `get_volume()` 会将躯体体积与穿戴、携带及手持物品的体积一并计入。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为以毫升（mL）为单位的整数体积。

### `ccb.services.monsters` {#ccbmonstersapi}

<!-- ccb-lua-class:CcbMonstersApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20997</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20997)

专门操作怪物的服务：查附近怪物、统计数量、施法、调整敌友态度与击杀。

**函数与方法 (13):**

<!-- ccb-lua-function:CcbMonstersApi.cast_spell -->
#### `ccb.services.monsters.cast_spell(monster, spell, options)` {#ccbmonstersapi-cast_spell}

以指定存活怪物为施法者构造并立即施放一个原生伪法术（`fake_spell`）。当未传入显式目标坐标且未开启交互瞄准（`targeted`）时，默认以该怪物当前所在的地图格作为施法目标。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为施法者的精确存活怪物 `GameHandle`。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要施放的已注册有效 `GameId<spell>`。
    - `options`（[<code>CcbCharacterCastSpellOptions</code>](services-characters.md#ccbcharactercastspelloptions)，可选）— 可选的施法配置表 `CcbCharacterCastSpellOptions`：`hit_self` 控制伪法术是否允许命中自身（默认 `false`）；`min_level` 为施放等级（`0..1000`，默认 `0`）；`max_level` 为等级上限（`-1..1000`，`-1` 表示无上限）；`target` 为非交互施法的绝对地图格 `TripointCoord`；`targeted` 为是否启用原生交互选点（与 `target` 互斥）；`message` 与 `npc_message` 为施法后显示的消息文本。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `spell`、布尔值 `accepted` 与 `cancelled`、`targeted`、`hit_self`、`min_level`、可选的 `max_level` 以及实际目标坐标 `target`（取消选点时为 `nil`）。

<!-- ccb-lua-function:CcbMonstersApi.count_groups_nearby -->
#### `ccb.services.monsters.count_groups_nearby(origin, groups, options)` {#ccbmonstersapi-count_groups_nearby}

不分页地完整统计给定中心点周边属于指定怪物组（`MonsterGroupManager::IsMonsterInGroup`）的已加载存活怪物总数。默认仅统计对当前玩家怀有敌意的怪物，可通过 `options.attitude` 切换为友方或全部。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的绝对地图格三维坐标 `TripointCoord`（`abs` 原点、`map_square` 尺度）。
    - `groups`（<code>GameId|GameId[]</code>）— 由最多 256 个有效 `GameId<monster_group>` 组成的稠密数组（传空表 `{}` 或 `nil` 会匹配全部怪物；注意底层 C++ 参数解析要求传入 Lua 表或 `nil`，单个怪物组 ID 也应包装为 `{ group_id }`）。
    - `options`（[<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions)，可选）— 可选的计数过滤表 `CcbNearbyMonsterCountOptions`：`radius` 为原生距离半径（`0..1000`，默认 `1000`）；`attitude` 为相对玩家的阵营态度，可选 `'hostile'`（默认）、`'friendly'` 或 `'both'`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为匹配的怪物整数数量。

<!-- ccb-lua-function:CcbMonstersApi.count_nearby -->
#### `ccb.services.monsters.count_nearby(origin, ids, options)` {#ccbmonstersapi-count_nearby}

不分页地完整统计给定中心点周边符合怪物类型与敌友态度条件的已加载怪物总数。当省略 `ids` 或传入空数组时匹配所有怪物类型。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的绝对地图格三维坐标 `TripointCoord`。
    - `ids`（<code>GameId[]</code>，可选）— 可选的怪物类型过滤列表，最多包含 256 个有效已注册 `GameId<monster>` 的稠密数组；传 `nil` 或空表 `{}` 时不限怪物类型。
    - `options`（[<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions)，可选）— 可选的计数过滤表 `CcbNearbyMonsterCountOptions`：`radius` 为距离半径（`0..1000`，默认 `1000`）；`attitude` 为态度过滤，取 `'hostile'`（默认）、`'friendly'` 或 `'both'`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为符合条件的怪物整数总数。

<!-- ccb-lua-function:CcbMonstersApi.count_species_nearby -->
#### `ccb.services.monsters.count_species_nearby(origin, species, options)` {#ccbmonstersapi-count_species_nearby}

不分页地完整统计给定中心点周边隶属于指定种族（`species`）的已加载存活怪物总数。默认仅统计敌对怪物，可通过 `options` 修改搜索半径与态度范围。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的绝对地图格三维坐标 `TripointCoord`。
    - `species`（<code>GameId|GameId[]</code>）— 由最多 256 个有效 `GameId<species>` 组成的稠密数组（传空表 `{}` 或 `nil` 会匹配所有怪物；注意底层 C++ 参数校验要求传入 Lua 表或 `nil`，单个种族 ID 也请包装为 `{ species_id }`）。
    - `options`（[<code>CcbNearbyMonsterCountOptions</code>](#ccbnearbymonstercountoptions)，可选）— 可选的计数过滤表 `CcbNearbyMonsterCountOptions`：`radius` 为距离半径（`0..1000`，默认 `1000`）；`attitude` 为 `'hostile'`（默认）、`'friendly'` 或 `'both'`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为匹配的怪物整数数量。

<!-- ccb-lua-function:CcbMonstersApi.die -->
#### `ccb.services.monsters.die(monster, options)` {#ccbmonstersapi-die}

触发指定存活怪物的原生死亡流程（`monster::die`），完整执行其死亡掉落、死亡特殊效果与绑定的死亡回调。即使死亡回调将怪物移出当前场景，底层对象存储也会安全保持至脱离引用的结果表构造完毕，且不会为已死亡怪物伪造任何句柄。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 隶属于当前活跃场景的精确存活怪物 `GameHandle`。
    - `options`（[<code>CcbMonsterDeathOptions</code>](#ccbmonsterdeathoptions)，可选）— 可选的死亡控制表 `CcbMonsterDeathOptions`：`remove_corpse` 设为 `true` 时禁用原生尸体与死亡掉落（`death_drops = false`）；`suppress_message` 设为 `true` 时启用静默死亡（`quiet_death = true`）；省略任一选项则保留该怪物原有的死亡策略。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含布尔值 `dead`、`changed`，以及调用时显式传入的 `remove_corpse` 或 `suppress_message` 标志。

<!-- ccb-lua-function:CcbMonstersApi.modify_disposition -->
#### `ccb.services.monsters.modify_disposition(monster, deltas)` {#ccbmonstersapi-modify_disposition}

按有符号差值增减存活怪物的愤怒（`anger`）、士气（`morale`）或友好度计数器（`friendly`）。若任一属性相加后超出 32 位有符号整数范围，不会写入任何修改，而是返回错误码为 `numeric_overflow` 的结果。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活怪物的精确 `GameHandle`。
    - `deltas`（[<code>CcbMonsterDispositionOptions</code>](#ccbmonsterdispositionoptions)）— 差值表 `CcbMonsterDispositionOptions`，至少须提供 `anger`、`morale`、`friendly` 三个整数键中的一项（传空表会抛出参数异常）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `before`、`after`（各自含有 `anger`、`morale`、`friendly` 与布尔值 `friendly_active`）以及 `relative = true`。

<!-- ccb-lua-function:CcbMonstersApi.nearby -->
#### `ccb.services.monsters.nearby(origin, radius, ids)` {#ccbmonstersapi-nearby}

按引擎原生生物追踪器的遍历顺序，查找与中心点处于同一 Z 层、且游戏距离不超过 `radius` 的所有存活怪物句柄。

- **参数**
    - `origin`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的绝对地图格三维坐标 `TripointCoord`（仅匹配与该坐标 `z` 值相同的怪物）。
    - `radius`（<code>integer</code>）— 原生游戏距离半径，取值范围为 `0..1000` 的整数。
    - `ids`（<code>GameId[]</code>，可选）— 可选的怪物类型白名单，最多包含 256 个有效 `GameId<monster>` 的稠密数组；传 `nil` 或空表 `{}` 时匹配全部怪物。
- **返回值**
    - 返回 `CcbNearbyMonstersResult`（`CcbResult`）；成功（`ok == true`）时 `value` 为匹配存活怪物的稠密 `GameHandle[]` 数组。

<!-- ccb-lua-function:CcbMonstersApi.seeing_position -->
#### `ccb.services.monsters.seeing_position(position, radius)` {#ccbmonstersapi-seeing_position}

按原生生物遍历顺序，返回与目标格处于同一 Z 层、距离在 `radius` 以内且当前视觉能够直接看见该地图格的所有存活怪物句柄。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 被观察格的绝对地图格三维坐标 `TripointCoord`。
    - `radius`（<code>integer</code>）— 最大搜索半径，取值范围为 `0..1000` 的整数。
- **返回值**
    - 直接返回能看见该格的存活怪物 `GameHandle[]` 稠密数组（无活跃地图或无匹配怪物时返回空表 `{}`）。

<!-- ccb-lua-function:CcbMonstersApi.set_disposition -->
#### `ccb.services.monsters.set_disposition(monster, values)` {#ccbmonstersapi-set_disposition}

直接覆写存活怪物的愤怒（`anger`）、士气（`morale`）或友好度计数器（`friendly`）数值。未在参数表中提供的属性保持原值不变。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活怪物的精确 `GameHandle`。
    - `values`（[<code>CcbMonsterDispositionOptions</code>](#ccbmonsterdispositionoptions)）— 目标数值表 `CcbMonsterDispositionOptions`，至少须指定 `anger`、`morale`、`friendly` 三个 32 位有符号整数键中的一项（其中 `friendly` 为 `0` 表示非友好，负数如 `-1` 表示永久友好，正数表示按回合递减的临时友好）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含修改前后的情绪快照 `before`、`after`（均含 `anger`、`morale`、`friendly`、`friendly_active`）以及 `relative = false`。

<!-- ccb-lua-function:CcbMonstersApi.set_friendly -->
#### `ccb.services.monsters.set_friendly(monster, friendly)` {#ccbmonstersapi-set_friendly}

快捷切换存活怪物对玩家的永久友好状态。设为友好时将底层 `friendly` 置为 `-1`（永久友好），取消友好时将其归零。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活怪物的精确 `GameHandle`。
    - `friendly`（<code>boolean</code>）— `true` 设为永久友好（`-1`），`false` 清除友好状态（设为 `0`）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含布尔值 `before`（原先是否友好）、`after`（现在是否友好）以及底层友好计数器是否改变的 `changed`。

<!-- ccb-lua-function:CcbMonstersApi.set_hp -->
#### `ccb.services.monsters.set_hp(monster, hp)` {#ccbmonstersapi-set_hp}

通过原生 `monster::set_hp` 直接为存活怪物赋值原始聚合生命值。此操作不会将数值截断到最大生命值，也不会触发治疗副作用或自动执行死亡流程。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活怪物的精确 `GameHandle`。
    - `hp`（<code>integer</code>）— 要直接写入的 32 位有符号整数生命值。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为写入后怪物当前的整数生命值。

<!-- ccb-lua-function:CcbMonstersApi.set_summon -->
#### `ccb.services.monsters.set_summon(monster, lifespan, summoner, temporary_drop_items)` {#ccbmonstersapi-set_summon}

将一个已存在的存活怪物配置为限时召唤物，设定其存在寿命、可选召唤者关联以及到期/死亡时是否允许留下尸体与掉落物。

- **参数**
    - `monster`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活怪物的精确 `GameHandle`。
    - `lifespan`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 召唤持续时长 `TimeDuration`，必须介于 `1` 回合到 `10000` 天之间（超出范围会抛出参数异常）。
    - `summoner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)，可选）— 可选的召唤者存活生物 `GameHandle`（不可传入被召唤怪物自身；省略或传 `nil` 时清空召唤者关联）。
    - `temporary_drop_items`（<code>boolean</code>，可选）— 可选布尔值，临时召唤物死亡时是否保留尸体与额外掉落；省略时默认为 `false`（即静默消失且不留尸体掉落）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `lifespan`、布尔值 `has_summoner` 与 `temporary_drop_items`。

<!-- ccb-lua-function:CcbMonstersApi.type_has_flag -->
#### `ccb.services.monsters.type_has_flag(monster_type, flag)` {#ccbmonstersapi-type_has_flag}

直接从已注册的怪物类型静态定义（`mtype`）上读取是否具备某个怪物标志位。由于不依赖存活实例句柄，即使单个怪物已经死亡并从场景移除，仍可用其类型 ID 安全查询。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效怪物类型 `GameId<monster>`。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效怪物标志位 `GameId<monster_flag>`。
- **返回值**
    - 直接返回布尔值，该怪物类型定义带有该标志位时为 `true`。

### `ccb.services.effects` {#ccbeffectsapi}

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
  -- 构造强类型效果 ID 与 30 回合时长，施加 1 级强度效果
  local eff = ccb.services.types.id("effect_type", "my_boost")
  local dur = ccb.services.time.duration_from_turns(30)
  ccb.services.effects.add(avatar, eff, dur, { intensity = 1 })
  ```

<!-- ccb-lua-function:CcbEffectsApi.adjust_intensity -->
#### `ccb.services.effects.adjust_intensity(creature, effect, delta, body_part)` {#ccbeffectsapi-adjust_intensity}

按有符号差值增减生物身上某个已激活状态效果的强度层数。若调整后强度降至 `0` 或以下会自动移除该效果（`removed = true`）；若目标当前原本就没有该效果，则安全返回 `changed = false`；对角色的止痛类效果会自动包裹在疼痛反应作用域中同步感知疼痛。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物（角色或怪物）的精确 `GameHandle`。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效状态效果 `GameId<effect>`。
    - `delta`（<code>integer</code>）— 有符号强度增减量，必须为 `-1000..1000` 范围内的整数。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的已注册 `GameId<body_part>`，用于指定修改哪个身体部位上的同名效果；省略时匹配目标身上的首个该效果实例。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含整数强度 `before`、`after` 以及布尔值 `changed` 与 `removed`。

<!-- ccb-lua-function:CcbEffectsApi.exact_intensity -->
#### `ccb.services.effects.exact_intensity(creature, effect, body_part)` {#ccbeffectsapi-exact_intensity}

精确读取生物在某一个特定身体部位槽位（或全身无部位槽位）上的状态效果当前强度。未注册的未知效果 ID 不会抛错，而是与未挂载该效果一样视为不存在并返回 `value = nil`。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物的精确 `GameHandle`。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要检查的 `GameId<effect>`（种类必须为 `'effect'`；若 ID 未注册则按不存在处理）。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的已注册 `GameId<body_part>`；注意省略此参数时仅查询全身无部位槽位（`bp_null`），不会匹配挂载在具体肢体上的同名效果。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时，若该精确槽位存在此效果则 `value` 为整数强度，不存在则为 `nil`。

<!-- ccb-lua-function:CcbEffectsApi.get -->
#### `ccb.services.effects.get(creature, effect, body_part)` {#ccbeffectsapi-get}

读取生物身上某个已激活状态效果的完整脱离引用快照。若目标未挂载匹配效果，返回 `ok = false` 且 `error.code = 'not_found'`；调用方应仅将 `not_found` 视为效果不存在，切勿吞掉失效句柄等其他错误码。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物（角色或怪物）的精确 `GameHandle`。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效状态效果 `GameId<effect>`。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的已注册 `GameId<body_part>`（不要求属于当前解剖结构）；传入时仅匹配该精确部位，省略时按原生不限定部位查找首个激活的同名效果。
- **返回值**
    - 返回 `CcbEffectSnapshotResult`（`CcbResult`）；命中（`ok == true`）时 `value` 为包含持续时间、强度、永久标志、肢体部位及抗性/互斥列表的 `CcbEffectSnapshot` 表，未命中时返回 `not_found` 错误。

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

列出指定存活生物当前挂载的所有激活状态效果快照，并按单页上限截断保护。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物（角色或怪物）的精确 `GameHandle`。
    - `limit`（<code>integer</code>，可选）— 可选的非负整数返回条数上限；省略时默认为 `64`，最大截断至 `256`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为包含 `items`（`CcbEffectSnapshot` 数组）、`total`、`returned`、`limit` 和布尔值 `truncated` 的表。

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

在同一个疼痛反应作用域内原子地移除角色身上的指定状态效果，并同步施加耦合的疼痛变化量。仅支持角色句柄（传入怪物句柄会返回 `wrong_target` 错误）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色（玩家化身或 NPC）的精确 `GameHandle`。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移除的有效已注册 `GameId<effect>`。
    - `delta`（<code>integer</code>）— 耦合施加的有符号整数疼痛增减值。
    - `options`（[<code>CcbEffectRemovePainDeltaOptions</code>](#ccbeffectremovepaindeltaoptions)，可选）— 可选配置表 `CcbEffectRemovePainDeltaOptions`：`body_part` 可传有效 `GameId<body_part>` 或字符串 `'ALL'`（省略时默认作用于 `'bp_null'` 全身槽位）；`exact_base` 为 `true` 时直接调整基础疼痛值而非感知疼痛差值（默认 `false`）。
- **返回值**
    - 返回 `CcbResult`；成功执行（`ok == true`）时 `value` 为布尔值 `true`。

<!-- ccb-lua-function:CcbEffectsApi.update -->
#### `ccb.services.effects.update(creature, effect, options)` {#ccbeffectsapi-update}

原地修改生物身上某个已存在状态效果的剩余持续时间、强度或永久暂停衰减标志。若目标当前不存在匹配效果会返回 `not_found` 错误，正在移除中的火焰效果（`onfire`）会返回 `rejected` 错误。

- **参数**
    - `creature`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活生物（角色或怪物）的精确 `GameHandle`。
    - `effect`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要更新的有效已注册 `GameId<effect>`。
    - `options`（[<code>CcbEffectUpdateOptions</code>](#ccbeffectupdateoptions)）— 更新配置表 `CcbEffectUpdateOptions`：支持用可选 `body_part`（`GameId<body_part>`）定位部位实例、用 `duration`（`1` 回合至 `365` 天的 `TimeDuration`）重设持续时间、用 `intensity`（`1..1000000` 的整数）重设强度、用 `permanent`（布尔值）暂停或恢复持续时间流逝；注意底层仅接受这四个键，传入未受支持的键会抛出参数异常。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含更新前的快照 `before` 以及更新后的快照 `after`（若回调副作用导致效果消失则为 `nil`）。

### `ccb.services.spells` {#ccbspellsapi}

<!-- ccb-lua-class:CcbSpellsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15137</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15137)

管理法术系统的静态定义查询，以及角色法术书的学习与遗忘、等级与熟练度经验修改、流派汇总统计、临时施法参数修正、魔力池（Mana）读写和施法活动排队。Mod 作者在实现秘籍传授、魔法流派成长、装备或状态带来的临时施法加成、魔力增减以及引导角色向指定地图格吟唱已学法术时使用本模块。所有角色接口均要求传入精确的存活角色句柄，且法术流派参数统一使用对应的变异特质类型 `GameId<mutation>`。

**函数与方法 (31):**

<!-- ccb-lua-function:CcbSpellsApi.adjust_casting -->
#### `ccb.services.spells.adjust_casting(character, property, amount, options)` {#ccbspellsapi-adjust_casting}

为角色法术书中满足筛选条件的已学法术写入某项施法属性的临时修正值（`set_temp_adjustment`）。可用于装备附魔、光环或自定义状态钩子在单回合/单次结算中动态修正施法等级、伤害、耗能、吟唱时间或难度。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `property`（<code>&#x27;caster_level&#x27;|&#x27;casting_time&#x27;|&#x27;damage&#x27;|&#x27;cost&#x27;|&#x27;aoe&#x27;|&#x27;range&#x27;|&#x27;duration&#x27;|&#x27;difficulty&#x27;|&#x27;somatic_difficulty&#x27;|&#x27;sound&#x27;|&#x27;concentration&#x27;</code>）— 要调整的施法属性名，必须为 `'caster_level'`、`'casting_time'`、`'damage'`、`'cost'`、`'aoe'`、`'range'`、`'duration'`、`'difficulty'`、`'somatic_difficulty'`、`'sound'` 或 `'concentration'` 之一。
    - `amount`（<code>number</code>）— 要设定的临时修正数值，必须为绝对值不超过 `1000000000` 的有限浮点数。
    - `options`（[<code>CcbSpellCastingAdjustmentOptions</code>](#ccbspellcastingadjustmentoptions)，可选）— 可选的筛选表 `CcbSpellCastingAdjustmentOptions`：`spell`（`GameId<spell>`）、`school`（流派 `GameId<mutation>`）与 `mod`（来源 `GameId<mod>`）三者最多只能指定其一；当未按单个 `spell` 精确指定时，还可搭配 `flag_whitelist` 与 `flag_blacklist` 按法术标志字符串过滤；省略时匹配角色全部已学法术。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `property`、`amount` 以及实际被更新的已学法术数量 `matched`。

<!-- ccb-lua-function:CcbSpellsApi.adjust_school_levels -->
#### `ccb.services.spells.adjust_school_levels(character, school, amount)` {#ccbspellsapi-adjust_school_levels}

将指定角色法术书中隶属于给定流派的所有已学法术，统一设为各自当前有效等级加上有符号偏移量 `amount`。仍遵循原生等级上限；若加减后目标等级变为负数，原生接口会使角色遗忘对应的法术。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 代表法术流派（`spell_class`）的有效已注册变异特质 `GameId<mutation>`。
    - `amount`（<code>integer</code>）— 要统一叠加的有符号整数等级偏移（正数升级，负数降级或遗忘）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为本次经由原生等级设置器更新的匹配法术整数数量。

<!-- ccb-lua-function:CcbSpellsApi.can_learn -->
#### `ccb.services.spells.can_learn(character, id)` {#ccbspellsapi-can_learn}

评估指定角色当前是否满足学习某项法术的前置条件（如流派冲突等），并一并读取该角色是否已掌握此法术及学会它所需的原生研读时长。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要评估的有效已注册法术 `GameId<spell>`。
- **返回值**
    - 返回 `CcbResult`；注意根据 C++ 绑定实现，成功（`ok == true`）时 `value` 并非单纯布尔值，而是包含布尔值 `known`（是否已学）、布尔值 `can_learn`（是否可学）与 `TimeDuration` 类型 `time`（预计学习耗时）的表。

<!-- ccb-lua-function:CcbSpellsApi.count -->
#### `ccb.services.spells.count(character, school)` {#ccbspellsapi-count}

统计角色原生法术书中已掌握的法术条目数量（包含等级为 0 的已学法术）。可限定统计单一法术流派，也可省略流派参数以统计全部已学法术。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的法术流派 `GameId<mutation>`；省略或传 `nil` 时统计所有流派的已学法术。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为匹配的已学法术整数总数。

<!-- ccb-lua-function:CcbSpellsApi.definition -->
#### `ccb.services.spells.definition(id)` {#ccbspellsapi-definition}

读取单个已注册法术的完整静态定义快照，涵盖名称、描述、效果类型、区域形状、能量来源、所属流派与技能、各项成长公式、引导配置、音效、有效目标及连带触发/习得法术。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<spell>`。
- **返回值**
    - 返回脱离底层引用的法术静态定义快照表（含 `id`、`name`、`effect`、`shape`、`energy_source`、`formulas`、`channel`、`sound`、`valid_targets`、`flags` 等）。

<!-- ccb-lua-function:CcbSpellsApi.definitions -->
#### `ccb.services.spells.definitions(options)` {#ccbspellsapi-definitions}

按法术 ID 字典序分页读取所有已注册法术的静态定义快照。

- **参数**
    - `options`（[<code>CcbSpellQueryOptions</code>](#ccbspellqueryoptions)，可选）— 可选的分页配置表：支持非负整数 `offset`（`0..1000000`，默认 `0`）与 `limit`（默认 `64`，最大 `256`）；注意底层 C++ 分页解析器仅接受整数 `offset` 与 `limit`，传入字符串 `query` 会抛出参数异常。
- **返回值**
    - 返回分页结果表，包含 `items`（法术定义快照数组）、`total`、`offset`、`limit`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbSpellsApi.difficulty -->
#### `ccb.services.spells.difficulty(character, spell, baseline)` {#ccbspellsapi-difficulty}

读取指定法术对目标角色而言的施法难度数值。默认情况下，已学法术返回含临时难度修正的实例难度，未学法术返回静态定义基础难度；将 `baseline` 设为 `true` 可强制读取静态基础难度。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<spell>`。
    - `baseline`（<code>boolean</code>，可选）— 可选布尔值，为 `true` 时即使角色已学会该法术也忽略实例临时修正并返回定义基础难度；默认 `false`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为原生整数施法难度。

<!-- ccb-lua-function:CcbSpellsApi.effective_level -->
#### `ccb.services.spells.effective_level(character, raw_spell_id)` {#ccbspellsapi-effective_level}

按引擎原生公式语义读取角色在指定原始法术 ID 上的有效法术等级。传入空字符串 `''`（原生空 ID）时会返回该角色所有已学法术中的最高有效等级；若角色未掌握指定法术或 ID 未知则返回 `-1`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确的存活角色 `GameHandle`（不会隐式回退到玩家化身）。
    - `raw_spell_id`（<code>string</code>）— 原始原生法术 ID 字符串（传 `''` 代表查询全身最高已学法术有效等级）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为整数有效等级（未掌握或无任何法术时为 `-1`）。

<!-- ccb-lua-function:CcbSpellsApi.experience_for_level -->
#### `ccb.services.spells.experience_for_level(spell, level)` {#ccbspellsapi-experience_for_level}

计算指定法术在给定等级对应的原生累计熟练度经验阈值（`exp_for_level`）。

- **参数**
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效 `GameId<spell>`。
    - `level`（<code>integer</code>）— 要查询的目标法术等级（32 位有符号整数）。
- **返回值**
    - 直接返回饱和截断在原生有符号整数范围内的经验阈值整数（不包裹 `CcbResult`）。

<!-- ccb-lua-function:CcbSpellsApi.forget -->
#### `ccb.services.spells.forget(character, spell)` {#ccbspellsapi-forget}

通过将原生法术等级置为 `-1` 使角色遗忘一个已掌握的法术。若角色原本并未掌握该法术，则返回错误码为 `not_known` 的 `CcbResult`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要遗忘的有效已注册 `GameId<spell>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含遗忘前的法术快照 `forgotten` 以及遗忘后是否仍保留在法术书中的布尔值 `known`。

<!-- ccb-lua-function:CcbSpellsApi.gain_experience -->
#### `ccb.services.spells.gain_experience(character, id, amount)` {#ccbspellsapi-gain_experience}

为角色已掌握的某项法术增加指定数量的熟练度经验值。若角色尚未学会该法术，会返回错误码为 `not_known` 的 `CcbResult`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色已掌握的有效 `GameId<spell>`。
    - `amount`（<code>integer</code>）— 要增加的经验点数，必须为 `1..1000000` 范围内的正整数。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含加经验前的法术快照 `before` 与加经验后的法术快照 `after`。

<!-- ccb-lua-function:CcbSpellsApi.gain_levels -->
#### `ccb.services.spells.gain_levels(character, id, amount)` {#ccbspellsapi-gain_levels}

为角色已掌握的某项法术直接提升指定级数（`gain_levels`），遵循该法术的最大等级上限。若角色尚未学会该法术，会返回错误码为 `not_known` 的 `CcbResult`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色已掌握的有效 `GameId<spell>`。
    - `amount`（<code>integer</code>）— 要增加的法术等级数，必须为 `1..1000000` 范围内的正整数。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含升级前的法术快照 `before` 与升级后的法术快照 `after`。

<!-- ccb-lua-function:CcbSpellsApi.get -->
#### `ccb.services.spells.get(character, spell)` {#ccbspellsapi-get}

读取角色已掌握的单项法术完整实例快照，包含当前经验、基础与有效等级、升级进度、收藏状态、能耗、失败率、吟唱耗时、伤害、射程与作用范围。若角色尚未学会该法术，返回错误码为 `not_known` 的结果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的有效已注册 `GameId<spell>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为脱离底层引用的已学法术状态快照表；未掌握时 `ok == false` 且 `error.code == 'not_known'`。

<!-- ccb-lua-function:CcbSpellsApi.knows -->
#### `ccb.services.spells.knows(character, id)` {#ccbspellsapi-knows}

检查指定角色的法术书中当前是否已掌握给定的法术。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要检查的有效已注册 `GameId<spell>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为布尔值，已学会该法术时为 `true`。

<!-- ccb-lua-function:CcbSpellsApi.learn -->
#### `ccb.services.spells.learn(character, id, options)` {#ccbspellsapi-learn}

令指定角色学习一项新法术，并可选设定初始等级或初始经验。若法术已学过会返回 `already_known`；若该法术带有角色尚未拥有的流派特质且未传 `force = true`，为避免无提示篡改流派会返回 `confirmation_required` 错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要学习的有效已注册 `GameId<spell>`。
    - `options`（[<code>CcbSpellLearnOptions</code>](#ccbspelllearnoptions)，可选）— 可选的学习配置表 `CcbSpellLearnOptions`：`force` 为 `true` 时绕过流派确认与前置互斥强制学习（默认 `false`）；`level` 为初始等级（`0..10000`）；`experience` 为初始经验（`0..1000000000`）；注意 `level` 与 `experience` 互斥，不可同时传入。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为新习得法术的完整已学快照表。

<!-- ccb-lua-function:CcbSpellsApi.level_adjustment -->
#### `ccb.services.spells.level_adjustment(character, spell_id)` {#ccbspellsapi-level_adjustment}

读取角色当前的全局施法者等级修正值，或针对某一个特定法术的施法等级修正值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `spell_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的有效 `GameId<spell>`；传入时读取该单法术的等级修正（未设置过则为 `0.0`），省略时读取全局 `caster_level_adjustment`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为浮点数等级修正值。

<!-- ccb-lua-function:CcbSpellsApi.level_sum -->
#### `ccb.services.spells.level_sum(character, school, minimum_level)` {#ccbspellsapi-level_sum}

对角色法术书中满足流派条件且有效等级不低于 `minimum_level` 的所有已学法术，求取其有效等级之和。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的法术流派 `GameId<mutation>`；省略或传 `nil` 时汇总所有流派。
    - `minimum_level`（<code>integer</code>，可选）— 参与求和的最低有效等级门槛，取值范围 `0..10000`，省略时默认为 `0`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为所有符合条件已学法术的有效等级整数总和。

<!-- ccb-lua-function:CcbSpellsApi.list -->
#### `ccb.services.spells.list(character, options)` {#ccbspellsapi-list}

按法术 ID 字典序分页列出指定角色当前已掌握的所有法术实例快照。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `options`（[<code>CcbSpellQueryOptions</code>](#ccbspellqueryoptions)，可选）— 可选的分页配置表：支持非负整数 `offset`（`0..1000000`，默认 `0`）与 `limit`（默认 `64`，最大 `256`）；注意底层 C++ 分页解析器仅接受整数 `offset` 与 `limit`，不支持传入字符串 `query`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为包含 `items`（已学法术快照数组）、`total`、`offset`、`limit`、`returned` 与 `has_more` 的分页表。

<!-- ccb-lua-function:CcbSpellsApi.mana -->
#### `ccb.services.spells.mana(character)` {#ccbspellsapi-mana}

读取指定角色当前的魔力池（Mana）状态快照，包含当前可用魔力、魔力上限、每回合自然恢复速率、施法限制忽略开关及最近一次施放的法术。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含整数 `current` 与 `maximum`、浮点数 `regeneration_per_turn`、布尔值 `casting_ignore` 以及可选的 `last_spell`（`GameId<spell>` 或 `nil`）。

<!-- ccb-lua-function:CcbSpellsApi.modify_mana -->
#### `ccb.services.spells.modify_mana(character, amount)` {#ccbspellsapi-modify_mana}

按有符号差值增减角色当前的可用魔力（经由原生 `mod_mana` 结算并遵循原生上下限截断）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `amount`（<code>integer</code>）— 有符号魔力增减量，取值范围为 `-1000000000..1000000000` 的整数（正数恢复，负数消耗）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含修改前后的魔力快照 `before`、`after`，以及 `requested` 和 `relative = true`。

<!-- ccb-lua-function:CcbSpellsApi.queue_cast -->
#### `ccb.services.spells.queue_cast(character, id, target)` {#ccbspellsapi-queue_cast}

为角色校验并启动面向指定绝对地图格坐标的非交互式施法活动（`cast_spell`）。若法术未学（`not_known`）、角色正忙于其他活动（`busy`）、法术为需要交互选择肢体的血魔法（`interactive_energy_source`）、目标超出活跃地图或射程/合法目标限制（`outside_active_map`/`invalid_target`），或当前能量/条件不足（`cannot_cast`），均会安全失败并返回对应错误码。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发起施法的精确存活角色 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色已掌握的有效 `GameId<spell>`。
    - `target`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 施法目标位置的绝对地图格三维坐标 `TripointCoord`（`abs` 原点、`map_square` 尺度）。
- **返回值**
    - 返回 `CcbResult`；成功排队（`ok == true`）时 `value` 包含布尔值 `accepted`、已学法术快照 `spell`、目标坐标 `target` 以及分配的活动 `activity`（`GameId<activity>` 或 `nil`）。

<!-- ccb-lua-function:CcbSpellsApi.school_level -->
#### `ccb.services.spells.school_level(character, school)` {#ccbspellsapi-school_level}

查询角色在指定法术流派下所有已学法术中的最高有效等级。若角色尚未学会该流派的任何法术，则 `value` 返回 `-1`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 代表法术流派的有效已注册变异特质 `GameId<mutation>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为该流派已学法术的最高整数有效等级（无匹配已学法术时为 `-1`）。

<!-- ccb-lua-function:CcbSpellsApi.school_level_adjustment -->
#### `ccb.services.spells.school_level_adjustment(character, school)` {#ccbspellsapi-school_level_adjustment}

读取角色针对某一个特定法术流派的施法者等级修正值（`caster_level_adjustment_by_school`）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 代表法术流派的有效已注册变异特质 `GameId<mutation>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为浮点数流派等级修正值（未设置过时为 `0.0`）。

<!-- ccb-lua-function:CcbSpellsApi.set_casting_ignore -->
#### `ccb.services.spells.set_casting_ignore(character, enabled)` {#ccbspellsapi-set_casting_ignore}

开启或关闭角色的施法限制忽略标志（`casting_ignore`，用于决定施法时是否忽略口诀、手势等常规施法限制）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `enabled`（<code>boolean</code>）— `true` 表示启用施法限制忽略，`false` 表示恢复常规施法限制检查。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含修改前的布尔值 `before` 与修改后的布尔值 `after`。

<!-- ccb-lua-function:CcbSpellsApi.set_experience -->
#### `ccb.services.spells.set_experience(character, spell, experience, native_assignment)` {#ccbspellsapi-set_experience}

直接设置某项法术的熟练度经验值。默认模式下要求角色已掌握该法术且经验在 `0..1000000000` 内；启用 `native_assignment = true` 时走原生有符号整数赋值语义：非负经验可直接学会未掌握的法术（不授予流派特质），负经验会使已掌握的法术被遗忘。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标有效已注册 `GameId<spell>`。
    - `experience`（<code>integer</code>）— 要设定的目标经验值（默认模式下须为 `0..1000000000`；`native_assignment = true` 时为任意 32 位有符号整数）。
    - `native_assignment`（<code>boolean</code>，可选）— 可选布尔值，默认 `false`；设为 `true` 时直接转发给原生 `set_spell_exp` 并允许通过非负/负经验隐式习得或遗忘法术。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `before` 与 `after` 两个快照槽位（在对应时刻若角色尚未掌握该法术，该槽位为 `nil`）。

<!-- ccb-lua-function:CcbSpellsApi.set_favorite -->
#### `ccb.services.spells.set_favorite(character, id, favorite)` {#ccbspellsapi-set_favorite}

在角色的法术书中将某项已学法术标记为收藏或取消收藏。若角色尚未学会该法术，会返回错误码为 `not_known` 的结果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色已掌握的有效 `GameId<spell>`。
    - `favorite`（<code>boolean</code>）— `true` 设为收藏法术，`false` 取消收藏标记。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含修改前的收藏布尔值 `before` 与修改后的布尔值 `after`。

<!-- ccb-lua-function:CcbSpellsApi.set_level -->
#### `ccb.services.spells.set_level(character, spell, level)` {#ccbspellsapi-set_level}

直接按引擎原生 `set_spell_level` 为指定角色赋值法术等级，不自动授予法术所属的流派变异特质。非负等级（`>= 0`）可直接令角色学会尚未掌握的法术，负等级（`< 0`）则会使角色遗忘已掌握的法术。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `spell`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标有效已注册 `GameId<spell>`。
    - `level`（<code>integer</code>）— 原生 32 位有符号整数等级（不附加额外的平台层等级上限，交由原生法术上限与负值遗忘规则处理）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `before` 与 `after` 快照（对应时刻若角色未掌握该法术则为 `nil`）。

<!-- ccb-lua-function:CcbSpellsApi.set_level_adjustment -->
#### `ccb.services.spells.set_level_adjustment(character, amount, spell_id)` {#ccbspellsapi-set_level_adjustment}

设置角色的全局施法者等级修正值，或为某一个指定法术单独设置施法等级修正值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `amount`（<code>number</code>）— 目标施法等级修正数值，必须为绝对值不超过 `1000000000` 的有限浮点数。
    - `spell_id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的有效 `GameId<spell>`；传入时仅更新该法术的独立等级修正，省略时更新全局 `caster_level_adjustment`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含 `before`、`after` 以及可选的 `spell`（全局修正时 `spell` 为 `nil`）。

<!-- ccb-lua-function:CcbSpellsApi.set_mana -->
#### `ccb.services.spells.set_mana(character, amount)` {#ccbspellsapi-set_mana}

设置角色当前的可用魔力值，并自动截断在 `[0, max_mana]` 合法区间内。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `amount`（<code>integer</code>）— 目标魔力数值，必须为 `0..1000000000` 范围内的非负整数（超出角色当前 `max_mana` 的部分会被截断到上限）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含修改前后的魔力快照 `before`、`after`，以及 `requested` 和 `relative = false`。

<!-- ccb-lua-function:CcbSpellsApi.set_mana_raw -->
#### `ccb.services.spells.set_mana_raw(character, amount)` {#ccbspellsapi-set_mana_raw}

绕过 `[0, max_mana]` 截断直接写入角色的底层原始魔力值，完整保留负数或超出魔力上限的过载数值。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `amount`（<code>integer</code>）— 要直接赋值的原生 32 位有符号整数魔力值。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含修改前后的魔力快照 `before`、`after`，以及 `requested` 和 `relative = false`。

<!-- ccb-lua-function:CcbSpellsApi.set_school_level_adjustment -->
#### `ccb.services.spells.set_school_level_adjustment(character, school, amount)` {#ccbspellsapi-set_school_level_adjustment}

为角色的某一个指定法术流派设置施法者等级修正值（`caster_level_adjustment_by_school`）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `school`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 代表法术流派的有效已注册变异特质 `GameId<mutation>`。
    - `amount`（<code>number</code>）— 目标流派等级修正数值，必须为绝对值不超过 `1000000000` 的有限浮点数。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含流派 ID `school`、修改前数值 `before` 与修改后数值 `after`。

### `ccb.services.martial_arts` {#ccbplatformmartialartsapi}

<!-- ccb-lua-class:CcbPlatformMartialArtsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19973</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19973) · **继承:** [<code>CcbMartialArtsApi</code>](#ccbmartialartsapi)

提供武术流派（`martial_art`）与武术招式（`martial_art_technique`）的定义查询、角色已学流派管理、当前流派切换、徒手偏好设置以及武术触发器执行接口。Mod 作者在制作武学传授事件、检查招式冷却与可用性、读取本地化招式文本或手动触发流派在移动/受击/暴击时的增益效果时使用本模块。注意 `learn` 与 `forget` 仅静默改写角色底层的已学流派集合（不校验注册表也不输出提示），而 `select` 与 `remove` 会校验已注册流派并同步刷新当前流派的静态效果。

**函数与方法 (15):**

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definition -->
#### `ccb.services.martial_arts.definition(id)` {#ccbplatformmartialartsapi-definition}

读取单个已注册武术流派的完整静态定义快照，包括本地化名称与描述、优先级、可传授标志、学习难度、手臂/腿部/非常规格挡解锁等级、主技能、徒手/近战限制以及关联招式与适用武器分页。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效武术流派 `GameId<martial_art>`。
- **返回值**
    - 返回脱离底层引用的武术流派定义快照表（含 `id`、`name`、`description`、`teachable`、`learn_difficulty`、`primary_skill`、`force_unarmed`、`techniques`、`weapons`、`weapon_categories` 等）。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.definitions -->
#### `ccb.services.martial_arts.definitions(options)` {#ccbplatformmartialartsapi-definitions}

按流派 ID 字典序分页查询已注册的武术流派静态定义，支持按 ID 或本地化名称子串不区分大小写筛选。

- **参数**
    - `options`（[<code>CcbMartialArtQueryOptions</code>](#ccbmartialartqueryoptions)，可选）— 可选的查询表 `CcbMartialArtQueryOptions`：`offset` 为非负起始偏移（`0..1000000`，默认 `0`）；`limit` 为单页上限（默认 `64`，最大 `256`）；`query` 为最多 128 字节的过滤子串，省略时返回全部流派。
- **返回值**
    - 返回分页结果表，包含 `items`（武术流派定义快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.forget -->
#### `ccb.services.martial_arts.forget(character, id)` {#ccbplatformmartialartsapi-forget}

直接从角色原生已学武术集合中移除指定流派 ID（`clear_style`），不附带界面消息，也不预校验该 ID 是否存在于当前武术注册表中。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要遗忘的 `GameId<martial_art>`（仅要求 `GameId` 种类为 `'martial_art'`，不强制校验注册表存在性）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含布尔值 `changed`（已学状态是否发生改变）与操作后的已知状态 `known`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.get -->
#### `ccb.services.martial_arts.get(character, id)` {#ccbplatformmartialartsapi-get}

读取指定角色针对某一个已注册武术流派的个人状态快照，包括是否已学会、是否正被选中激活、徒手/近战限制规则及当前角色是否开启了保持双手空闲。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效武术流派 `GameId<martial_art>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为武术状态快照表（含 `id`、`name`、`known`、`selected`、`teachable`、`strictly_unarmed`、`strictly_melee`、`allow_all_weapons`、`force_unarmed`、`keep_hands_free`）。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.learn -->
#### `ccb.services.martial_arts.learn(character, id)` {#ccbplatformmartialartsapi-learn}

静默向角色原生已学武术集合写入一个武术流派（`add_martialart`），不耦合任何界面提示弹窗或表现层消息，也不预校验该 ID 是否在当前注册表中存在。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要学习的 `GameId<martial_art>`（仅校验 `GameId` 种类为 `'martial_art'`）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含布尔值 `changed`（本次调用是否新增了已知状态）和操作后的布尔值 `known`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.list -->
#### `ccb.services.martial_arts.list(character, options)` {#ccbplatformmartialartsapi-list}

按流派 ID 字典序分页列出指定角色当前已掌握的所有武术流派状态快照，可选仅筛选允许传授（`teachable`）的流派。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `options`（[<code>CcbMartialArtStateQueryOptions</code>](#ccbmartialartstatequeryoptions)，可选）— 可选的状态分页表 `CcbMartialArtStateQueryOptions`：`offset` 为起始偏移（`0..1000000`，默认 `0`）；`limit` 为单页条数上限（默认 `64`，最大 `256`）；`teachable_only` 为 `true` 时仅包含可传授流派（默认 `false`）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为包含 `items`（武术状态快照数组）、`offset`、`limit`、`total`、`returned` 与 `has_more` 的分页表。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.remove -->
#### `ccb.services.martial_arts.remove(character, id)` {#ccbplatformmartialartsapi-remove}

从角色已学流派中完整移除一个已注册武术流派；若该流派当前正处于选中状态，会先清理其激活增益并在回退到默认流派后重新刷新静态武术效果。注意内置兜底流派 `style_none` 与 `style_kicks` 不允许被移除（传入会抛出参数异常）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册且非内置兜底流派的有效 `GameId<martial_art>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含布尔值 `changed`、该流派移除前后的状态快照 `before` 与 `after`，以及角色当前最新选中流派的快照 `current`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.select -->
#### `ccb.services.martial_arts.select(character, id)` {#ccbplatformmartialartsapi-select}

将角色当前激活的武术切换为某个已学会的流派，自动清除旧流派效果、应用新流派静态效果并输出切换提示消息。若角色尚未学会目标流派，会直接抛出参数异常，请先确保 `get`/`list` 中该流派为已知或先调用 `learn`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 角色已经掌握的有效已注册 `GameId<martial_art>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含是否实际发生切换的布尔值 `changed`、切换前原选中流派快照 `before` 以及切换后新选中流派快照 `after`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.set_hands_free -->
#### `ccb.services.martial_arts.set_hands_free(character, keep_hands_free)` {#ccbplatformmartialartsapi-set_hands_free}

设置角色的“保持双手空闲”（`keep_hands_free`）偏好开关，控制拾取物品时是否避免自动占用手持槽位以维持徒手武术流派。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `keep_hands_free`（<code>boolean</code>）— `true` 表示开启保持双手空闲，`false` 表示允许常规自动持握。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含布尔值 `changed`、修改前状态 `before` 与修改后状态 `after`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definition -->
#### `ccb.services.martial_arts.technique_definition(id)` {#ccbplatformmartialartsapi-technique_definition}

读取单个已注册武术招式（`martial_art_technique`）的完整静态定义快照，同时包含引擎自动生成的完整规则说明（`description`）与作者手写的简短风味描述（`flavor_description`），以及主动激活、冷却、擒拿与击退/眩晕属性。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效武术招式 `GameId<martial_art_technique>`。
- **返回值**
    - 直接返回脱离底层引用的 `CcbTechniqueDefinitionSnapshot` 表（含 `id`、`name`、`description`、`flavor_description`、`cooldown_seconds`、`target_mode`、`manual_activation`、擒拿参数及 `flags`/`attack_vectors` 等）。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_definitions -->
#### `ccb.services.martial_arts.technique_definitions(options)` {#ccbplatformmartialartsapi-technique_definitions}

按招式 ID 字典序分页查询所有已注册的武术招式静态定义快照，支持按招式 ID 或本地化名称子串不区分大小写筛选。

- **参数**
    - `options`（[<code>CcbMartialArtQueryOptions</code>](#ccbmartialartqueryoptions)，可选）— 可选的查询表 `CcbMartialArtQueryOptions`：`offset` 为非负偏移（`0..1000000`，默认 `0`）；`limit` 为单页条数上限（默认 `64`，最大 `256`）；`query` 为最多 128 字节的过滤子串，省略时返回全部招式。
- **返回值**
    - 返回分页结果表，包含 `items`（`CcbTechniqueDefinitionSnapshot` 数组）、`offset`、`limit`、`total`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_description -->
#### `ccb.services.martial_arts.technique_description(id)` {#ccbplatformmartialartsapi-technique_description}

按当前游戏语言即时翻译并返回指定原始招式 ID 的作者手写简短描述（不包含自动拼接的数值规则文本）。不会预先拦截空串或未知 ID；传入未注册 ID 时会触发原生工厂诊断日志并返回回退定义的默认文本。

- **参数**
    - `id`（<code>string</code>）— 原始武术招式 ID 字符串（不做长度、内嵌 NUL 或注册表存在性的前置校验）。
- **返回值**
    - 直接返回本地化后的招式简短风味描述字符串。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_name -->
#### `ccb.services.martial_arts.technique_name(id)` {#ccbplatformmartialartsapi-technique_name}

按当前游戏语言即时翻译并返回指定原始招式 ID 的显示名称。不会预先校验 ID 是否已注册；若传入未知 ID，会保留原生工厂诊断日志并返回回退定义的名称。

- **参数**
    - `id`（<code>string</code>）— 原始武术招式 ID 字符串（不做长度、内嵌 NUL 或注册表存在性的前置校验）。
- **返回值**
    - 直接返回本地化后的武术招式名称字符串。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.technique_state -->
#### `ccb.services.martial_arts.technique_state(character, id)` {#ccbplatformmartialartsapi-technique_state}

读取某个主动或条件武术招式在指定角色身上的当前可用性、不可用原因以及基于游戏日历计算的只读剩余冷却秒数。此查询不会触发动态冷却时长回调处理器，也不包含针对具体攻击目标的射程/目标检查。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的有效武术招式 `GameId<martial_art_technique>`。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 为 `CcbTechniqueState` 表，包含 `id`、布尔值 `available`、本地化原因 `reason`（可用时为空串）、`base_cooldown_seconds` 与 `remaining_seconds`。

<!-- ccb-lua-function:CcbPlatformMartialArtsApi.trigger -->
#### `ccb.services.martial_arts.trigger(character, trigger)` {#ccbplatformmartialartsapi-trigger}

在指定角色身上立即触发当前选中武术流派对应时机的增益或效果回调（如静态光环、移动、停顿、命中、闪避、格挡、暴击、击杀等）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标存活角色的精确 `GameHandle`。
    - `trigger`（<code>string</code>）— 武术触发器时机名称字符串；注意 C++ 绑定实际接受的精确取值为 `'static'`、`'move'`、`'pause'`、`'hit'`、`'attack'`、`'dodge'`、`'block'`、`'get_hit'`、`'miss'`、`'crit'` 或 `'kill'`（请勿带 `'on'` 前缀，传入 `'onmove'` 等会抛出参数异常）。
- **返回值**
    - 返回 `CcbResult`；成功（`ok == true`）时 `value` 包含本次执行的 `trigger` 名称字符串以及触发后角色当前选中流派的状态快照 `current`。

### `ccb.services.targeting` {#ccbtargetingapi}

<!-- ccb-lua-class:CcbTargetingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:13400</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L13400)

交互式目标与坐标选择器服务模块，提供地图格、相邻格、方向偏移、矩形区域及大地图（OMT）格点的玩家拾取界面。Mod 作者在编写主动技能、自定义物品交互或区域指令并需要玩家手动选点时使用该模块。所有接口均须在活跃的运行时动作回调与已加载地图上下文中运行，当玩家取消选择或无可用目标时统一返回 `nil`。

**函数与方法 (10):**

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent -->
#### `ccb.services.targeting.choose_adjacent(message, allow_vertical)` {#ccbtargetingapi-choose_adjacent}

打开相邻格选择器，让玩家在当前主角周围一格范围内选择一个地图格。常用于近身开关、放置或交互动作；玩家按取消退出时返回 `nil`。

- **参数**
    - `message`（<code>string</code>）— 界面顶部显示的提示文本，长度不超过 1024 个 UTF-8 字节，允许传空字符串 `""`。
    - `allow_vertical`（<code>boolean</code>，可选）— 是否允许玩家切换上下 Z 层以选择垂直相邻格；省略时默认为 `false`（仅限当前层）。
- **返回值**
    - 选中的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）；若玩家取消选择则返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_for_action -->
#### `ccb.services.targeting.choose_adjacent_for_action(message, failure_message, action, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_for_action}

按原生相邻动作规则高亮周围可交互的相邻格供玩家选择，例如开门、调查或撬锁等原生动作。若周围没有任何满足该动作条件的相邻格，则显示 `failure_message` 并返回 `nil`；传入未知的动作 ID 会抛出参数异常。

- **参数**
    - `message`（<code>string</code>）— 选择器显示的提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `failure_message`（<code>string</code>）— 周围不存在符合该动作条件的相邻格时显示的失败提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `action`（<code>string</code>）— 原生相邻动作标识符字符串（必须为引擎已注册的有效 `action_id`，不可传未知动作名）。
    - `allow_vertical`（<code>boolean</code>，可选）— 是否允许跨 Z 层选择上下相邻格；省略时默认为 `false`。
    - `allow_autoselect`（<code>boolean</code>，可选）— 当仅有一个合法候选格时是否直接自动选中而不弹出选择交互；省略时默认为 `true`。
- **返回值**
    - 选中的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）；无匹配相邻格或玩家取消时返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where -->
#### `ccb.services.targeting.choose_adjacent_where(message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where}

以当前主角所在格为中心，仅高亮 `candidates` 白名单中给出的相邻候选格供玩家选择。适合由 Lua 脚本自行筛选合法目标格（如特定地形、家具或装置）后再交由玩家确认的场景。

- **参数**
    - `message`（<code>string</code>）— 选择器显示的提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `failure_message`（<code>string</code>）— 没有任何候选格位于主角相邻范围内时显示的失败提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `candidates`（<code>TripointCoord[]</code>）— 允许被选中的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）紧凑数组，每一项都必须位于主角相邻一格范围内。
    - `allow_vertical`（<code>boolean</code>，可选）— 是否允许切换 Z 层选择上下相邻候选格；省略时默认为 `false`。
    - `allow_autoselect`（<code>boolean</code>，可选）— 当仅剩唯一可用候选格时是否自动完成选择；省略时默认为 `true`。
- **返回值**
    - 选中的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）；无可用候选格或玩家取消时返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.choose_adjacent_where_at -->
#### `ccb.services.targeting.choose_adjacent_where_at(center, message, failure_message, candidates, allow_vertical, allow_autoselect)` {#ccbtargetingapi-choose_adjacent_where_at}

以指定的已加载地图格 `center` 为中心打开相邻格高亮选择器，而非固定以主角位置为中心。可通过 `candidates` 限定可选白名单，适用于远程无人机、召唤物或指定机关周边的相邻选格。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 作为相邻选择中心的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`），必须位于当前已加载的活跃地图内。
    - `message`（<code>string</code>）— 选择器显示的提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `failure_message`（<code>string</code>）— 无可用相邻候选格时显示的失败提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `candidates`（<code>TripointCoord[]</code>，可选）— 允许选中的绝对地图格坐标紧凑数组，每项均须与 `center` 相邻；省略时允许选择 `center` 原生相邻区域内的所有格子。
    - `allow_vertical`（<code>boolean</code>，可选）— 是否允许跨 Z 层选择垂直相邻格；省略时默认为 `false`。
    - `allow_autoselect`（<code>boolean</code>，可选）— 仅有一个有效候选格时是否自动选中；省略时默认为 `true`。
- **返回值**
    - 选中的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）；无可选格或玩家取消时返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.choose_area -->
#### `ccb.services.targeting.choose_area(message, start, allow_vertical)` {#ccbtargetingapi-choose_area}

打开矩形或跨层长方体区域框选界面，让玩家在已加载地图中拉出对角范围。返回表中的两个角点已按 X/Y/Z 各轴自动归一化为最小坐标 `first` 与最大坐标 `second`，可直接用于区间遍历。

- **参数**
    - `message`（<code>string</code>）— 区域框选时显示的提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `start`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)，可选）— 框选光标的起始绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`，须在已加载地图内）；省略时默认使用主角当前位置加上视角偏移。
    - `allow_vertical`（<code>boolean</code>，可选）— 是否允许在框选区域时改变 Z 层以选出立体区域；省略时默认为 `false`。
- **返回值**
    - 包含归一化最小角点 `first` 与最大角点 `second`（均为 `abs_ms` 尺度的 `TripointCoord`）的独立表；玩家取消时返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.choose_direction -->
#### `ccb.services.targeting.choose_direction(message, allow_vertical)` {#ccbtargetingapi-choose_direction}

打开方向选择器，让玩家选择一个相邻方向并返回相对偏移坐标，而不绑定具体绝对地图格。适合推拉、冲锋、喷射等只需要相对方向向量的逻辑。

- **参数**
    - `message`（<code>string</code>）— 方向选择提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `allow_vertical`（<code>boolean</code>，可选）— 是否允许选择正上或正下（跨 Z 层）方向；省略时默认为 `false`。
- **返回值**
    - 表示所选方向的相对地图格偏移坐标（`rel_ms` 尺度的 `TripointCoord`）；玩家取消时返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.choose_map_square -->
#### `ccb.services.targeting.choose_map_square(message, center, allow_vertical)` {#ccbtargetingapi-choose_map_square}

打开自由地图光标选点界面，允许玩家在当前已加载地图内移动光标并选定任意地图格。该选择器不受主角视线遮挡限制；若需限制在可见射程内，请改用 `choose_visible_map_square`。

- **参数**
    - `message`（<code>string</code>）— 选点界面显示的提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)，可选）— 光标初始所在的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`，须在已加载地图内）；省略时默认为主角当前位置加上视角偏移。
    - `allow_vertical`（<code>boolean</code>，可选）— 是否允许玩家在选点过程中上下切换 Z 层；省略时默认为 `false`。
- **返回值**
    - 选中的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）；玩家取消时返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.choose_overmap_point -->
#### `ccb.services.targeting.choose_overmap_point(message, center, distance)` {#ccbtargetingapi-choose_overmap_point}

打开大地图（Overmap）选点界面，让玩家以大地图地形格（`abs_omt`）为单位选择目标地点。常用于远程传送、空投支援、雷达扫描或任务目标点指定。

- **参数**
    - `message`（<code>string</code>）— 大地图选点界面显示的提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)，可选）— 大地图光标的初始中心坐标，支持绝对大地图地形坐标（`abs_omt`）或绝对地图格坐标（`abs_ms`，会自动投影至所在 OMT）；省略时默认为主角当前所在的 `abs_omt`。
    - `distance`（<code>integer</code>，可选）— 允许选择的最大大地图半径距离（整数，取值范围 `0..1000`）；省略时不限制选择距离。
- **返回值**
    - 选中的绝对大地图地形坐标（`abs_omt` 尺度的 `TripointCoord`）；玩家取消时返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.choose_visible_map_square -->
#### `ccb.services.targeting.choose_visible_map_square(message, range)` {#ccbtargetingapi-choose_visible_map_square}

打开受射程与视野约束的瞄准选格界面，仅允许玩家在给定射程内的可见地图格上选定目标。非常适合需要视线瞄准的法术、投掷或远程装置技能。

- **参数**
    - `message`（<code>string</code>）— 瞄准界面显示的提示文本，长度不超过 1024 个 UTF-8 字节，允许为空字符串。
    - `range`（<code>integer</code>）— 最大瞄准射程（整数，取值范围 `0..1000`，超出范围会抛出参数异常）。
- **返回值**
    - 选中的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）；玩家取消时返回 `nil`。

<!-- ccb-lua-function:CcbTargetingApi.look_around -->
#### `ccb.services.targeting.look_around()` {#ccbtargetingapi-look_around}

打开原生“环顾四周（Look Around）”检视光标界面，并返回玩家确认选中的地图格坐标。可用于复用游戏原生的环境查看体验来拾取观察目标格。

- **参数**
    - 无需传参
- **返回值**
    - 玩家在环顾界面确认选中的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）；按取消退出时返回 `nil`。

### `ccb.services.spawns` {#ccbspawnsapi}

<!-- ccb-lua-class:CcbSpawnsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20914</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20914)

生物与幻觉生成服务模块，负责在当前已加载地图中查询怪物组候选成员，以及刷出单个怪物、怪物种群、幻觉生物和模板 NPC。Mod 作者在编写事件刷怪、召唤法术、精神幻觉或剧情 NPC 登场逻辑时使用该模块。只读查询可在读取阶段运行，而所有实体放置接口均须在活跃的可写运行时回调及已加载地图上下文中使用。

**函数与方法 (9):**

<!-- ccb-lua-function:CcbSpawnsApi.choose_monster_from_group -->
#### `ccb.services.spawns.choose_monster_from_group(group)` {#ccbspawnsapi-choose_monster_from_group}

按照指定怪物组的原生权重配置与当前世界随机数生成器抽取一种怪物 ID，但不会在地图上实际生成实体。要求当前存在活跃地图上下文以绑定世界随机源；若怪物组未能抽出有效怪物类型则会抛出运行时异常。

- **参数**
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的怪物组定义 ID（`GameId<monster_group>`）。
- **返回值**
    - 按怪物组权重随机抽出的单个怪物类型 `GameId<monster>`。

<!-- ccb-lua-function:CcbSpawnsApi.group_members -->
#### `ccb.services.spawns.group_members(monster_group)` {#ccbspawnsapi-group_members}

递归展开指定怪物组（包含嵌套引用的子怪物组），返回去重并按 ID 字典序排列的全部候选怪物类型。纯只读查询且不消耗随机数，适合用于预览或校验某怪物组可能产出的所有怪物种类。

- **参数**
    - `monster_group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的怪物组定义 ID（`GameId<monster_group>`）。
- **返回值**
    - 返回包含 `group`（原 `GameId<monster_group>`）、`monsters`（去重排序后的 `GameId<monster>[]` 数组）和 `total`（成员总数）的独立结果表。

<!-- ccb-lua-function:CcbSpawnsApi.hallucination -->
#### `ccb.services.spawns.hallucination(position, options)` {#ccbspawnsapi-hallucination}

在指定的已加载地图格上直接尝试生成一个幻觉生物。可通过 `options.monster` 指定幻化出的怪物类型及存活时长；注意底层校验要求提供 `lifespan` 时必须同时指定 `monster`。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 放置幻觉的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`，必须位于当前已加载地图内）。
    - `options`（[<code>CcbHallucinationSpawnOptions</code>](#ccbhallucinationspawnoptions)，可选）— 可选幻觉生成配置表，运行时读取 `monster`（`GameId<monster>`，省略时走原生默认随机幻觉抽取）与 `lifespan`（`1 turn..10000 days` 内的 `TimeDuration`，仅在同时提供 `monster` 时可用）；省略时使用原生默认随机幻觉规则。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `spawned`（布尔值，是否成功生成）与 `position`（绝对地图格坐标），生成成功且生物仍在追踪器中时还包含 `handle`（生物 `GameHandle`）与 `kind`（生物作用域类别字符串）。

<!-- ccb-lua-function:CcbSpawnsApi.hostile_hallucination -->
#### `ccb.services.spawns.hostile_hallucination(position, target_range, lifespan)` {#ccbspawnsapi-hostile_hallucination}

在主角周围 `target_range` 距离内寻找已加载的敌对怪物作为模板，并在 `position` 周围 `1..10` 格内随机选点生成一个同种类型的幻觉怪物。当范围内没有敌对怪物或附近找不到可放置空位时直接返回 `false`；若范围内仅有 1 个候选敌对怪物，则不会额外消耗随机数抽取。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 幻觉放置搜索的中心绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`，须在已加载地图内）。
    - `target_range`（<code>integer</code>）— 以当前主角为中心搜索已加载敌对怪物候选模板的最大原生游戏距离（整数）。
    - `lifespan`（[<code>TimeDuration</code>](entrypoint-and-core.md#timeduration)）— 幻觉持续时长（`TimeDuration`，允许范围 `0 turns..10000 days`；传入 0 回合时采用原生默认幻觉寿命）。
- **返回值**
    - 布尔值：成功挑出敌对怪物模板并在目标附近放置幻觉时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbSpawnsApi.monster -->
#### `ccb.services.spawns.monster(monster_type, position, radius, upgrade)` {#ccbspawnsapi-monster}

在指定地图格或周围环形半径内快速刷出一只指定类型的怪物。搜索时优先尝试中心格，中心被占时向外寻找最近可用圈层；若整个搜索半径内均无合法空位，则返回错误码为 `"blocked"` 的 `CcbResult`。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要刷出的怪物定义 ID（`GameId<monster>`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 已加载地图内的目标中心绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
    - `radius`（<code>integer</code>，可选）— 允许向外搜索空位的半径（整数，范围 `0..60`）；省略时默认为 `0`（仅尝试 `position` 本格）。
    - `upgrade`（<code>boolean</code>，可选）— 放置成功后是否立即应用原生随时间进化的怪物升级（`try_upgrade`）；省略时默认为 `true`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `handle`（新怪物的 `GameHandle`）、`monster`（进化后的实际 `GameId<monster>`）、`position`（实际落点 `abs_ms` 坐标）和 `hallucination`（布尔值）；无可用空位时 `error.code` 为 `"blocked"`。

<!-- ccb-lua-function:CcbSpawnsApi.monster_configured -->
#### `ccb.services.spawns.monster_configured(monster_type, position, options)` {#ccbspawnsapi-monster_configured}

使用完整配置项在指定中心附近搜索空位并生成一只怪物，支持内外半径、室内外限制、友好/宠物/安抚状态、自定义名称、召唤者绑定及召唤寿命。若设置了 `lifespan`，默认还会禁止临时召唤怪死亡时留下额外掉落物与尸体（除非显式开启 `temporary_drop_items = true`）。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要生成的怪物定义 ID（`GameId<monster>`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 已加载地图内的放置搜索中心绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
    - `options`（[<code>CcbMonsterSpawnOptions</code>](#ccbmonsterspawnoptions)，可选）— 可选 `CcbMonsterSpawnOptions` 配置表，支持 `min_radius`/`max_radius`（`0..60`，默认均为 `0`）、`outdoor_only`、`indoor_only`、`open_air_allowed`、`upgrade`（默认 `true`）、`friendly`、`pet`、`pacified`、`hallucination`、`temporary_drop_items`、`name`（最多 256 字节）、`summoner`（召唤者 `GameHandle`）及 `lifespan`（`1 turn..10000 days` 的 `TimeDuration`）；省略时全部采用默认配置。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `handle`、`monster`、`position`、`hallucination`、`friendly`、`pet`、`pacified`、`temporary`、`has_summoner` 与 `name`；无法落点或被引擎拒绝时返回 `blocked`、`spawn_rejected` 或 `spawn_unavailable` 错误。

<!-- ccb-lua-function:CcbSpawnsApi.monster_from_group -->
#### `ccb.services.spawns.monster_from_group(monster_group, position, options)` {#ccbspawnsapi-monster_from_group}

先按指定怪物组的原生权重随机抽取一种怪物，再按与 `monster_configured` 完全一致的选项在目标位置附近生成该怪物。适合希望兼具怪物组随机性与宠物、召唤寿命或室内外地形约束的场景。

- **参数**
    - `monster_group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 用于抽取怪物的怪物组 ID（`GameId<monster_group>`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 已加载地图内的放置搜索中心绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
    - `options`（[<code>CcbMonsterSpawnOptions</code>](#ccbmonsterspawnoptions)，可选）— 可选 `CcbMonsterSpawnOptions` 配置表（支持的字段、默认值与约束同 `monster_configured`）；省略时在中心本格按默认带进化规则生成。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `handle`、`monster`（实际抽中并进化后的 `GameId<monster>`）、`position`、`hallucination`、`friendly`、`pet`、`pacified`、`temporary`、`has_summoner` 与 `name`。

<!-- ccb-lua-function:CcbSpawnsApi.npc -->
#### `ccb.services.spawns.npc(template, position, options)` {#ccbspawnsapi-npc}

根据已注册的 `npc_template` 模板在指定位置附近生成一名原生 NPC。支持限制搜索半径、室内外环境、附加初始变异特征（`traits`）、唯一标识（`unique_id`）、幻觉标记以及固定或随机区间的存续寿命；如需生成小队可在 Lua 中循环组合。

- **参数**
    - `template`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的 NPC 模板 ID（`GameId<npc_template>`）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 已加载地图内的放置搜索中心绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
    - `options`（[<code>CcbNpcSpawnOptions</code>](services-npcs.md#ccbnpcspawnoptions)，可选）— 可选 `CcbNpcSpawnOptions` 配置表，支持 `min_radius`/`max_radius`（`0..60`，默认均为 `0`）、`outdoor_only`、`indoor_only`、`open_air_allowed`、`hallucination`（为 `true` 时自动附加 `HALLUCINATION` 特征并清空 `unique_id`）、`unique_id`（最多 256 字节无 NUL 字符串）、`traits`（最多 128 项的 `GameId<mutation>[]`）和 `lifespan`（正数常量或 `{minimum, maximum}` 区间 `TimeDuration`）；省略时在中心格按模板默认属性生成永久 NPC。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `handle`（NPC 的 `GameHandle`）、`template`、`id`（角色数值 ID）、`unique_id`、`position`、`hallucination`、`tracked` 与 `visible`（主角当前是否可见）；放置受阻或失败时返回 `blocked`、`spawn_rejected` 或 `spawn_unavailable` 错误。

<!-- ccb-lua-function:CcbSpawnsApi.population -->
#### `ccb.services.spawns.population(monster_type, position, options)` {#ccbspawnsapi-population}

通过原生周边随机搜点机制批量刷出一群真实怪物与/或幻觉怪物（先运行幻觉尝试，再运行真实怪物尝试）。与单只刷怪不同，本接口在循环放置前预先构造怪物原型，不会运行额外的 `try_upgrade` 进化步骤；单次搜点受阻不会报错，也不会消耗寿命区间随机抽取。

- **参数**
    - `monster_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 单个怪物原型 `GameId<monster>`，或怪物组 `GameId<monster_group>`（传入怪物组时会在每次放置尝试前重新按权重抽取新成员）。
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 已加载地图内的种群搜索中心绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
    - `options`（[<code>CcbMonsterPopulationOptions</code>](#ccbmonsterpopulationoptions)，可选）— 可选 `CcbMonsterPopulationOptions` 配置表，支持 `count`（真实怪物尝试次数或返回非负整数的无参同步函数，默认 `1`）、`hallucinations`（幻觉尝试次数，默认 `0`）、`min_radius`（`0..60`，默认 `1`）、`max_radius`（`0..60`，默认 `10`）、`outdoor_only`、`indoor_only`、`open_air_allowed`、`friendly`、`temporary_drop_items`（默认 `false`）及 `lifespan`（`0 turns..10000 days` 内的固定值或 `{minimum, maximum}` 区间）；省略时默认在 `1..10` 格半径内尝试生成 1 只真实怪物。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `spawned`（实际成功落点并被生物追踪器记录的总数，含幻觉）与 `visible`（其中当前对主角可见的数量）。

### `ccb.services.hordes` {#ccbhordesapi}

<!-- ccb-lua-class:CcbHordesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16134</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16134)

大地图尸潮与怪物群管理服务模块，同时涵盖新版单实体尸潮地图（`horde_map` 的 `HordeEntityToken`）与传统大地图怪物群（`mongroup` 的 `LegacyHordeToken`）的定义查询、态势扫描、增删改和声响信号广播。Mod 作者在设计尸潮攻城、巨响引怪、大地图生态巡逻或动态刷群事件时使用该模块。所有实时扫描与变更仅作用于已经生成的大地图（`existing_only = true`），不会隐式触发未探索大地图生成，且签发的令牌均与当前运行时和世界世代严格绑定。

**函数与方法 (17):**

<!-- ccb-lua-function:CcbHordesApi.alert_entity -->
#### `ccb.services.hordes.alert_entity(token, destination, intensity)` {#ccbhordesapi-alert_entity}

更新指定大地图尸潮实体的追踪目标点与追踪强度，引导其朝目标地图格行进。若底层尸潮表重插失败会自动回滚原实体状态；提交成功后传入的 `HordeEntityToken` 依然保持有效。

- **参数**
    - `token`（[<code>HordeEntityToken</code>](#hordeentitytoken)）— 精确绑定当前世代的大地图尸潮实体令牌（`HordeEntityToken`）。
    - `destination`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 引导尸潮实体前往的目标绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
    - `intensity`（<code>integer</code>）— 追踪强度整数，取值范围为 `0..1000000`（即 `CcbHordeLimits.maximum_tracking_intensity`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbHordeAlertResult`（包含 `status = "committed"` 以及修改前后的独立快照 `before` 和 `after`），且原 `token` 继续有效。

<!-- ccb-lua-function:CcbHordesApi.broadcast_signal -->
#### `ccb.services.hordes.broadcast_signal(center, signal_power)` {#ccbhordesapi-broadcast_signal}

从指定绝对地图格位置向已存在的大地图尸潮广播吸引信号（类似巨响或信标吸引周边尸潮汇聚）。引擎会按原生规则先将信号源投影归一化到所在的绝对子地图（`abs_sm`）坐标后再通知尸潮。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 信号源所在的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
    - `signal_power`（<code>integer</code>）— 广播信号强度整数，取值范围为 `0..10000`（即 `CcbHordeLimits.maximum_signal_power`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbHordeSignalResult`，包含 `status = "broadcast"`、按子地图归一化后的绝对地图格起点 `center` 以及 `signal_power`。

<!-- ccb-lua-function:CcbHordesApi.contains -->
#### `ccb.services.hordes.contains(group, monster)` {#ccbhordesapi-contains}

按原生怪物组查询规则判断指定的怪物组定义中是否包含某种怪物。纯只读查询；若传入的 `GameId` 种类不匹配或未注册则会抛出参数异常。

- **参数**
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要检查的怪物组（尸潮定义）ID（`GameId<monster_group>`）。
    - `monster`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查找的怪物定义 ID（`GameId<monster>`）。
- **返回值**
    - 布尔值：该怪物组定义包含指定怪物时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbHordesApi.definition -->
#### `ccb.services.hordes.definition(id, options)` {#ccbhordesapi-definition}

读取单个已注册怪物组（尸潮定义）的完整配置快照，包括默认怪物、是否动物群、安全标记、替换组策略、总权重以及分页条目列表 `entries`。当某怪物组含有大量条目时，可通过 `options` 对其内部的 `entries` 子列表分页翻阅。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的怪物组（尸潮定义）ID（`GameId<monster_group>`）。
    - `options`（[<code>CcbHordePageOptions</code>](#ccbhordepageoptions)，可选）— 可选 `CcbHordePageOptions` 分页表，用于控制返回表内 `entries` 子页的 `offset`（`0..1000000`，默认 `0`）和 `limit`（上限 `256`，默认 `64`）；省略时从第 0 条起最多返回 64 条定义项。
- **返回值**
    - 返回独立的 `CcbHordeDefinition` 快照表，包含 `id`、`default_monster`、`is_animal`、`replace_monster_group`、`new_monster_group`、`replacement_time`、`safe`、`frequency_total` 及分页条目 `entries`。

<!-- ccb-lua-function:CcbHordesApi.definitions -->
#### `ccb.services.hordes.definitions(options)` {#ccbhordesapi-definitions}

分页列出当前已注册的全部怪物组（尸潮定义）摘要信息。可用于浏览全局可用的怪物组目录及其条目数量、默认怪物与安全分类。

- **参数**
    - `options`（[<code>CcbHordePageOptions</code>](#ccbhordepageoptions)，可选）— 可选 `CcbHordePageOptions` 分页表，支持 `offset`（`0..1000000`，默认 `0`）与 `limit`（上限 `256`，默认 `64`）；省略时返回前 64 条怪物组摘要。
- **返回值**
    - 返回 `CcbHordeDefinitionPage` 分页表，其 `items` 为 `CcbHordeDefinitionSummary[]`，并带有 `total`、`offset`、`limit`、`returned` 和 `has_more`。

<!-- ccb-lua-function:CcbHordesApi.entities -->
#### `ccb.services.hordes.entities(center, options)` {#ccbhordesapi-entities}

以给定的大地图地形格为中心，扫描已生成大地图内的单实体尸潮（`horde_entity`），按位置、活跃状态与怪物 ID 稳定排序后分页返回。每条返回的快照都带有世代安全的 `HordeEntityToken`，可用于后续精确检视、警报引导或移除。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 查询中心的绝对大地图地形坐标（`abs_omt` 尺度的 `TripointCoord`）。
    - `options`（[<code>CcbHordeEntityQueryOptions</code>](#ccbhordeentityqueryoptions)，可选）— 可选 `CcbHordeEntityQueryOptions` 查询表，支持 `offset`（默认 `0`）、`limit`（默认 `64`，上限 `256`）、`radius`（水平 OMT 半径 `0..30`，默认 `0`）、`radius_z`（垂直层半径 `0..5`，默认 `0`）、`flavors`（筛选 `"active"`/`"idle"`/`"dormant"`/`"immobile"` 的紧凑字符串数组，默认包含全部四种状态）与 `monster`（按特定 `GameId<monster>` 过滤）；省略时仅扫描 `center` 本 OMT 格内的全部状态尸潮实体。
- **返回值**
    - 返回 `CcbHordeEntityPage` 分页结果表，包含 `items`（`CcbHordeEntitySnapshot[]`）、分页元数据、生效半径以及已扫描的现存大地图数量 `existing_overmaps`。

<!-- ccb-lua-function:CcbHordesApi.entity -->
#### `ccb.services.hordes.entity(token)` {#ccbhordesapi-entity}

根据已签发的 `HordeEntityToken` 重新解析并读取单个大地图尸潮实体的最新快照。若该实体已被移除、已加载转化为实体怪物或令牌跨越了不同世界世代，则会返回包含错误码（如 `missing_horde_entity` 或 `stale_world`）的失败 `CcbResult`。

- **参数**
    - `token`（[<code>HordeEntityToken</code>](#hordeentitytoken)）— 精确绑定世代的大地图尸潮实体令牌（`HordeEntityToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为该实体当前的 `CcbHordeEntitySnapshot` 独立快照（含位置、怪物 ID、活跃 `flavor`、目标点、追踪强度等）。

<!-- ccb-lua-function:CcbHordesApi.legacy_group -->
#### `ccb.services.hordes.legacy_group(token)` {#ccbhordesapi-legacy_group}

根据 `LegacyHordeToken` 读取单个传统大地图怪物群（`mongroup`）的最新状态快照，包含种群数量、兴趣值、行为模式以及最多前 64 只被单独追踪的具体怪物列表。若该群组已消散或令牌已过期失效，则返回失败的 `CcbResult`。

- **参数**
    - `token`（[<code>LegacyHordeToken</code>](#legacyhordetoken)）— 精确绑定世代的传统怪物群令牌（`LegacyHordeToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbHordeLegacyGroupSnapshot` 独立快照表。

<!-- ccb-lua-function:CcbHordesApi.legacy_groups -->
#### `ccb.services.hordes.legacy_groups(center, options)` {#ccbhordesapi-legacy_groups}

以指定大地图地形格为中心，在已生成大地图范围内扫描传统大地图怪物群（`mongroup`）并分页返回。每个匹配的怪物群快照均附带可用于 `update_legacy_group` 或 `remove_legacy_group` 的 `LegacyHordeToken`。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 查询中心的绝对大地图地形坐标（`abs_omt` 尺度的 `TripointCoord`）。
    - `options`（[<code>CcbHordeLegacyQueryOptions</code>](#ccbhordelegacyqueryoptions)，可选）— 可选 `CcbHordeLegacyQueryOptions` 查询表，支持 `offset`（默认 `0`）、`limit`（默认 `64`，上限 `256`）、`radius`（水平 OMT 半径 `0..30`，默认 `0`）、`radius_z`（垂直层半径 `0..5`，默认 `0`）以及 `horde_only`（布尔值，是否仅返回标记为 `horde = true` 的群组，默认 `false`）；省略时扫描 `center` 所在 OMT 对应的全部传统怪物群。
- **返回值**
    - 返回 `CcbHordeLegacyGroupPage` 分页结果表，包含 `items`（`CcbHordeLegacyGroupSnapshot[]`）、分页计数、生效过滤条件与 `existing_overmaps`。

<!-- ccb-lua-function:CcbHordesApi.limits -->
#### `ccb.services.hordes.limits()` {#ccbhordesapi-limits}

读取尸潮服务模块的各项安全边界常量与支持的状态名称列表。Mod 作者可在构造动态范围查询或参数校验前先读取本表，避免硬编码半径、分页或信号强度上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbHordeLimits` 常量表，包含 `maximum_radius`（30）、`maximum_radius_z`（5）、`maximum_limit`（256）、`maximum_offset`（1000000）、`maximum_tracking_intensity`（1000000）、`maximum_signal_power`（10000）、`maximum_legacy_population`（1000000）、`flavors` 字符串数组及 `existing_only`（`true`）。

<!-- ccb-lua-function:CcbHordesApi.monsters -->
#### `ccb.services.hordes.monsters(id, recursive, options)` {#ccbhordesapi-monsters}

分页列出某个怪物组定义中引用的怪物类型 ID 列表。可控制是否递归展开子怪物组，以及按 ID 字节序去重排序或保留原生定义顺序与重复项。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要展开的怪物组（尸潮定义）ID（`GameId<monster_group>`）。
    - `recursive`（<code>boolean</code>，可选）— 是否递归包含嵌套引用的子怪物组中的怪物；省略时默认为 `false`（仅读取直接怪物条目）。
    - `options`（[<code>CcbHordeMonsterQuery</code>](#ccbhordemonsterquery)，可选）— 可选 `CcbHordeMonsterQuery` 分页与排序表，支持 `offset`（默认 `0`）、`limit`（默认 `64`，上限 `256`）和 `order`（`"id"` 按字节序排序并去重，`"native"` 保留原始顺序与重复项，默认 `"id"`）；省略时按 `"id"` 去重返回前 64 项。
- **返回值**
    - 返回 `CcbHordeMonsterPage` 分页表，其 `items` 为 `GameId<monster>[]`，并包含 `group`、`recursive`、`total`、`offset`、`limit`、`returned` 与 `has_more`。

<!-- ccb-lua-function:CcbHordesApi.remove_entity -->
#### `ccb.services.hordes.remove_entity(token)` {#ccbhordesapi-remove_entity}

从现存大地图的尸潮表中精确移除 `token` 指向的单个尸潮实体。移除提交后该 `HordeEntityToken` 立即作废，后续若再次传入会返回失效错误。

- **参数**
    - `token`（[<code>HordeEntityToken</code>](#hordeentitytoken)）— 要移除的大地图尸潮实体令牌（`HordeEntityToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbHordeEntityRemoveResult`（包含移除前实体快照、`status = "committed"` 与 `removed = true`），此后该 `token` 失效。

<!-- ccb-lua-function:CcbHordesApi.remove_legacy_group -->
#### `ccb.services.hordes.remove_legacy_group(token)` {#ccbhordesapi-remove_legacy_group}

从现存大地图中精确移除 `token` 指向的传统怪物群（`mongroup`）。移除提交成功后该 `LegacyHordeToken` 立即作废。

- **参数**
    - `token`（[<code>LegacyHordeToken</code>](#legacyhordetoken)）— 要移除的传统怪物群令牌（`LegacyHordeToken`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbHordeLegacyGroupRemoveResult`（包含移除前群组快照、`status = "committed"` 与 `removed = true`），此后该 `token` 失效。

<!-- ccb-lua-function:CcbHordesApi.spawn_entity -->
#### `ccb.services.hordes.spawn_entity(position, monster)` {#ccbhordesapi-spawn_entity}

在已生成大地图的指定绝对地图格位置插入一个新的大地图尸潮实体。若目标所在的大地图尚未生成则返回 `not_found` 错误；若目标地图格已被另一个尸潮实体占据则返回 `occupied` 错误。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 插入尸潮实体的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`），所在大地图必须已经存在。
    - `monster`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要创建的尸潮怪物类型 ID（`GameId<monster>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbHordeEntityCreateResult`（包含新签发的有效 `HordeEntityToken`、实体快照字段及 `status = "committed"`）。

<!-- ccb-lua-function:CcbHordesApi.spawn_legacy_group -->
#### `ccb.services.hordes.spawn_legacy_group(options)` {#ccbhordesapi-spawn_legacy_group}

在已生成大地图的指定绝对子地图（`abs_sm`）坐标处创建一个传统怪物群（`mongroup`）。若目标位置所属的大地图尚未生成，不会隐式生成大地图，而是返回 `not_found` 错误。

- **参数**
    - `options`（[<code>CcbHordeLegacyGroupOptions</code>](#ccbhordelegacygroupoptions)）— 必填 `CcbHordeLegacyGroupOptions` 配置表，必须提供 `group`（`GameId<monster_group>`）和 `position`（`abs_sm` 绝对子地图坐标），可选设置 `population`（`0..1000000`，默认 `100`）、`interest`（`15..100`）、`dying`（布尔值）、`horde`（默认 `true`）、`behavior`（`"none"`/`"city"`/`"roam"`/`"nemesis"`，默认 `"roam"`）、`target` 与 `nemesis_target`（同 Z 层的 `abs_sm` 坐标）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbHordeLegacyGroupCreateResult`（包含新群组的有效 `LegacyHordeToken`、群组快照字段与 `status = "committed"`）。

<!-- ccb-lua-function:CcbHordesApi.summary -->
#### `ccb.services.hordes.summary(position)` {#ccbhordesapi-summary}

快速汇总单个大地图地形格（`abs_omt`）上的全部尸潮态势，同时统计新版单实体尸潮各活跃状态计数与传统尸潮群组的估算人口。适合在不拉取完整实体明细列表的情况下进行高频威胁度检测。

- **参数**
    - `position`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 要汇总的绝对大地图地形坐标（`abs_omt` 尺度的 `TripointCoord`）。
- **返回值**
    - 返回 `CcbHordeSummary` 汇总表，包含 `position`、`entities`、`active`、`idle`、`dormant`、`immobile`、`legacy_hordes`、`legacy_population`、`estimated_size`、`has_horde` 与 `existing_only`。

<!-- ccb-lua-function:CcbHordesApi.update_legacy_group -->
#### `ccb.services.hordes.update_legacy_group(token, options)` {#ccbhordesapi-update_legacy_group}

原地修改一个现存传统怪物群的人口、兴趣度、衰减标记、尸潮标记、行为模式或行进目标，未在 `options` 中提供的项保持原值不变。提交成功后原有的 `LegacyHordeToken` 继续保持有效。

- **参数**
    - `token`（[<code>LegacyHordeToken</code>](#legacyhordetoken)）— 指向目标传统怪物群的世代绑定令牌（`LegacyHordeToken`）。
    - `options`（[<code>CcbHordeLegacyGroupUpdateOptions</code>](#ccbhordelegacygroupupdateoptions)）— `CcbHordeLegacyGroupUpdateOptions` 更新配置表，可按需指定 `population`（`0..1000000`）、`interest`（`15..100`）、`dying`、`horde`、`behavior`（`"none"`/`"city"`/`"roam"`/`"nemesis"`）、`target` 或 `nemesis_target`（必须与群组处于同一 Z 层的 `abs_sm` 坐标）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbHordeLegacyGroupUpdateResult`（包含 `status = "committed"` 及更新前后的 `before`、`after` 快照），原 `token` 依然有效。

### `CcbMartialArtsApi` {#ccbmartialartsapi}

<!-- ccb-lua-class:CcbMartialArtsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19955</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19955)

角色武术流派基础查询服务模块，提供对角色当前所选原生武术流派状态的只读检视（完整平台运行时还通过扩展接口提供流派定义查询、学习、切换与触发器操作）。Mod 作者在判断角色当前流派是否强制徒手（例如配合 `inventory.wielded` 判定实际徒手攻击规则）或检查“保持双手空闲”设置时使用该模块。接口要求显式传入精确的存活角色句柄，不会隐式回退到全局玩家。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbMartialArtsApi.current -->
#### `CcbMartialArtsApi.current(character)` {#ccbmartialartsapi-current}

读取指定角色当前选中的原生武术流派状态快照，包含武器判定常用的强制徒手标记 `force_unarmed` 与 `keep_hands_free` 设置。当需要判断手持物品的角色在战斗中是否仍按徒手流派规则出招时，应结合本接口返回的 `value.force_unarmed` 一并判定。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的精确存活句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为当前所选武术流派的独立状态快照表，包含 `id`（`GameId<martial_art>`）、`name`、`known`、`selected`、`teachable`、`strictly_unarmed`、`strictly_melee`、`allow_all_weapons`、`force_unarmed` 和 `keep_hands_free`。

## 参数与返回值结构表 (66)

#### `CcbCreatureDamageOptions` {#ccbcreaturedamageoptions}

<!-- ccb-lua-class:CcbCreatureDamageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14666</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14666) · **继承:** [<code>CcbCharacterDamageOptions</code>](services-characters.md#ccbcharacterdamageoptions)

配置ccb 生物伤害时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 来源的临时句柄。 |

#### `CcbCreatureNearbyOptions` {#ccbcreaturenearbyoptions}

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

#### `CcbCreatureNearbyPage` {#ccbcreaturenearbypage}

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

#### `CcbCreatureSnapshot` {#ccbcreaturesnapshot}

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

#### `CcbCreatureTeleportResult` {#ccbcreatureteleportresult}

<!-- ccb-lua-class:CcbCreatureTeleportResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15411</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15411) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 生物 teleport的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCreatureTeleportValue</code>](#ccbcreatureteleportvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbCreatureTeleportValue` {#ccbcreatureteleportvalue}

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

#### `CcbDamageResult` {#ccbdamageresult}

<!-- ccb-lua-class:CcbDamageResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14680</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14680) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 伤害的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbDamageValue</code>](#ccbdamagevalue) | 操作成功时返回的具体结果数据。 |

#### `CcbDamageValue` {#ccbdamagevalue}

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

#### `CcbEffectAddOptions` {#ccbeffectaddoptions}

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

#### `CcbEffectRelatedIdPage` {#ccbeffectrelatedidpage}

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

#### `CcbEffectRemovePainDeltaOptions` {#ccbeffectremovepaindeltaoptions}

<!-- ccb-lua-class:CcbEffectRemovePainDeltaOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19405</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19405)

配置ccb 状态效果移除疼痛变化量时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>body_part?</code> | <code>GameId&#124;string</code> | 目标身体部位 ID。 |
| <code>exact_base?</code> | <code>boolean</code> | 是否开启精确基础。 |

#### `CcbEffectResistanceIds` {#ccbeffectresistanceids}

<!-- ccb-lua-class:CcbEffectResistanceIds -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19306</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19306)

用于描述状态效果抗性ID 列表的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>mutations</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | 对应突变的配置项。 |
| <code>effects</code> | [<code>CcbEffectRelatedIdPage</code>](#ccbeffectrelatedidpage) | 对应状态效果的配置项。 |

#### `CcbEffectSnapshot` {#ccbeffectsnapshot}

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

#### `CcbEffectSnapshotResult` {#ccbeffectsnapshotresult}

<!-- ccb-lua-class:CcbEffectSnapshotResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19342</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19342) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 状态效果快照的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEffectSnapshot</code>](#ccbeffectsnapshot) | 操作成功时返回的具体结果数据。 |

#### `CcbEffectUpdateOptions` {#ccbeffectupdateoptions}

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

#### `CcbFakeSpellOptions` {#ccbfakespelloptions}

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

#### `CcbHallucinationSpawnOptions` {#ccbhallucinationspawnoptions}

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

#### `CcbHordeAlertResult` {#ccbhordealertresult}

<!-- ccb-lua-class:CcbHordeAlertResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16041</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16041)

ccb 尸潮警戒的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |
| <code>before</code> | [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot) | 对应之后的配置项。 |

#### `CcbHordeDefinition` {#ccbhordedefinition}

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

#### `CcbHordeDefinitionEntry` {#ccbhordedefinitionentry}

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

#### `CcbHordeDefinitionEntryPage` {#ccbhordedefinitionentrypage}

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

#### `CcbHordeDefinitionPage` {#ccbhordedefinitionpage}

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

#### `CcbHordeDefinitionSummary` {#ccbhordedefinitionsummary}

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

#### `CcbHordeEntityCreateResult` {#ccbhordeentitycreateresult}

<!-- ccb-lua-class:CcbHordeEntityCreateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16046</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16046) · **继承:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

ccb 尸潮实体创建的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |

#### `CcbHordeEntityPage` {#ccbhordeentitypage}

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

#### `CcbHordeEntityQueryOptions` {#ccbhordeentityqueryoptions}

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

#### `CcbHordeEntityRemoveResult` {#ccbhordeentityremoveresult}

<!-- ccb-lua-class:CcbHordeEntityRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16057</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16057) · **继承:** [<code>CcbHordeEntitySnapshot</code>](#ccbhordeentitysnapshot)

ccb 尸潮实体移除的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |
| <code>removed</code> | <code>boolean</code> | 是否开启已移除。 |

#### `CcbHordeEntitySnapshot` {#ccbhordeentitysnapshot}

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

#### `CcbHordeLegacyGroupCreateResult` {#ccbhordelegacygroupcreateresult}

<!-- ccb-lua-class:CcbHordeLegacyGroupCreateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16054</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16054) · **继承:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

ccb 尸潮旧版分组创建的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |

#### `CcbHordeLegacyGroupOptions` {#ccbhordelegacygroupoptions}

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

#### `CcbHordeLegacyGroupPage` {#ccbhordelegacygrouppage}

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

#### `CcbHordeLegacyGroupRemoveResult` {#ccbhordelegacygroupremoveresult}

<!-- ccb-lua-class:CcbHordeLegacyGroupRemoveResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16066</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16066) · **继承:** [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot)

ccb 尸潮旧版分组移除的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |
| <code>removed</code> | <code>boolean</code> | 是否开启已移除。 |

#### `CcbHordeLegacyGroupSnapshot` {#ccbhordelegacygroupsnapshot}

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

#### `CcbHordeLegacyGroupUpdateOptions` {#ccbhordelegacygroupupdateoptions}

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

#### `CcbHordeLegacyGroupUpdateResult` {#ccbhordelegacygroupupdateresult}

<!-- ccb-lua-class:CcbHordeLegacyGroupUpdateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16049</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16049)

ccb 尸潮旧版分组更新的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;committed&quot;</code> | 对应状态的配置项。 |
| <code>before</code> | [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot) | 对应之前的配置项。 |
| <code>after</code> | [<code>CcbHordeLegacyGroupSnapshot</code>](#ccbhordelegacygroupsnapshot) | 对应之后的配置项。 |

#### `CcbHordeLegacyMonsterPage` {#ccbhordelegacymonsterpage}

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

#### `CcbHordeLegacyMonsterSnapshot` {#ccbhordelegacymonstersnapshot}

<!-- ccb-lua-class:CcbHordeLegacyMonsterSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15985</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15985)

ccb 尸潮旧版怪物的只读状态快照。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>name</code> | <code>string</code> | 显示名称（或稳定名称）。 |
| <code>position</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 坐标。 |

#### `CcbHordeLegacyQueryOptions` {#ccbhordelegacyqueryoptions}

<!-- ccb-lua-class:CcbHordeLegacyQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15933</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15933) · **继承:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

配置ccb 尸潮旧版查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>radius_z?</code> | <code>integer</code> | 半径楼层 Z的数值。 |
| <code>horde_only?</code> | <code>boolean</code> | 是否开启尸潮仅。 |

#### `CcbHordeLimits` {#ccbhordelimits}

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

#### `CcbHordeMonsterPage` {#ccbhordemonsterpage}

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

#### `CcbHordeMonsterQuery` {#ccbhordemonsterquery}

<!-- ccb-lua-class:CcbHordeMonsterQuery -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16149</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16149) · **继承:** [<code>CcbHordePageOptions</code>](#ccbhordepageoptions)

用于描述尸潮怪物查询的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>order?</code> | <code>&quot;id&quot;&#124;&quot;native&quot;</code> | 对应顺序的配置项。 |

#### `CcbHordePageOptions` {#ccbhordepageoptions}

<!-- ccb-lua-class:CcbHordePageOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15923</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15923)

配置ccb 尸潮分页时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |

#### `CcbHordeSignalResult` {#ccbhordesignalresult}

<!-- ccb-lua-class:CcbHordeSignalResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16061)

ccb 尸潮 signal的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>status</code> | <code>&quot;broadcast&quot;</code> | 对应状态的配置项。 |
| <code>center</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 中心的地图坐标。 |
| <code>signal_power</code> | <code>integer</code> | signal 威力的数值。 |

#### `CcbHordeStringPage` {#ccbhordestringpage}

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

#### `CcbHordeSummary` {#ccbhordesummary}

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

#### `CcbMartialArtQueryOptions` {#ccbmartialartqueryoptions}

<!-- ccb-lua-class:CcbMartialArtQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19963</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19963)

配置ccb 武术艺术查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbMartialArtStateQueryOptions` {#ccbmartialartstatequeryoptions}

<!-- ccb-lua-class:CcbMartialArtStateQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19968</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19968)

配置ccb 武术艺术状态查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>teachable_only?</code> | <code>boolean</code> | 是否开启可传授仅。 |

#### `CcbMonsterDeathOptions` {#ccbmonsterdeathoptions}

<!-- ccb-lua-class:CcbMonsterDeathOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21040</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21040)

配置ccb 怪物死亡时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>remove_corpse?</code> | <code>boolean</code> | 是否开启移除 corpse。 |
| <code>suppress_message?</code> | <code>boolean</code> | 是否开启suppress 消息。 |

#### `CcbMonsterDispositionOptions` {#ccbmonsterdispositionoptions}

<!-- ccb-lua-class:CcbMonsterDispositionOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21061</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21061)

配置ccb 怪物倾向时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>anger?</code> | <code>integer</code> | 愤怒的数值。 |
| <code>morale?</code> | <code>integer</code> | 士气的数值。 |
| <code>friendly?</code> | <code>integer</code> | 友好的数值。 |

#### `CcbMonsterPopulationOptions` {#ccbmonsterpopulationoptions}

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

#### `CcbMonsterSpawnOptions` {#ccbmonsterspawnoptions}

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

#### `CcbNearbyMonsterCountOptions` {#ccbnearbymonstercountoptions}

<!-- ccb-lua-class:CcbNearbyMonsterCountOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21029</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21029)

配置ccb 附近怪物数量时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>radius?</code> | <code>integer</code> | 搜索或作用半径（格数）。 |
| <code>attitude?</code> | <code>&#x27;hostile&#x27;&#124;&#x27;friendly&#x27;&#124;&#x27;both&#x27;</code> | 对应态度的配置项。 |

#### `CcbNearbyMonstersResult` {#ccbnearbymonstersresult}

<!-- ccb-lua-class:CcbNearbyMonstersResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:21000</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L21000) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 附近怪物的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | <code>GameHandle[]</code> | 操作成功时返回的具体结果数据。 |

#### `CcbSpellCastingAdjustmentOptions` {#ccbspellcastingadjustmentoptions}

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

#### `CcbSpellLearnOptions` {#ccbspelllearnoptions}

<!-- ccb-lua-class:CcbSpellLearnOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15132</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15132)

配置ccb 法术学习时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |
| <code>level?</code> | <code>integer</code> | 等级的数值。 |
| <code>experience?</code> | <code>integer</code> | 经验的数值。 |

#### `CcbSpellQueryOptions` {#ccbspellqueryoptions}

<!-- ccb-lua-class:CcbSpellQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15127</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15127)

配置ccb 法术查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>query?</code> | <code>string</code> | 查询的名称或 ID。 |

#### `CcbTechniqueChoice` {#ccbtechniquechoice}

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

#### `CcbTechniqueChoiceOptions` {#ccbtechniquechoiceoptions}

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

#### `CcbTechniqueChoiceResult` {#ccbtechniquechoiceresult}

<!-- ccb-lua-class:CcbTechniqueChoiceResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:14599</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L14599) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 招式选项的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value</code> | <code>CcbTechniqueChoice&#124;nil</code> | 操作成功时返回的具体结果数据。 |

#### `CcbTechniqueDefinitionSnapshot` {#ccbtechniquedefinitionsnapshot}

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

#### `CcbTechniqueFlagPage` {#ccbtechniqueflagpage}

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

#### `CcbTechniqueIdPage` {#ccbtechniqueidpage}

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

#### `CcbTechniqueState` {#ccbtechniquestate}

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

#### `CcbVisibleMonsterSummary` {#ccbvisiblemonstersummary}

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

#### `HordeEntityToken` {#hordeentitytoken}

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

#### `LegacyHordeToken` {#legacyhordetoken}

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
