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
translation_source_fingerprint: d80df7ec9e988b1752583ac75498869ebd954e2835a1cebc8605eeb8a3a8c47c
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

[Mod API 首页](../index.md) · [常用写法速查](../cheatsheet.md) · [游戏事件列表](../hooks-reference.md) · [全部类与函数索引](class-index.md) · 配套教程: [护甲穿戴与多口袋容器](../../../../mods/armor-and-pockets.md) · [合成配方、拆解与建造](../../../../mods/recipes-and-construction.md)

<!-- ccb-lua-api-v1-summary: total_classes=1494 total_functions=2098 volume_classes=63 volume_functions=95 -->

> **小提醒：** 大多数操作函数返回带 `ok = true/false` 的结果（`CcbResult`）；`nearby` / `visible_monsters` 这类查询成功时直接返回列表表，出错时才返回 `{ ok = false, error = ... }`。详情见 [接口返回值与常见坑](services-contracts.md)。

**看看主角手上拿着什么物品**

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- 查询当前手持物品句柄；空手时 res.value 为 nil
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

## 模块与函数详解

### `ccb.services.items` {#ccbitemsapi}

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

检查指定角色持有的某件物品（或其在特定激活方式 `method` 下）当前弹药或充能是否足以支撑至少 `quantity` 次使用。要求 `item_handle` 必须实际归属于 `character`，不会隐式回退到当前玩家。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要检查的精确实时物品句柄（`GameHandle`），必须由 `character` 持有。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 持有该物品的精确实时角色句柄（`GameHandle`）。
    - `method`（<code>string</code>，可选）— 可选的物品使用动作或激活方法名字符串（最多 256 字节）；省略时按该物品默认弹药消耗规则检查。
    - `quantity`（<code>integer</code>，可选）— 需要满足的使用次数或消耗单位数（整数，范围 `1..1000000000`）；省略时默认为 `1`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，弹药或充能足够时为 `true`，不足时为 `false`。

<!-- ccb-lua-function:CcbItemsApi.clear_old_owner -->
#### `ccb.services.items.clear_old_owner(item_handle)` {#ccbitemsapi-clear_old_owner}

清除物品实例上记录的“前任所属阵营（`old_owner`）”标记。常用于抹除赃物的历史归属记录，使原生失窃物品判定（如 `inventory.has_stolen_from`）不再将该物品视为从旧阵营窃取。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `changed`（布尔值，原本存在旧归属并被清除时为 `true`）和 `before`（清除前的旧阵营 `GameId<faction>`，原本无旧归属时为 `nil`）。

<!-- ccb-lua-function:CcbItemsApi.clear_owner -->
#### `ccb.services.items.clear_owner(item_handle, remember_previous)` {#ccbitemsapi-clear_owner}

移除物品实例当前的所属阵营标记，使其变为无主物品。可通过 `remember_previous` 决定在清空当前归属前是否把原所属阵营转存到 `old_owner` 中。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `remember_previous`（<code>boolean</code>，可选）— 若为 `true` 且物品原本有现属阵营，则在清除前将原阵营写入 `old_owner`；省略时默认为 `false`（直接清除而不覆盖 `old_owner`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `changed`（布尔值）、`before`（清除前的阵营 `GameId<faction>` 或 `nil`）以及更新后的 `old_owner`（`GameId<faction>` 或 `nil`）。

<!-- ccb-lua-function:CcbItemsApi.erase_var -->
#### `ccb.services.items.erase_var(handle, key)` {#ccbitemsapi-erase_var}

删除保存在指定物品实例上的自定义动态变量。若目标变量键原本不存在，操作仍会正常完成且 `value` 返回 `false`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `key`（<code>string</code>）— 要删除的变量键名字符串，长度必须为 `1..128` 字节且不得包含控制字符。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，表示该键原本存在并已被移除时为 `true`，原本不存在时为 `false`。

<!-- ccb-lua-function:CcbItemsApi.food_fun -->
#### `ccb.services.items.food_fun(id)` {#ccbitemsapi-food_fun}

读取指定物品类型静态定义中的基础食物愉悦度（`fun` 值）。若该物品类型并非可食用物（无 `comestible` 定义），则安全返回 `0`。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的物品类型 ID（`GameId<item>`）。
- **返回值**
    - 整数：该物品定义的基础食用愉悦度（可正可负，非可食用物返回 `0`）。

<!-- ccb-lua-function:CcbItemsApi.get_color_grading_mask -->
#### `ccb.services.items.get_color_grading_mask(handle)` {#ccbitemsapi-get_color_grading_mask}

读取指定物品实例当前生效的精灵调色遮罩（Color Grading Mask，包括十六进制颜色、混合强度与不透明度）。若该物品实例及其物品类型均未配置调色遮罩，则 `value` 为 `nil`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为当前生效的 `CcbColorGradingMask` 表（其中 `color` 统一返回十六进制颜色字符串），未启用遮罩时为 `nil`。

<!-- ccb-lua-function:CcbItemsApi.get_var -->
#### `ccb.services.items.get_var(handle, key)` {#ccbitemsapi-get_var}

读取绑定在指定物品实例上的动态变量值（支持数值、字符串与绝对地图格坐标）。注意当该物品未定义所请求的变量键时，不会返回空值成功结果，而是返回 `error.code == "not_found"` 的失败 `CcbResult`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `key`（<code>string</code>）— 要读取的变量键名字符串，长度必须为 `1..128` 字节且不含控制字符。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为变量快照表（包含 `kind` 为 `"number"`、`"string"`、`"coordinate"`、`"empty"` 或 `"unsupported"`，以及对应的 `value` 或 `display`）；键不存在时返回 `not_found` 错误。

<!-- ccb-lua-function:CcbItemsApi.gun_damage -->
#### `ccb.services.items.gun_damage(handle, damage_type, with_ammo)` {#ccbitemsapi-gun_damage}

计算指定物品作为枪械或远程武器时的远程伤害数值。既可汇总全部伤害类型的总伤害，也可只查询某一特定伤害类型的分量，并可控制是否计入当前已装填弹药带来的伤害修正。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `damage_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的伤害类型 ID（`GameId<damage_type>`）；省略时返回所有伤害类型的远程总伤害之和。
    - `with_ammo`（<code>boolean</code>，可选）— 计算枪械伤害时是否将当前已装填弹药计入其中；省略时默认为 `true`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为数值（`number`），表示指定伤害类型的分量或枪械总远程伤害。

<!-- ccb-lua-function:CcbItemsApi.has_ammo -->
#### `ccb.services.items.has_ammo(item_handle, character)` {#ccbitemsapi-has_ammo}

按原生对话条件 `has_ammo` 的语义，结合指定携带者角色判断目标物品是否拥有可用弹药或充能。即使 `item_handle` 当前位于角色背包之外（例如对话中的外部物品句柄），也会以 `character` 作为参照携带者进行判定。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要检查的精确实时物品句柄（`GameHandle`），允许不在 `character` 的物品栏中。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为原生弹药可用性参照携带者的精确实时角色句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为与原生 `has_ammo` 条件一致的布尔值。

<!-- ccb-lua-function:CcbItemsApi.has_flag -->
#### `ccb.services.items.has_flag(handle, flag)` {#ccbitemsapi-has_flag}

检查指定物品实例当前是否具有某个生效的 JSON 标志位（综合考虑物品类型固有标志与实例级动态附加标志）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的 JSON 标志位 ID（`GameId<json_flag>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，物品当前具有该生效标志位时为 `true`。

<!-- ccb-lua-function:CcbItemsApi.has_technique -->
#### `ccb.services.items.has_technique(handle, technique)` {#ccbitemsapi-has_technique}

检查指定物品实例当前是否具备某项武术或武器技法（同时包含武器类型固有技法与实例动态附加的技法）。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `technique`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的武术技法 ID（`GameId<martial_art_technique>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，该物品拥有此技法时为 `true`。

<!-- ccb-lua-function:CcbItemsApi.melee_damage -->
#### `ccb.services.items.melee_damage(handle, damage_type)` {#ccbitemsapi-melee_damage}

读取指定物品作为近战武器挥击时的基础近战伤害整数值。可按单一伤害类型查询，也可省略伤害类型以获取所有注册伤害类型的近战伤害总和。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `damage_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的伤害类型 ID（`GameId<damage_type>`）；省略时累加并返回所有伤害类型的近战伤害总值。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为整数（`integer`），表示对应伤害类型或总计的近战伤害值。

<!-- ccb-lua-function:CcbItemsApi.modify_battery_charges -->
#### `ccb.services.items.modify_battery_charges(handle, delta)` {#ccbitemsapi-modify_battery_charges}

增减指定物品内的电池电量（`"battery"` 类型弹药），结果会自动钳制在 `0` 到该物品当前原生电池容量上限之间。适用于给电子工具、手电筒或改装设备执行充电与耗电操作。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `delta`（<code>integer</code>）— 带符号的电量增减整数（正数为充电，负数为扣电，须在原生 32 位有符号整数范围内）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含修改前的电量 `before` 与钳制生效后的电量 `after`（均为整数）。

<!-- ccb-lua-function:CcbItemsApi.on_map -->
#### `ccb.services.items.on_map(center, minimum, maximum)` {#ccbitemsapi-on_map}

一次性捕获以 `center` 为中心、同一 Z 层正方形半径范围内已加载地面上的所有顶层物品句柄（按原生 `map::points_in_radius` 与格子堆叠顺序排列）。容器内的嵌套内容物仍归属于外层容器而非单独列出，且返回数组在脚本后续改动地图物品前已完成固定，不受分页上限截断。

- **参数**
    - `center`（[<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord)）— 搜索中心的绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
    - `minimum`（<code>integer</code>）— 排除中心附近的最小原生游戏距离（非负整数，传 `0` 表示包含中心本格）。
    - `maximum`（<code>integer</code>）— 同 Z 层正方形搜索外径（非负整数，超出活跃地图边界的部分会自动裁剪）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为按扫描顺序排列的顶层地面物品 `GameHandle[]` 紧凑数组。

<!-- ccb-lua-function:CcbItemsApi.page -->
#### `ccb.services.items.page(holder, options, continuation)` {#ccbitemsapi-page}

对角色槽位、地图格、容器口袋或载具货舱（`CcbItemHolder`）内的物品树进行有界深度优先分页遍历，每项同时返回安全的物品句柄、有界快照、直接持有者与嵌套深度。当页满或达到节点扫描预算时返回一次性续读游标 `continuation`；一旦任何物品持有者发生变动或游标已被消费一次，旧游标即自动失效。

- **参数**
    - `holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 显式指定的遍历根持有者描述符（`CcbItemHolder`，支持 `'character'`、`'map_tile'`、`'container_pocket'` 与 `'vehicle_cargo'` 四种类型）。
    - `options`（<code>table&lt;string, integer|boolean&gt;</code>，可选）— 可选分页与深度控制表，支持 `page_size`（每页条数，默认 `64`，上限 `256`）、`max_depth`（最大递归容器深度，默认 `8`，上限 `64`）与 `recursive`（是否递归展开嵌套容器，默认 `true`）；省略时采用上述默认值。
    - `continuation`（[<code>CcbItemPageContinuation</code>](#ccbitempagecontinuation)，可选）— 上一页返回的非空一次性游标（`CcbItemPageContinuation`）；传入时 `holder` 与 `options` 必须与签发该游标时完全一致，省略时从头开始遍历第一页。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbItemPageResult` 表（含 `items`、`complete`、`truncated`、`stop_reason` 以及可安全续读时的单次游标 `continuation`/`next`）。

<!-- ccb-lua-function:CcbItemsApi.possible_from_group -->
#### `ccb.services.items.possible_from_group(group, options)` {#ccbitemsapi-possible_from_group}

枚举某个物品组（`item_group`）可能产出的所有物品类型 ID。默认按物品 ID 字节序排序并去重，也可通过 `options.order = "native"` 保留底层物品组展开时的原始顺序。

- **参数**
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的物品组 ID（`GameId<item_group>`）。
    - `options`（<code>{order?: &quot;id&quot;|&quot;native&quot;}</code>，可选）— 可选排序配置表 `{ order?: "id" &#124; "native" }`；省略或设为 `"id"` 时按 ID 排序并去重，设为 `"native"` 时保留原生枚举顺序。
- **返回值**
    - 返回包含 `group`（原 `GameId<item_group>`）、`items`（`GameId<item>[]` 数组）和 `total`（返回条目总数）的独立表。

<!-- ccb-lua-function:CcbItemsApi.quality -->
#### `ccb.services.items.quality(handle, quality, strict)` {#ccbitemsapi-quality}

查询指定物品实例在某项工具品质（如撬动 `PRY`、切割 `CUT`、拧螺丝 `SCREW` 等）上提供的品质等级整数。可通过 `strict` 切换是否使用引擎的严格品质判定规则。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `quality`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的工具品质 ID（`GameId<quality>`）。
    - `strict`（<code>boolean</code>，可选）— 是否启用原生严格品质判定（过滤部分受状态限制的品质来源）；省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为该物品在指定工具品质上的原生整数等级。

