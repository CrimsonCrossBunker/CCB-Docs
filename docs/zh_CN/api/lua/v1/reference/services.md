---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services
title: 游戏接口总览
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
translation_source_fingerprint: 9e164494c4bde342b4fa797bd105e87f9857d6c1afddec3a850dcc287a32cfeb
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 游戏接口总览

写日常玩法逻辑时，主要用 `ccb.services` 下的 68 个子模块（改血量、查背包、加 Buff、刷物品、看天气、算轨道等等），外加 22 个快捷函数。下面按玩法分好 6 个主题页，点进去就是对应的说明、例子和函数列表。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [角色属性、技能与日常活动](../../../../mods/scripting-and-services.md) · [Mod 教程目录](../../../../mods/index.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=1 volume_functions=22 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**快速开始：拿主角句柄并发送一条消息**

```lua
local ccb = require("ccb")
-- 获取当前控制主角的临时句柄，未进入存档时返回无效句柄
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- 向左下角日志输出当前回合数提示
    ccb.services.message("Mod 已就绪！当前回合：" .. ccb.services.turn())
end
```

## 按功能查找子模块

| 玩法分类 | 所在分卷 | 包含子模块 |
| --- | --- | --- |
| 角色与属性 | [角色与属性](services-characters.md) | [<code>handles</code>](entrypoint-and-core.md#ccbhandlesapi) (1), [<code>characters</code>](services-characters.md#ccbcharactersapi) (60), [<code>needs</code>](services-characters.md#ccbneedsapi) (32), [<code>wounds</code>](services-characters.md#ccbplatformwoundsapi) (11), [<code>vitamins</code>](services-characters.md#ccbvitaminsapi) (7), [<code>addictions</code>](services-characters.md#ccbaddictionsapi) (8), [<code>morale</code>](services-characters.md#ccbplatformmoraleapi) (2), [<code>skills</code>](services-characters.md#ccbskillsapi) (10), [<code>proficiencies</code>](services-characters.md#ccbproficienciesapi) (12), [<code>mutations</code>](services-characters.md#ccbmutationsapi) (23), [<code>bionics</code>](services-characters.md#ccbplatformbionicsapi) (14), [<code>activities</code>](services-characters.md#ccbplatformactivitiesapi) (20), [<code>progression</code>](services-characters.md#ccbplatformprogressionapi) (1), [<code>achievements</code>](services-characters.md#ccbplatformachievementsapi) (1), [<code>statistics</code>](services-characters.md#ccbstatisticsapi) (10) |
| 战斗、怪物与法术 | [战斗、怪物与法术](services-combat.md) | [<code>creatures</code>](services-combat.md#ccbcreaturesapi) (17), [<code>monsters</code>](services-combat.md#ccbmonstersapi) (13), [<code>effects</code>](services-combat.md#ccbeffectsapi) (9), [<code>spells</code>](services-combat.md#ccbspellsapi) (31), [<code>martial_arts</code>](services-combat.md#ccbplatformmartialartsapi) (15), [<code>targeting</code>](services-combat.md#ccbtargetingapi) (10), [<code>spawns</code>](services-combat.md#ccbspawnsapi) (9), [<code>hordes</code>](services-combat.md#ccbhordesapi) (17) |
| 物品、背包与交易 | [物品、背包与交易](services-items.md) | [<code>items</code>](services-items.md#ccbitemsapi) (29), [<code>inventory</code>](services-items.md#ccbplatforminventoryapi) (2), [<code>equipment</code>](services-items.md#ccbequipmentapi) (4), [<code>crafting</code>](services-items.md#ccbcraftingapi) (1), [<code>recipes</code>](services-items.md#ccbplatformrecipesapi) (11), [<code>requirements</code>](services-items.md#ccbrequirementsapi) (4), [<code>trade</code>](services-items.md#ccbtradeapi) (7), [<code>item_categories</code>](services-items.md#ccbitemcategoriesapi) (3) |
| 世界、地图与载具 | [世界、地图与载具](services-world.md) | [<code>world</code>](services-world.md#ccbworldapi) (25), [<code>map</code>](services-world.md#ccbmapapi) (4), [<code>mapgen</code>](services-world.md#ccbmapgenapi) (10), [<code>overmap</code>](services-world.md#ccbovermapapi) (20), [<code>relocation</code>](services-world.md#ccbrelocationapi) (12), [<code>vehicles</code>](services-world.md#ccbvehiclesapi) (22), [<code>weather</code>](services-world.md#ccbweatherapi) (21), [<code>zones</code>](services-world.md#ccbzonesapi) (12), [<code>space</code>](services-world.md#ccbspaceapi) (9), [<code>environment_models</code>](services-world.md#ccbenvironmentmodelsapi) (3), [<code>coords</code>](services-world.md#ccbcoordsapi) (45) |
| NPC、派系与任务 | [NPC、派系与任务](services-npcs.md) | [<code>npcs</code>](services-npcs.md#ccbnpcsapi) (55), [<code>factions</code>](services-npcs.md#ccbfactionsapi) (15), [<code>followers</code>](services-npcs.md#ccbfollowersapi) (3), [<code>camps</code>](services-npcs.md#ccbcampsapi) (10), [<code>missions</code>](services-npcs.md#ccbmissionsapi) (21), [<code>interaction</code>](services-npcs.md#ccbplatforminteractionapi) (4), [<code>lore</code>](services-npcs.md#ccbplatformloreapi) (3), [<code>snippets</code>](services-npcs.md#ccbplatformsnippetsapi) (9), [<code>text</code>](services-npcs.md#ccbplatformtextapi) (1) |
| 时间、弹窗与工具 | [时间、弹窗与工具](services-utility.md) | [<code>time</code>](services-utility.md#ccbtimeapi) (13), [<code>units</code>](services-utility.md#ccbunitsapi) (3), [<code>random</code>](services-utility.md#ccbplatformrandomapi) (10), [<code>constants</code>](services-utility.md#ccbconstantsapi) (1), [<code>variables</code>](services-utility.md#ccbvariablesapi) (19), [<code>enums</code>](services-utility.md#ccbenumsapi) (5), [<code>types</code>](services-utility.md#ccbtypesapi) (2), [<code>registry</code>](services-utility.md#ccbregistryapi) (5), [<code>serde</code>](services-utility.md#ccbserdeapi) (3), [<code>mods</code>](services-utility.md#ccbmodsapi) (2), [<code>options</code>](services-utility.md#ccboptionsapi) (1), [<code>safety</code>](services-utility.md#ccbsafetyapi) (1), [<code>messages</code>](services-utility.md#ccbplatformmessagesapi) (4), [<code>sound</code>](services-utility.md#ccbplatformsoundapi) (6), [<code>tileset</code>](services-utility.md#ccbplatformtilesetapi) (2), [<code>gameplay</code>](services-utility.md#ccbplatformgameplayapi) (0), [<code>native_events</code>](runtime-and-events.md#ccbplatformnativeeventsapi) (1) |

## `ccb.services` 顶层快捷函数

### 快捷操作入口 · `ccb.services` {#ccbplatformservices}

<!-- ccb-lua-class:CcbPlatformServices -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:16427</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L16427)

日常玩法操作总入口：包含 68 个分类子模块和 22 个快捷函数，覆盖角色、物品、地图、任务、天气、太空等常用操作。

**函数与方法 (22):**

<!-- ccb-lua-function:CcbPlatformServices.activity_snapshot -->
#### `ccb.services.activity_snapshot(character, limit)` {#ccbplatformservices-activity_snapshot}

一次读取角色当前正在进行的活动列表。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取活动快照。

<!-- ccb-lua-function:CcbPlatformServices.bionics_snapshot -->
#### `ccb.services.bionics_snapshot(character, limit)` {#ccbplatformservices-bionics_snapshot}

一次读取角色已安装的仿生插件（CBM）清单。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取仿生插件列表。

<!-- ccb-lua-function:CcbPlatformServices.character_snapshot -->
#### `ccb.services.character_snapshot(character)` {#ccbplatformservices-character_snapshot}

一次读取角色的基础状态快照（名称、血量等）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
- **返回值**
    - 返回操作结果（`CcbResult`），`ok == true` 时从 `value` 读取快照。

<!-- ccb-lua-function:CcbPlatformServices.current_tile_snapshot -->
#### `ccb.services.current_tile_snapshot(character, field_limit)` {#ccbplatformservices-current_tile_snapshot}

读取角色脚下那一格的地形、家具和场地效果。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `field_limit`（<code>integer</code>，可选）— 可选，最多返回的场地效果条数。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取当前方格信息。

<!-- ccb-lua-function:CcbPlatformServices.diagnostic -->
#### `ccb.services.diagnostic(text)` {#ccbplatformservices-diagnostic}

向游戏调试日志写入一条开发者诊断消息（不会改动游戏状态）。

- **参数**
    - `text`（<code>string</code>）— 要记录的诊断文本。
- **返回值**
    - 无返回值。

<!-- ccb-lua-function:CcbPlatformServices.effects_snapshot -->
#### `ccb.services.effects_snapshot(character, limit)` {#ccbplatformservices-effects_snapshot}

一次读取角色身上当前的 Buff 与负面效果列表。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取状态效果列表。

<!-- ccb-lua-function:CcbPlatformServices.equipment_snapshot -->
#### `ccb.services.equipment_snapshot(character, limit)` {#ccbplatformservices-equipment_snapshot}

一次读取角色当前穿戴的装备列表。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取装备列表。

<!-- ccb-lua-function:CcbPlatformServices.format -->
#### `ccb.services.format(text, arguments)` {#ccbplatformservices-format}

使用游戏原生占位符语法（支持 `%1$s` 等位置参数）拼接文本。

- **参数**
    - `text`（<code>string</code>）— 带占位符的模板字符串（可先经 `translate` 翻译）。
    - `arguments`（<code>(string|number|boolean)[]</code>）— 按顺序填入占位符的值数组（字符串、数字或布尔值）。
- **返回值**
    - 返回格式化后的字符串。

<!-- ccb-lua-function:CcbPlatformServices.inventory_snapshot -->
#### `ccb.services.inventory_snapshot(character, limit)` {#ccbplatformservices-inventory_snapshot}

一次读取角色背包里的物品摘要列表。

- **参数**
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），`ok == true` 时从 `value` 读取物品清单。

<!-- ccb-lua-function:CcbPlatformServices.item_contents_snapshot -->
#### `ccb.services.item_contents_snapshot(character, item_handle, offset, limit)` {#ccbplatformservices-item_contents_snapshot}

分页读取某个容器物品里面装着的子物品。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有该物品的角色句柄（`GameHandle`）。
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 容器物品的句柄（`GameHandle`）。
    - `offset`（<code>integer</code>，可选）— 跳过前面的条数，用于翻页。
    - `limit`（<code>integer</code>，可选）— 单次最多返回的条数。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取子物品列表。

<!-- ccb-lua-function:CcbPlatformServices.message -->
#### `ccb.services.message(text)` {#ccbplatformservices-message}

在游戏底部消息栏显示一条普通提示文字。

- **参数**
    - `text` — 要显示的字符串内容。
- **返回值**
    - 无返回值（仅写入消息栏）。
- **常见用法**（向消息栏发一条提示）

  ```lua
  local ccb = require("ccb")
  -- 往画面侧边消息栏输出一行提示日志
  ccb.services.message("欢迎回来！现在是第 " .. tostring(ccb.services.turn()) .. " 回合。")
  ```

<!-- ccb-lua-function:CcbPlatformServices.missions_snapshot -->
#### `ccb.services.missions_snapshot(character, limit)` {#ccbplatformservices-missions_snapshot}

一次读取角色当前进行中的任务列表。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取任务列表。

<!-- ccb-lua-function:CcbPlatformServices.movement_modes_snapshot -->
#### `ccb.services.movement_modes_snapshot(character)` {#ccbplatformservices-movement_modes_snapshot}

读取角色当前可用和已选中的移动模式（走、跑、潜行等）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取移动模式信息。

<!-- ccb-lua-function:CcbPlatformServices.mutations_snapshot -->
#### `ccb.services.mutations_snapshot(character, limit)` {#ccbplatformservices-mutations_snapshot}

一次读取角色当前拥有的突变与特性列表。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取突变列表。

<!-- ccb-lua-function:CcbPlatformServices.nearby_creatures_snapshot -->
#### `ccb.services.nearby_creatures_snapshot(character, radius, limit)` {#ccbplatformservices-nearby_creatures_snapshot}

读取角色周围一定半径内的生物与怪物摘要。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为搜索中心的角色句柄（`GameHandle`）。
    - `radius`（<code>integer</code>，可选）— 搜索半径（格数）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取附近生物列表。

<!-- ccb-lua-function:CcbPlatformServices.skills_snapshot -->
#### `ccb.services.skills_snapshot(character, limit)` {#ccbplatformservices-skills_snapshot}

一次读取角色各项技能的等级与练习进度。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色句柄（`GameHandle`）。
    - `limit`（<code>integer</code>，可选）— 可选的最大返回条数上限。
- **返回值**
    - 返回操作结果（`CcbResult`），成功时从 `value` 读取技能列表。

<!-- ccb-lua-function:CcbPlatformServices.time_snapshot -->
#### `ccb.services.time_snapshot()` {#ccbplatformservices-time_snapshot}

读取当前时间、日出日落和午夜节点快照。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbTimeSnapshot` 表。

<!-- ccb-lua-function:CcbPlatformServices.translate -->
#### `ccb.services.translate(text, context)` {#ccbplatformservices-translate}

把源文本交给当前语言的翻译系统查找译文。

- **参数**
    - `text`（<code>string</code>）— 源语言文本。
    - `context`（<code>string</code>，可选）— 可选的翻译语境提示。
- **返回值**
    - 返回翻译后的字符串（没有译文时返回原文）。
- **常见用法**（按当前游戏语言翻译文本）

  ```lua
  local ccb = require("ccb")
  -- 在世界就绪后按玩家当前所选语言查找翻译文本
  local text = ccb.services.translate("Charge complete")
  ```

<!-- ccb-lua-function:CcbPlatformServices.translate_plural -->
#### `ccb.services.translate_plural(singular, plural, count, context)` {#ccbplatformservices-translate_plural}

按数量 `count` 选择合适的单复数译文。

- **参数**
    - `singular`（<code>string</code>）— 单数源文本。
    - `plural`（<code>string</code>）— 复数源文本。
    - `count`（<code>integer</code>）— 决定单复数的数量整数。
    - `context`（<code>string</code>，可选）— 可选的翻译语境提示。
- **返回值**
    - 返回翻译后的字符串。

<!-- ccb-lua-function:CcbPlatformServices.turn -->
#### `ccb.services.turn()` {#ccbplatformservices-turn}

读取游戏当前经过的总回合数。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前回合整数。
- **常见用法**（读取当前回合数）

  ```lua
  local ccb = require("ccb")
  -- 获取自纪元起经过的当前游戏回合整数
  local now = ccb.services.turn()
  ```

<!-- ccb-lua-function:CcbPlatformServices.turn_native_int -->
#### `ccb.services.turn_native_int()` {#ccbplatformservices-turn_native_int}

以原生整数口径读取当前总回合数（一般日常脚本直接用 `turn()` 即可）。

- **参数**
    - 无需传参
- **返回值**
    - 返回当前回合整数。

<!-- ccb-lua-function:CcbPlatformServices.weather_snapshot -->
#### `ccb.services.weather_snapshot()` {#ccbplatformservices-weather_snapshot}

读取当前天气、温度与风力风向快照。

- **参数**
    - 无需传参
- **返回值**
    - 返回 `CcbWeatherSnapshot` 表。
