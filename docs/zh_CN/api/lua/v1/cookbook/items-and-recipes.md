---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.items-and-recipes
title: Cookbook：物品、护甲、多口袋与配方/建造
language: zh_CN
status: active
doc_type: how-to
audiences:
- mod-author
- api-user
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/content/items_and_tools.lua
- data/mods/Lua_First_Example/content/recipes_and_crafting.lua
source_symbols:
- container_pocket
- magazine_pocket
- file_storage_pocket
- armor_portion
source_queries:
- define_item
- define_recipe
- define_construction
source_fingerprint: cf5d9e7a583f2a578c5f1f4dd8ffe2ce694840b452de2c83e2b4a953badacec8
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4f9e8c7252817ee34d5061b70acd5ce6841050e142108e490aa0bc2421f8aa5d
prerequisites:
- api.lua.platform-v1.overview
depends_on: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/items-and-recipes/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/items-and-recipes/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/items-and-recipes/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/items-and-recipes/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/items_and_tools.lua
- path: data/mods/Lua_First_Example/content/recipes_and_crafting.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/recipes_and_crafting.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.items-and-recipes%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.items-and-recipes%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 物品、防具、口袋、配方与建造（实战手册）

在 CCB 里，不管是往世界里加一件新道具、给背包缝上水密口袋，还是写一套制作、拆解和建造蓝图，全都通过 `ccb.content` 来完成。

下面按“**一次只学一个小功能**”的顺序，从最简单的一件小道具开始，拆成 7 个独立步骤带你搭完。

> **小提示：** 第 1–6 节默认写在 Mod 的 `main.lua`（或它加载的模块）里；如果你要把纯静态建造数据放进 `*.data.lua`，请看第 7 节对比。

---

## 1. 先做一件最简单的新物品

想让游戏里多出一种物品，只需两步：用 `ccb.content.Item { ... }` 填好基本信息，再用 `ccb.content.add(...)` 交给引擎。

```lua
local ccb = require("ccb")
local content = ccb.content

local charm = content.Item {
    id = "my_cleanwater_charm",
    name = "净水护身符",
    description = "一块写着 Lua 示例的小铭牌。",
    symbol = "*",
}
content.add(charm)
```
*(参照游戏内置范例 `data/mods/Lua_First_Example/content/cleanwater_charm.lua`)*

### 逐项看懂它

- **`content.Item { ... }`**：创建物品构造器，返回 `ItemDefinition`。此时物品还没进游戏，必须最后调用 `content.add(...)`。
  - **`id`（`string`，必填）**：全游戏唯一的物品 ID。建议加自己的 Mod 前缀（如 `my_`），避免与原版或其他 Mod 冲突。
  - **`name`（`string | LocalizedText`，可选）**：物品显示名称；**不填时默认直接使用 `id`**。如需区分单复数，用 `content.plural_text("单数", "复数")`。
  - **`description`（`string | LocalizedText`，可选）**：物品说明文字；**不接受 `plural_text`**，传复数文本会直接报错。
  - **`symbol`（`string`，可选）**：地图和列表里显示的单个字符；**不填时默认为 `"?"`**。
- **`content.add(charm)`**：先把物品放进当前 Mod 的待加载清单，等全部检查通过后再一起生效；如果有一步写错，引擎会整包撤回并报错，不会留下半成品数据。

---

## 2. 给物品加重量、工具品质与右键使用动作

在调用 `content.add(...)` 之前，可以连续调用物品方法，给它配上重量、材质、近战伤害、工具品质和点击使用动作。

```lua
local tool = content.Item {
    id = "my_field_knife", name = "多功能野外小刀",
    symbol = "/", color = "c_light_cyan", category = "tools",
}
tool:mass_grams(420)
tool:volume_ml(300)
tool:price_cents(4500)
tool:material("steel", 2)
tool:melee_damage("cut", 14)
tool:quality("CUT", 3)
tool:flag("DURABLE_MELEE")
tool:on_use("my_mod_use_knife", "切换刀片模式")
content.add(tool)
```
*(参照游戏内置范例 `data/mods/Lua_First_Example/content/items_and_tools.lua`)*

### 逐项看懂它