<!-- ccb-lua-function:CcbItemsApi.set_color_grading_mask -->
#### `ccb.services.items.set_color_grading_mask(handle, mask)` {#ccbitemsapi-set_color_grading_mask}

为指定物品实例设置、覆盖或恢复自定义的精灵调色遮罩（随存档持久化保存在该物品实例上）。传入 `nil` 可清除实例级覆盖并恢复物品类型默认遮罩，传入空表 `{}` 则安装恒等无偏色覆盖。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `mask`（[<code>CcbColorGradingMask</code>](services-world.md#ccbcolorgradingmask)，可选）— 可选 `CcbColorGradingMask` 表，可包含 `color`（十六进制/命名 RGB 字符串或 3 通道 `0..255` 整数数组，拒绝随机色与终端颜色名）、`intensity`（`0..1` 浮点数，默认 `1`）与 `opacity`（`0..1` 浮点数，默认 `1`）；省略或传 `nil` 时恢复该物品类型的默认遮罩设置。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为更新保存后该物品当前实际生效的 `CcbColorGradingMask` 表（无遮罩时为 `nil`）。

<!-- ccb-lua-function:CcbItemsApi.set_fault -->
#### `ccb.services.items.set_fault(handle, fault, options)` {#ccbitemsapi-set_fault}

尝试向指定物品实例施加一项具体故障（`fault`，如枪械卡壳、引擎部件故障等）。可通过 `options` 控制是否无视物品故障兼容列表强制写入，以及是否向持有该物品的角色发送故障提示消息。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `fault`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的故障定义 ID（`GameId<fault>`）。
    - `options`（[<code>CcbItemFaultOptions</code>](#ccbitemfaultoptions)，可选）— 可选 `CcbItemFaultOptions` 配置表，支持 `force`（是否强制附加故障，默认 `false`）、`message`（是否允许发送故障消息，默认 `true`）及 `holder`（拥有该物品的精确角色 `GameHandle`，提供后才可向该角色发送消息，且若该角色未持有此物品会返回 `not_owned` 错误）；省略时按非强制且无持有者消息上下文运行。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `fault`、`accepted`（引擎是否接受该故障）、`before`、`after`、`changed`、`force` 和 `message`。

<!-- ccb-lua-function:CcbItemsApi.set_flag -->
#### `ccb.services.items.set_flag(handle, flag, enabled)` {#ccbitemsapi-set_flag}

在指定物品实例上动态开启或移除一个实例级 JSON 标志位（`own_flag`）。注意如果某个标志位来自物品类型的静态定义（`type_flags`），移除实例级标志不会抹除类型固有标志，可通过返回表中的 `own_after` 与 `effective_after` 区分两者。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的 JSON 标志位 ID（`GameId<json_flag>`）。
    - `enabled`（<code>boolean</code>）— 为 `true` 时在实例上添加该标志，为 `false` 时从实例自有标志中移除该标志。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `effective_before`、`own_before`、`effective_after`、`own_after` 与 `changed`（实例自有标志是否发生改变）。

<!-- ccb-lua-function:CcbItemsApi.set_owner -->
#### `ccb.services.items.set_owner(item_handle, owner, remember_previous)` {#ccbitemsapi-set_owner}

将指定物品实例的当前所属阵营设置为 `owner` 角色所在的阵营。若 `owner` 角色本身没有关联任何有效阵营，则会返回 `missing_faction` 错误。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为新归属参照的精确存活角色句柄（`GameHandle`），物品归属将设为该角色所属阵营。
    - `remember_previous`（<code>boolean</code>，可选）— 若为 `true` 且物品此前已有不同于新阵营的旧归属，则将此前的阵营记录到 `old_owner`；省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `changed`、`before`（原阵营 `GameId<faction>` 或 `nil`）、`after`（新阵营 `GameId<faction>`）及 `old_owner`（`GameId<faction>` 或 `nil`）。

<!-- ccb-lua-function:CcbItemsApi.set_random_fault -->
#### `ccb.services.items.set_random_fault(handle, fault_type, options)` {#ccbitemsapi-set_random_fault}

按给定的故障类别名称（`fault_type`），从该物品支持的同类故障池中随机抽取并施加一项故障。若物品本身不支持该类别故障且未开启 `options.force`，则不会产生任何变化。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `fault_type`（<code>string</code>）— 非空且不含 NUL 的原生故障类别字符串（长度 `1..256` 字节）。
    - `options`（[<code>CcbItemFaultOptions</code>](#ccbitemfaultoptions)，可选）— 可选 `CcbItemFaultOptions` 配置表，支持 `force`（默认 `false`）、`message`（默认 `true`）及 `holder`（拥有该物品的精确角色 `GameHandle`）；省略时按非强制模式且不绑定持有者消息运行。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `fault_type`、`changed`、`before_count`、`after_count`、`force` 和 `message`。

<!-- ccb-lua-function:CcbItemsApi.set_technique -->
#### `ccb.services.items.set_technique(handle, technique, enabled)` {#ccbitemsapi-set_technique}

在指定物品实例上动态添加或移除一项实例级武术/武器技法。若某技法属于该物品类型的固有静态技法，从实例移除后 `after` 仍会因类型自带而保持为 `true`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `technique`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的武术技法 ID（`GameId<martial_art_technique>`）。
    - `enabled`（<code>boolean</code>）— 为 `true` 时向该物品实例附加此技法，为 `false` 时移除实例附加的此技法。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含修改前物品是否拥有该技法的 `before` 与修改后的 `after`（均为布尔值）。

<!-- ccb-lua-function:CcbItemsApi.set_var -->
#### `ccb.services.items.set_var(handle, key, value)` {#ccbitemsapi-set_var}

在指定物品实例上写入或覆盖一个持久化自定义变量，支持字符串、有限数值以及绝对地图格坐标三种值类型。适合在特殊任务道具、绑定装备或自定义装置上跨回合存储脚本元数据。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `key`（<code>string</code>）— 变量键名字符串，长度必须为 `1..128` 字节且不能包含控制字符。
    - `value`（<code>string|number|TripointCoord</code>）— 要写入的变量值：可为字符串（最多 4096 字节且不含 NUL）、有限数值（绝对值不超过 `1e15`）或绝对地图格坐标（`abs_ms` 尺度的 `TripointCoord`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `existed`（此前是否已存在同名变量）、`after`（新变量快照），若此前已存在还包含 `before`（旧变量快照）。

<!-- ccb-lua-function:CcbItemsApi.snapshot -->
#### `ccb.services.items.snapshot(handle, relation_limit)` {#ccbitemsapi-snapshot}

读取指定物品实例的完整独立快照，涵盖名称、分类、充能、重量体积、灾变前后价格、新鲜度/腐败度、营养成分、受损耐久、弹药能量、功能分类布尔表、调色遮罩以及有界关联 ID 列表（材质、标志、故障、技法与归属阵营）。所有返回数据均为深拷贝纯数据表，不持有任何底层借用指针。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `relation_limit`（<code>integer</code>，可选）— 限制材质、类型标志、实例标志、故障与技法等关联子列表各自最多返回的条目数（非负整数，上限 `256`）；省略时默认为 `64`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为该物品的有界独立快照表（含 `uid`、`id`、`name`、`weight`、`volume`、`condition`、`resources`、`nutrition`、`classification`、`color_grading_mask` 等完整状态）。

<!-- ccb-lua-function:CcbItemsApi.transfer -->
#### `ccb.services.items.transfer(item_handle, source_holder, destination_holder, quantity)` {#ccbitemsapi-transfer}

在两个显式持有者（角色背包/穿戴/手持槽、地面格、容器口袋、载具货舱）之间原子转移指定物品或其部分充能。若目标位置容量不足、存在可合并堆叠冲突或装入被拒，整个操作会安全拒绝并保持源物品原封不动；整件转移提交后原 `item_handle` 立即失效，必须改用返回的 `value.handle`。

- **参数**
    - `item_handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 源物品的精确实时句柄（`GameHandle`），不会按类型 ID 模糊匹配其他同种物品。
    - `source_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 证明该物品当前所在位置的精确源持有者描述符（`CcbItemHolder`）。
    - `destination_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 接收该物品的目标持有者描述符（`CcbItemHolder`）。
    - `quantity`（<code>integer</code>，可选）— 要转移的整件数量或按充能计数物品的充能数；省略时默认转移整个源物品（对装有内容物的容器栈做部分拆分转移会返回 `unsupported_transfer` 错误）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbItemTransferResult`，包含目标物品的新安全句柄 `handle`、`quantity`、`source_handle_stale`（整件转移为 `true`，部分充能拆分为 `false`）、`source_holder`、`holder` 与目标物品快照 `item`。

<!-- ccb-lua-function:CcbItemsApi.transform -->
#### `ccb.services.items.transform(handle, target, options)` {#ccbitemsapi-transform}

将指定物品实例原地变形转换为另一种物品类型（例如工具开关形态切换、腐烂转化或阶段进化）。转换提交后原有的输入 `handle` 必定永久退役失效（`old_handle_stale == true`），后续操作必须使用返回表中的新 `handle`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要转换的精确实时物品句柄（`GameHandle`）。
    - `target`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 转换后的目标物品类型 ID（`GameId<item>`）。
    - `options`（[<code>CcbItemTransformOptions</code>](#ccbitemtransformoptions)，可选）— 可选 `CcbItemTransformOptions` 配置表，支持 `carrier`（持有该物品的精确角色 `GameHandle`，提供时会校验所有权并将携带者上下文传给原生 `item::convert`）、`active`（转换后是否激活，有温度追踪的物品会保留在激活队列中）和 `browsed`（是否标记为已浏览）；省略时不绑定携带者并保持转换后的默认激活与浏览状态。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbItemTransformResult`，包含转换前后的可变状态 `before` 与 `after`、`changed = true`、`old_handle_stale = true` 以及替换后的新 `handle`。

<!-- ccb-lua-function:CcbItemsApi.update -->
#### `ccb.services.items.update(handle, updates)` {#ccbitemsapi-update}

原地批量修改指定物品实例的可变运行时属性，例如充能数、损伤值、老化度（`degradation`）、烧焦程度、收藏标记、激活状态、已浏览标记或腐败进度。至少需要提供一个有效更新项，且不能同时设置 `rot` 与 `relative_rot`。

- **参数**
    - `handle`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标实时物品的精确句柄（`GameHandle`）。
    - `updates`（[<code>CcbItemUpdateOptions</code>](#ccbitemupdateoptions)）— 必填 `CcbItemUpdateOptions` 更新表，至少包含以下键之一：`charges`（`0..1000000000`，仅限可充能物品）、`damage`（`0..max_damage`）、`degradation`（`0..max_damage`）、`burnt`（`0..1000000000`，仅限正体积物品）、`favorite`、`active`、`browsed`、`rot`（`TimeDuration`，仅限会腐败物品）或 `relative_rot`（`-1000000..1000000` 数值，仅限会腐败物品，不可与 `rot` 同传）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含修改前的可变状态快照 `before` 与修改生效后的快照 `after`。

### `ccb.services.inventory` {#ccbplatforminventoryapi}

<!-- ccb-lua-class:CcbPlatformInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18689</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18689) · **继承:** [<code>CcbInventoryApi</code>](#ccbinventoryapi)

角色物品栏与装备快速检视扩展服务模块（继承自 `CcbInventoryApi`），在通用背包查询与增删接口之上，补充了无需分页扫描即可直接读取手持物品和按精确类型判断穿戴状态的快捷接口。Mod 作者在高频检查角色当前手里握着什么武器，或按精确 `itype_id` 判断是否穿着某件护甲/服饰时使用该模块。所有接口均要求显式传入精确的角色句柄，并将物理持握状态与武术流派策略保持解耦。

**函数与方法 (2):**

<!-- ccb-lua-function:CcbPlatformInventoryApi.is_wearing -->
#### `ccb.services.inventory.is_wearing(character, item)` {#ccbplatforminventoryapi-is_wearing}

检查指定角色当前已穿戴装备槽（`outfit::worn`）中是否存在类型 ID 与 `item` 完全一致的物品。仅匹配直接穿在身上的物品本身：手持物品、容器内嵌套内容物、JSON 标志位或物品类别均不计入匹配；传入未知或空物品 ID 会返回 `value = false` 而非报错。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的精确存活句柄（`GameHandle`）。
    - `item`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要精确匹配的物品类型 ID（`GameId<item>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，仅当角色身上正穿着该精确类型 ID 的物品时为 `true`，否则为 `false`。

<!-- ccb-lua-function:CcbPlatformInventoryApi.wielded -->
#### `ccb.services.inventory.wielded(character)` {#ccbplatforminventoryapi-wielded}

直接获取角色当前手上物理持握的唯一物品句柄，无需通过 `items.page` 或遍历全背包扫描。注意即使角色当前选用了“强制徒手（`force_unarmed`）”的武术流派，只要手上物理拿着物品仍会如实返回该句柄；如需结合武术徒手规则判断，请额外配合 `martial_arts.current(character)`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的精确存活句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为当前手持物品的实时 `GameHandle`，若角色未物理持握任何物品则为 `nil`。

### `ccb.services.equipment` {#ccbequipmentapi}

<!-- ccb-lua-class:CcbEquipmentApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17855</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17855)

让角色手持武器、穿戴装备、脱下装备或收起当前武器。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbEquipmentApi.stow_current_weapon -->
#### `ccb.services.equipment.stow_current_weapon(actor)` {#ccbequipmentapi-stow_current_weapon}

按原生“收起当前武器（`player_weapon_away`）”的分支顺序尝试收起角色当前激活的武器生化插件或手持物理武器。注意本接口不会事先用 `inventory.weapon_state(actor).can_stow` 做容量预检：若走物理收枪路径（`remove_weapon_i_add`）而角色背包没有任何口袋能容纳该武器，原生 `i_add` 可能会丢弃该物品且不会报错；如需严格容量预检的原子卸装，请改用 `equipment.unequip`。

- **参数**
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行收起武器动作的精确实时主角、角色或 NPC 句柄（`GameHandle`），绝不隐式推断。
- **返回值**
    - 返回 `CcbEquipmentStowResult`；当句柄有效且原生分支已运行时，`value` 包含 `invoked = true`、`path`（`"weapon_bionic"` 或 `"remove_weapon_i_add"`），走生化武器路径时还包含布尔值 `bionic_deactivated`。

<!-- ccb-lua-function:CcbEquipmentApi.unequip -->
#### `ccb.services.equipment.unequip(actor, item, destination_holder)` {#ccbequipmentapi-unequip}

将 `actor` 当前正在手持或穿戴的指定物品原子性地卸下，并放入显式指定的角色背包持有者 `destination_holder` 中。若该物品受规则限制无法脱下/卸下，或目标背包无法完整容纳（包括已存在可合并的同种堆叠栈），事务会在预检或回滚阶段拒绝并保持原装备状态不变。

- **参数**
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 拥有并正装备着该物品的精确实时主角、角色或 NPC 句柄（`GameHandle`）。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— `actor` 当前正手持或穿戴的那件实时物品精确句柄（`GameHandle`）。
    - `destination_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 接收卸下物品的目标角色背包持有者描述符（`CcbItemHolder`，其 `kind` 必须为 `'character'` 且 `slot` 必须为 `'inventory'`）。
- **返回值**
    - 返回 `CcbEquipmentResult`；事务完整提交后 `value`（`CcbEquipmentValue`）包含卸入背包后的新 `handle`、`item` 快照、`source_handle_stale = true` 及空的 `displaced` 数组；被拒绝时通过 `error.code` 说明原因且原装备与目标背包保持原状。

<!-- ccb-lua-function:CcbEquipmentApi.wear -->
#### `ccb.services.equipment.wear(actor, item, source_holder, displaced_destination)` {#ccbequipmentapi-wear}

让 `actor` 原子性地穿戴来自 `source_holder` 的指定物品，并将因同层冲突、刚性重叠、动力装甲排斥或双手受限（`RESTRICT_HANDS` 顶替双手武器）而被挤下的已有装备一并转移至 `displaced_destination`。整个穿戴与被顶替装备安置过程同成同败，提交后源物品与所有被顶替物品的旧句柄均作废，由返回表提供更新后的新句柄。

- **参数**
    - `actor`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要穿戴该物品的精确实时主角、角色或 NPC 句柄（`GameHandle`）。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要穿戴的精确实时物品句柄（`GameHandle`），绝不按类型 ID 模糊选取。
    - `source_holder`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 当前存放 `item` 的精确角色持有者描述符（`CcbItemHolder`，`kind` 必须为 `'character'`，`slot` 可为 `'inventory'`、`'worn'` 或 `'wielded'`）。
    - `displaced_destination`（[<code>CcbItemHolder</code>](#ccbitemholder)）— 用于接收所有被顶替卸下装备的目标角色背包持有者描述符（`CcbItemHolder`，`kind` 必须为 `'character'` 且 `slot` 必须为 `'inventory'`）。
- **返回值**
    - 返回 `CcbEquipmentResult`；事务原子提交后 `value`（`CcbEquipmentValue`）包含穿戴就位后的新 `handle`、`item` 快照、`displaced`（被顶替物品的新句柄与快照数组）及 `displaced_count`；失败时自动回滚并在 `error` 中返回稳定错误码。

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

### `ccb.services.crafting` {#ccbcraftingapi}

<!-- ccb-lua-class:CcbCraftingApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19796</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19796)

主角配方制作启动服务模块，用于按原生制作流程为当前玩家主角（Avatar）发起单件、批量或连续制作活动。Mod 作者在自定义工作台交互、快捷合成指令或剧情触发手工制作时使用该模块。本模块仅支持当前玩家主角，若需安排随从 NPC 承担制作任务，请改用 `services.activities.assign_npc_job`。

**函数与方法 (1):**

<!-- ccb-lua-function:CcbCraftingApi.start -->
#### `ccb.services.crafting.start(character, recipe, batch, continue_while_possible)` {#ccbcraftingapi-start}

为玩家主角启动指定配方的原生制作流程。制作启动过程中若存在多种可选替代材料，引擎可能会弹出原生选材提示框；若玩家在选材时取消或环境/材料不满足开造条件，接口仍会正常返回并通过 `value.craft_activity_active` 反映制作活动是否实际激活。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 精确的当前玩家主角句柄（`GameHandle`，传入 NPC 句柄会返回 `wrong_target` 错误）。
    - `recipe`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 主角当前可用（已学会或可从身边书籍/协助者获取）的配方 ID（`GameId<recipe>`，不可用时返回 `recipe_unavailable` 错误）。
    - `batch`（<code>integer</code>，可选）— 批量制作份数，取值范围 `1..1000`；省略时默认为 `1`。
    - `continue_while_possible`（<code>boolean</code>，可选）— 是否在材料与条件允许时自动连续重复制作（对应原生 `make_all_craft`）；省略时默认为 `false`（仅制作指定的一批）。
- **返回值**
    - 返回 `CcbCraftingStartResult`；成功时 `value` 包含 `recipe`、`batch`、`continue_while_possible`、`craft_activity_active`（布尔值，当前是否已处于 `ACT_CRAFT` 或 `ACT_CRAFT_WAIT` 活动）以及当前激活的活动 ID `activity`（无活动时为 `nil`）。

### `ccb.services.recipes` {#ccbplatformrecipesapi}

<!-- ccb-lua-class:CcbPlatformRecipesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19812</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19812) · **继承:** [<code>CcbRecipesApi</code>](#ccbrecipesapi)

制作配方查询与角色配方记忆管理服务模块，提供结合具体角色实时背包、技能、专长与士气状态的配方可用性分页检索、单配方快照检视，以及角色永久已学配方的查询、传授与遗忘。Mod 作者在编写自定义合成浏览器、任务奖励解锁配方、洗点遗忘配方或判定某配方当前能否开造时使用该模块。所有涉及可用性评估或记忆变更的接口均须显式传入目标角色的 `GameHandle`，无隐式玩家回退。

**函数与方法 (11):**

<!-- ccb-lua-function:CcbPlatformRecipesApi.all -->
#### `ccb.services.recipes.all(character, options)` {#ccbplatformrecipesapi-all}

以指定角色的制作库存、技能与专长为上下文，分页查询已注册配方列表及其可用性快照（行为与 `list` 一致，默认排除废弃配方 `obsolete`）。每条返回的配方都会附带针对该角色与指定批量的耗时估算及 `availability`（是否已知、技能/专长/材料/士气是否达标、当前是否可制作）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于评估配方已知状态、材料库存与制作耗时的精确实时角色句柄（`GameHandle`）。
    - `options`（[<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions)，可选）— 可选 `CcbRecipeQueryOptions` 筛选与分页表，支持 `offset`（`0..1000000`，默认 `0`）、`limit`（上限 `256`，默认 `64`）、`batch`（批量 `1..1000`，默认 `1`）、`include_obsolete`（默认 `false`）、`known`（布尔过滤）、`craftable`（布尔过滤）、`skill`（主技能 `GameId<skill>`）、`result`（产物 `GameId<item>`）及 `flag`（`1..128` 字节配方标志）；省略时按批量 1 返回前 64 条非废弃配方。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbRecipePage` 分页表，包含 `items`（配方快照数组）、`total`、`offset`、`limit`、`returned`、`has_more` 和 `batch`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_flag -->
#### `ccb.services.recipes.by_flag(flag, character, options)` {#ccbplatformrecipesapi-by_flag}

筛选带有指定原生配方标志（`flag`）的所有配方，并结合目标角色的库存与能力分页返回配方快照。若 `options` 中同时设置了 `flag` 键，会以首个参数 `flag` 为准。

- **参数**
    - `flag`（<code>string</code>）— 要匹配的原生配方标志字符串，长度必须为 `1..128` 个非 NUL 字节。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于计算配方可用性与制作耗时的精确实时角色句柄（`GameHandle`）。
    - `options`（[<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions)，可选）— 可选 `CcbRecipeQueryOptions` 分页与附加筛选表（支持 `offset`、`limit`、`batch`、`include_obsolete`、`known`、`craftable`、`skill`、`result` 等）；省略时按批量 1 返回前 64 条匹配配方。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为匹配该标志的 `CcbRecipePage` 分页结果表。

<!-- ccb-lua-function:CcbPlatformRecipesApi.by_skill -->
#### `ccb.services.recipes.by_skill(skill, character, options)` {#ccbplatformrecipesapi-by_skill}

按配方所使用的主技能（`primary_skill`）筛选配方，并结合目标角色的实时能力与库存分页返回快照。若 `options` 中也包含 `skill` 键，会被首个参数 `skill` 覆盖。

- **参数**
    - `skill`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要匹配的主技能 ID（`GameId<skill>`）。
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于计算配方可用性与耗时的精确实时角色句柄（`GameHandle`）。
    - `options`（[<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions)，可选）— 可选 `CcbRecipeQueryOptions` 分页与附加筛选表；省略时按批量 1 返回前 64 条以该技能为主技能的非废弃配方。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为匹配该主技能的 `CcbRecipePage` 分页结果表。

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget -->
#### `ccb.services.recipes.forget(character, id)` {#ccbplatformrecipesapi-forget}

让指定角色遗忘一条永久已学会的配方。该操作仅移除角色自身记住的配方，不会影响通过身边参考书籍或同伴协助临时获得的配方可用性。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的精确存活句柄（`GameHandle`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要遗忘的配方 ID（`GameId<recipe>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `changed`（布尔值，角色此前确实记住了该配方且现已遗忘时为 `true`）与 `known`（操作后的永久记忆状态，遗忘后为 `false`）。

<!-- ccb-lua-function:CcbPlatformRecipesApi.forget_category -->
#### `ccb.services.recipes.forget_category(character, category, subcategory)` {#ccbplatformrecipesapi-forget_category}

批量遗忘指定角色在某一制作大类（可选进一步限定到子分类）下所有永久已学会的配方。不会枚举或改动仅靠书籍、电子设备或协助者临时可用的配方；诸如 `CSC_ALL`、收藏、最近使用等原生特殊选择器仍保留引擎原有的筛选规则。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的精确存活句柄（`GameHandle`）。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 制作配方大类 ID（`GameId<crafting_category>`）。
    - `subcategory`（<code>string</code>，可选）— 可选的原生子分类 ID 字符串（最多 256 个非 NUL 字节）；省略或传空字符串 `""` 时选中该大类下的全部已学配方。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbPlatformRecipeCategoryForget` 表，包含 `changed`、`forgotten_count`（本次遗忘的配方数）、`known_before`、`known_after`、`category` 以及 `subcategory`（未传时为 `nil`）。

<!-- ccb-lua-function:CcbPlatformRecipesApi.get -->
#### `ccb.services.recipes.get(character, id, batch)` {#ccbplatformrecipesapi-get}

读取单条指定配方的详细定义快照，并针对给定角色与制作批量 `batch` 计算精确的制作耗时及材料/技能/专长/士气满足状态。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于评估制作耗时与可用性的精确实时角色句柄（`GameHandle`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的配方 ID（`GameId<recipe>`）。
    - `batch`（<code>integer</code>，可选）— 用于计算总耗时与材料需求量的批量份数（整数，范围 `1..1000`）；省略时默认为 `1`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为独立的单条配方快照表（包含产物、分类、难度、主副技能、书籍来源、专长要求、批量耗时 `time` 及 `availability` 子表）。

<!-- ccb-lua-function:CcbPlatformRecipesApi.has_flag -->
#### `ccb.services.recipes.has_flag(id, flag)` {#ccbplatformrecipesapi-has_flag}

检查指定配方的静态定义是否带有某个原生配方标志字符串。无需传入角色句柄，适合在纯静态配方过滤逻辑中直接使用。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已注册的配方 ID（`GameId<recipe>`）。
    - `flag`（<code>string</code>）— 要检查的配方标志字符串，长度必须为 `1..128` 个非 NUL 字节。
- **返回值**
    - 布尔值：该配方定义带有指定标志时返回 `true`，否则返回 `false`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.knows -->
#### `ccb.services.recipes.knows(character, id)` {#ccbplatformrecipesapi-knows}

查询指定角色是否已经“永久学会（记在脑中）”某条配方，而非仅凭身边的参考书籍或协助者临时可制作。若需连同书籍等临时来源一起判断是否可用，请查看 `recipes.get(character, id)` 返回快照中的 `availability.known`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的精确存活句柄（`GameHandle`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查询的配方 ID（`GameId<recipe>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，仅当角色自身已永久掌握该配方时为 `true`。

<!-- ccb-lua-function:CcbPlatformRecipesApi.learn -->
#### `ccb.services.recipes.learn(character, id)` {#ccbplatformrecipesapi-learn}

按原生角色学习规则向指定角色传授一条配方。引擎会遵守配方定义上的 `never_learn` 策略：对于标记了不可背诵（`never_learn = true`）的配方，不会强行写入永久记忆，`value.known` 仍会保持为 `false`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的精确存活句柄（`GameHandle`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要传授的配方 ID（`GameId<recipe>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `changed`（布尔值，本次操作是否新学会了该配方）和 `known`（操作结束后角色是否已掌握该配方）。

<!-- ccb-lua-function:CcbPlatformRecipesApi.limits -->
#### `ccb.services.recipes.limits()` {#ccbplatformrecipesapi-limits}

读取配方查询接口的分页、批量与关联列表安全上限常量表。便于脚本在构建通用配方浏览器或批量检索时动态获取默认页大小与上限。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含 `default_limit`（64）、`maximum_limit`（256）、`maximum_offset`（1000000）、`maximum_batch`（1000）和 `maximum_relation_values`（128）的独立常量表。

<!-- ccb-lua-function:CcbPlatformRecipesApi.list -->
#### `ccb.services.recipes.list(character, options)` {#ccbplatformrecipesapi-list}

结合指定角色的当前制作库存、技能与专长，按过滤条件分页列出配方快照。支持按是否已知、是否当前可制作、主技能、产物物品或配方标志组合筛选，默认过滤掉已废弃（`obsolete`）的配方。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于评估库存材料与技能可用性的精确实时角色句柄（`GameHandle`），无隐式玩家回退。
    - `options`（[<code>CcbRecipeQueryOptions</code>](#ccbrecipequeryoptions)，可选）— 可选 `CcbRecipeQueryOptions` 筛选与分页表（支持 `offset`、`limit`、`batch`、`include_obsolete`、`known`、`craftable`、`skill`、`result` 与 `flag`）；省略时按批量 1 返回前 64 条非废弃配方。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbRecipePage` 分页表，包含 `items`、`total`、`offset`、`limit`、`returned`、`has_more` 和 `batch`。

### `ccb.services.requirements` {#ccbrequirementsapi}

<!-- ccb-lua-class:CcbRequirementsApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19806</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19806)

制作与建造需求组（`requirement_data`）检视服务模块，用于针对指定角色的当前制作库存评估工具、工具品质与消耗材料的逐组满足情况。Mod 作者在自定义合成界面中展示缺失工具或替代材料明细，或检查独立 `requirement` 定义及特定配方的物料门槛时使用该模块。所有接口均为无副作用的只读查询，并要求显式传入提供制作库存上下文的角色 `GameHandle`。

**函数与方法 (4):**

<!-- ccb-lua-function:CcbRequirementsApi.for_recipe -->
#### `ccb.services.requirements.for_recipe(character, id, batch)` {#ccbrequirementsapi-for_recipe}

读取指定配方在给定批量下的物料、工具与品质需求快照，并额外附上去重替代组合数及角色的技能/专长满足状态。使用配方自身的组件过滤器（`get_component_filter`）对照角色当前制作库存逐组判定是否已满足。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于提供制作库存与技能/专长判定的精确实时角色句柄（`GameHandle`）。
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要分析需求的配方 ID（`GameId<recipe>`）。
    - `batch`（<code>integer</code>，可选）— 制作批量份数（整数，范围 `1..1000`），按充能消耗的工具与材料数量均按此批量换算；省略时默认为 `1`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为独立的需求快照表，除包含 `can_make`、`all_text`、`missing_text`、`tools`、`qualities`、`components` 分组明细外，还额外包含 `recipe`、`deduped_alternative_count`、`deduped_too_complex`、`has_required_skills` 与 `has_required_proficiencies`。

<!-- ccb-lua-function:CcbRequirementsApi.get -->
#### `ccb.services.requirements.get(character, id, batch)` {#ccbrequirementsapi-get}

按原始字符串 ID 查询一条独立注册的 `requirement_data` 需求定义快照，并结合指定角色的制作库存评估各组工具、品质与材料是否齐全。若该需求 ID 未注册（无效），则成功返回 `value = nil` 而非抛出异常。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于提供制作库存判定的精确实时角色句柄（`GameHandle`）。
    - `id`（<code>string</code>）— 要查询的原生 `requirement` 定义字符串 ID（长度必须为 `1..256` 个非 NUL 字节）。
    - `batch`（<code>integer</code>，可选）— 计算材料与按充能消耗工具数量的批量倍数（整数，范围 `1..1000`）；省略时默认为 `1`。
- **返回值**
    - 返回 `CcbResult`；若该需求 ID 存在则 `value` 为独立的需求快照表（含 `id`、`name`、`can_make`、`tools`、`qualities`、`components`、`all_text`、`missing_text` 等），若 ID 不存在则 `value` 为 `nil`。

<!-- ccb-lua-function:CcbRequirementsApi.limits -->
#### `ccb.services.requirements.limits()` {#ccbrequirementsapi-limits}

读取需求查询接口的分页、批量、需求组数、每组替代项上限及描述文本截断字节上限常量。

- **参数**
    - 无需传参
- **返回值**
    - 返回包含 `default_limit`（64）、`maximum_limit`（256）、`maximum_offset`（1000000）、`maximum_batch`（1000）、`maximum_groups`（128）、`maximum_alternatives_per_group`（64）和 `maximum_text_bytes`（32768）的独立常量表。

<!-- ccb-lua-function:CcbRequirementsApi.list -->
#### `ccb.services.requirements.list(character, options)` {#ccbrequirementsapi-list}

分页遍历引擎中已注册的全部 `requirement_data` 需求定义，并以给定角色的当前制作库存评估每条需求在指定批量下是否可满足。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于评估制作库存满足情况的精确实时角色句柄（`GameHandle`）。
    - `options`（[<code>CcbRequirementQueryOptions</code>](#ccbrequirementqueryoptions)，可选）— 可选 `CcbRequirementQueryOptions` 分页与批量表，支持 `offset`（`0..1000000`，默认 `0`）、`limit`（上限 `256`，默认 `64`）与 `batch`（`1..1000`，默认 `1`）；省略时按批量 1 返回前 64 条需求快照。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为有界需求分页表，包含 `items`（需求快照数组）、`total`、`offset`、`limit`、`returned`、`has_more` 和 `batch`。

### `ccb.services.trade` {#ccbtradeapi}

<!-- ccb-lua-class:CcbTradeApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18632</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18632)

NPC 交易、定制询价与原子易货结算服务模块，既支持打开原生交互式易货窗口（`open`/`pay`）与查询在售清单、定制报价，也提供基于单次报价令牌（`TradeQuoteToken`）的无界面精确物品报价与原子交割事务（`quote`/`get`/`commit`）。Mod 作者在编写商人服务收费、脚本化远程商店、阵营信用额度兑换或精确物品买卖时使用该模块。所有接口均须显式传入买卖双方句柄；任何全局物品持有者变动、回合过期或读档都会使未提交的 `TradeQuoteToken` 立即失效，从而防止过期价格或重复交割。

**函数与方法 (7):**

<!-- ccb-lua-function:CcbTradeApi.commit -->
#### `ccb.services.trade.commit(token, settlement)` {#ccbtradeapi-commit}

消费一张仍然有效的单次报价令牌（`TradeQuoteToken`），原子性地完成买卖双方的精确物品双向交割，并同步更新 NPC 信用账本（`npc_debt` 或 `npc_allowance`）。若报价已过期、已被消费、期间任何物品或好感/欠款状态发生过变动，或目标背包容量不足，事务将拒绝提交或自动回滚。

- **参数**
    - `token`（[<code>TradeQuoteToken</code>](#tradequotetoken)）— 由 `trade.quote` 签发的运行时单次非持久化报价令牌（`TradeQuoteToken`）。
    - `settlement`（<code>CcbTradeSettlement</code>）— 显式指定的提交结算策略表（`CcbTradeSettlement`），必须与创建报价时的策略与币种一致：支持 `{ strategy = "npc_debt", currency = "cash" }`（要求买卖双方恰好为一名主角与一名 NPC）或 `{ strategy = "npc_allowance", currency = "cash" }`（兑现报价时已绑定的单件 NPC 赠予额度；注意纯 `"cash"` 策略目前仅支持报价预览不支持提交）。
- **返回值**
    - 返回 `CcbTradeCommitResult`；原子交割与账本写入全部成功后，`value`（`CcbTradeCommitValue`）包含 `committed = true`、`consumed = true`、结算前后双方现金与 NPC `debt`/`sold` 数值以及逐行转移明细 `lines`；失败或回滚时通过 `error.code` 返回精确错误码。

<!-- ccb-lua-function:CcbTradeApi.get -->
#### `ccb.services.trade.get(token)` {#ccbtradeapi-get}

在不产生任何状态变更的前提下，重新校验一张 `TradeQuoteToken` 当前是否仍然有效并读取其完整报价快照。一旦令牌因回合过期、任何物品变动、价格/阵营/好感变化或已被提交而失效，即按闭式失败原则返回对应的失效错误码。

- **参数**
    - `token`（[<code>TradeQuoteToken</code>](#tradequotetoken)）— 由 `trade.quote` 签发的运行时非持久化报价令牌（`TradeQuoteToken`）。
- **返回值**
    - 返回 `CcbResult`；令牌仍有效时 `value` 为独立的 `CcbTradeQuoteSnapshot` 报价快照表，已失效时在 `error.code` 中返回具体失效原因。

<!-- ccb-lua-function:CcbTradeApi.open -->
#### `ccb.services.trade.open(seller, buyer, cost, title, use_delegate)` {#ccbtradeapi-open}

在可写运行时阶段打开游戏原生的交互式易货交易窗口。目前仅支持当前活跃玩家主角作为 `buyer`、指定 NPC 作为 `seller`，并可在易货天平上附带一笔非负的初始服务费用 `cost`。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为卖方商人的精确实时 NPC 句柄（`GameHandle`）。
    - `buyer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 作为买方的当前活跃玩家主角精确句柄（`GameHandle`）。
    - `cost`（<code>integer</code>）— 计入本次交易差额的非负附加服务费用整数（单位为美分 `cent`，`0` 表示普通自由易货）。
    - `title`（<code>string</code>）— 交易窗口顶部显示的交易标题字符串，长度不超过 4096 字节且不得包含 NUL 字节。
    - `use_delegate`（<code>boolean</code>，可选）— 是否通过 `seller:get_trade_delegate()` 解析对讲机或柜台代理商人进行交易；省略时默认为 `false`（直接与 `seller` 本人交易）。
- **返回值**
    - 返回 `CcbResult`；成功完成界面交互后，`value` 在玩家确认成交时为 `true`，玩家取消交易时为 `false`。

<!-- ccb-lua-function:CcbTradeApi.order_price -->
#### `ccb.services.trade.order_price(seller, buyer, item_type, count)` {#ccbtradeapi-order_price}

按原生 NPC 交易定价规则只读试算向某名 NPC 定制或订购一批指定类型物品原型所需的总价（单位为美分），不会锁定或扣除任何库存。建议在实际付款前紧邻重新询价，且付款后的实际物品交付仍需由 Lua 脚本通过物品栏接口显式完成。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供报价的卖方精确实时 NPC 句柄（`GameHandle`）。
    - `buyer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 询价买方的精确实时角色句柄（`GameHandle`，必须与 `seller` 是不同角色）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要询价的有效物品类型 ID（`GameId<item>`）。
    - `count`（<code>integer</code>）— 订购数量整数，范围 `1..1000000`（对于按充能计数的物品类型表示总充能数）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 表包含 `item`、`item_name`、`count`、`cost_cents`（正整数美分总价）和 `count_by_charges`；若计算出的原生价格非正或溢出则返回 `invalid_price` 错误。

<!-- ccb-lua-function:CcbTradeApi.pay -->
#### `ccb.services.trade.pay(seller, buyer, cost)` {#ccbtradeapi-pay}

让活跃玩家主角向指定 NPC 支付一笔服务费用（优先抵扣该 NPC 已有的欠款信用账本，余额不足时自动打开原生易货窗口用物资补足差额）。仅可在运行时可写阶段使用，不会隐式推断买方。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 收取费用的精确实时 NPC 句柄（`GameHandle`）。
    - `buyer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 支付费用的当前活跃玩家主角精确句柄（`GameHandle`）。
    - `cost`（<code>integer</code>）— 要支付的非负服务费用整数（单位为美分 `cent`）。
- **返回值**
    - 返回 `CcbResult`；成功完成交互后，`value` 在费用成功结清时为 `true`，玩家取消支付时为 `false`。

<!-- ccb-lua-function:CcbTradeApi.quote -->
#### `ccb.services.trade.quote(seller, buyer, lines, options)` {#ccbtradeapi-quote}

针对一组显式的精确物品转移行生成无副作用的权威交易报价快照，并签发一张受世代与回合寿命保护的 `TradeQuoteToken`。报价阶段绝不改动任何物品、现金、欠款或 NPC 好感，且严格禁止在同一报价中同时转移容器及其内部嵌套内容物，或重复引用同一物品 UID。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 卖方角色或 NPC 的精确实时句柄（`GameHandle`，买卖双方不可相同且至少一方须为 NPC）。
    - `buyer`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 买方角色或 NPC 的精确实时句柄（`GameHandle`）。
    - `lines`（<code>CcbTradeQuoteLineInput[]</code>）— 紧凑的交易明细行数组（`CcbTradeQuoteLineInput[]`，最多 256 行），每行须显式指定 `direction`（`'seller_to_buyer'` 或 `'buyer_to_seller'`）、精确 `item` 句柄、`quantity`（非充能物品必须为 `1`，按充能计数物品为 `1..当前充能数`）、`source_holder`（角色 `'inventory'`/`'worn'`/`'wielded'`/`'contained'`）与 `destination_holder`（角色 `'inventory'`）。
    - `options`（[<code>CcbTradeQuoteOptions</code>](#ccbtradequoteoptions)）— 必填 `CcbTradeQuoteOptions` 配置表，必须提供 `settlement = { strategy = 'cash'&#124;'npc_debt'&#124;'npc_allowance', currency = 'cash', allowance? = integer }`（其中 `'npc_allowance'` 仅限 NPC 卖给活跃主角的 1 件原生在售商品且满足 `price < owed + allowance`），并可选指定 `expiry_turns`（报价有效回合数，范围 `1..10000`，默认 `10` 回合）。
- **返回值**
    - 返回 `CcbResult`；报价校验通过时 `value` 为独立的 `CcbTradeQuoteSnapshot` 表（含 `token`、双向总价、净结算额、欠款/好感前后预览及逐行单价明细 `lines`）。

<!-- ccb-lua-function:CcbTradeApi.selling_offers -->
#### `ccb.services.trade.selling_offers(seller)` {#ccbtradeapi-selling_offers}

按原生商人售卖初始化逻辑（`npc_trading::init_selling`）完整列出指定 NPC 当前愿意出售的所有物品及其估价与精确源位置，不设分页截断。本查询不会预留或锁定物品；其中的 `source_holder`、`item` 与 `quantity` 可直接用于后续构造 `trade.quote` 的精确交易行。

- **参数**
    - `seller`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 要查询在售商品清单的精确实时 NPC 句柄（`GameHandle`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为按原生顺序排列的 `CcbSellingOffer[]` 紧凑数组（每项包含可直接传给 `quote` 的 `source_holder`、实时 `item` 句柄、`item_name`、整件转移量 `quantity`、原生估价 `price` 及计价用的 `count`/`charges`）。

### `ccb.services.item_categories` {#ccbitemcategoriesapi}

<!-- ccb-lua-class:CcbItemCategoriesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17386</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17386)

物品分类运行时刷新倍率服务模块，用于在游戏运行期间动态读取或批量调整现有原生物品分类（`item_category`）的战利品生成权重倍率。Mod 作者在实现动态物资稀缺度、世界事件调节特定类别物资掉落率或自定义生态难度时使用该模块。该模块专门负责运行时的动态倍率变更，与内容定义阶段的 `content.ItemCategoryDefinition` 构造器相互独立。

**函数与方法 (3):**

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rate -->
#### `ccb.services.item_categories.set_spawn_rate(id, rate)` {#ccbitemcategoriesapi-set_spawn_rate}

修改单个已注册物品分类在当前运行时的物品生成权重倍率。设为 `0` 可抑制该分类下的动态刷新，设为 `1` 表示标准默认倍率。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已存在的原生物品分类 ID（`GameId<item_category>`）。
    - `rate`（<code>number</code>）— 新的运行时生成倍率，必须为 `0..1000000` 闭区间内的有限数值。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbItemCategorySpawnRateResult`，包含 `id`、修改前倍率 `before`、修改后倍率 `after` 以及布尔值 `changed`。

<!-- ccb-lua-function:CcbItemCategoriesApi.set_spawn_rates -->
#### `ccb.services.item_categories.set_spawn_rates(updates)` {#ccbitemcategoriesapi-set_spawn_rates}

一次性原子校验并批量更新多个不重复物品分类的运行时生成倍率。在提交任何底层改动前会先完整校验所有条目（分类 ID 必须全部有效且互不重复），任一条目非法都会抛出异常并保证不产生部分写入。

- **参数**
    - `updates`（<code>CcbItemCategorySpawnRateOptions[]</code>）— 从下标 1 开始、长度在 `1..256` 之间且分类 ID 互不重复的 `CcbItemCategorySpawnRateOptions[]` 紧凑数组，每项包含 `id`（`GameId<item_category>`）和 `spawn_rate`（`0..1000000` 内的有限数值）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbItemCategorySpawnRateBatchResult`，包含按提交顺序排列的 `items`（`CcbItemCategorySpawnRateResult[]`）与已提交的分类数量 `count`。

<!-- ccb-lua-function:CcbItemCategoriesApi.spawn_rate -->
#### `ccb.services.item_categories.spawn_rate(id)` {#ccbitemcategoriesapi-spawn_rate}

读取指定物品分类当前生效的运行时物品生成倍率数值。

- **参数**
    - `id`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 已存在的原生物品分类 ID（`GameId<item_category>`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为该物品分类当前的运行时生成倍率浮点数（`number`）。

### `CcbInventoryApi` {#ccbinventoryapi}

<!-- ccb-lua-class:CcbInventoryApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17547</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17547)

查询、挑选和消耗角色背包物品的服务（支持弹出选择清单与按类型/数量扣减）。

**函数与方法 (34):**

<!-- ccb-lua-function:CcbInventoryApi.carried_items -->
#### `CcbInventoryApi.carried_items(character)` {#ccbinventoryapi-carried_items}

按引擎原生遍历顺序获取指定角色随身携带的全部物品句柄列表。结果涵盖角色当前手持的物理武器、身上穿戴的衣物护甲，以及各层容器口袋内嵌套存放的所有物品。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的实时 `GameHandle`（必须解析为存活且有效的 `Character` 实例）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为从 1 开始连续编号的 `GameHandle` 数组，按原生遍历顺序对应每件随身物品。

<!-- ccb-lua-function:CcbInventoryApi.category_count -->
#### `CcbInventoryApi.category_count(character, category)` {#ccbinventoryapi-category_count}

统计角色随身物品中属于指定物品分类的实例数量。判定时按每件物品自身的浅层分类（`get_category_shallow`）与目标分类比对，不因容器内装着其他类别的内容物而改变外层容器的分类归属。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 目标角色的实时 `GameHandle`。
    - `category`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要统计的目标物品分类 ID，类型为 `GameId<item_category>`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为非负整数，表示匹配该物品分类的随身物品实例总数。

<!-- ccb-lua-function:CcbInventoryApi.choose -->
#### `CcbInventoryApi.choose(character, candidates, title)` {#ccbinventoryapi-choose}

打开原生单选物品栏弹窗，让玩家从角色已持有的候选物品列表中挑选一件物品。仅可在允许修改物品的可写回调阶段运行，且所有候选句柄必须去重并确实归属于该角色，但函数本身不会消耗或移动所选物品。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发起选择的角色实时 `GameHandle`。
    - `candidates`（<code>GameHandle[]</code>）— 由 1 至 512 个互不重复的实时物品 `GameHandle` 组成的稠密数组，且每件物品都必须当前由 `character` 持有。
    - `title`（<code>string</code>，可选）— 可选的弹窗标题文本（1 至 512 字节且不含 NUL 字符）；省略时默认使用 `"Select an item."`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ accepted, cancelled, item, quantity }`：若玩家确认选择，则 `accepted = true`、`item` 为选中物品的 `GameHandle`、`quantity` 在按充能计数的物品上为非负充能数否则为 `1`；若玩家取消，则 `cancelled = true`、`item = nil` 且 `quantity = 0`。

<!-- ccb-lua-function:CcbInventoryApi.choose_many -->
#### `CcbInventoryApi.choose_many(character, candidates, title)` {#ccbinventoryapi-choose_many}

打开原生多选物品栏弹窗，允许玩家从角色已持有的候选物品列表中勾选一件或多件物品及对应数量。仅可在允许修改物品的可写回调阶段运行，候选句柄必须互不重复且均属于该角色。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 发起选择的角色实时 `GameHandle`。
    - `candidates`（<code>GameHandle[]</code>）— 由 1 至 512 个互不重复的实时物品 `GameHandle` 组成的稠密数组，所有物品均须由 `character` 持有。
    - `title`（<code>string</code>，可选）— 可选的弹窗标题文本（1 至 512 字节且不含 NUL 字符）；省略时默认使用 `"Select items."`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ accepted, cancelled, items, count }`，其中 `items` 是由 `{ item = GameHandle, quantity = integer }` 组成的稠密数组，`count` 为选中条目数（未选任何物品或取消时 `count = 0` 且 `cancelled = true`）。

<!-- ccb-lua-function:CcbInventoryApi.choose_many_map -->
#### `CcbInventoryApi.choose_many_map(character, candidates, options)` {#ccbinventoryapi-choose_many_map}

打开原生周围地面物品多选弹窗，允许从当前激活地图上的指定顶层地面物品候选中选择多项物品及数量。需要在可写回调阶段且存在激活地图时运行；若任一候选句柄并非顶层地图物品、已离开原记录坐标或超出当前现实泡泡边界，将直接抛出参数错误。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行查看与交互判定的角色实时 `GameHandle`。
    - `candidates`（<code>GameHandle[]</code>）— 由 1 至 512 个互不重复的顶层地面物品 `GameHandle`（作用域须为 `map`）组成的稠密数组。
    - `options`（[<code>CcbInventoryChoiceOptions</code>](#ccbinventorychoiceoptions)，可选）— 可选的配置表，实际支持 `title`（弹窗标题字符串，1 至 512 字节不含 NUL，默认 `"Select items."`）与 `accessible`（布尔值，默认 `true`，为真时要求目标格对角色可触及；传入其他未知键名会报错）；省略时采用上述默认值。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ accepted, cancelled, accessible, items, count }`，其中 `items` 为 `{ item = GameHandle, quantity = integer }` 数组，`count` 为实际选中的条目数。

<!-- ccb-lua-function:CcbInventoryApi.choose_map -->
#### `CcbInventoryApi.choose_map(character, candidates, options)` {#ccbinventoryapi-choose_map}

打开原生周围地面物品单选弹窗，从当前激活地图上的指定顶层地面物品候选中挑选一件物品。需要在可写回调阶段且存在激活地图时运行；所有候选物品必须仍位于各自句柄记录的地图格上。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 执行查看与交互判定的角色实时 `GameHandle`。
    - `candidates`（<code>GameHandle[]</code>）— 由 1 至 512 个互不重复的顶层地面物品 `GameHandle`（作用域须为 `map`）组成的稠密数组。
    - `options`（[<code>CcbInventoryChoiceOptions</code>](#ccbinventorychoiceoptions)，可选）— 可选的配置表，实际支持 `title`（弹窗标题字符串，1 至 512 字节不含 NUL，默认 `"Select an item."`）与 `accessible`（布尔值，默认 `true`，控制是否限制为角色可触及位置；传入其他未知键名会报错）；省略时采用上述默认值。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ accepted, cancelled, accessible, item, quantity }`：选中时 `item` 为对应 `GameHandle`、`quantity` 为充能数（按充能计数的物品）或 `1`；取消时 `item = nil` 且 `quantity = 0`。

<!-- ccb-lua-function:CcbInventoryApi.consume -->
#### `CcbInventoryApi.consume(character, item_type, count, charges)` {#ccbinventoryapi-consume}

带前置库存校验地从角色物品栏中扣除指定类型的物品实例或充能，并刷新角色的制作物品缓存。当 `charges` 为 0（或省略）且目标物品类型本身按充能计数（`count_by_charges`）时，`count` 会自动折算为要扣除的充能数；若角色持有的数量或充能不足，则不做任何部分扣除，直接返回错误码 `insufficient_items` 或 `insufficient_charges`，且不会弹出缺失提示窗。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被扣除物品的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要消耗的物品类型 ID，类型为有效的 `GameId<item>`。
    - `count`（<code>integer</code>，可选）— 可选的非负物品实例扣除数量（`0..1000000000`）；省略时默认为 `0`，但 `count` 与 `charges` 不能同时为 `0`。
    - `charges`（<code>integer</code>，可选）— 可选的非负充能扣除数量（`0..1000000000`）；省略时默认为 `0`，且不能与 `count` 同时为 `0`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ id, count, charges, item_fragments, charge_fragments }`，记录折算后的实际扣除个数/充能数及被移除的物品/充能分片数量；库存不足时 `ok = false`。

<!-- ccb-lua-function:CcbInventoryApi.consume_by_type -->
#### `CcbInventoryApi.consume_by_type(character, item_type, count, charges)` {#ccbinventoryapi-consume_by_type}

按原生对话效果（`u_consume_item` / `npc_consume_item`）的兼容语义消耗角色持有的指定类型物品或工具充能。与 `consume` 不同，本函数通过原生对话 `talker` 检索（充能可来自工具内部），未知物品 ID 会走原生未定义物品模板逻辑；当充能分支未满足时仍可能落入数量分支，而最终未能匹配时会弹出原生的缺失物品提示窗，同时令服务本身保持 `ok = true` 并以 `value.matched = false` 报告未匹配。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被消耗物品的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 目标物品类型 ID，类型为 `GameId<item>`。
    - `count`（<code>integer</code>）— 原生 32 位有符号整数范围内的物品数量（`0` 与负数均保留原生行为；当 `charges == 0` 且物品按充能计数时自动转为充能数）。
    - `charges`（<code>integer</code>）— 原生 32 位有符号整数范围内的充能数量（匹配的充能可来自装填了该弹药/能源的工具）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbInventoryConsumeByTypeResult` 表 `{ id, count, charges, matched }`，其中 `matched` 表示原生数量或充能分支是否匹配（请求数量为 0 时即使未改动库存也可能为 `true`）。

<!-- ccb-lua-function:CcbInventoryApi.consume_dialogue_sum -->
#### `CcbInventoryApi.consume_dialogue_sum(alpha, beta, participant, entries)` {#ccbinventoryapi-consume_dialogue_sum}

按原生对话加权合计消耗（`u_consume_item_sum` / `npc_consume_item_sum`）规则，从目标对话参与者的归属物资池中按比例递增扣除多种替代物品。扫描范围将角色递归背包、周围可拾取地面物品与已加载载具货舱合并为同一个无序候选集（仅限归属于该角色的物品），按 `entries` 顺序累加共享完成度 `coverage` 直至达到 `1.0`；整件移除时会将容器内容物倾倒在原地并使旧句柄失效，按充能计数的堆叠则直接原地扣减充能，且中途完成度不足 `1.0` 时不会回滚已执行的扣减。

- **参数**
    - `alpha`（<code>GameHandle|nil</code>）— 对话发起方（通常为玩家角色）的实时 `GameHandle`；若当前上下文无发起方则传 `nil`（但 `alpha` 与 `beta` 至少须提供一个有效角色）。
    - `beta`（<code>GameHandle|nil</code>）— 对话目标方（通常为 NPC）的实时 `GameHandle`；若当前上下文无目标方则传 `nil`。
    - `participant`（<code>CcbInventoryDialogueParticipant</code>）— 请求执行扣除的原生对话角色槽位，取值为 `'alpha'` 或 `'beta'`；若所指槽位为 `nil`，会自动回退到另一方非空角色句柄。
    - `entries`（<code>CcbInventoryConsumeSumEntry[]</code>）— 有序稠密加权条目数组（允许空数组 `{}`，最多 128 项），每项为 `{ item = GameId<item>, amount = number }`，其中 `amount` 为 `(0, 1000000000]` 内的有限正数（代表独自凑满 100% 所需的数量），未注册的 `GameId<item>` 会被视作无匹配跳过。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbInventoryConsumeDialogueSumValue` 表 `{ coverage, fulfilled, changed, removed_items, modified_charge_stacks }`，其中 `fulfilled` 表示共享完成度 `coverage` 是否达到至少 `1`。

<!-- ccb-lua-function:CcbInventoryApi.consume_sum -->
#### `CcbInventoryApi.consume_sum(character, entries)` {#ccbinventoryapi-consume_sum}

在角色的制作可用物品栏（`crafting_inventory`）范围内，按给定的加权替代清单依次扣除物品直至总完成度达到 100%。每项条目按剩余缺口向上取整计算需扣数量并累加完成度比例；扣除过程是增量提交的，若遍历完所有条目后总完成度仍不足 `1.0`，已扣除的物品不会回滚。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被消耗制作物资的角色实时 `GameHandle`。
    - `entries`（<code>table</code>）— 由 1 至 128 个加权条目组成的稠密数组，每项为 `{ item = GameId<item>, amount = number }`，其中 `item` 必须为已注册的有效物品 ID，`amount` 为 `(0, 1000000000]` 内的有限正数。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ fulfilled, coverage, consumed }`，其中 `fulfilled` 表示完成度是否达到 `1.0`，`coverage` 为封顶至 `1.0` 的完成度数值，`consumed` 为实际发生扣除的 `{ item, available, consumed, fragments }` 明细数组。

<!-- ccb-lua-function:CcbInventoryApi.contains -->
#### `CcbInventoryApi.contains(character, item)` {#ccbinventoryapi-contains}

判断指定角色当前是否持有某一个精确的物品实例（对应原生 `Character::has_item`）。检查范围涵盖角色当前手持物品、穿戴装备以及任意嵌套深度的容器内部。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查的角色实时 `GameHandle`。
    - `item`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待确认归属的精确物品实例实时 `GameHandle`；若该句柄已过期失效，函数会返回常规句柄错误结果。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，该精确物品实例位于角色身上时为 `true`，否则为 `false`。

<!-- ccb-lua-function:CcbInventoryApi.give -->
#### `CcbInventoryApi.give(character, item_type, quantity, options)` {#ccbinventoryapi-give}

直接创建新物品并尝试塞入角色背包口袋（`Character::i_add`），不会在装不下时把多余物品丢到地面。对于非充能计数的物品（且未指定外层 `container`），单次最多创建 100 个实例；一旦角色背包容量或负重无法继续收纳便立即停止后续生成，并在返回结果中分别记录已入包数量与被拒收数量。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收物品的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要发放的物品类型 ID，类型为有效的 `GameId<item>`。
    - `quantity`（<code>integer</code>）— 正整数发放数量（`1..1000000000`；按充能计数或装入 `container` 时作为充能数，否则作为实例个数且上限为 `100`）。
    - `options`（[<code>CcbInventoryGiveOptions</code>](#ccbinventorygiveoptions)，可选）— 可选的生成配置表，实际支持 `container`（`GameId<item>`，创建一个该类型的容器并将 `quantity` 充能的内容物装入其容器口袋后再交付）和 `flags`（由 1 至 128 个 `GameId<json_flag>` 组成的稠密数组，赋予生成出的物品；传入其他未知键名会报错）；省略时不包裹额外容器也不附加额外标签。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ id, requested, added, rejected, count_by_charges, instances, items, contained }`，其中 `items` 为已成功入包的 `{ handle, holder, uid, id, name, location, depth, parent_uid? }` 列表。

<!-- ccb-lua-function:CcbInventoryApi.give_group -->
#### `CcbInventoryApi.give_group(character, group, options)` {#ccbinventoryapi-give_group}

对指定物品组（`item_group`）执行一次原生随机抽样，并将抽出的物品逐件尝试直接放入角色背包（不回退掉落到地面）。若该物品组单次抽出的顶层物品超过 256 件，会直接返回 `result_limit` 错误且不修改背包；入包过程中遇到首个装不下的物品即停止后续放入。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收抽样物品的角色实时 `GameHandle`。
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要抽样的物品组 ID，类型为有效的 `GameId<item_group>`。
    - `options`（[<code>CcbInventoryGiveOptions</code>](#ccbinventorygiveoptions)，可选）— 可选的生成配置表，仅支持 `flags`（由 1 至 128 个 `GameId<json_flag>` 组成的稠密数组，附加给抽出的每件顶层物品；因物品组自带容器结构，此处传入 `container` 会报错）；省略时不附加额外标签。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ group, generated, added, rejected, items }`，记录抽样总数、成功入包数、因背包不足未放入的数量以及入包物品明细数组。

<!-- ccb-lua-function:CcbInventoryApi.hand_in -->
#### `CcbInventoryApi.hand_in(character, recipient, item_type, count, charges)` {#ccbinventoryapi-hand_in}

执行任务上交式的物品扣除：校验接收方角色有效后，按与 `consume` 相同的前置校验规则从交出方角色身上移除指定物品或充能，并生成一条本地化交付提示文本。注意本函数仅从 `character` 身上消耗并销毁对应物资（不会把物品实例塞进 `recipient` 的背包；若需实际转移物品所有权与实体，请改用 `transfer_by_type`）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 交出物品的角色实时 `GameHandle`。
    - `recipient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 名义上接收上交物品的目标角色实时 `GameHandle`（用于校验存活状态及拼接提示文本中的姓名）。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要上交的物品类型 ID，类型为有效的 `GameId<item>`。
    - `count`（<code>integer</code>，可选）— 可选的非负物品实例数量（`0..1000000000`）；省略时默认为 `0`，但不能与 `charges` 同时为 `0`。
    - `charges`（<code>integer</code>，可选）— 可选的非负充能数量（`0..1000000000`）；省略时默认为 `0`，但不能与 `count` 同时为 `0`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ id, count, charges, item_fragments, charge_fragments, notice }`，其中 `notice` 为格式化后的交付提示字符串；库存不足时返回 `insufficient_items` 或 `insufficient_charges` 错误。

<!-- ccb-lua-function:CcbInventoryApi.has_item_flag -->
#### `CcbInventoryApi.has_item_flag(character, flag)` {#ccbinventoryapi-has_item_flag}

检查角色随身持有、穿戴或手持的任意物品是否带有指定的运行时生效标签（`Character::has_item_with_flag`）。与 `has_item_type_flag` 不同，本函数会综合考量物品实例动态附加的标签、改装件与故障带来的有效标签。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查的角色实时 `GameHandle`。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要匹配的 JSON 标签 ID，类型为有效的 `GameId<json_flag>`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，存在至少一件带该有效标签的随身物品时为 `true`。

<!-- ccb-lua-function:CcbInventoryApi.has_item_type_flag -->
#### `CcbInventoryApi.has_item_type_flag(character, flag)` {#ccbinventoryapi-has_item_type_flag}

按原生对话条件（`u_has_item_with_flag` / `npc_has_item_with_flag`）的缓存语义，检查角色是否携带有静态原型定义了指定标签的物品。仅检查物品类型定义上声明的静态标签，忽略单个物品实例后天附加的动态标签；若传入语法合法但未注册的标签 ID，将保持原生缓存行为（视同无过滤）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查的角色实时 `GameHandle`。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要检测的物品原型标签 ID，类型为 `GameId<json_flag>`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，匹配原生类型标签缓存条件时为 `true`。

<!-- ccb-lua-function:CcbInventoryApi.has_items -->
#### `CcbInventoryApi.has_items(character, item_type, count, charges)` {#ccbinventoryapi-has_items}

按原生对话条件（`u_has_items` / `npc_has_items`）的数量与充能规则，判断角色是否持有足够数量或充能的指定类型物品。充能查询包含装在工具内部的充能；当 `charges == 0` 且该物品按充能计数时，会自动将 `count` 当作所需充能数进行核验。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要核验的物品类型 ID，类型为有效的 `GameId<item>`。
    - `count`（<code>integer</code>）— 非负整数所需物品实例数（`0..1000000000`）。
    - `charges`（<code>integer</code>）— 非负整数所需充能数（`0..1000000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，角色满足所请求的物品与充能条件时为 `true`。

<!-- ccb-lua-function:CcbInventoryApi.has_items_sum -->
#### `CcbInventoryApi.has_items_sum(character, entries)` {#ccbinventoryapi-has_items_sum}

判断角色的制作可用物品栏（含周围拾取范围）加上当前地图内归属于角色阵营的所有已加载载具货舱，能否按加权比例凑齐给定清单。对每个条目取 `max(实例数, 充能数) / amount` 累加总完成度，一旦累计值达到或超过 `1.0` 即判定为满足；需要当前存在激活的游戏地图。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待统计制作库存与同阵营载具货舱的角色实时 `GameHandle`。
    - `entries`（<code>CcbInventorySumEntry[]</code>）— 由 1 至 128 个 `CcbInventorySumEntry`（`{ item = GameId<item>, amount = number }`）组成的稠密数组，其中 `item` 须为有效物品 ID，`amount` 为 `(0, 1000000000]` 内的有限正数。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，加权总完成度达到 `1.0` 及以上时为 `true`。

<!-- ccb-lua-function:CcbInventoryApi.has_software -->
#### `CcbInventoryApi.has_software(character, software, minimum_charges, device)` {#ccbinventoryapi-has_software}

检查角色随身携带的电子设备或存储介质中是否存有指定的软件物品，并可选核验宿主设备的最低剩余电量与设备型号。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查的角色实时 `GameHandle`。
    - `software`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查找的软件物品类型 ID，类型为有效的 `GameId<item>`。
    - `minimum_charges`（<code>integer</code>，可选）— 可选的宿主设备最低剩余电量/充能要求（`0..INT_MAX`）；省略时默认为 `0`（不要求剩余电量）。
    - `device`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的宿主电子设备物品类型 ID（`GameId<item>`）；省略时允许任意存有该软件的设备匹配。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，找到满足电量与设备限制的对应软件时为 `true`。

<!-- ccb-lua-function:CcbInventoryApi.has_stolen_from -->
#### `CcbInventoryApi.has_stolen_from(holder, owner)` {#ccbinventoryapi-has_stolen_from}

按原生失窃物品判定条件扫描持有者身上的全部物品，检查其中是否存在曾归属于指定物主角色阵营的物品。底层对每件物品执行 `is_old_owner(owner, true)`，因此没有记录旧物主阵营的物品也会像原生对话条件那样被判定为匹配。

- **参数**
    - `holder`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被搜查随身物品的角色实时 `GameHandle`。
    - `owner`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 用于比对物品旧物主身份的目标角色实时 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，搜出符合原生旧物主判定条件的物品时为 `true`。

<!-- ccb-lua-function:CcbInventoryApi.has_type -->
#### `CcbInventoryApi.has_type(character, item_type)` {#ccbinventoryapi-has_type}

快速判断角色当前是否携带有至少 1 件指定类型的物品，或拥有大于 0 的该类型充能（包含工具内的充能）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要查找的物品类型 ID，类型为有效的 `GameId<item>`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，持有该物品实例或正数充能时为 `true`。

<!-- ccb-lua-function:CcbInventoryApi.has_worn_flag -->
#### `CcbInventoryApi.has_worn_flag(character, flag, body_part)` {#ccbinventoryapi-has_worn_flag}

检查角色当前穿戴在身上的衣物或护甲中是否有带指定标签的装备，并可限定只检查覆盖特定身体部位的穿戴物。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查的角色实时 `GameHandle`。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要检测的穿戴物 JSON 标签 ID，类型为有效的 `GameId<json_flag>`。
    - `body_part`（[<code>GameId</code>](entrypoint-and-core.md#gameid)，可选）— 可选的身体部位 ID（`GameId<body_part>`）；传入时仅检查覆盖该身体部位的已穿戴物品，省略时检查全身所有穿戴物。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，存在符合条件的已穿戴装备时为 `true`。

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

收集角色当前已穿戴或正手持且带有指定标签的所有物品的辐照度（`irradiation`），并按指定聚合方式汇总计算。仅统计处于穿戴或手持状态的匹配物品，单纯放在背包口袋内但未穿戴/未手持的物品不计入统计。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查的角色实时 `GameHandle`。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 用于筛选穿戴/手持物品的标签 ID，类型为有效的 `GameId<json_flag>`。
    - `aggregate`（<code>&#x27;first&#x27;|&#x27;last&#x27;|&#x27;min&#x27;|&#x27;max&#x27;|&#x27;sum&#x27;|&#x27;average&#x27;</code>，可选）— 可选的聚合计算方式，取值为 `'first'`、`'last'`、`'min'`、`'max'`、`'sum'` 或 `'average'`；省略时默认使用 `'min'`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ value, count, aggregate }`，分别表示聚合后的辐照度整数值、参与统计的装备件数以及实际生效的聚合方式名称。

<!-- ccb-lua-function:CcbInventoryApi.items_of_type -->
#### `CcbInventoryApi.items_of_type(character, item_type, shuffle)` {#ccbinventoryapi-items_of_type}

捕获角色随身物品（含手持、穿戴与容器嵌套物品）中所有类型精确等于 `item_type` 的实时物品句柄。默认按原生遍历顺序只读返回；当 `shuffle` 设为 `true` 时会使用世界共享随机数发生器打乱顺序，此时必须在允许修改物品的可写回调中执行。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检索的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要精确匹配的物品类型 ID，类型为有效的 `GameId<item>`。
    - `shuffle`（<code>boolean</code>，可选）— 可选布尔值，是否使用世界共享 RNG 随机打乱匹配列表（会推进随机数状态，要求可写回调）；省略时默认为 `false`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为由匹配的实时物品 `GameHandle` 组成的稠密数组。

<!-- ccb-lua-function:CcbInventoryApi.items_with_flag -->
#### `CcbInventoryApi.items_with_flag(character, flag)` {#ccbinventoryapi-items_with_flag}

按引擎原生遍历顺序捕获角色随身物品（含手持、穿戴与嵌套物品）中所有带有指定有效标签的实时物品句柄。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检索的角色实时 `GameHandle`。
    - `flag`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要筛选的 JSON 标签 ID，类型为有效的 `GameId<json_flag>`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为由带该标签的实时物品 `GameHandle` 组成的稠密数组。

<!-- ccb-lua-function:CcbInventoryApi.receive_group -->
#### `CcbInventoryApi.receive_group(character, group, options)` {#ccbinventoryapi-receive_group}

从指定物品组（`item_group`）随机生成一批物品，并通过原生 `i_add_or_drop` 交付给角色：背包放不下时会自动掉落在角色脚下地面。保留物品的 `PRESERVE_SPAWN_LOC` 生成位置记录，并在完成后刷新角色的制作库存缓存。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收物品组的角色实时 `GameHandle`。
    - `group`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要生成并交付的物品组 ID，类型为有效的 `GameId<item_group>`。
    - `options`（[<code>CcbInventoryReceiptOptions</code>](#ccbinventoryreceiptoptions)，可选）— 可选的 `CcbInventoryReceiptOptions` 配置表，此处仅支持 `force_equip`（布尔值，默认 `false`；设为 `true` 时先尝试穿戴或手持，失败再退回入包或掉落地面；不支持 `container` 字段）；省略时仅尝试入包或掉落。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ id, attempted_instances, accepted_instances }`，记录物品组 ID、尝试交付件数与成功接收件数。

<!-- ccb-lua-function:CcbInventoryApi.receive_item -->
#### `CcbInventoryApi.receive_item(character, item_type, quantity, options)` {#ccbinventoryapi-receive_item}

创建默认状态的指定物品并通过原生 `i_add_or_drop` 交付给角色（装不下时自动掉落在脚下地面）。非充能计数的枪械/工具会自动装填默认弹药，带 `PRESERVE_SPAWN_LOC` 的物品会记录角色当前绝对坐标；按充能计数的物品或指定了 `options.container` 时会将 `quantity` 用作充能数。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收物品的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要创建并交付的物品类型 ID，类型为有效的 `GameId<item>`。
    - `quantity`（<code>integer</code>）— 原生 32 位有符号整数范围内的数量（按充能计数或装入容器时作为充能数；按个数计数时作为循环生成次数，`<= 0` 则不生成实例）。
    - `options`（[<code>CcbInventoryReceiptOptions</code>](#ccbinventoryreceiptoptions)，可选）— 可选的 `CcbInventoryReceiptOptions` 配置表：支持 `force_equip`（布尔值，默认 `false`，设为 `true` 时优先尝试穿戴/手持）与 `container`（`GameId<item>`，创建一个该类型的容器并将 `quantity` 充能的物品装入后再交付）；省略时直接按默认入包/掉落规则交付。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ id, name, attempted_instances, accepted_instances }`，其中 `name` 为所生成物品或外层容器的本地化显示名称。

<!-- ccb-lua-function:CcbInventoryApi.remove_type -->
#### `CcbInventoryApi.remove_type(character, item_type)` {#ccbinventoryapi-remove_type}

递归遍历角色全身（包含背包、已穿戴护甲、当前手持武器及所有嵌套容器内部），彻底移除所有类型等于 `item_type` 的物品并使它们的旧 `GameHandle` 失效。若传入未注册的物品 ID，则不会匹配任何物品且移除计数为 `0`。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 被清理物品的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要全部移除的物品类型 ID，类型为 `GameId<item>`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ id, removed }`，其中 `removed` 为被移除的顶层匹配物品总数。

<!-- ccb-lua-function:CcbInventoryApi.resources -->
#### `CcbInventoryApi.resources(character, item_type, quantity)` {#ccbinventoryapi-resources}

一次性只读查询角色针对某种物品的持有实例数、总充能数，以及是否满足指定阈值数量下的实例、充能、制作工具与制作材料条件。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待查询库存资源的角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要统计的物品类型 ID，类型为有效的 `GameId<item>`。
    - `quantity`（<code>integer</code>）— 用于判定各项布尔达标条件的非负需求数量（`0..1000000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为表 `{ id, quantity, amount, charges, has_amount, has_charges, has_tools, has_components }`，汇总实际持有量与四类库存条件判定结果。

<!-- ccb-lua-function:CcbInventoryApi.transfer_by_type -->
#### `CcbInventoryApi.transfer_by_type(character, recipient, item_type, count)` {#ccbinventoryapi-transfer_by_type}

按物品类型从源角色身上取出指定数量的充能或物品实例，将所有权变更为接收方角色所属阵营后放入接收方背包。按充能计数的物品会优先尝试按充能转移，不足时再回退到按实例数量检查；若源角色库存不足，不会改动双方背包，函数依然返回 `ok = true` 并以 `value.matched = false` 表示库存不足（若库存充足但接收方角色没有任何所属阵营，则返回 `missing_faction` 错误）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 提供物品的源角色实时 `GameHandle`。
    - `recipient`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 接收物品并赋予其阵营所有权的目标角色实时 `GameHandle`。
    - `item_type`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 要移交的物品类型 ID，类型为有效的 `GameId<item>`。
    - `count`（<code>integer</code>）— 要移交的正整数数量（`1..1000000000`）。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为 `CcbInventoryTransferByTypeResult` 表 `{ id, count, matched, kind, fragments, notice }`，其中 `kind` 为 `'charges'`、`'items'` 或 `'none'`，`notice` 为格式化后的移交或缺失提示文本。

<!-- ccb-lua-function:CcbInventoryApi.weapon_state -->
#### `CcbInventoryApi.weapon_state(character)` {#ccbinventoryapi-weapon_state}

只读探查角色当前的手持武器状态，不更改任何装备状态。会同时检查角色是否处于持武攻击状态（`armed`）、当前武器能否收纳（`can_stow`，综合判断武器型生化插件能否关闭或背包剩余容积能否装下；空手时恒为 `false`）以及能否丢弃（`can_drop`，带有 `NO_UNWIELD` 标签或空手时为 `false`）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待查询武器状态的角色实时 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为独立的 `CcbInventoryWeaponState` 表 `{ armed, can_stow, can_drop, id?, uid? }`（持有物品时附带其 `GameId<item>` 与实例 `uid`）。

<!-- ccb-lua-function:CcbInventoryApi.wielded_matches -->
#### `CcbInventoryApi.wielded_matches(character, criterion)` {#ccbinventoryapi-wielded_matches}

检查角色当前手持的物品是否符合给定的单一判定准则；若角色当前未手持任何物品则直接返回 `false`。准则的匹配维度由传入 `GameId` 的具体种类自动决定：支持标签、武器分类、所用技能（枪械取射击技能，其他取近战技能）、兼容弹药类型以及构成材质（材质占比大于 0 即匹配）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待检查手持物的角色实时 `GameHandle`。
    - `criterion`（[<code>GameId</code>](entrypoint-and-core.md#gameid)）— 有效的判定准则 `GameId`，其种类必须为 `json_flag`、`weapon_category`、`skill`、`ammunition` 或 `material` 之一。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为布尔值，当前手持物品满足该准则时为 `true`。

<!-- ccb-lua-function:CcbInventoryApi.worn_items -->
#### `CcbInventoryApi.worn_items(character)` {#ccbinventoryapi-worn_items}

按引擎原生遍历顺序捕获角色当前直接穿戴在身上的全部衣物与护甲句柄（不包含这些穿戴物口袋里面存放的内容物）。

- **参数**
    - `character`（[<code>GameHandle</code>](entrypoint-and-core.md#gamehandle)）— 待获取穿戴列表的角色实时 `GameHandle`。
- **返回值**
    - 返回 `CcbResult`；成功时 `value` 为由所有直接穿戴物品的实时 `GameHandle` 组成的稠密数组。

## 参数与返回值结构表 (54)

#### `CcbRecipesApi` {#ccbrecipesapi}

<!-- ccb-lua-class:CcbRecipesApi -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19783</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19783)

配方相关接口集合。

#### `CcbBoundedItemList` {#ccbboundeditemlist}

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

#### `CcbCraftingStartResult` {#ccbcraftingstartresult}

<!-- ccb-lua-class:CcbCraftingStartResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19793</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19793) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 制作开始的返回结果表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbCraftingStartValue</code>](#ccbcraftingstartvalue) | 操作成功时返回的具体结果数据。 |

#### `CcbCraftingStartValue` {#ccbcraftingstartvalue}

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

#### `CcbEquipmentDisplacedItem` {#ccbequipmentdisplaceditem}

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

#### `CcbEquipmentError` {#ccbequipmenterror}

<!-- ccb-lua-class:CcbEquipmentError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17819</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17819) · **继承:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

用于描述装备错误的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>code</code> | <code>CcbEquipmentErrorCode</code> | 机器可识别的错误代码或状态代码。 |

#### `CcbEquipmentResult` {#ccbequipmentresult}

<!-- ccb-lua-class:CcbEquipmentResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17842</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17842) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 装备的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEquipmentValue</code>](#ccbequipmentvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbEquipmentError</code>](#ccbequipmenterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbEquipmentStowResult` {#ccbequipmentstowresult}

<!-- ccb-lua-class:CcbEquipmentStowResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17851</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17851) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 装备收起的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbEquipmentStowValue</code>](#ccbequipmentstowvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbEquipmentError</code>](#ccbequipmenterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbEquipmentStowValue` {#ccbequipmentstowvalue}

<!-- ccb-lua-class:CcbEquipmentStowValue -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17846</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17846)

用于描述装备收起值的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>invoked</code> | <code>true</code> | 对应`invoked`的配置项。 |
| <code>path</code> | <code>CcbEquipmentStowPath</code> | 对应路径的配置项。 |
| <code>bionic_deactivated?</code> | <code>boolean</code> | 是否开启仿生插件 deactivated。 |

#### `CcbEquipmentValue` {#ccbequipmentvalue}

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

#### `CcbInventoryChoiceOptions` {#ccbinventorychoiceoptions}

<!-- ccb-lua-class:CcbInventoryChoiceOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:476</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L476)

配置ccb 背包选项时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>title?</code> | <code>string</code> | 标题的名称或 ID。 |
| <code>allow_cancel?</code> | <code>boolean</code> | 控制允许取消。 |

#### `CcbInventoryConsumeByTypeResult` {#ccbinventoryconsumebytyperesult}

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

#### `CcbInventoryConsumeSumEntry` {#ccbinventoryconsumesumentry}

<!-- ccb-lua-class:CcbInventoryConsumeSumEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17550</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17550)

用于描述背包消耗合计条目的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 物品的游戏 ID。 |
| <code>amount</code> | <code>number</code> | 数量或变化量。 |

#### `CcbInventoryGiveOptions` {#ccbinventorygiveoptions}

<!-- ccb-lua-class:CcbInventoryGiveOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:480</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L480)

配置ccb 背包给予时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>birthday?</code> | [<code>TimePoint</code>](entrypoint-and-core.md#timepoint) | `birthday`的游戏时刻。 |
| <code>charges?</code> | <code>integer</code> | 充能次数（数值）。 |

#### `CcbInventoryReceiptOptions` {#ccbinventoryreceiptoptions}

<!-- ccb-lua-class:CcbInventoryReceiptOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17710</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17710)

配置ccb 背包 receipt时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force_equip?</code> | <code>boolean</code> | 是否开启强制装备。 |
| <code>container?</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 容器的游戏 ID。 |

#### `CcbInventorySumEntry` {#ccbinventorysumentry}

<!-- ccb-lua-class:CcbInventorySumEntry -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17639</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17639)

