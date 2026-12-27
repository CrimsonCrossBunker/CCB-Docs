---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.items
title: 物品与容器系统
language: zh_CN
status: active
doc_type: explanation
audiences:
- mod-author
- api-user
- experienced-contributor
- maintainer
owners:
- CCB maintainers
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/item.h
- src/domains/items/item_contents.h
- src/domains/items/item_pocket.h
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- 'class item : public visitable'
- class item_pocket
- ItemDefinition:container_pocket
- CcbItemsApi.snapshot
source_queries: []
source_fingerprint: e574a96a5ec992dd368cfdd2610ea7011f06348997ba3a25cae349d5327dd201
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 0618d19ddfa7b758a8f39e920525f4a1e90575482c03235e99124a7811f71854
prerequisites:
- architecture.overview
depends_on:
- cpp.items
- cpp.pockets
- api.lua.platform-v1.overview
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/items/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/items/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/items/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/items/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/item.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/item.h
- path: src/domains/items/item_contents.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_contents.h
- path: src/domains/items/item_pocket.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/items/item_pocket.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.items%29%3A+&body=Document+ID%3A+subsystems.items%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 物品与口袋容器系统技术手册

你可以把 CCB 的物品系统想成三层：**图纸（`itype`）、实物（`item`）、还有“大背包里套小袋子”的口袋（`item_pocket`）。** 图纸只定义“水壶一般多重、长什么样”，实物记录“你手里这个水壶现在装着多少水”，口袋则负责检查“这把步枪塞不塞得进这个袋子”。

## 1. 单位标准与 C++ 源码位置

为了避免小数累计误差，引擎内部全部使用整型公制单位：
- **重量**：定义物品时用克（`mass_grams`），设置口袋承重上限时用毫克（`max_weight_milligrams`，1 克 = 1000 毫克）。
- **体积与长度**：体积用毫升（`ml`），长度用毫米（`mm`）；物品价格用美分（`price_cents`）。

| 概念 | 大白话作用 | C++ 权威路径 |
| --- | --- | --- |
| 物品实物 | 记录耐久、数量、标签、当前装了什么 | `class item`（`src/item.h`） |
| 容器内容物 | 挂在物品上，管理一个或多个隔层口袋 | `item_contents`（`src/domains/items/item_contents.h`） |
| 单个口袋 | 检查体积、重量、长度、是否防水或单件枪套 | `class item_pocket`（`src/domains/items/item_pocket.h`） |

## 2. 一张图看懂嵌套口袋

比如一件战术胸挂可以同时拥有主仓、弹匣仓和防水水袋仓，主仓里还能再塞进一个急救箱：

```mermaid
graph TD
    Rig["战术胸挂"] --> P1["主仓 Pocket"]
    Rig --> P2["弹匣 Pocket"]
    Rig --> P3["水袋 Pocket (防水)"]
    P1 --> Box["急救箱 -> 药剂小仓 -> 注射器"]
```

## 3. Lua 示例：定义一个防水水壶

在 `*.data.lua` 中先创建物品图纸，加上防水口袋后，最后调用 `ccb.content.add` 提交注册：

```lua
local ccb = require("ccb")
-- 创建物品原型草稿；text 附带翻译上下文，未填 symbol 时默认是 "?"
local canteen = ccb.content.Item {
    id = "ccb_canteen_sealed",
    name = ccb.content.text("sealed canteen", "manual item"),
    description = ccb.content.text("Holds water safely.", "manual item"),
    symbol = ")",
}
-- 空壶自重 250 克（g），外部总体积 1200 毫升（ml）
canteen:mass_grams(250):volume_ml(1200)
-- 在 add 前追加储水口袋：容量 1000 ml、承重上限 1200000 毫克（mg，即 1.2 kg），开启防水；取放耗时默认 100
canteen:container_pocket({ max_volume_ml = 1000,
    max_weight_milligrams = 1200000, watertight = true })
ccb.content.add(canteen)
```

**字段与默认值说明：**
- `id`（必填）：全局唯一的物品编号。
- `name`（可选）：默认回退为 `id`；用 `ccb.content.text(原文, 上下文)` 包装后可参与翻译。
- `description`（可选）：显示给玩家的说明文字（不接受复数文本）。
- `symbol`（可选）：字符画面符号，默认 `"?"`。
- `container_pocket(options)`：必须在 `add` 之前调用。`max_volume_ml`（毫升）和 `max_weight_milligrams`（毫克）为**必填**；`watertight`（防水）、`airtight`（气密）、`rigid`（不变形膨胀）、`holster`（只放一件）默认均为 `false`；`moves`（取放耗时）默认 `100`。

## 4. Lua 示例：运行时查询物品状态

```lua
local ccb = require("ccb")
local function inspect_item(item_handle)
    -- 构造强类型 json_flag ID，检查物品是否带有 FIRE 标签
    local fire = ccb.services.types.id("json_flag", "FIRE")
    local flag_res = ccb.services.items.has_flag(item_handle, fire)
    -- 获取独立只读快照，最多展开 16 条关联内容，避免大容器拖慢脚本
    local snap_res = ccb.services.items.snapshot(item_handle, 16)
    -- 先检查 ok：若物品已销毁或变形导致句柄失效，安全回退为 false 和 nil
    return flag_res.ok and flag_res.value or false,
        snap_res.ok and snap_res.value or nil
end
```

- `item_handle`（`GameHandle`，必填）：实时物品句柄；物体销毁或原地变形后旧句柄会安全失效。
- `snapshot(handle, relation_limit)`：返回只读快照（结果表里的 `value`），`16` 限制最多返回多少条关联内容，防止大容器拖慢脚本。

## 5. 坐骑装备、储物转移与着色遮罩

- **动物护甲与负重**：动物护甲占用坐骑护甲槽位并计入 `mountable_weight_ratio` 总负荷，在动物装备界面显示抗性与描述（如轻量的 `padded_armor_horse`）。
- **储物不清空**：卸下坐骑储物袋时会完整保留里面已有物品；转移操作通过可中断活动 `ACT_PET_TRANSFER`（`src/activities/p2_pet_transfer.cpp`）逐件重校验执行。
- **逐层着色**：物品支持 `color_grading_mask`（在光照前给贴图着色；穿戴装备未单独设置时默认继承穿戴者遮罩，设为 `{}` 可显式关闭），详见[图块手册](../resources/tiles.md)。

延伸阅读：[C++ Items 子系统](../cpp/items.md)、[C++ Pockets 子系统](../cpp/pockets.md)、[物品与配方实战](../api/lua/v1/cookbook/items-and-recipes.md)。