- **`color` / `category`（可选）**：指定颜色名和物品分类 ID；省略时沿用默认显示与分类规则。
- **`:mass_grams(grams)` / `:volume_ml(ml)` / `:price_cents(cents)`**：分别设置重量（克）、体积（毫升）和灾前价格（美分），必须传非负整数，传负数会直接报错。
- **`:material(id, portions)`**：添加材质与份数，`portions` 必须是正整数。
- **`:melee_damage(damage_type, amount)`**：添加近战伤害（如 `"cut"`、`"stab"`、`"bash"`），可多次调用叠加。
- **`:quality(id, level, speed?)`**：赋予工具品质（如 3 级切割 `"CUT"`）。第三个参数 `speed` 为可选小数，表示作业速度倍率，**不填时默认 `1.0`**。
- **`:flag(id)`**：追加原版物品标签（如 `"DURABLE_MELEE"`）。
- **`:on_use(handler_id, label?, description?, options?)`**：绑定玩家使用物品时执行的 Lua 回调。
  - `handler_id`（必填）：通过 `ccb.runtime.handler` 注册的回调 ID，不能为空字符串；
  - `label`（可选）：动作菜单按钮文字；**不填时默认显示 `handler_id` 本身**。
  - `options.id`（可选）：若手动指定动作 ID，最长 128 个字符，仅允许小写字母、数字、下划线和冒号。

---

## 3. 给背包、弹匣或设备加装口袋（Pocket）

在 CCB 中，容器能装什么由“缝在物品上的一个个口袋”决定，按调用顺序依次追加。

### 3.1 普通储物口袋与水密口袋（`:container_pocket`）

最普通的杂物袋只需要指定容量和承重即可：

```lua
local pack = content.Item { id = "my_field_pack", name = "野外腰包", symbol = "[" }

pack:container_pocket {
    description = "主杂物袋",
    max_volume_ml = 1500,
    max_weight_milligrams = 4000000,
}
content.add(pack)
```

如果想再缝一个能装水并密封保鲜的水囊，在同一个物品上再调用一次 `:container_pocket`，打开 `watertight` 和 `sealed_spoil_multiplier`：

```lua
local bladder = content.Item { id = "my_water_bladder", name = "密封水囊", symbol = "(" }

bladder:container_pocket {
    description = "密封水囊",
    max_volume_ml = 500,
    max_weight_milligrams = 1000000,
    watertight = true,
    rigid = true,
    sealed_spoil_multiplier = 0.25,
}
content.add(bladder)
```

### 逐项看懂 `:container_pocket`

- **必填项（缺一即报错）**：
  - `max_volume_ml`（非负整数，**必填**）：口袋容积上限（毫升）。
  - `max_weight_milligrams`（非负整数，**必填**）：口袋承重上限（毫克，`1000000` 毫克 = 1 千克）。
- **可选项与精确默认值**：
  - `max_item_length_mm`（整数）：可装入物品最大长度（毫米）；**不填时引擎按容积自动推导为 `default_length_from_volume * sqrt(2)`**。
  - `moves`（整数）：拿取或放入物品耗时，**默认 `100`**。
  - `rigid`（布尔）：为 `true` 时硬壳定型不随内部物品膨胀，**默认 `false`**。
  - `watertight` / `airtight` / `open_container` / `transparent` / `fire_protection` / `holster` / `forbidden`：全部**默认 `false`**。
  - `weight_multiplier` / `volume_multiplier` / `spoil_multiplier` / `insulation` / `volume_encumber_modifier`：全部**默认 `1.0`**。
  - `sealed_spoil_multiplier`（小数）：设置后口袋自动变为**可密封容器**，密封后食物腐烂倍率乘以该值（`0.25` 即延缓腐烂至 4 倍时长）；**不填则不可密封**。

### 3.2 弹匣口袋与电子存储口袋（`:magazine_pocket` / `:file_storage_pocket`）

下面分别给装备加上专用弹匣槽和电子存储空间：

```lua
local rig = content.Item { id = "my_tactical_rig", name = "战术终端包", symbol = "[" }
rig:magazine_pocket {
    description = "备用手枪弹匣槽",
    ammo_capacities = { ["9mm"] = 15 },
    holster = true,
    rigid = true,
}
rig:file_storage_pocket {
    description = "内置固态芯片",
    max_volume_ml = 50,
    max_weight_milligrams = 100000,
    memory_kb = 4096,
}
content.add(rig)
```