用于描述背包合计条目的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>item</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 物品的游戏 ID。 |
| <code>amount</code> | <code>number</code> | 数量或变化量。 |

#### `CcbInventoryTransferByTypeResult` {#ccbinventorytransferbytyperesult}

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

#### `CcbInventoryWeaponState` {#ccbinventoryweaponstate}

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

#### `CcbItemActivationOptions` {#ccbitemactivationoptions}

<!-- ccb-lua-class:CcbItemActivationOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17327</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17327)

配置ccb 物品激活时传入的选项表。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>target</code> | [<code>TripointCoord</code>](entrypoint-and-core.md#tripointcoord) | 目标的地图坐标。 |

#### `CcbItemActivationResult` {#ccbitemactivationresult}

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

#### `CcbItemActivityResult` {#ccbitemactivityresult}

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

#### `CcbItemCategorySpawnRateBatchResult` {#ccbitemcategoryspawnratebatchresult}

<!-- ccb-lua-class:CcbItemCategorySpawnRateBatchResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17382</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17382)

ccb 物品分类生成倍率批量的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>items</code> | <code>CcbItemCategorySpawnRateResult[]</code> | 当前页返回的结果数组。 |
| <code>count</code> | <code>integer</code> | 数量。 |

#### `CcbItemCategorySpawnRateOptions` {#ccbitemcategoryspawnrateoptions}

