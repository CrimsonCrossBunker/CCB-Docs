---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.items
title: 物品与 Pocket 容器系统技术手册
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
source_fingerprint: 66a78c05ea6831f65403593f583b166270af2a608d96ebae906a355e160a868f
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 3c5920489ae15be7c24d00860c6ccd910a99a44b4200398ccaf7f958382a9198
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/item.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/item.h
- path: src/domains/items/item_contents.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_contents.h
- path: src/domains/items/item_pocket.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/items/item_pocket.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.items%29%3A+&body=Document+ID%3A+subsystems.items%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 物品与 Pocket 容器系统技术手册

本手册说明 **Cataclysm: Cleanwater Bomb（CCB）** 的物品实例模型（`item`）、**多 Pocket 递归容器树**（`item_contents` / `item_pocket`）、物理度量标准，以及 **Lua Platform v1（`ccb.content.Item` / `ccb.services.items`）** 定义与查询契约。

---

## 1. 物品物理量与度量衡标准

CCB 引擎内部使用整型公制单位，消除浮点累计误差：

* **重量**：定义构建器中使用克（`mass_grams`），口袋上限使用毫克（`max_weight_milligrams`）。
* **体积**：单位为毫升（`ml`），如 `volume_ml` 与 `max_volume_ml`。
* **几何长度**：单位为毫米（`mm`），约束长杆武器、步枪与刀鞘适配。
* **价值**：单位为美分（`price_cents`）。

---

## 2. Pocket 容器嵌套架构（L1 `src/item.h` & `src/domains/items/`）

CCB 使用多隔层 `item_pocket` 树替代扁平背包列表；每个容器（背包、弹匣、水壶、刀鞘、枪套）由一个或多个 `item_pocket` 组成：

```mermaid
graph TD
    Rig["战术胸挂 ccb_tactical_rig"] --> P1["主仓 Pocket 1"]
    Rig --> P2["弹匣副仓 Pocket 2"]
    Rig --> P3["水袋仓 Pocket 3 (watertight = true)"]
    P1 --> Box["急救箱"]
    Box --> P4["药剂子仓"]
    P4 --> Syringe["净化注射器"]
```

### Pocket 核心控制属性

* `max_volume_ml` / `max_weight_milligrams`：口袋最大容纳体积（ml）与承重上限（mg）。
* `watertight` / `airtight`：是否气密防水或气密防挥发。
* `open_container` / `holster` / `forbidden`：是否倾倒洒出、单件枪套或内部受限仓。
* `rigid` 与 `moves`：非刚性口袋在装入物品时向外传递体积膨胀；`moves` 控制拔取与放入消耗。

---

## 3. Lua Platform v1 物品定义与运行时服务

在 `*.data.lua` 或内容注册模块中，通过 `ccb.content.Item` 与链式构建方法定义带密封口袋的物品：

```lua
local ccb = require("ccb")

local canteen = ccb.content.Item {
    id = "ccb_canteen_sealed",
    name = ccb.content.text("sealed field canteen", "manual item"),
    description = ccb.content.text("A watertight military canteen.", "manual item"),
    symbol = ")",
}
canteen:mass_grams(250)
canteen:volume_ml(1200)
canteen:container_pocket({
    max_volume_ml = 1000,
    max_weight_milligrams = 1200000,
    watertight = true,
    open_container = false,
})
ccb.content.add(canteen)
```

运行时通过 `ccb.services.items` 使用代际安全的 `GameHandle` 查询或修改物品属性：

```lua
local ccb = require("ccb")

local function inspect_item_state(item_handle)
    local fire_flag = ccb.services.types.id("json_flag", "FIRE")
    local flag_res = ccb.services.items.has_flag(item_handle, fire_flag)
    local snap_res = ccb.services.items.snapshot(item_handle, 16)
    local has_fire = flag_res.ok and flag_res.value or false
    local snap = snap_res.ok and snap_res.value or nil
    return has_fire, snap
end
```

关于递归失效边界、物品移动事务与测试入口，请参阅 [C++ Item 子系统](../cpp/items.md)、[C++ Item pocket 子系统](../cpp/pockets.md)与[物品与配方实战](../api/lua/v1/cookbook/items-and-recipes.md)。

---

## 4. 坐骑装备、容器储物与视觉着色遮罩

* **动物护甲与负重核算**：动物护甲占用坐骑护甲槽位并计入 `mountable_weight_ratio` 总负荷，在动物装备界面显示护甲抗性及完整描述（如 `padded_armor_horse` 轻量选项）。
* **容器完整保留与 `ACT_PET_TRANSFER`**：坐骑储物装备装卸时保留内部已有物品，不再强行清空袋内道具；动物储物界面确认的物品转移通过可中断活动 `ACT_PET_TRANSFER` 逐件重校验执行。
* **色彩分级遮罩**：物品支持 `color_grading_mask`（在光照之前逐层着色；无独立遮罩的穿戴装备默认继承穿戴者遮罩，除非设 `{}` 显式禁用）。详见 [Tileset 手册](../resources/tiles.md)。
