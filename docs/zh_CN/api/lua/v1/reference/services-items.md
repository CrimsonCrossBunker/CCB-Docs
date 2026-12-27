---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-items
title: 物品、背包与交易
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
translation_source_fingerprint: 154d159c7a80291bb432b3d3279f958217e2ecb00034cb081c94cb6c0a96d6b5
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-items/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-items/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-items/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-items/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-items%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-items%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 物品、背包与交易

查看和转移背包物品、穿脱装备、学会配方、开始制作、查询材料与交易结算。

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [添加物品、配方与怪物](../../../../mods/content-data-lua.md) · [给游戏写逻辑](../../../../mods/scripting-and-services.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=63 volume_functions=95 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**看看主角手上拿着什么物品**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar then
    local res = ccb.services.inventory.wielded(avatar)
    if res.ok and res.value then ccb.services.message("正在手持物品。") end
end
```

## 本页包含的子模块

| 子模块 | 用途说明 | 函数数 |
| --- | --- | --- |
| [<code>ccb.services.items</code>](#ccbitemsapi) | 翻页查背包、转移物品、改属性、开关标志和激活 | 29 |
| [<code>ccb.services.inventory</code>](#ccbplatforminventoryapi) | 查询角色手持物品及是否穿着指定装备 | 2 |
| [<code>ccb.services.equipment</code>](#ccbequipmentapi) | 手持武器、穿戴或脱下装备并收起武器 | 4 |
| [<code>ccb.services.crafting</code>](#ccbcraftingapi) | 让角色直接开始指定配方的制作 | 1 |
| [<code>ccb.services.recipes</code>](#ccbplatformrecipesapi) | 查询配方清单、前置条件并让角色学会或遗忘 | 11 |
| [<code>ccb.services.requirements</code>](#ccbrequirementsapi) | 查询制作与建造所需的材料要求表 | 4 |
| [<code>ccb.services.trade</code>](#ccbtradeapi) | 发起交易、询价并结算买卖订单 | 7 |
| [<code>ccb.services.item_categories</code>](#ccbitemcategoriesapi) | 读取或修改物品分类的刷新倍率 | 3 |

## 类型与函数详情

### CcbItemsApi

<!-- ccb-lua-class:CcbItemsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17407</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17407)

操作单个物品实体的服务：激活、读取/写入自定义变量、检查弹药、修改状态与查询属性。

**函数与方法 (29):**

<!-- ccb-lua-function:CcbItemsApi.activate -->
#### `ccb.services.items.activate(item_handle, character_handle, method, options)` {#ccbitemsapi-activate}

触发某件物品实体上的使用/激活方法。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 物品 `GameHandle`。
    - `character_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 使用者角色 `GameHandle`。
    - `method`（<code>string</code>）— 可选的激活方法名。
    - `options`（[<code>CcbItemActivationOptions</code>](#ccbitemactivationoptions)）— 可选参数表。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbItemsApi.ammo_sufficient -->
#### `ccb.services.items.ammo_sufficient(item_handle, character, method, quantity)` {#ccbitemsapi-ammo_sufficient}

调用弹药 sufficient。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品的临时句柄。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `method`（<code>string</code>，可选）— 方法的名称或 ID。
    - `quantity`（<code>integer</code>，可选）— 数量（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.clear_old_owner -->
#### `ccb.services.items.clear_old_owner(item_handle)` {#ccbitemsapi-clear_old_owner}

移除或清除旧所属方。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.clear_owner -->
#### `ccb.services.items.clear_owner(item_handle, remember_previous)` {#ccbitemsapi-clear_owner}

移除或清除所属方。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品的临时句柄。
    - `remember_previous`（<code>boolean</code>，可选）— 是否开启remember 上一个。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.erase_var -->
#### `ccb.services.items.erase_var(handle, key)` {#ccbitemsapi-erase_var}

移除或清除变量。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.food_fun -->
#### `ccb.services.items.food_fun(id)` {#ccbitemsapi-food_fun}

调用食物愉悦度。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回整数。

<!-- ccb-lua-function:CcbItemsApi.get_color_grading_mask -->
#### `ccb.services.items.get_color_grading_mask(handle)` {#ccbitemsapi-get_color_grading_mask}

读取颜色分级遮罩。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.get_var -->
#### `ccb.services.items.get_var(handle, key)` {#ccbitemsapi-get_var}

读取变量。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `key`（<code>string</code>）— 键名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.gun_damage -->
#### `ccb.services.items.gun_damage(handle, damage_type, with_ammo)` {#ccbitemsapi-gun_damage}

调用枪械伤害。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `damage_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 伤害类型的游戏 ID。
    - `with_ammo`（<code>boolean</code>，可选）— 是否开启带弹药。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.has_ammo -->
#### `ccb.services.items.has_ammo(item_handle, character)` {#ccbitemsapi-has_ammo}

判断是否拥有弹药。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品的临时句柄。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.has_flag -->
#### `ccb.services.items.has_flag(handle, flag)` {#ccbitemsapi-has_flag}

判断是否拥有标记。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.has_technique -->
#### `ccb.services.items.has_technique(handle, technique)` {#ccbitemsapi-has_technique}

判断是否拥有招式。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `technique`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 招式的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.melee_damage -->
#### `ccb.services.items.melee_damage(handle, damage_type)` {#ccbitemsapi-melee_damage}

调用近战伤害。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `damage_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 伤害类型的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.modify_battery_charges -->
#### `ccb.services.items.modify_battery_charges(handle, delta)` {#ccbitemsapi-modify_battery_charges}

调整电池充能次数。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `delta`（<code>integer</code>）— 增减变化量（正数增加，负数减少）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.on_map -->
#### `ccb.services.items.on_map(center, minimum, maximum)` {#ccbitemsapi-on_map}

调用在地图。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 中心点坐标。
    - `minimum`（<code>integer</code>）— 最小的数值。
    - `maximum`（<code>integer</code>）— 最大的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.page -->
#### `ccb.services.items.page(holder, options, continuation)` {#ccbitemsapi-page}

调用分页。

- **参数**
    - `holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 指定持有者。
    - `options`（<code>table&lt;string, integer|boolean&gt;</code>，可选）— 配置选项表。
    - `continuation`（[<code>CcbItemPageContinuation</code>](#ccbitempagecontinuation)，可选）— 指定`continuation`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.possible_from_group -->
#### `ccb.services.items.possible_from_group(group, options)` {#ccbitemsapi-possible_from_group}

调用possible 起始分组。

- **参数**
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分组的游戏 ID。
    - `options`（<code>{order?: &quot;id&quot;|&quot;native&quot;}</code>，可选）— 配置选项表。
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbItemsApi.quality -->
#### `ccb.services.items.quality(handle, quality, strict)` {#ccbitemsapi-quality}

调用工具品质。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `quality`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 工具品质的游戏 ID。
    - `strict`（<code>boolean</code>，可选）— 是否开启严格模式。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_color_grading_mask -->
#### `ccb.services.items.set_color_grading_mask(handle, mask)` {#ccbitemsapi-set_color_grading_mask}

设置颜色分级遮罩。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `mask`（[<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask)，可选）— 指定遮罩。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_fault -->
#### `ccb.services.items.set_fault(handle, fault, options)` {#ccbitemsapi-set_fault}

设置故障。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `fault`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 故障的游戏 ID。
    - `options`（[<code>CcbItemFaultOptions</code>](#ccbitemfaultoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_flag -->
#### `ccb.services.items.set_flag(handle, flag, enabled)` {#ccbitemsapi-set_flag}

设置标记。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_owner -->
#### `ccb.services.items.set_owner(item_handle, owner, remember_previous)` {#ccbitemsapi-set_owner}

设置所属方。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
    - `remember_previous`（<code>boolean</code>，可选）— 是否开启remember 上一个。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_random_fault -->
#### `ccb.services.items.set_random_fault(handle, fault_type, options)` {#ccbitemsapi-set_random_fault}

设置随机故障。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `fault_type`（<code>string</code>）— 故障类型的名称或 ID。
    - `options`（[<code>CcbItemFaultOptions</code>](#ccbitemfaultoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_technique -->
#### `ccb.services.items.set_technique(handle, technique, enabled)` {#ccbitemsapi-set_technique}

设置招式。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `technique`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 招式的游戏 ID。
    - `enabled`（<code>boolean</code>）— 是否启用。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.set_var -->
#### `ccb.services.items.set_var(handle, key, value)` {#ccbitemsapi-set_var}

设置变量。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `key`（<code>string</code>）— 键名。
    - `value`（<code>string|number|TripointCoord</code>）— 要写入的值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.snapshot -->
#### `ccb.services.items.snapshot(handle, relation_limit)` {#ccbitemsapi-snapshot}

读取当前状态快照。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `relation_limit`（<code>integer</code>，可选）— relation 上限（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.transfer -->
#### `ccb.services.items.transfer(item_handle, source_holder, destination_holder, quantity)` {#ccbitemsapi-transfer}

调用转移。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品的临时句柄。
    - `source_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 指定来源持有者。
    - `destination_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 指定目标位置持有者。
    - `quantity`（<code>integer</code>，可选）— 数量（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.transform -->
#### `ccb.services.items.transform(handle, target, options)` {#ccbitemsapi-transform}

调用变形。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `target`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标对象或位置。
    - `options`（[<code>CcbItemTransformOptions</code>](#ccbitemtransformoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemsApi.update -->
#### `ccb.services.items.update(handle, updates)` {#ccbitemsapi-update}

调用更新。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标对象的临时句柄。
    - `updates`（[<code>CcbItemUpdateOptions</code>](#ccbitemupdateoptions)）— 指定`updates`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbPlatformInventoryApi

<!-- ccb-lua-class:CcbPlatformInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18689</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18689) · **继承:** [<code>CcbInventoryApi</code>](#ccbinventoryapi)

平台背包相关接口集合。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformInventoryApi.is_wearing -->
#### `ccb.services.inventory.is_wearing(character, item)` {#ccbplatforminventoryapi-is_wearing}

检查是否处于`wearing`状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标物品或物品 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformInventoryApi.wielded -->
#### `ccb.services.inventory.wielded(character)` {#ccbplatforminventoryapi-wielded}

调用手持的。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbEquipmentApi

<!-- ccb-lua-class:CcbEquipmentApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17855)

让角色手持武器、穿戴装备、脱下装备或收起当前武器。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbEquipmentApi.stow_current_weapon -->
#### `ccb.services.equipment.stow_current_weapon(actor)` {#ccbequipmentapi-stow_current_weapon}

调用收起当前武器。

- **参数**
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色的临时句柄。
- **返回值**
    - 返回 [<code>CcbEquipmentStowResult</code>](#ccbequipmentstowresult)。

<!-- ccb-lua-function:CcbEquipmentApi.unequip -->
#### `ccb.services.equipment.unequip(actor, item, destination_holder)` {#ccbequipmentapi-unequip}

调用卸下。

- **参数**
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色的临时句柄。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品或物品 ID。
    - `destination_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 指定目标位置持有者。
- **返回值**
    - 返回 [<code>CcbEquipmentResult</code>](#ccbequipmentresult)。

<!-- ccb-lua-function:CcbEquipmentApi.wear -->
#### `ccb.services.equipment.wear(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wear}

调用穿戴。

- **参数**
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色的临时句柄。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品或物品 ID。
    - `source_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 指定来源持有者。
    - `displaced_destination`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 指定displaced 目标位置。
- **返回值**
    - 返回 [<code>CcbEquipmentResult</code>](#ccbequipmentresult)。

<!-- ccb-lua-function:CcbEquipmentApi.wield -->
#### `ccb.services.equipment.wield(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wield}

让角色手持指定物品作为武器。

- **参数**
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色 `GameHandle`。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要手持的物品 `GameHandle`。
    - `source_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 可选的原持有者句柄。
    - `displaced_destination`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 可选的替换下来原武器的去处。
- **返回值**
    - 返回 `CcbResult`。

### CcbCraftingApi

<!-- ccb-lua-class:CcbCraftingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19796)

制作相关接口集合。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbCraftingApi.start -->
#### `ccb.services.crafting.start(character, recipe, batch, continue_while_possible)` {#ccbcraftingapi-start}

调用开始。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `recipe`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 配方 ID。
    - `batch`（<code>integer</code>，可选）— 批量（数值）。
    - `continue_while_possible`（<code>boolean</code>，可选）— 是否开启`continue_while_possible`。
- **返回值**
    - 返回 [<code>CcbCraftingStartResult</code>](#ccbcraftingstartresult)。

### CcbPlatformRecipesApi

<!-- ccb-lua-class:CcbPlatformRecipesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19812) · **继承:** [<code>CcbRecipesApi</code>](#ccbrecipesapi)

平台配方相关接口集合。

**函数与方法 (11):**

<!-- ccb-lua-function:CcbPlatformRecipesApi.all -->
#### `ccb.services.recipes.all(character, options)` {#ccbplatformrecipesapi-all}

调用全部。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_flag -->
#### `ccb.services.recipes.by_flag(flag, character, options)` {#ccbplatformrecipesapi-by_flag}

调用按标记。

- **参数**
    - `flag`（<code>string</code>）— 标志名。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_skill -->
#### `ccb.services.recipes.by_skill(skill, character, options)` {#ccbplatformrecipesapi-by_skill}

调用按技能。

- **参数**
    - `skill`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 技能 ID。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget -->
#### `ccb.services.recipes.forget(character, id)` {#ccbplatformrecipesapi-forget}

调用遗忘。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget_category -->
#### `ccb.services.recipes.forget_category(character, category, subcategory)` {#ccbplatformrecipesapi-forget_category}

调用遗忘分类。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分类的游戏 ID。
    - `subcategory`（<code>string</code>，可选）— 子分类的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.get -->
#### `ccb.services.recipes.get(character, id, batch)` {#ccbplatformrecipesapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `batch`（<code>integer</code>，可选）— 批量（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.has_flag -->
#### `ccb.services.recipes.has_flag(id, flag)` {#ccbplatformrecipesapi-has_flag}

判断是否拥有标记。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `flag`（<code>string</code>）— 标志名。
- **返回值**
    - 返回布尔值（`true` / `false`）。

<!-- ccb-lua-function:CcbPlatformRecipesApi.knows -->
#### `ccb.services.recipes.knows(character, id)` {#ccbplatformrecipesapi-knows}

调用`knows`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.learn -->
#### `ccb.services.recipes.learn(character, id)` {#ccbplatformrecipesapi-learn}

调用学习。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.limits -->
#### `ccb.services.recipes.limits()` {#ccbplatformrecipesapi-limits}

调用上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbPlatformRecipesApi.list -->
#### `ccb.services.recipes.list(character, options)` {#ccbplatformrecipesapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbRequirementsApi

<!-- ccb-lua-class:CcbRequirementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19806)

材料需求相关接口集合。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbRequirementsApi.for_recipe -->
#### `ccb.services.requirements.for_recipe(character, id, batch)` {#ccbrequirementsapi-for_recipe}

调用对应配方。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `batch`（<code>integer</code>，可选）— 批量（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRequirementsApi.get -->
#### `ccb.services.requirements.get(character, id, batch)` {#ccbrequirementsapi-get}

调用读取。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `id`（<code>string</code>）— 唯一 ID。
    - `batch`（<code>integer</code>，可选）— 批量（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbRequirementsApi.limits -->
#### `ccb.services.requirements.limits()` {#ccbrequirementsapi-limits}

调用上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回 键值表。

<!-- ccb-lua-function:CcbRequirementsApi.list -->
#### `ccb.services.requirements.list(character, options)` {#ccbrequirementsapi-list}

列出当前条目。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `options`（[<code>CcbRequirementQueryOptions</code>](#ccbrequirementqueryoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbTradeApi

<!-- ccb-lua-class:CcbTradeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18632</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18632)

交易相关接口集合。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbTradeApi.commit -->
#### `ccb.services.trade.commit(token, settlement)` {#ccbtradeapi-commit}

调用提交。

- **参数**
    - `token`（[<code>TradeQuoteToken</code>](#tradequotetoken)）— 指定令牌。
    - `settlement`（<code>CcbTradeSettlement</code>）— 指定`settlement`。
- **返回值**
    - 返回 [<code>CcbTradeCommitResult</code>](#ccbtradecommitresult)。

<!-- ccb-lua-function:CcbTradeApi.get -->
#### `ccb.services.trade.get(token)` {#ccbtradeapi-get}

调用读取。

- **参数**
    - `token`（[<code>TradeQuoteToken</code>](#tradequotetoken)）— 指定令牌。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.open -->
#### `ccb.services.trade.open(seller, buyer, cost, title, use_delegate)` {#ccbtradeapi-open}

调用打开。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 卖方的临时句柄。
    - `buyer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 买方的临时句柄。
    - `cost`（<code>integer</code>）— 消耗的数值。
    - `title`（<code>string</code>）— 标题的名称或 ID。
    - `use_delegate`（<code>boolean</code>，可选）— 是否开启使用 delegate。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.order_price -->
#### `ccb.services.trade.order_price(seller, buyer, item_type, count)` {#ccbtradeapi-order_price}

调用顺序价格。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 卖方的临时句柄。
    - `buyer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 买方的临时句柄。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.pay -->
#### `ccb.services.trade.pay(seller, buyer, cost)` {#ccbtradeapi-pay}

调用`pay`。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 卖方的临时句柄。
    - `buyer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 买方的临时句柄。
    - `cost`（<code>integer</code>）— 消耗的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.quote -->
#### `ccb.services.trade.quote(seller, buyer, lines, options)` {#ccbtradeapi-quote}

调用询价。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 卖方的临时句柄。
    - `buyer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 买方的临时句柄。
    - `lines`（<code>CcbTradeQuoteLineInput[]</code>）— `lines`列表。
    - `options`（[<code>CcbTradeQuoteOptions</code>](#ccbtradequoteoptions)）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbTradeApi.selling_offers -->
#### `ccb.services.trade.selling_offers(seller)` {#ccbtradeapi-selling_offers}

调用`selling_offers`。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 卖方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbItemCategoriesApi

<!-- ccb-lua-class:CcbItemCategoriesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17386</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17386)

物品分类相关接口集合。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rate -->
#### `ccb.services.item_categories.set_spawn_rate(id, rate)` {#ccbitemcategoriesapi-set_spawn_rate}

设置生成倍率。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
    - `rate`（<code>number</code>）— 倍率的数值。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rates -->
#### `ccb.services.item_categories.set_spawn_rates(updates)` {#ccbitemcategoriesapi-set_spawn_rates}

设置生成 rates。

- **参数**
    - `updates`（<code>CcbItemCategorySpawnRateOptions[]</code>）— `updates`列表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbItemCategoriesApi.spawn_rate -->
#### `ccb.services.item_categories.spawn_rate(id)` {#ccbitemcategoriesapi-spawn_rate}

调用生成倍率。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 唯一 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbInventoryApi

<!-- ccb-lua-class:CcbInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17547)

查询、挑选和消耗角色背包物品的服务（支持弹出选择清单与按类型/数量扣减）。

**函数与方法 (34):**

<!-- ccb-lua-function:CcbInventoryApi.carried_items -->
#### `CcbInventoryApi.carried_items(character)` {#ccbinventoryapi-carried_items}

调用携带的物品。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.category_count -->
#### `CcbInventoryApi.category_count(character, category)` {#ccbinventoryapi-category_count}

调用分类数量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分类的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.choose -->
#### `CcbInventoryApi.choose(character, candidates, title)` {#ccbinventoryapi-choose}

调用选择。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `candidates`（<code>GameHandle[]</code>）— 候选列表。
    - `title`（<code>string</code>，可选）— 标题的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.choose_many -->
#### `CcbInventoryApi.choose_many(character, candidates, title)` {#ccbinventoryapi-choose_many}

调用选择 many。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `candidates`（<code>GameHandle[]</code>）— 候选列表。
    - `title`（<code>string</code>，可选）— 标题的名称或 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.choose_many_map -->
#### `CcbInventoryApi.choose_many_map(character, candidates, options)` {#ccbinventoryapi-choose_many_map}

调用选择 many 地图。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `candidates`（<code>GameHandle[]</code>）— 候选列表。
    - `options`（[<code>CcbInventoryChoiceOptions</code>](#ccbinventorychoiceoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.choose_map -->
#### `CcbInventoryApi.choose_map(character, candidates, options)` {#ccbinventoryapi-choose_map}

调用选择地图。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `candidates`（<code>GameHandle[]</code>）— 候选列表。
    - `options`（[<code>CcbInventoryChoiceOptions</code>](#ccbinventorychoiceoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.consume -->
#### `CcbInventoryApi.consume(character, item_type, count, charges)` {#ccbinventoryapi-consume}

调用消耗。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `count`（<code>integer</code>，可选）— 用于决定单复数或循环次数。
    - `charges`（<code>integer</code>，可选）— 充能次数（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.consume_by_type -->
#### `CcbInventoryApi.consume_by_type(character, item_type, count, charges)` {#ccbinventoryapi-consume_by_type}

调用消耗按类型。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.consume_dialogue_sum -->
#### `CcbInventoryApi.consume_dialogue_sum(alpha, beta, participant, entries)` {#ccbinventoryapi-consume_dialogue_sum}

调用消耗对话合计。

- **参数**
    - `alpha`（<code>GameHandle|nil</code>）— 指定`alpha`。
    - `beta`（<code>GameHandle|nil</code>）— 指定`beta`。
    - `participant`（<code>CcbInventoryDialogueParticipant</code>）— 指定参与者。
    - `entries`（<code>CcbInventoryConsumeSumEntry[]</code>）— 条目列表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.consume_sum -->
#### `CcbInventoryApi.consume_sum(character, entries)` {#ccbinventoryapi-consume_sum}

调用消耗合计。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `entries`（<code>table</code>）— 条目键值表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.contains -->
#### `CcbInventoryApi.contains(character, item)` {#ccbinventoryapi-contains}

调用包含。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标物品或物品 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.give -->
#### `CcbInventoryApi.give(character, item_type, quantity, options)` {#ccbinventoryapi-give}

调用给予。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `quantity`（<code>integer</code>）— 数量（数值）。
    - `options`（[<code>CcbInventoryGiveOptions</code>](#ccbinventorygiveoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.give_group -->
#### `CcbInventoryApi.give_group(character, group, options)` {#ccbinventoryapi-give_group}

调用给予分组。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分组的游戏 ID。
    - `options`（[<code>CcbInventoryGiveOptions</code>](#ccbinventorygiveoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.hand_in -->
#### `CcbInventoryApi.hand_in(character, recipient, item_type, count, charges)` {#ccbinventoryapi-hand_in}

调用hand 内。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `recipient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `recipient`的临时句柄。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `count`（<code>integer</code>，可选）— 用于决定单复数或循环次数。
    - `charges`（<code>integer</code>，可选）— 充能次数（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_item_flag -->
#### `CcbInventoryApi.has_item_flag(character, flag)` {#ccbinventoryapi-has_item_flag}

判断是否拥有物品标记。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_item_type_flag -->
#### `CcbInventoryApi.has_item_type_flag(character, flag)` {#ccbinventoryapi-has_item_type_flag}

判断是否拥有物品类型标记。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_items -->
#### `CcbInventoryApi.has_items(character, item_type, count, charges)` {#ccbinventoryapi-has_items}

判断是否拥有物品。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
    - `charges`（<code>integer</code>）— 充能次数（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_items_sum -->
#### `CcbInventoryApi.has_items_sum(character, entries)` {#ccbinventoryapi-has_items_sum}

判断是否拥有物品合计。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `entries`（<code>CcbInventorySumEntry[]</code>）— 条目列表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_software -->
#### `CcbInventoryApi.has_software(character, software, minimum_charges, device)` {#ccbinventoryapi-has_software}

判断是否拥有`software`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `software`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— `software`的游戏 ID。
    - `minimum_charges`（<code>integer</code>，可选）— 最小充能次数（数值）。
    - `device`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— `device`的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_stolen_from -->
#### `CcbInventoryApi.has_stolen_from(holder, owner)` {#ccbinventoryapi-has_stolen_from}

判断是否拥有stolen 起始。

- **参数**
    - `holder`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有者的临时句柄。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 所属方的临时句柄。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_type -->
#### `CcbInventoryApi.has_type(character, item_type)` {#ccbinventoryapi-has_type}

判断是否拥有类型。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.has_worn_flag -->
#### `CcbInventoryApi.has_worn_flag(character, flag, body_part)` {#ccbinventoryapi-has_worn_flag}

判断是否拥有worn 标记。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 指定作用的身体部位 ID，不填则作用于全身。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.is_wearing -->
#### `CcbInventoryApi.is_wearing(character, item_type)` {#ccbinventoryapi-is_wearing}

判断角色当前是否穿着指定类型的装备。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 角色 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型 `GameId`。
- **返回值**
    - 返回 `CcbResult`。

<!-- ccb-lua-function:CcbInventoryApi.item_radiation -->
#### `CcbInventoryApi.item_radiation(character, flag, aggregate)` {#ccbinventoryapi-item_radiation}

调用物品辐射。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
    - `aggregate`（<code>&#x27;first&#x27;|&#x27;last&#x27;|&#x27;min&#x27;|&#x27;max&#x27;|&#x27;sum&#x27;|&#x27;average&#x27;</code>，可选）— 指定`aggregate`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.items_of_type -->
#### `CcbInventoryApi.items_of_type(character, item_type, shuffle)` {#ccbinventoryapi-items_of_type}

调用物品的类型。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `shuffle`（<code>boolean</code>，可选）— 是否开启`shuffle`。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.items_with_flag -->
#### `CcbInventoryApi.items_with_flag(character, flag)` {#ccbinventoryapi-items_with_flag}

调用物品带标记。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 标志名。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.receive_group -->
#### `CcbInventoryApi.receive_group(character, group, options)` {#ccbinventoryapi-receive_group}

调用receive 分组。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 分组的游戏 ID。
    - `options`（[<code>CcbInventoryReceiptOptions</code>](#ccbinventoryreceiptoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.receive_item -->
#### `CcbInventoryApi.receive_item(character, item_type, quantity, options)` {#ccbinventoryapi-receive_item}

调用receive 物品。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `quantity`（<code>integer</code>）— 数量（数值）。
    - `options`（[<code>CcbInventoryReceiptOptions</code>](#ccbinventoryreceiptoptions)，可选）— 配置选项表。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.remove_type -->
#### `CcbInventoryApi.remove_type(character, item_type)` {#ccbinventoryapi-remove_type}

移除或清除类型。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.resources -->
#### `CcbInventoryApi.resources(character, item_type, quantity)` {#ccbinventoryapi-resources}

调用资源。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `quantity`（<code>integer</code>）— 数量（数值）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.transfer_by_type -->
#### `CcbInventoryApi.transfer_by_type(character, recipient, item_type, count)` {#ccbinventoryapi-transfer_by_type}

调用转移按类型。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `recipient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `recipient`的临时句柄。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 物品类型的游戏 ID。
    - `count`（<code>integer</code>）— 用于决定单复数或循环次数。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.weapon_state -->
#### `CcbInventoryApi.weapon_state(character)` {#ccbinventoryapi-weapon_state}

调用武器状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.wielded_matches -->
#### `CcbInventoryApi.wielded_matches(character, criterion)` {#ccbinventoryapi-wielded_matches}

调用手持的 matches。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
    - `criterion`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— `criterion`的游戏 ID。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

<!-- ccb-lua-function:CcbInventoryApi.worn_items -->
#### `CcbInventoryApi.worn_items(character)` {#ccbinventoryapi-worn_items}

调用worn 物品。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色句柄（例如 `ccb.services.handles.avatar()`）。
- **返回值**
    - 返回操作结果（`CcbResult`）：先判断 `ok` 是否为 `true`，成功读 `value`，失败看 `error`。

### CcbRecipesApi

<!-- ccb-lua-class:CcbRecipesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19783</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19783)

配方相关接口集合。

### CcbBoundedItemList

<!-- ccb-lua-class:CcbBoundedItemList -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:20480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L20480)

用于描述bounded 物品列表的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |

### CcbCraftingStartResult

<!-- ccb-lua-class:CcbCraftingStartResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19793</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19793) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 制作开始的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCraftingStartValue</code>](#ccbcraftingstartvalue) | 操作成功时返回的具体结果数据。 |

### CcbCraftingStartValue

<!-- ccb-lua-class:CcbCraftingStartValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19786</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19786)

用于描述制作开始值的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>recipe</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 配方的游戏 ID。 |
| <code>batch</code> | <code>integer</code> | 批量（数值）。 |
| <code>continue_while_possible</code> | <code>boolean</code> | 是否开启`continue_while_possible`。 |
| <code>craft_activity_active</code> | <code>boolean</code> | 是否开启制作活动启用。 |
| <code>activity?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 活动的游戏 ID。 |

### CcbEquipmentDisplacedItem

<!-- ccb-lua-class:CcbEquipmentDisplacedItem -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17822</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17822)

用于描述装备 displaced 物品的平台接口或数据结构。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>source_uid</code> | <code>integer</code> | 来源唯一编号的数值。 |
| <code>source_handle_stale</code> | <code>boolean</code> | 是否开启来源临时句柄 stale。 |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | 物品键值表。 |

### CcbEquipmentError

<!-- ccb-lua-class:CcbEquipmentError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17819</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17819) · **继承:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

用于描述装备错误的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>code</code> | <code>CcbEquipmentErrorCode</code> | 机器可识别的错误代码或状态代码。 |

### CcbEquipmentResult

<!-- ccb-lua-class:CcbEquipmentResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17842</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17842) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 装备的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEquipmentValue</code>](#ccbequipmentvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbEquipmentError</code>](#ccbequipmenterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbEquipmentStowResult

<!-- ccb-lua-class:CcbEquipmentStowResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17851) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 装备收起的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEquipmentStowValue</code>](#ccbequipmentstowvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbEquipmentError</code>](#ccbequipmenterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbEquipmentStowValue

<!-- ccb-lua-class:CcbEquipmentStowValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17846</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17846)

用于描述装备收起值的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>invoked</code> | <code>true</code> | 对应`invoked`的配置项。 |
| <code>path</code> | <code>CcbEquipmentStowPath</code> | 对应路径的配置项。 |
| <code>bionic_deactivated?</code> | <code>boolean</code> | 是否开启仿生插件 deactivated。 |

### CcbEquipmentValue

<!-- ccb-lua-class:CcbEquipmentValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17828</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17828)

用于描述装备值的平台接口或数据结构。

**字段 (12):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>true</code> | 对应接受的的配置项。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>operation</code> | <code>CcbEquipmentOperation</code> | 对应操作的配置项。 |
| <code>source_uid</code> | <code>integer</code> | 来源唯一编号的数值。 |
| <code>source_handle_stale</code> | <code>boolean</code> | 是否开启来源临时句柄 stale。 |
| <code>old_handle_stale</code> | <code>boolean</code> | 是否开启旧临时句柄 stale。 |
| <code>source_holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | 对应来源持有者的配置项。 |
| <code>destination_holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | 对应目标位置持有者的配置项。 |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | 物品键值表。 |
| <code>displaced</code> | <code>CcbEquipmentDisplacedItem[]</code> | `displaced`列表。 |
| <code>displaced_count</code> | <code>integer</code> | displaced 数量（数值）。 |

### CcbInventoryChoiceOptions

<!-- ccb-lua-class:CcbInventoryChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L476)

配置ccb 背包选项时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | 标题的名称或 ID。 |
| <code>allow_cancel?</code> | <code>boolean</code> | 控制允许取消。 |

### CcbInventoryConsumeByTypeResult

<!-- ccb-lua-class:CcbInventoryConsumeByTypeResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17734</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17734)

ccb 背包消耗按类型的返回结果表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>count</code> | <code>integer</code> | 数量。 |
| <code>charges</code> | <code>integer</code> | 充能次数（数值）。 |
| <code>matched</code> | <code>boolean</code> | 是否开启匹配。 |

### CcbInventoryConsumeSumEntry

<!-- ccb-lua-class:CcbInventoryConsumeSumEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17550</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17550)

用于描述背包消耗合计条目的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 物品的游戏 ID。 |
| <code>amount</code> | <code>number</code> | 数量或变化量。 |

### CcbInventoryGiveOptions

<!-- ccb-lua-class:CcbInventoryGiveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L480)

配置ccb 背包给予时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>birthday?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | `birthday`的游戏时刻。 |
| <code>charges?</code> | <code>integer</code> | 充能次数（数值）。 |

### CcbInventoryReceiptOptions

<!-- ccb-lua-class:CcbInventoryReceiptOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17710)

配置ccb 背包 receipt时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force_equip?</code> | <code>boolean</code> | 是否开启强制装备。 |
| <code>container?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 容器的游戏 ID。 |

### CcbInventorySumEntry

<!-- ccb-lua-class:CcbInventorySumEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17639</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17639)

用于描述背包合计条目的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 物品的游戏 ID。 |
| <code>amount</code> | <code>number</code> | 数量或变化量。 |

### CcbInventoryTransferByTypeResult

<!-- ccb-lua-class:CcbInventoryTransferByTypeResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17758)

ccb 背包转移按类型的返回结果表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>count</code> | <code>integer</code> | 数量。 |
| <code>matched</code> | <code>boolean</code> | 是否开启匹配。 |
| <code>kind</code> | <code>&quot;charges&quot;&#124;&quot;items&quot;&#124;&quot;none&quot;</code> | 对应类型的配置项。 |
| <code>fragments</code> | <code>integer</code> | `fragments`的数值。 |
| <code>notice</code> | <code>string</code> | 提醒的名称或 ID。 |

### CcbInventoryWeaponState

<!-- ccb-lua-class:CcbInventoryWeaponState -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17563</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17563)

用于描述背包武器状态的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>armed</code> | <code>boolean</code> | 是否开启已上膛。 |
| <code>can_stow</code> | <code>boolean</code> | 控制是否能收起。 |
| <code>can_drop</code> | <code>boolean</code> | 控制是否能丢弃。 |
| <code>id?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>uid?</code> | <code>integer</code> | 唯一编号的数值。 |

### CcbItemActivationOptions

<!-- ccb-lua-class:CcbItemActivationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17327)

配置ccb 物品激活时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |

### CcbItemActivationResult

<!-- ccb-lua-class:CcbItemActivationResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17330</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17330)

ccb 物品激活的返回结果表。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>destroyed</code> | <code>boolean</code> | 是否开启`destroyed`。 |
| <code>stale</code> | <code>boolean</code> | 是否开启`stale`。 |
| <code>method</code> | <code>string</code> | 方法的名称或 ID。 |
| <code>item?</code> | <code>table&lt;string, any&gt;</code> | 物品键值表。 |
| <code>handle?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |

### CcbItemActivityResult

<!-- ccb-lua-class:CcbItemActivityResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17338</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17338)

ccb 物品活动的返回结果表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>quantity</code> | <code>integer</code> | 数量（数值）。 |
| <code>item_uid</code> | <code>integer</code> | 物品唯一编号的数值。 |
| <code>input_handle_retired</code> | <code>boolean</code> | 是否开启输入临时句柄 retired。 |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | 活动键值表。 |

### CcbItemCategorySpawnRateBatchResult

<!-- ccb-lua-class:CcbItemCategorySpawnRateBatchResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17382</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17382)

ccb 物品分类生成倍率批量的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemCategorySpawnRateResult[]</code> | 当前页返回的结果数组。 |
| <code>count</code> | <code>integer</code> | 数量。 |

### CcbItemCategorySpawnRateOptions

<!-- ccb-lua-class:CcbItemCategorySpawnRateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17372)

配置ccb 物品分类生成倍率时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>spawn_rate</code> | <code>number</code> | 生成倍率的数值。 |

### CcbItemCategorySpawnRateResult

<!-- ccb-lua-class:CcbItemCategorySpawnRateResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17376</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17376)

ccb 物品分类生成倍率的返回结果表。

**字段 (4):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>before</code> | <code>number</code> | 之前的数值。 |
| <code>after</code> | <code>number</code> | 之后的数值。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |

### CcbItemFaultOptions

<!-- ccb-lua-class:CcbItemFaultOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17365</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17365)

配置ccb 物品故障时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |
| <code>message?</code> | <code>boolean</code> | 面向读者的说明文字。 |
| <code>holder?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 持有者的临时句柄。 |

### CcbItemHolder

<!-- ccb-lua-class:CcbItemHolder -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17273</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17273)

用于描述物品持有者的平台接口或数据结构。

**字段 (8):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;&#124;&#x27;map_tile&#x27;&#124;&#x27;container_pocket&#x27;&#124;&#x27;vehicle_cargo&#x27;</code> | 对应类型的配置项。 |
| <code>character?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>slot?</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;</code> | 对应槽位的配置项。 |
| <code>tile?</code> | [<code>MapTileToken</code>](content.md#maptiletoken) | 对应方格的配置项。 |
| <code>container?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 容器的临时句柄。 |
| <code>pocket_index?</code> | <code>integer</code> | 口袋索引的数值。 |
| <code>vehicle?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 载具的临时句柄。 |
| <code>part?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 部件的临时句柄。 |

### CcbItemPageContinuation

<!-- ccb-lua-class:CcbItemPageContinuation -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17264</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17264)

用于描述物品分页 continuation的平台接口或数据结构。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>continuation_id</code> | <code>integer</code> | `continuation_id`的数值。 |
| <code>holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | 对应持有者的配置项。 |
| <code>page_size</code> | <code>integer</code> | 分页大小的数值。 |
| <code>max_depth</code> | <code>integer</code> | 最大深度的数值。 |
| <code>recursive</code> | <code>boolean</code> | 是否开启`recursive`。 |
| <code>same_runtime_world_holder</code> | <code>boolean</code> | 是否开启same 运行时世界持有者。 |
| <code>reason</code> | <code>&#x27;page&#x27;&#124;&#x27;node_budget&#x27;</code> | 对应原因的配置项。 |

### CcbItemPageEntry

<!-- ccb-lua-class:CcbItemPageEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17283</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17283)

用于描述物品分页条目的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>snapshot</code> | <code>table&lt;string, any&gt;</code> | 快照键值表。 |
| <code>holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | 对应持有者的配置项。 |
| <code>depth</code> | <code>integer</code> | 深度的数值。 |
| <code>uid</code> | <code>integer</code> | 唯一编号的数值。 |
| <code>parent_uid?</code> | <code>integer</code> | parent 唯一编号的数值。 |

### CcbItemPageResult

<!-- ccb-lua-class:CcbItemPageResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17291</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17291)

ccb 物品分页的返回结果表。

**字段 (11):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemPageEntry[]</code> | 当前页返回的结果数组。 |
| <code>holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | 对应持有者的配置项。 |
| <code>page_size</code> | <code>integer</code> | 分页大小的数值。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>complete</code> | <code>boolean</code> | 是否开启完成。 |
| <code>truncated</code> | <code>boolean</code> | 结果是否因超过上限而被截断。 |
| <code>stop_reason</code> | <code>&#x27;empty&#x27;&#124;&#x27;complete&#x27;&#124;&#x27;page&#x27;&#124;&#x27;node_budget&#x27;&#124;&#x27;max_depth&#x27;&#124;&#x27;cycle&#x27;&#124;&#x27;repeated_item&#x27;&#124;&#x27;invalid_pocket&#x27;&#124;&#x27;stale_cursor&#x27;</code> | 对应stop 原因的配置项。 |
| <code>max_depth</code> | <code>integer</code> | 最大深度的数值。 |
| <code>recursive</code> | <code>boolean</code> | 是否开启`recursive`。 |
| <code>continuation?</code> | [<code>CcbItemPageContinuation</code>](#ccbitempagecontinuation) | 对应`continuation`的配置项。 |
| <code>next?</code> | [<code>CcbItemPageContinuation</code>](#ccbitempagecontinuation) | 对应下一个的配置项。 |

### CcbItemRelocationValue

<!-- ccb-lua-class:CcbItemRelocationValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:15434</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L15434)

用于描述物品传送与迁移值的平台接口或数据结构。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>source_removed</code> | <code>boolean</code> | 是否开启来源已移除。 |
| <code>before</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 之前的地图坐标。 |
| <code>requested</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 请求的的地图坐标。 |
| <code>after?</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 之后的地图坐标。 |
| <code>handle?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>remote?</code> | <code>boolean</code> | 是否开启`remote`。 |
| <code>reason?</code> | <code>string</code> | 原因的名称或 ID。 |

### CcbItemTransferResult

<!-- ccb-lua-class:CcbItemTransferResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17354</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17354)

ccb 物品转移的返回结果表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>quantity</code> | <code>integer</code> | 数量（数值）。 |
| <code>source_handle_stale</code> | <code>boolean</code> | 是否开启来源临时句柄 stale。 |
| <code>old_handle_stale</code> | <code>boolean</code> | 是否开启旧临时句柄 stale。 |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |
| <code>source_holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | 对应来源持有者的配置项。 |
| <code>holder</code> | [<code>CcbItemHolder</code>](#ccbitemholder) | 对应持有者的配置项。 |
| <code>item</code> | <code>table&lt;string, any&gt;</code> | 物品键值表。 |

### CcbItemTransformOptions

<!-- ccb-lua-class:CcbItemTransformOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17315</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17315)

配置ccb 物品变形时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>carrier?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `carrier`的临时句柄。 |
| <code>active?</code> | <code>boolean</code> | 当前是否处于启用状态。 |
| <code>browsed?</code> | <code>boolean</code> | 是否开启`browsed`。 |

### CcbItemTransformResult

<!-- ccb-lua-class:CcbItemTransformResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17320</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17320)

ccb 物品变形的返回结果表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>before</code> | <code>table&lt;string, any&gt;</code> | 之前键值表。 |
| <code>after</code> | <code>table&lt;string, any&gt;</code> | 之后键值表。 |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>old_handle_stale</code> | <code>boolean</code> | 是否开启旧临时句柄 stale。 |
| <code>handle</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 目标对象的临时句柄。 |

### CcbItemUpdateOptions

<!-- ccb-lua-class:CcbItemUpdateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17304</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17304)

配置ccb 物品更新时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>charges?</code> | <code>integer</code> | 充能次数（数值）。 |
| <code>damage?</code> | <code>integer</code> | 伤害的数值。 |
| <code>degradation?</code> | <code>integer</code> | 衰减的数值。 |
| <code>burnt?</code> | <code>integer</code> | `burnt`的数值。 |
| <code>favorite?</code> | <code>boolean</code> | 是否开启`favorite`。 |
| <code>active?</code> | <code>boolean</code> | 当前是否处于启用状态。 |
| <code>browsed?</code> | <code>boolean</code> | 是否开启`browsed`。 |
| <code>relative_rot?</code> | <code>number</code> | `relative_rot`的数值。 |
| <code>rot?</code> | [<code>TimeDuration</code>](entrypoint-and-core.md#timeduration) | `rot`的持续时长。 |

### CcbPickupAtOptions

<!-- ccb-lua-class:CcbPickupAtOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17344)

配置ccb 拾取位置时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>extra_moves_per_item?</code> | <code>integer</code> | 额外耗时 per 物品的数值。 |
| <code>max_volume_ml?</code> | <code>number</code> | 最大体积毫升的数值。 |
| <code>max_mass_g?</code> | <code>number</code> | 最大重量 g的数值。 |

### CcbPickupAtResult

<!-- ccb-lua-class:CcbPickupAtResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17349)

ccb 拾取位置的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scheduled</code> | <code>boolean</code> | 是否开启`scheduled`。 |
| <code>selected_count</code> | <code>integer</code> | 选中的数量（数值）。 |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | 活动键值表。 |

### CcbPlatformRecipeCategoryForget

<!-- ccb-lua-class:CcbPlatformRecipeCategoryForget -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19880</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19880)

用于描述平台配方分类遗忘的平台接口或数据结构。

**字段 (6):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>changed</code> | <code>boolean</code> | 是否开启变更。 |
| <code>forgotten_count</code> | <code>integer</code> | forgotten 数量（数值）。 |
| <code>known_before</code> | <code>integer</code> | 已知之前的数值。 |
| <code>known_after</code> | <code>integer</code> | 已知之后的数值。 |
| <code>category</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 分类的游戏 ID。 |
| <code>subcategory?</code> | <code>string</code> | 子分类的名称或 ID。 |

### CcbRecipePage

<!-- ccb-lua-class:CcbRecipePage -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19769</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19769)

ccb 配方的分页查询结果。

**字段 (7):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>table</code> | 当前页返回的结果数组。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>offset</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>returned</code> | <code>integer</code> | 当前这一页实际返回的条目数。 |
| <code>has_more</code> | <code>boolean</code> | 控制是否拥有 more。 |
| <code>batch</code> | <code>integer</code> | 批量（数值）。 |

### CcbRecipeQueryOptions

<!-- ccb-lua-class:CcbRecipeQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19758</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19758)

配置ccb 配方查询时传入的选项表。

**字段 (9):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>batch?</code> | <code>integer</code> | 批量（数值）。 |
| <code>include_obsolete?</code> | <code>boolean</code> | 是否开启包含已弃用。 |
| <code>known?</code> | <code>boolean</code> | 是否开启已知。 |
| <code>craftable?</code> | <code>boolean</code> | 是否开启`craftable`。 |
| <code>skill?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 技能的游戏 ID。 |
| <code>result?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 结果的游戏 ID。 |
| <code>flag?</code> | <code>string</code> | 标记的名称或 ID。 |

### CcbRequirementQueryOptions

<!-- ccb-lua-class:CcbRequirementQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19778)

配置ccb 材料需求查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>batch?</code> | <code>integer</code> | 批量（数值）。 |

### CcbTradeAllowanceSettlement

<!-- ccb-lua-class:CcbTradeAllowanceSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18469)

用于描述交易 allowance settlement的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_allowance&#x27;</code> | 对应策略的配置项。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 对应货币的配置项。 |

### CcbTradeCommitError

<!-- ccb-lua-class:CcbTradeCommitError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18598) · **继承:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

用于描述交易提交错误的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>code</code> | <code>CcbTradeCommitErrorCode</code> | 机器可识别的错误代码或状态代码。 |

### CcbTradeCommitLineResult

<!-- ccb-lua-class:CcbTradeCommitLineResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18601</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18601)

ccb 交易提交连线的返回结果表。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | 对应方向的配置项。 |
| <code>item_uid</code> | <code>integer</code> | 物品唯一编号的数值。 |
| <code>transferred_item_uid</code> | <code>integer</code> | transferred 物品唯一编号的数值。 |
| <code>quantity</code> | <code>integer</code> | 数量（数值）。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |

### CcbTradeCommitResult

<!-- ccb-lua-class:CcbTradeCommitResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18628) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 交易提交的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbTradeCommitValue</code>](#ccbtradecommitvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbTradeCommitError</code>](#ccbtradecommiterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

### CcbTradeCommitValue

<!-- ccb-lua-class:CcbTradeCommitValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18608</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18608)

用于描述交易提交值的平台接口或数据结构。

**字段 (18):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>committed</code> | <code>true</code> | 对应`committed`的配置项。 |
| <code>allowance?</code> | <code>integer</code> | `allowance`的数值。 |
| <code>allowance_offer_price?</code> | <code>number</code> | allowance 提供价格的数值。 |
| <code>consumed</code> | <code>true</code> | 对应`consumed`的配置项。 |
| <code>quote_id</code> | <code>integer</code> | 询价 ID的数值。 |
| <code>commit_generation</code> | <code>integer</code> | 提交世代的数值。 |
| <code>settlement_strategy</code> | <code>CcbTradeCommitSettlementStrategy</code> | 对应settlement 策略的配置项。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 对应货币的配置项。 |
| <code>settlement_amount</code> | <code>integer</code> | settlement 数量（数值）。 |
| <code>debt_before</code> | <code>integer</code> | debt 之前的数值。 |
| <code>debt_after</code> | <code>integer</code> | debt 之后的数值。 |
| <code>sold_before</code> | <code>integer</code> | sold 之前的数值。 |
| <code>sold_after</code> | <code>integer</code> | sold 之后的数值。 |
| <code>buyer_cash_before</code> | <code>integer</code> | 买方 cash 之前的数值。 |
| <code>seller_cash_before</code> | <code>integer</code> | 卖方 cash 之前的数值。 |
| <code>buyer_cash_after</code> | <code>integer</code> | 买方 cash 之后的数值。 |
| <code>seller_cash_after</code> | <code>integer</code> | 卖方 cash 之后的数值。 |
| <code>lines</code> | <code>CcbTradeCommitLineResult[]</code> | `lines`列表。 |

### CcbTradeNpcDebtSettlement

<!-- ccb-lua-class:CcbTradeNpcDebtSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18465)

用于描述交易 NPC debt settlement的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_debt&#x27;</code> | 对应策略的配置项。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 对应货币的配置项。 |

### CcbTradeQuoteHolder

<!-- ccb-lua-class:CcbTradeQuoteHolder -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18476)

用于描述交易询价持有者的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>kind</code> | <code>&#x27;character&#x27;</code> | 对应类型的配置项。 |
| <code>character</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 角色的临时句柄。 |
| <code>slot</code> | <code>&#x27;inventory&#x27;&#124;&#x27;worn&#x27;&#124;&#x27;wielded&#x27;&#124;&#x27;contained&#x27;</code> | 对应槽位的配置项。 |
| <code>container?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 容器的临时句柄。 |
| <code>pocket_index?</code> | <code>integer</code> | 口袋索引的数值。 |

### CcbTradeQuoteHolderSnapshot

<!-- ccb-lua-class:CcbTradeQuoteHolderSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18483) · **继承:** [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder)

ccb 交易询价持有者的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>locator</code> | <code>table&lt;string, any&gt;</code> | `locator`键值表。 |
| <code>mutation_generation</code> | <code>integer</code> | 突变世代的数值。 |

### CcbTradeQuoteLineInput

<!-- ccb-lua-class:CcbTradeQuoteLineInput -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18487</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18487)

用于描述交易询价连线输入的平台接口或数据结构。

**字段 (5):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | 对应方向的配置项。 |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 物品的临时句柄。 |
| <code>quantity</code> | <code>integer</code> | 数量（数值）。 |
| <code>source_holder</code> | [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder) | 对应来源持有者的配置项。 |
| <code>destination_holder</code> | [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder) | 对应目标位置持有者的配置项。 |

### CcbTradeQuoteLineSnapshot

<!-- ccb-lua-class:CcbTradeQuoteLineSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18498</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18498)

ccb 交易询价连线的只读状态快照。

**字段 (15):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>direction</code> | <code>&#x27;seller_to_buyer&#x27;&#124;&#x27;buyer_to_seller&#x27;</code> | 对应方向的配置项。 |
| <code>item</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 物品的临时句柄。 |
| <code>item_uid</code> | <code>integer</code> | 物品唯一编号的数值。 |
| <code>item_identity_generation</code> | <code>integer</code> | 物品 identity 世代的数值。 |
| <code>quantity</code> | <code>integer</code> | 数量（数值）。 |
| <code>charges_at_quote</code> | <code>integer</code> | 充能次数位置询价的数值。 |
| <code>source_holder</code> | [<code>CcbTradeQuoteHolderSnapshot</code>](#ccbtradequoteholdersnapshot) | 对应来源持有者的配置项。 |
| <code>destination_holder</code> | [<code>CcbTradeQuoteHolderSnapshot</code>](#ccbtradequoteholdersnapshot) | 对应目标位置持有者的配置项。 |
| <code>source_holder_mutation_generation</code> | <code>integer</code> | 来源持有者突变世代的数值。 |
| <code>destination_holder_mutation_generation</code> | <code>integer</code> | 目标位置持有者突变世代的数值。 |
| <code>unit_price</code> | <code>integer</code> | 单位价格的数值。 |
| <code>total</code> | <code>integer</code> | 匹配条件的总条目数。 |
| <code>tax</code> | <code>integer</code> | `tax`的数值。 |
| <code>accepted</code> | <code>boolean</code> | 是否开启接受的。 |
| <code>rejection_reason?</code> | <code>string</code> | rejection 原因的名称或 ID。 |

### CcbTradeQuoteOptions

<!-- ccb-lua-class:CcbTradeQuoteOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18494</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18494)

配置ccb 交易询价时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>settlement</code> | [<code>CcbTradeQuoteSettlement</code>](#ccbtradequotesettlement) | 对应`settlement`的配置项。 |
| <code>expiry_turns?</code> | <code>integer</code> | expiry 回合数（数值）。 |

### CcbTradeQuoteSettlement

<!-- ccb-lua-class:CcbTradeQuoteSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18458)

用于描述交易询价 settlement的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | 对应策略的配置项。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 对应货币的配置项。 |
| <code>allowance?</code> | <code>integer</code> | `allowance`的数值。 |

### CcbTradeQuoteSnapshot

<!-- ccb-lua-class:CcbTradeQuoteSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18515</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18515)

ccb 交易询价的只读状态快照。

**字段 (33):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>token</code> | [<code>TradeQuoteToken</code>](#tradequotetoken) | 对应令牌的配置项。 |
| <code>allowance?</code> | <code>integer</code> | `allowance`的数值。 |
| <code>allowance_offer_price?</code> | <code>number</code> | allowance 提供价格的数值。 |
| <code>seller</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 卖方的临时句柄。 |
| <code>buyer</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 买方的临时句柄。 |
| <code>seller_stable_id</code> | <code>integer</code> | 卖方稳定 ID的数值。 |
| <code>buyer_stable_id</code> | <code>integer</code> | 买方稳定 ID的数值。 |
| <code>seller_identity_generation</code> | <code>integer</code> | 卖方 identity 世代的数值。 |
| <code>buyer_identity_generation</code> | <code>integer</code> | 买方 identity 世代的数值。 |
| <code>holder_mutation_generation</code> | <code>integer</code> | 持有者突变世代的数值。 |
| <code>pricing_generation</code> | <code>integer</code> | pricing 世代的数值。 |
| <code>faction_generation</code> | <code>integer</code> | 派系世代的数值。 |
| <code>debt_generation</code> | <code>integer</code> | debt 世代的数值。 |
| <code>opinion_generation</code> | <code>integer</code> | 好感世代的数值。 |
| <code>settlement_strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | 对应settlement 策略的配置项。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 对应货币的配置项。 |
| <code>seller_to_buyer_total</code> | <code>integer</code> | 卖方到买方总数（数值）。 |
| <code>buyer_to_seller_total</code> | <code>integer</code> | 买方到卖方总数（数值）。 |
| <code>net</code> | <code>integer</code> | `net`的数值。 |
| <code>tax</code> | <code>integer</code> | `tax`的数值。 |
| <code>settlement_amount</code> | <code>integer</code> | settlement 数量（数值）。 |
| <code>debt_before</code> | <code>integer&#124;nil</code> | 对应debt 之前的配置项。 |
| <code>debt_after</code> | <code>integer&#124;nil</code> | 对应debt 之后的配置项。 |
| <code>sold_before</code> | <code>integer&#124;nil</code> | 对应sold 之前的配置项。 |
| <code>sold_after</code> | <code>integer&#124;nil</code> | 对应sold 之后的配置项。 |
| <code>buyer_cash_before</code> | <code>integer</code> | 买方 cash 之前的数值。 |
| <code>seller_cash_before</code> | <code>integer</code> | 卖方 cash 之前的数值。 |
| <code>free_exchange</code> | <code>boolean</code> | 是否开启`free_exchange`。 |
| <code>issued_turn</code> | <code>integer</code> | issued 回合的数值。 |
| <code>expires_turn</code> | <code>integer</code> | expires 回合的数值。 |
| <code>available_settlement_modes</code> | <code>string[]</code> | 可用 settlement 模式列表。 |
| <code>lines</code> | <code>CcbTradeQuoteLineSnapshot[]</code> | `lines`列表。 |
| <code>rejection_reasons</code> | <code>string[]</code> | `rejection_reasons`列表。 |

### TradeQuoteToken

<!-- ccb-lua-class:TradeQuoteToken -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18438</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18438)

交易询价令牌相关数据结构。

**字段 (16):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>quote_id</code> | <code>integer</code> | 询价 ID的数值。 |
| <code>runtime_generation</code> | <code>integer</code> | 运行时世代的数值。 |
| <code>world_generation</code> | <code>integer</code> | 世界世代的数值。 |
| <code>seller_stable_id</code> | <code>integer</code> | 卖方稳定 ID的数值。 |
| <code>buyer_stable_id</code> | <code>integer</code> | 买方稳定 ID的数值。 |
| <code>seller_identity_generation</code> | <code>integer</code> | 卖方 identity 世代的数值。 |
| <code>buyer_identity_generation</code> | <code>integer</code> | 买方 identity 世代的数值。 |
| <code>holder_mutation_generation</code> | <code>integer</code> | 持有者突变世代的数值。 |
| <code>pricing_generation</code> | <code>integer</code> | pricing 世代的数值。 |
| <code>faction_generation</code> | <code>integer</code> | 派系世代的数值。 |
| <code>debt_generation</code> | <code>integer</code> | debt 世代的数值。 |
| <code>opinion_generation</code> | <code>integer</code> | 好感世代的数值。 |
| <code>issued_turn</code> | <code>integer</code> | issued 回合的数值。 |
| <code>expires_turn</code> | <code>integer</code> | expires 回合的数值。 |
| <code>registered</code> | <code>boolean</code> | 是否开启`registered`。 |
| <code>is_valid</code> | <code>fun(self: TradeQuoteToken): boolean</code> | 是否是否有效回调函数。 |