<!-- ccb-lua-class:CcbItemCategorySpawnRateOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17372</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17372)

配置ccb 物品分类生成倍率时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>id</code> | [<code>GameId</code>](entrypoint-and-core.md#gameid) | 唯一标识 ID。 |
| <code>spawn_rate</code> | <code>number</code> | 生成倍率的数值。 |

#### `CcbItemCategorySpawnRateResult` {#ccbitemcategoryspawnrateresult}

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

#### `CcbItemFaultOptions` {#ccbitemfaultoptions}

<!-- ccb-lua-class:CcbItemFaultOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17365</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17365)

配置ccb 物品故障时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>force?</code> | <code>boolean</code> | 是否开启强制。 |
| <code>message?</code> | <code>boolean</code> | 面向读者的说明文字。 |
| <code>holder?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | 持有者的临时句柄。 |

#### `CcbItemHolder` {#ccbitemholder}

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

#### `CcbItemPageContinuation` {#ccbitempagecontinuation}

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

#### `CcbItemPageEntry` {#ccbitempageentry}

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

#### `CcbItemPageResult` {#ccbitempageresult}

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

#### `CcbItemRelocationValue` {#ccbitemrelocationvalue}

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

#### `CcbItemTransferResult` {#ccbitemtransferresult}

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

#### `CcbItemTransformOptions` {#ccbitemtransformoptions}