### 逐项看懂它

- **`:magazine_pocket { ... }`**：`ammo_capacities`（`table<string, integer>`，**必填**）至少含一种弹药及其正整数容量，传空表或 `<= 0` 会直接报错。
- **`:file_storage_pocket { ... }`**：`memory_kb`（非负整数，**必填**）指定电子存储容量（KB），传负数会直接报错。

---

## 4. 给物品配上穿戴护甲与分部位防护

用 `:armor` 开启护甲属性，用 `:armor_portion` 为指定身体部位配置累赘度（穿戴负担）、覆盖率与防护厚度：

```lua
local vest = content.Item { id = "my_vest", name = "轻型防弹背心", symbol = "[", category = "armor" }

vest:armor {
    warmth = 10,
    max_worn = 1,
}
vest:armor_portion {
    covers = { "torso" },
    encumbrance = 8,
    coverage = 85,
    materials = { "kevlar", "cotton" },
    material_thickness = 2.0,
    environmental_protection = 2,
}
content.add(vest)
```

### 逐项看懂它

- **`:armor(options?)`**：整个 `options` 表可省略（直接写 `vest:armor()`）。`warmth`（保暖值）对新护甲**不填默认 `0`**，继承时省略沿用父级；`max_worn` 省略沿用引擎默认上限。
- **`:armor_portion(options)`**：会自动开启物品的护甲标记（`has_armor = true`）。可多次调用分别配置躯干、手臂等部位：
  - `covers`（`string[]`，**必填**）：覆盖的身体部位数组（如 `{"torso"}`）；传 `{}` 合法但代表不覆盖任何部位；不传此字段会直接报错。
  - `encumbrance`（整数，可选）：累赘度，**默认 `0`**。
  - `coverage`（整数，可选）：覆盖率，**默认 `0`**。
  - `material_thickness`（小数，可选）：材质厚度（毫米），**默认 `0.0`**。
  - `environmental_protection`（整数，可选）：环境防护值，**默认 `0`**。
  - `materials` / `sub_parts`（均为可选 `string[]`）：省略时按引擎默认展开子部位。

---

## 5. 复用材料清单，并编写合成与拆解配方

> **注意：** CCB **没有** `define_recipe` 函数。无论是合成还是拆解配方，统一用 `content.Recipe { ... }` 配合 `content.add(...)` 提交。

### 5.1 先抽出一份公用材料包（`content.Requirement`）

```lua
local req_wiring = content.Requirement {
    id = "my_req_wiring",
    name = "基础布线工具组",
}
req_wiring:component_any {
    { id = "wire", count = 4 },
    { id = "cable", count = 4 },
}
req_wiring:tool_any {
    { id = "soldering_iron", charges = 10 },
}
content.add(req_wiring)
```

- **`component_any(choices)`**：玩家凑齐列表里**任意一项**即可；每项 `id` 必填，`count` 可选（**默认 `1`**）。注意 `Requirement` 的选项里**没有** `recoverable` 字段，也不设 128 项长度上限。
- **`tool_any(choices)`**：`count`（不消耗，**默认 `1`**）与 `charges`（消耗电量或次数）二选一，**不能同时填写**在同一项里。

### 5.2 再编写正式合成配方（`content.Recipe`）

```lua
local craft_vest = content.Recipe {
    id = "my_vest", result = "my_vest",
    category = "CC_ARMOR", subcategory = "CSC_ARMOR_TORSO",
    skill = "tailor", difficulty = 4, duration_moves = 3600,
}
craft_vest:component_any {
    { id = "kevlar_plate", count = 2 },
    { id = "rag", count = 6, recoverable = false },
}
craft_vest:quality("SEW", 2, 1)
craft_vest:requirement("my_req_wiring", 1)
content.add(craft_vest)
```

### 逐项看懂 `Recipe` 必填与默认值