<!-- ccb-lua-class:CcbItemTransformOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17315</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17315)

配置ccb 物品变形时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>carrier?</code> | [<code>GameHandle</code>](entrypoint-and-core.md#gamehandle) | `carrier`的临时句柄。 |
| <code>active?</code> | <code>boolean</code> | 当前是否处于启用状态。 |
| <code>browsed?</code> | <code>boolean</code> | 是否开启`browsed`。 |

#### `CcbItemTransformResult` {#ccbitemtransformresult}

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

#### `CcbItemUpdateOptions` {#ccbitemupdateoptions}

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

#### `CcbPickupAtOptions` {#ccbpickupatoptions}

<!-- ccb-lua-class:CcbPickupAtOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17344</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17344)

配置ccb 拾取位置时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>extra_moves_per_item?</code> | <code>integer</code> | 额外耗时 per 物品的数值。 |
| <code>max_volume_ml?</code> | <code>number</code> | 最大体积毫升的数值。 |
| <code>max_mass_g?</code> | <code>number</code> | 最大重量 g的数值。 |

#### `CcbPickupAtResult` {#ccbpickupatresult}

<!-- ccb-lua-class:CcbPickupAtResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:17349</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L17349)

ccb 拾取位置的返回结果表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>scheduled</code> | <code>boolean</code> | 是否开启`scheduled`。 |
| <code>selected_count</code> | <code>integer</code> | 选中的数量（数值）。 |
| <code>activity</code> | <code>table&lt;string, any&gt;</code> | 活动键值表。 |

#### `CcbPlatformRecipeCategoryForget` {#ccbplatformrecipecategoryforget}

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

#### `CcbRecipePage` {#ccbrecipepage}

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

#### `CcbRecipeQueryOptions` {#ccbrecipequeryoptions}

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

#### `CcbRequirementQueryOptions` {#ccbrequirementqueryoptions}

<!-- ccb-lua-class:CcbRequirementQueryOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:19778</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L19778)

配置ccb 材料需求查询时传入的选项表。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>offset?</code> | <code>integer</code> | 偏移的数值。 |
| <code>limit?</code> | <code>integer</code> | 本次查询允许返回的最大条数。 |
| <code>batch?</code> | <code>integer</code> | 批量（数值）。 |

#### `CcbTradeAllowanceSettlement` {#ccbtradeallowancesettlement}

<!-- ccb-lua-class:CcbTradeAllowanceSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18469</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18469)

用于描述交易 allowance settlement的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_allowance&#x27;</code> | 对应策略的配置项。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 对应货币的配置项。 |

#### `CcbTradeCommitError` {#ccbtradecommiterror}

<!-- ccb-lua-class:CcbTradeCommitError -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18598</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18598) · **继承:** [<code>CcbPlatformResultError</code>](entrypoint-and-core.md#ccbplatformresulterror)

用于描述交易提交错误的平台接口或数据结构。

**字段 (1):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>code</code> | <code>CcbTradeCommitErrorCode</code> | 机器可识别的错误代码或状态代码。 |

#### `CcbTradeCommitLineResult` {#ccbtradecommitlineresult}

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

#### `CcbTradeCommitResult` {#ccbtradecommitresult}

<!-- ccb-lua-class:CcbTradeCommitResult -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18628</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18628) · **继承:** [<code>CcbResult</code>](entrypoint-and-core.md#ccbresult)

ccb 交易提交的返回结果表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>value?</code> | [<code>CcbTradeCommitValue</code>](#ccbtradecommitvalue) | 操作成功时返回的具体结果数据。 |
| <code>error?</code> | [<code>CcbTradeCommitError</code>](#ccbtradecommiterror) | 操作失败时的错误信息表（含 `code` 和 `message`）。 |

#### `CcbTradeCommitValue` {#ccbtradecommitvalue}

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

#### `CcbTradeNpcDebtSettlement` {#ccbtradenpcdebtsettlement}

<!-- ccb-lua-class:CcbTradeNpcDebtSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18465</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18465)

用于描述交易 NPC debt settlement的平台接口或数据结构。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>&#x27;npc_debt&#x27;</code> | 对应策略的配置项。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 对应货币的配置项。 |

#### `CcbTradeQuoteHolder` {#ccbtradequoteholder}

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

#### `CcbTradeQuoteHolderSnapshot` {#ccbtradequoteholdersnapshot}

<!-- ccb-lua-class:CcbTradeQuoteHolderSnapshot -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18483</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18483) · **继承:** [<code>CcbTradeQuoteHolder</code>](#ccbtradequoteholder)

ccb 交易询价持有者的只读状态快照。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>locator</code> | <code>table&lt;string, any&gt;</code> | `locator`键值表。 |
| <code>mutation_generation</code> | <code>integer</code> | 突变世代的数值。 |

#### `CcbTradeQuoteLineInput` {#ccbtradequotelineinput}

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

#### `CcbTradeQuoteLineSnapshot` {#ccbtradequotelinesnapshot}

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

#### `CcbTradeQuoteOptions` {#ccbtradequoteoptions}

<!-- ccb-lua-class:CcbTradeQuoteOptions -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18494</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18494)

配置ccb 交易询价时传入的选项表。

**字段 (2):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>settlement</code> | [<code>CcbTradeQuoteSettlement</code>](#ccbtradequotesettlement) | 对应`settlement`的配置项。 |
| <code>expiry_turns?</code> | <code>integer</code> | expiry 回合数（数值）。 |

#### `CcbTradeQuoteSettlement` {#ccbtradequotesettlement}

<!-- ccb-lua-class:CcbTradeQuoteSettlement -->
**类型定义:** [<code>data/lua/types/ccb_platform_v1.d.lua:18458</code>](https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua#L18458)

用于描述交易询价 settlement的平台接口或数据结构。

**字段 (3):**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| <code>strategy</code> | <code>CcbTradeQuoteSettlementStrategy</code> | 对应策略的配置项。 |
| <code>currency</code> | <code>&#x27;cash&#x27;</code> | 对应货币的配置项。 |
| <code>allowance?</code> | <code>integer</code> | `allowance`的数值。 |

#### `CcbTradeQuoteSnapshot` {#ccbtradequotesnapshot}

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

#### `TradeQuoteToken` {#tradequotetoken}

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