- **构造字段默认值**：
  - `category` / `subcategory`：普通配方不填时分别**默认 `"CC_OTHER"` 和 `"CSC_OTHER_OTHER"`**；当 `uncraft = true` 时两者才可省略（默认 `""`）。
  - `difficulty` **默认 `0`**、`duration_moves` **默认 `100`**、`result_multiplier` **默认 `1`**。
  - `autolearn` **默认 `true`**（注意是默认达标即自动学会！若只想靠配方书学习，请显式写 `autolearn = false`）。
  - `reversible` **默认 `false`**（只要填了大于 0 的 `disassembly_moves` 就会自动变为 `true`）。
- **配方材料上限与 `recoverable`**：
  - `Recipe:component_any(choices)` 和 `:tool_any(choices)` 的选项数组上限为 **1–128 项**。
  - 与 `Requirement` 不同，`Recipe` 的材料选项支持 **`recoverable`**（布尔，**默认 `true`**，设为 `false` 表示拆解时该材料无法回收）。
- 进阶能力：`:proficiency(id, { required = false, time_multiplier = 1.5 })` 可配置专长惩罚，`:byproduct(item_id, count)` 可加副产物，`:on_complete("handler_id")` 可挂制作完成回调。

### 5.3 单独注册拆解配方（`uncraft = true`）

```lua
local uncraft_vest = content.Recipe {
    id = "my_vest_uncraft",
    result = "my_vest",
    uncraft = true,
    skill = "tailor",
    difficulty = 2,
    duration_moves = 1200,
}
uncraft_vest:component_any {
    { id = "kevlar_plate", count = 1 },
    { id = "rag", count = 4 },
}
uncraft_vest:quality("CUT", 1, 1)
content.add(uncraft_vest)
```

- **`uncraft = true`**：注册到引擎拆解词典，不出现在制作菜单中，可省略 `category` / `subcategory`。若希望允许其他 Mod 覆盖此拆解配方，可改用 `content.upsert_uncraft(uncraft_vest)`。

---

## 6. 新增建造蓝图与共享建造组

建造菜单里的每一个施工选项都需要先挂到一个 `ConstructionGroup` 分组下，再用 `Construction` 描述所需技能、前导地形和材料：

```lua
local group = content.ConstructionGroup { id = "my_build_beacon", name = "搭建净水信标基座" }
content.upsert_construction_group(group)

local build = content.Construction {
    id = "my_constr_beacon",
    group = "my_build_beacon",
    category = "UTILITY",
    post_terrain = "t_concrete",
    duration_moves = 2000,
}
build:requires_skill("fabrication", 2)
build:pre_terrain("t_dirt")
build:precheck("check_empty")
build:using_requirement("my_req_wiring", 1)
content.add(build)
```

### 逐项看懂它

- **`ConstructionGroup` + `upsert_construction_group`**：多个 Mod 需要往同一个建造组里加子项时，用 `upsert_construction_group` 不会触发重复 ID 冲突；`name` 不填时默认取 `id`。
- **`Construction { ... }`**：`duration_moves`（耗时）**默认 `0`**，`activity_level`（体力消耗倍率）**默认 `1.0`**；链式 `:pre_terrain` 限制建造前地形，`:precheck("check_empty")` 检查地面无杂物，`:using_requirement` 绑定第 5.1 节的材料清单。

---

## 7. 进阶提醒：`.data.lua` 静态加载 vs `main.lua` 动态注册

| 对比维度 | `main.lua` 链式写法（本文第 1–6 节） | `*.data.lua` 静态定义 |
| --- | --- | --- |
| **执行阶段** | 主脚本阶段（每个 Mod 独立执行，最后统一检查生效） | 静态数据阶段（按文件序执行，纯静态条目自动走缓存加速） |
| **建造接口差异** | `content.Construction { ... }` + 链式方法 + `content.add` | `content.define_construction { ... }` |
| **配方接口注意** | 统一用 `content.Recipe` + `content.add` | **无** `define_recipe`，所有配方都在 `main.lua` 阶段提交 |
| **继承清理口袋** | `copy_from = "父ID"` 时加上 `replace_pockets = true` 清空父级口袋 | 静态表需显式覆盖字段或配合 `extend` |

> **继续查参数与下一步**：完整物品与配方字段见 [内容定义 API 字典](../reference/content.md)。想给第 2 节的 `on_use` 加上冷却和定时脉冲效果？继续阅读 [主动道具、状态效果与定时任务](active-items-buffs-and-tasks.md)。
