---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.items-and-recipes
title: 做物品、护甲和配方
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
translation_source_fingerprint: e77a05dd195f673ae2735b1674e3f4ad26774000b851c5421677e1620ed91476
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

# 做物品、护甲和配方

在 CCB 中，无论是新增一把野外工具、一套分层防弹护甲、带密封水囊与弹匣井的战术背心，还是编写配套的合成配方、拆解表和地形建造蓝图，全部通过 `ccb.content` 完成。本页先讲清物品与配方在引擎内的加载规则、继承机制与单位换算，再按功能模块逐一展开完整配置项与默认值。

---

## 加载机制与编写规则

动手写具体条目之前，先厘清 CCB 内容注册的四条底层规则，可以避开绝大多数加载期报错与隐性覆盖问题。

### 静态文件与主脚本

CCB 启动 Mod 时分两阶段加载内容（完整原理见 [加载顺序与存档规则](../lifecycle-and-architecture.md)）：

| 对比维度 | `*.data.lua` 有序静态定义 | `main.lua` 事务构建器 |
| --- | --- | --- |
| **启用方式** | `mod.lua` 开启 `ordered_data_files = true` 并指定 `data_path` | Mod 入口 `main.lua`（及其 `require` 的子模块） |
| **物品接口** | `ccb.content.define_item { ... }`（单表直出，无需 `add`） | `ccb.content.Item { ... }` 链式构建 + `ccb.content.add(def)` |
| **建造接口** | `ccb.content.define_construction { ... }` | `ccb.content.Construction { ... }` + `ccb.content.add(def)` |
| **配方接口** | **无** `define_recipe` 函数 | 统一在 `main.lua` 用 `ccb.content.Recipe` + `add` / `upsert_uncraft` |
| **专属能力** | 原生枪械 `gun`、枪械配件 `gunmod`、`CABLE` / `CORPSE` 静态口袋、二进制缓存加速 | 链式方法、同事务克隆修改 `edit_item(id)`、整包原子校验与回滚 |

在 `main.lua` 阶段，调用 `content.Item { ... }` 或 `content.Recipe { ... }` 只是在内存里创建草稿句柄，**必须最后提交给注册函数才会进入游戏**：

- `content.add(def)`：以“新增”模式放入当前 Mod 的待生效事务；若与已有条目重名则报错。
- `content.upsert_item(item_def)` / `content.upsert(def)`：按当前 Mod 的加载顺位新增或整条替换同名定义。
- `content.edit_item(id)` / `content.edit_recipe(id)`：克隆**当前 Mod 在本次事务中早先已暂存**的条目，修改后再用 `content.edit(clone)` 写回。
- **出错整包原子回滚**：引擎会对当前 Mod 提交的全部物品、材质、工具品质、需求包和配方统一校验类型、数值范围与跨表 ID 引用。只要其中任意一个字段非法（例如负数重量、未注册的 `on_use` 回调名、不存在的技能 ID），当前 Mod 的全部暂存改动会按阶段完整回滚，绝不在注册表里留下半截脏数据。

### 模板继承与口袋清理

定义变体装备或改造原版物品时，可以通过 `abstract` 与 `copy_from` 复用父级属性：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 定义仅供 copy_from 继承的抽象模板（abstract = true 不会在世界中刷出实体物品）
local base_pouch = content.Item {
    id = "my_abstract_pouch",
    abstract = true,
    name = "战术附包模板",
    symbol = "[",
    color = "c_dark_gray",
}
base_pouch:material("canvas", 2)
-- 挂载 1000 毫升（1 升）、承重 2,000,000 毫克（2 千克）的基础储物袋
base_pouch:container_pocket { max_volume_ml = 1000, max_weight_milligrams = 2000000 }
content.add(base_pouch) -- 提交进当前 Mod 的原子内容事务
```

子物品继承该模板时，如果不想保留父级自带的口袋，必须显式打开 `replace_pockets = true`：

```lua
-- 继承父模板并清空父级口袋与工具品质（replace_pockets 默认 false 会继续追加口袋）
local med_pouch = content.Item {
    id = "my_med_pouch",
    copy_from = "my_abstract_pouch",
    name = "急救硬壳附包",
    replace_pockets = true,
    replace_qualities = true,
}
-- 将继承来的质量按 1.2 倍比例放大（自动截断为毫克整数）
med_pouch:adjust_measurements { mass_milligrams = { factor = 1.2 } }
-- 换装 1200 ml、承重 2.5 kg 的硬壳口袋（rigid = true 装满后不撑大外部体积）
med_pouch:container_pocket {
    max_volume_ml = 1200, max_weight_milligrams = 2500000, rigid = true,
}
content.add(med_pouch)
```

继承与覆盖的精确规则如下：

- `abstract = true`：仅注册为供 `copy_from` 继承的模板，不会生成实体物品；默认 `false`。
- `copy_from`：填写原版物品 ID、早先注册的模板 ID，或填自身 `id`（配合 `upsert_item` 基于前序同名定义打补丁）。未显式填写的标量属性全部沿用父级。
- `replace_pockets = true`：先清空父级继承来的全部口袋，再按顺序挂载当前新加的口袋；默认 `false`（即在父级口袋后面继续追加新口袋）。
- `replace_qualities = true` / `remove_qualities = { "CUT" }`：清空或按 ID 移除父级工具品质；同样支持 `:clear_flags()`、`:clear_melee_damage()`、`:clear_use_actions()` 清空对应继承列表。
- `:adjust_measurements(changes)`：对继承或已设的 `mass_milligrams`、`volume_ml`、`longest_side_mm`、`price_cents`、`price_postapoc_cents`、`melee_to_hit` 做比例缩放（`{ factor = 0.8 }`，正数截断取整）或加减偏移（`{ offset = -50000 }`），两者二选一。

### 计量单位与多语言文本

`main.lua` 构建器统一采用**纯整数明确单位**，彻底消除字符串单位解析歧义；而 `*.data.lua` 的 `define_item` 则沿用带单位的字符串（如 `mass = "450 g"`、`volume = "350 ml"`、`price = "45 USD"`）：

- **质量**：`:mass_grams(g)` 用**克**，`:mass_milligrams(mg)` 与口袋 `max_weight_milligrams` 用**毫克**（`1000` 毫克 = 1 克，`1000000` 毫克 = 1 千克）。注意在 `content.Item { ... }` 构造表里不能同时填写 `mass_grams` 和 `mass_milligrams`；链式调用 `:mass_milligrams(mg)` 会覆盖先前设置的克数。
- **体积与长度**：体积统一用**毫升**（`volume_ml`、`max_volume_ml`）；长度与厚度统一用**毫米**（`longest_side_mm`、`max_item_length_mm`、`material_thickness`）。
- **货币、容量与耗时**：价格用**美分**（`price_cents = 4500` 即 45 美元）；电子存储用 **KB**（`electronic_size_kb`、`memory_kb`）；工具功率用**毫瓦**（`power_milliwatts`）；动作耗时用**行动点**（`moves`，标准速度 100 下 `100` 行动点 = 1 回合 = 1 秒）或**回合**（`turns`）。
- **`content.text` 与 `content.plural_text`**：
    - `content.text(str, context?)`：创建延迟翻译文本，玩家在游戏内切换语言时会自动刷新译文。
    - `content.plural_text(singular, plural, context?)`：创建带单复数形式的翻译文本。**仅限可计数的名称字段**（如 `Item` 的 `name`）支持单复数；把 `plural_text` 传给任何 `description`、`Recipe.name`、`Requirement.name` 或提示消息都会立即抛出运行时错误。

---

## 基础物品与物理属性

### 最小物品定义

最简单的一件物品只需要唯一 `id`，其余显示字段均有安全默认值：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 创建最小物品草稿：可计数名称支持 plural_text，description 必须用单数 text
local charm = content.Item {
    id = "my_cleanwater_charm",
    name = content.plural_text("净水护身符", "净水护身符"),
    description = content.text("一块刻着过滤编号的金属铭牌。"),
    symbol = "*", -- 省略时默认 "?"
    color = "c_light_cyan", -- 省略时默认 "white"
    category = "spare_parts",
}
content.add(charm) -- 必须调用 add() 才会正式注册进游戏
```

`content.Item(options)` 常用基础标识与外观字段如下：

- `id`（`string`，**必填**）：全游戏唯一物品 ID（上限 256 字节，不能含 `#` 或空字符），建议统一加 Mod 前缀。
- `name`（`string | LocalizedText`，可选）：显示名称；无 `copy_from` 时**默认等于 `id`**。接受 `content.plural_text`。
- `description`（`string | LocalizedText`，可选）：物品说明文字；**拒绝 `plural_text`**。
- `symbol`（`string`，可选）：地图与背包字符图标，**默认 `"?"`**。
- `color`（`string`，可选）：原生颜色 ID（如 `"c_light_cyan"`、`"yellow"`），**默认 `"white"`**。
- `category`（`string`，可选）：物品分类 ID（如 `"tools"`、`"armor"`、`"weapons"`、`"drugs"`）；省略时由引擎按物品子类型自动归类。
- `looks_like`（`string`，可选）：贴图集回退外观 ID，当前贴图缺少本物品图标时借用该 ID 的贴图。
- `stackable` / `stack_size` / `phase` / `light`：分别控制是否可堆叠、单份体积对应的堆叠数量、物态（`'solid'` / `'liquid'` / `'gas'` / `'plasma'`）以及自带发光强度。

### 重量体积与材质标签

在提交 `content.add` 之前，通过链式方法补齐物理尺寸、价格、构成材质与行为标签：

```lua
local knife = content.Item {
    id = "my_field_knife",
    name = content.text("多功能野外小刀"),
    description = content.text("兼具切割与撬动能力的不锈钢折刀。"),
    symbol = "/",
    color = "c_light_gray",
    longest_side_mm = 210, -- 最长边 210 毫米（决定能否塞进短口袋）
}
-- 构建器数值统一采用明确整数单位：克（g）、毫升（ml）与美分（cents，3500 = 35 美元）
knife:mass_grams(320)
knife:volume_ml(250)
knife:price_cents(3500)
knife:price_postapoc_cents(1200) -- 灾后以物易物估值 12 美元
-- 3 份钢 + 1 份塑料构成材质权重，决定抗性比例与维修耗材
knife:material("steel", 3)
knife:material("plastic", 1)
knife:flag("DURABLE_MELEE")
knife:flag("BELT_CLIP") -- 允许挂在腰带类快挂槽位上
content.add(knife)
```

物理与材质方法要点：

- `:mass_grams(grams)` / `:mass_milligrams(mg)` / `:volume_ml(ml)` / `:price_cents(cents)` / `:price_postapoc_cents(cents)`：全部要求非负整数，负数或超出原生上限会立即报错。
- `longest_side_mm`（`integer`，可选）：物品最长边（毫米）。不填时继承父级或按体积自动估算；显式传 `-1` 强制按体积重新推导长度。
- `:material(id, portions)`：按份数声明材质构成（如 3 份钢 + 1 份塑料），`portions` 必须是正整数（默认每份权重截断为整数），直接决定护甲抗性比例、维修材料和可燃/导电性质。
- `:replace_material(original, replacement)`：在继承物品上把材质 `original` 替换为 `replacement`，并按两种材质的密度比自动重算物品质量。
- `:flag(id)` / `:clear_flags()`：追加原生物品标签（如 `"DURABLE_MELEE"`、`"WATERPROOF"`、`"TRADER_AVOID"`），或先清空继承来的全部标签再重新添加。

### 工具品质与供能工具

想让物品充当制作、拆解、宰杀或维修工具，使用 `:quality` 赋予工具品质；需要装填电池、燃料或消耗充能时，调用 `:tool` 开启工具槽位：

```lua
local welder = content.Item {
    id = "my_micro_welder",
    name = content.text("便携微弧焊笔"),
    symbol = ";",
    color = "c_yellow",
    -- charged_qualities 仅在工具剩余电量充足时才生效
    charged_qualities = {
        { id = "WELD", level = 2, speed = 1.0 },
    },
}
welder:mass_grams(480):volume_ml(400) -- 480 克、400 毫升
welder:quality("SCREW", 1, 1.0) -- 常驻工具品质（无需耗电，speed 默认 1.0）
welder:tool {
    ammo_types = { "battery" },
    max_charges = 200,
    initial_charges = 100, -- 新刷出时默认带 100 点电量
    charges_per_use = 10, -- 每次激活前至少要求剩余 10 点电量
}
-- 必须同时挂载弹匣袋或弹匣井，工具才能实际装入电池充能
welder:magazine_pocket { ammo_capacities = { battery = 200 }, rigid = true }
content.add(welder)
```

- `:quality(id, level, speed?)`：赋予常驻工具品质（无需耗电），如 `("CUT", 2)`、`("BUTCHER", 20)`、`("PRY", 2)`。`speed` 为大于 0 的作业速度倍率，**默认 `1.0`**。继承物品可用 `:adjust_quality(id, level_offset)` 增减等级。
- `charged_qualities`（`ItemChargedQualityOptions[]`，可选）：仅在物品剩余电量/充能充足时才生效的耗电品质列表；传空表 `{}` 可清空父级耗电品质。
- `:tool(options?)`：开启工具子类型，未填字段保留继承值或原生默认值：
    - `ammo_types`（`string[]`）：接受的弹药/能源类型 ID 列表（如 `{ "battery" }`）；需同时配一个 `:magazine_pocket` 或 `:magazine_well` 才能实际容纳该能源。
    - `max_charges` / `initial_charges` / `charges_per_use`（非负整数）：最大充能、新生成时初始充能，以及激活前的最低充能门槛。
    - `turns_per_charge` / `power_milliwatts`（非负整数）：持续开启状态下每消耗 1 点充能维持的回合数，或以毫瓦计的功率消耗。
    - `charge_factor`（正整数）：配方扣费与充能换算倍率；`crafting_subtype`（`string`）可指定在配方中等效替代的另一种工具 ID。

---

## 近战远程与食物医药

### 近战与投掷属性

任何物品都可以配置近战伤害、命中修正、武术招式与投掷伤害面板：

```lua
local baton = content.Item {
    id = "my_shock_baton",
    name = content.text("战术甩棍"),
    symbol = "/",
    color = "c_blue",
    -- 按几何属性自动推导近战命中修正（与整数 melee_to_hit 互斥，不可同时填写）
    melee_accuracy = { grip = "weapon", length = "short", surface = "line", balance = "good" },
    techniques = { "WBLOCK_1", "RAPID" },
    weapon_categories = { "BATONS" },
    throwing_recovery_chance = 90, -- 投掷命中后 90% 概率完好回收（0..100）
}
baton:mass_grams(620):volume_ml(380):material("steel", 1) -- 620 g, 380 ml
baton:melee_damage("bash", 22) -- 22 点钝击面板伤害
baton:throwing_damage {
    { type = "bash", amount = 14, armor_penetration = 2 },
}
content.add(baton)
```

近战与投掷核心字段说明：

- **命中加值二选一**：直接填整数 `melee_to_hit`（如 `2`），或填结构表 `melee_accuracy` 让引擎按握把（`grip`，默认 `'weapon'`）、长度（`length`，默认 `'hand'`）、打击面（`surface`，默认 `'any'`）和重心（`balance`，默认 `'neutral'`）自动推导；**两者同时填写会直接报错**。
- `:melee_damage(damage_type, amount)`：设置指定伤害类型（如 `"bash"`、`"cut"`、`"stab"`）的面板数值；可配合 `:clear_melee_damage()` 重置，或用 `:adjust_melee_damage { factors = { bash = 1.2 }, bonuses = { bash = 4 } }` 先乘系数再加固定值。
- `techniques` / `weapon_categories` / `minimum_skills`：分别设置武器自带招式数组、武器流派分类数组（供武术识别）以及最低使用技能表（如 `{ melee = 2 }`）。
- `:throwing_damage(entries)`：替换投掷伤害列表，每项支持 `type`、`amount`（默认 `0`）、`armor_penetration`（默认 `0`）、`armor_multiplier`（默认 `1.0`）、`damage_multiplier`（默认 `1.0`）。`throwing_recovery_chance` 为 `0..100` 的投出后完好回收概率。
- `:mounted_charge(options)`：配置骑乘冲锋属性，`max_steps` 必填，`damage_type` 默认 `'stab'`，`multiplier_per_step` 默认 `0.10`（范围 `0..0.5`），`max_multiplier` 默认 `1.5`（范围 `1..2`）。

### 弹药弹匣与枪械定义

在 `main.lua` 中，`:ammunition` 用于定义或修改弹药属性；而包含完整枪机参数、开火模式、枪管长度与配件槽位的枪械本体（`gun`）和枪械配件（`gunmod`），则在 `*.data.lua` 中通过 `ccb.content.define_item` 声明：

```lua
-- main.lua：定义 9mm 特种弹药
local ammo = content.Item {
    id = "my_9mm_clean",
    name = content.plural_text("9mm 净化弹", "9mm 净化弹"),
    symbol = "=",
    color = "c_cyan",
}
ammo:mass_grams(12):volume_ml(5):material("brass", 1):material("powder", 1) -- 单发基准质量与体积
ammo:ammunition {
    type = "9mm",
    count = 50, -- 默认一盒生成 50 发（省略时默认 1，stack_size 默认跟随 count）
    damage = { { type = "bullet", amount = 26, armor_penetration = 6 } },
    dispersion = 95,
    loudness = 135,
}
content.add(ammo)
```

在 `*.data.lua` 中定义一把支持弹匣供弹的半自动手枪（之后仍可在 `main.lua` 用 `copy_from` 为它挂载 Lua 动作）：

```lua
-- data/guns.data.lua：完整枪械与弹匣井静态定义
local ccb = require("ccb")
ccb.content.define_item {
    id = "my_service_pistol",
    name = ccb.content.plural_text("制式手枪", "制式手枪"),
    description = ccb.content.text("使用 9mm 弹匣的紧凑型半自动手枪。"),
    symbol = "(", color = "c_dark_gray",
    -- .data.lua 静态定义使用带单位字符串（克、毫升、美元）
    mass = "780 g", volume = "520 ml", price = "650 USD",
    materials = { "steel", "plastic" },
    gun = {
        skill = "pistol", ammunition = { "9mm" },
        range = 2, dispersion = 420, durability = 8, reload_time = 100, -- 换弹基础耗时 100 行动点
        bolt_hold_open = true, chamber_capacity = 1, -- 支持空仓挂机与 1 发膛内携弹
        damage = { type = "bullet", amount = 2 },
        modes = { { id = "DEFAULT", label = "半自动", quantity = 1 } },
        mod_locations = { { id = "sights", count = 1 }, { id = "muzzle", count = 1 } },
    },
    -- allowed_items 第 1 项（"glockmag"）会自动成为新刷出枪械预装的默认弹匣
    pockets = { { kind = "MAGAZINE_WELL", allowed_items = { "glockmag" } } },
}
```

弹药与枪械关键配置项：

- `:ammunition(options)`（`ItemDefinition`）：`type` 为弹药类型 ID（可配合 `define_ammunition_type` 新增口径）；新弹药 `count`（默认盒装发数）**默认 `1`**，`stack_size` 默认跟随 `count`；另支持 `damage`、`dispersion`、`loudness`、`recovery_chance`。
- `:magazine_ammo(ammo_type, capacity)` 与 `:magazine_capacity(capacity)`：配置旧式兼容弹匣子类型容量；实际装弹空间仍需配合下节的 `:magazine_pocket` 或 `:ammo_pocket(ammo_type, capacity)`。
- `define_item` 的 `gun` 表（`StaticItemGun`）：支持 `skill`（射击技能 ID）、`ammunition`（兼容口径数组）、`damage`、`range`、`dispersion`、`sight_dispersion`、`recoil`、`handling`、`durability`、`loudness`、`clip_size`、`reload_time`、`modes`（开火模式）、`mod_locations`（配件槽），以及精细枪机模拟参数（`open_bolt`、`open_bolt_auto`、`chamber_capacity`、`reload_fills_chamber`、`bolt_hold_open`、`clip_eject`）。
- `define_item` 的 `gunmod` 表（`StaticOrderedGunmod`）：支持 `location`（安装槽位）、`targets`（适用枪种，如 `{ "pistol", "rifle" }`）、`dispersion_modifier`、`sight_dispersion`、`loudness_modifier`、`damage_modifier`、`added_pockets` 与 `magazine_adapters`。

### 食物饮品与医疗用品

用 `:comestible` 将物品设为食物、饮品或药品，用 `:vitamin` 补充每份维生素含量，医疗耗材则可调用 `:heal` 或 `:activate_effects` 接入原生医疗与药物耐受流程：

```lua
local ration = content.Item {
    id = "my_energy_gel",
    name = content.text("高能电解质凝胶"),
    symbol = "%",
    color = "c_light_green",
    default_container = "wrapper", -- 新生成时默认封装在包装袋内
}
ration:mass_grams(90):volume_ml(80) -- 90 克、80 毫升
ration:comestible {
    type = "FOOD",
    calories = 320, -- FOOD 与 DRINK 必填每份千卡热量（MED 默认 0）
    quench = 15,
    fun = 4,
    healthy = 1,
    spoils_in_turns = 864000, -- 保质期 864,000 回合（10 天；填 0 表示永不腐烂）
    charges = 2, -- 默认一包 2 份（stack_size 默认等于 charges）
}
-- :vitamin 必须在 :comestible 之后链式调用
ration:vitamin("calcium", 10):vitamin("iron", 8)
content.add(ration)
```

如果做的是绷带、止血贴或兴奋剂药片，可直接安装原生急救面板或药物效果：

```lua
local patch = content.Item { id = "my_trauma_patch", name = "速效止血贴", symbol = "!" }
patch:mass_grams(30):volume_ml(40) -- 30 克、40 毫升
-- 启用原生急救部位选择界面（每级急救技能加成默认按基础值的 25% 递增）
patch:heal {
    move_cost = 150, -- 敷贴消耗 150 行动点（必填）
    bandages_power = 4,
    disinfectant_power = 2,
    bleed = 15, -- 降低 15 点出血强度
}
content.add(patch)
```

食物与医药参数及精确默认值：

- `:comestible(options)`（**注意：同一件物品不能既是 `:comestible` 又是 `:book`，否则直接报错**）：
    - `type`（`'FOOD'` | `'DRINK'` | `'MED'`，**必填**）：食用分类。
    - `calories`（整数）：每份千卡热量；**对 `'FOOD'` 与 `'DRINK'` 必填**（漏填非继承物品会校验失败），对 `'MED'` **默认 `0`**。
    - `charges`（整数）：默认份数；食物与饮品**默认 `1`**，药品**默认 `0`**（沿用引擎分类默认份数）。`stack_size` **默认等于 `charges`**。
    - `quench`（解渴值）、`fun`（心情修正）、`healthy`（健康修正）、`spoils_in_turns`（保质期回合数，`0` 表示永不腐烂）：全部**默认 `0`**。
    - `freezing_point_celsius`（小数）：冰点摄氏度，**默认 `0.0`**。
- `:vitamin(vitamin_id, amount)`：设置每份包含的维生素单位数；**必须在 `:comestible` 之后调用**。
- `:heal(options)`：启用原生急救部位选择界面与急救技能加成。`move_cost` **必填**；`limb_power` 默认 `0`，`head_power` **默认 `limb_power` 的 80%**，`torso_power` **默认 `limb_power` 的 150%**，每级技能成长 `limb_scaling` / `bandages_scaling` / `disinfectant_scaling` **均默认对应基础值的 25%**；另支持 `bleed`（止血强度）、`bite`（清咬伤概率）、`infect`（消炎概率）和 `used_up_item`（用完后留下的空壳物品）。
- `:activate_effects(options)`：走原生药物激活与成瘾耐受结算，`move_cost` **默认 `100`**，`effects` 数组填写 `{ id = "...", duration_turns = 0, intensity = 0, permanent = false }`，可选 `damage_over_time` 持续伤害或负值治疗。
- `:on_consume(handler_id, label?)`：在角色吃下或喝下该消耗品时额外触发一段 Lua 回调。

---

## 物品口袋系统

CCB 中容器能装进什么东西，完全由挂载在物品上的一个个口袋按顺序决定。`ItemDefinition` 提供 4 个专用口袋构建器方法与 1 个弹药累加方法，而特殊底层口袋也可在 `define_item` 的 `pockets` 数组中声明。

### 储物袋与密封水囊

`:container_pocket` 对应最常用的 `CONTAINER` 储物口袋，既能做背包主仓、枪套，也能做装液体的密封水囊或气密罐：

```lua
local pack = content.Item { id = "my_hydration_pack", name = "水袋战术背囊", symbol = "[" }
pack:mass_grams(650):volume_ml(1200) -- 空包重 650 g、收纳体积 1200 ml
-- 口袋 1：8000 ml（8 升）、承重 15 kg（15,000,000 mg）的软质主装备仓
pack:container_pocket {
    description = content.text("主装备仓"),
    max_volume_ml = 8000,
    max_weight_milligrams = 15000000,
    volume_encumber_modifier = 0.8, -- 装满时仅按 80% 系数折算穿戴累赘度（默认 1.0）
}
-- 口袋 2：2000 ml（2 升）硬壳密封水囊（watertight 允许装液体，密封后腐烂速度降至 25%）
pack:container_pocket {
    description = content.text("内置密封水囊"),
    max_volume_ml = 2000,
    max_weight_milligrams = 2500000,
    watertight = true,
    rigid = true,
    sealed_spoil_multiplier = 0.25,
}
content.add(pack)
```

`:container_pocket` 及所有尺寸型口袋（`ItemSizedPocketOptions`）的完整字段与精确默认值如下：

| 字段名 | 类型与要求 | 默认值 | 作用说明 |
| --- | --- | --- | --- |
| `max_volume_ml` | 非负整数（`:container_pocket` **必填**） | 其余口袋默认 `0` | 口袋最大容积（毫升） |
| `max_weight_milligrams` | 非负整数（`:container_pocket` **必填**） | 其余口袋默认 `0` | 口袋最大承重（毫克，`1000000` = 1 千克） |
| `max_item_length_mm` | 非负整数（可选） | `default_length * sqrt(2)` | 单件物品最大长度（毫米），省略时按容积自动推导 |
| `min_item_length_mm` | 非负整数（可选） | `0` | 单件物品最小长度门槛（毫米），常用于长枪挂带 |
| `max_item_volume_ml` | 非负整数（可选） | 不单设上限 | 单件物品最大体积上限（毫升） |
| `min_item_volume_ml` | 非负整数（可选） | `0` | 单件物品最小体积门槛（毫升），防止碎杂物塞入大仓 |
| `magazine_well_ml` | 非负整数（可选） | `0` | 装入物品后不计入软包外扩体积的免膨胀容积（毫升） |
| `moves` | 非负整数（可选） | `100` | 从该口袋存取物品消耗的基础行动点 |
| `rigid` | `boolean`（可选） | `false` | 硬壳定型：内部物品不会撑大外部物品体积 |
| `watertight` / `airtight` | `boolean`（可选） | `false` | 允许盛装液体（`watertight`）或气体（`airtight`） |
| `open_container` | `boolean`（可选） | `false` | 敞口容器：塞进其他包或倾倒时内容物会洒出 |
| `transparent` | `boolean`（可选） | `false` | 透明口袋，无需打开即可看见内容物 |
| `fire_protection` | `boolean`（可选） | `false` | 阻隔火焰引爆内部弹药或燃料 |
| `holster` | `boolean`（可选） | `false` | 快拔套模式：该口袋最多只能装入 **1 件**物品 |
| `forbidden` | `boolean`（可选） | `false` | 内部专用仓，禁止玩家平时手动塞入普通杂物 |
| `sealed_spoil_multiplier` | 非负小数（可选） | 未启用密封 | 填写后口袋变为**可密封容器**，密封期间腐烂速度乘该系数 |
| `spoil_multiplier` | 非负小数（可选） | `1.0` | 未密封常态下的食物腐烂速度倍率 |
| `weight_multiplier` | 非负小数（可选） | `1.0` | 口袋内物品计算总重时的乘数 |
| `volume_multiplier` | 非负小数（可选） | `1.0` | 口袋内物品占用外部膨胀体积的乘数 |
| `volume_encumber_modifier` | 非负小数（可选） | `1.0` | 口袋装满时附加给穿戴部位的累赘度倍率（`0` 表示不额外增加累赘） |
| `insulation` | 非负小数（可选） | `1.0` | 保温系数，延缓内容物冻结或升温 |
| `allowed_items` | `string[]`（可选） | 无限制 | 仅允许装入列出的物品 ID（至少 1 项，第 1 项自动设为 `default_magazine`） |
| `allowed_flags` / `allowed_materials` | `string[]`（可选） | 无限制 | 仅允许带指定标签（如 `BELT_CLIP`）或指定基础材质的物品放入 |
| `description` | `string \| LocalizedText` | `""` | 物品详情界面中展示的该口袋名称说明 |

### 弹匣袋与弹匣井

弹药存储分两层：**直接装子弹或电量的口袋**用 `:magazine_pocket`（或简化版 `:ammo_pocket`），而**装可拆卸弹匣或电池盒的插槽**用 `:magazine_well`（注意方法名是 `:magazine_well`，没有 `_pocket` 后缀）：

```lua
-- 1) 可拆卸弹匣本体：使用 :magazine_pocket 直接容纳 30 发 9mm 子弹
local mag = content.Item { id = "my_smg_mag", name = "9mm 聚合物弹匣", symbol = "#" }
mag:mass_grams(110):volume_ml(180):material("plastic", 1)
mag:magazine_pocket {
    description = content.text("弹匣供弹仓"),
    ammo_capacities = { ["9mm"] = 30 }, -- 容量必须为正整数
    rigid = true,
}
content.add(mag)

-- 2) 弹匣插槽：注意方法名为 :magazine_well（无 _pocket 后缀），allowed_items 首项为默认预装弹匣
local carbine_kit = content.Item { id = "my_mag_adapter", name = "备用弹匣转换座", symbol = "(" }
carbine_kit:mass_grams(220):volume_ml(160)
carbine_kit:magazine_well {
    allowed_items = { "my_smg_mag", "glockbigmag" },
    rigid = true,
    moves = 80, -- 插拔消耗 80 行动点（默认 100）
}
content.add(carbine_kit)
```

三者分工与校验边界：

- `:magazine_pocket(options)`：生成 `MAGAZINE` 口袋。`ammo_capacities`（`table<string, integer>`，**必填**）至少包含 1 种弹药类型且容量必须为正整数（传空表或 `<= 0` 直接报错）；**不读取** `max_volume_ml` / `max_weight_milligrams`。
- `:ammo_pocket(ammo_type, capacity)`：便捷方法，多次调用会把多种口径容量合并进同一个自动追加的刚性（`rigid = true`）弹药袋中，同时不改变物品原本的弹匣子类型。
- `:magazine_well(options)`：生成 `MAGAZINE_WELL` 弹匣井口袋。支持全部 `ItemSizedPocketOptions` 字段，且额外支持用 `flags` 作为 `allowed_flags` 的简写别名。若提供了 `allowed_items`，数组第 1 项自动成为新生成武器默认预装的 `default_magazine`；未指定 `allowed_items` 时也可单独填写 `default_magazine`（不能为空字符串）。

### 电子存储与线缆尸体袋

电子设备（手机、U 盘、战术终端）使用 `:file_storage_pocket` 存储电子书、照片与配方文件；而动力线缆袋（`CABLE`）和生物尸体内置仿生仓（`CORPSE`）则在 `*.data.lua` 的 `define_item` 中通过 `pockets = { { kind = "..." } }` 声明，并在 `main.lua` 中配合 `:link_cable` 与 `source_monster` 使用：

```lua
-- main.lua：电子存储口袋（memory_kb 单位为 KB；软件物品自身占用空间由 electronic_size_kb 决定）
local tablet = content.Item {
    id = "my_field_tablet", name = "三防电子手账", symbol = ",", electronic_size_kb = 0,
}
tablet:mass_grams(360):volume_ml(240)
tablet:file_storage_pocket {
    description = content.text("内置闪存芯片"),
    memory_kb = 65536, -- 64 MB 闪存容量（65,536 KB，必填）
    max_volume_ml = 10, -- 允许拷入微小虚拟数据条目的体积与质量上限（10 ml / 10 g）
    max_weight_milligrams = 10000,
    rigid = true,
}
content.add(tablet)
```

对于跨载具/设备供电的电缆和特殊静态口袋，在 `*.data.lua` 与 `main.lua` 中分别按如下方式配置：

```lua
-- data/cables.data.lua：静态声明 CABLE 线缆袋（注意静态口袋用 capacity / mass_limit 字符串键）
local ccb = require("ccb")
ccb.content.define_item {
    id = "my_jumper_unit",
    name = ccb.content.text("便携跨接电缆盒"),
    symbol = "&", color = "c_yellow",
    mass = "500 g", volume = "400 ml",
    -- rigid = true 保持线缆盘盒外形体积固定
    pockets = { { kind = "CABLE", capacity = "250 ml", mass_limit = "1 kg", rigid = true } },
}
```

- `:file_storage_pocket(options)`：生成 `E_FILE_STORAGE` 口袋。`memory_kb`（非负整数，**必填**）设定总电子容量（KB）；想让某个软件或数据文件本身占用容量，在该文件物品的 `content.Item` 构造表中填 `electronic_size_kb`。
- `:link_cable(options)`（`ItemDefinition`）：为电缆类物品安装原生接线交互菜单。`cable_length` 默认 `-1`（直接采用该工具的 `max_charges` 作为最大拉线格数），`charge_milliwatts` 设置输电功率（毫瓦），`efficiency` **默认 `0.85`**，`move_cost` **默认 `5`**，`targets` **默认 `{ "no_link", "vehicle_port" }`**（可选 `'ups'`、`'solarpack'`、`'vehicle_battery'`、`'bio_cable'`、`'vehicle_tow'`、`'automatic'`）。
- `define_item` 的 `pockets` 静态口袋 `kind` 取值：完整支持 `"CONTAINER"`、`"MAGAZINE"`、`"MAGAZINE_WELL"`、`"E_FILE_STORAGE"`、`"CABLE"`（存线缆并维护连接端点）、`"CORPSE"`（存放尸体体内未解剖取出的 CBM 仿生件；尸体物品本身可用 `source_monster = "mon_..."` 关联怪物原型）、`"MOD"`（枪械/工具配件槽）及 `"MIGRATION"`（旧存档超容溢出缓冲袋）。注意静态表里容积与承重字段名分别为带单位字符串的 `capacity`、`mass_limit`、`memory_capacity` 和 `sealed_data = { spoil_multiplier = 0.25 }`。

---

## 穿戴护甲与使用动作

### 穿戴护甲与部位防护

穿戴装备通过 `:armor` 设置整体保暖值和同种穿戴件数上限，再调用一到多次 `:armor_portion` 为不同身体区域分别指定覆盖率、累赘度、材质与厚度：

```lua
local jacket = content.Item {
    id = "my_hazmat_jacket", name = content.text("轻型防化夹克"),
    symbol = "[", color = "c_green", category = "armor",
}
jacket:mass_grams(1450):volume_ml(3200) -- 1450 克、3200 毫升
jacket:material("kevlar", 2):material("neoprene", 2)
-- VARSIZE 支持合身裁剪，OUTER 声明穿在外套层
jacket:flag("VARSIZE"):flag("WATERPROOF"):flag("OUTER")
jacket:armor { warmth = 15, max_worn = 1 } -- 保暖值 15（默认 0），最多同时穿 1 件
-- 躯干防护片：95% 覆盖率，2.2 毫米（mm）复合厚度，6 点环境防毒/防酸保护
jacket:armor_portion {
    covers = { "torso" }, encumbrance = 10, coverage = 95,
    materials = { "kevlar", "neoprene" },
    material_thickness = 2.2, environmental_protection = 6,
}
-- 双臂防护片：1.5 毫米氯丁橡胶袖套
jacket:armor_portion {
    covers = { "arm_l", "arm_r" }, encumbrance = 8, coverage = 90,
    materials = { "neoprene" },
    material_thickness = 1.5, environmental_protection = 6,
}
content.add(jacket)
```

护甲构建器的工作细节与默认值：

- `:armor(options?)`：`options` 可整个省略（写 `jacket:armor()` 即可激活无覆盖部位的穿戴属性，例如徽章、吊坠）。新建护甲 `warmth`（保暖值）**默认 `0`**，`max_worn`（同名物品最多同时穿几件）省略时沿用引擎默认值；继承护甲省略字段时保留父级数值。
- `:armor_portion(options)`：调用后会自动开启物品的护甲槽位（无需先调 `:armor` 也能生效，但需要设 `warmth` 时再调 `:armor`）。引擎在全局终结阶段会根据物品标签（如 `PERSONAL`、`SKINTIGHT`、`NORMAL`、`WAIST`、`OUTER`、`BELTED`）和材质自动聚合子部位防护：
    - `covers`（`string[]`，**必填**）：覆盖的主身体部位 ID 数组（如 `{"torso"}`、`{"leg_l", "leg_r"}`、`{"head"}`）。传空表 `{}` 合法（代表不覆盖任何部位），漏传该字段会直接报错。
    - `sub_parts`（`string[]`，可选）：精确限定覆盖的子部位 ID；省略时引擎自动展开 `covers` 下的全部标准子部位。
    - `encumbrance`（累赘度）、`coverage`（近战与远程覆盖率百分比 `0..100`）、`environmental_protection`（防毒/防辐射/防酸雾环境防护）：均为整数，**全部默认 `0`**。
    - `material_thickness`（小数，可选）：该部位的平均材质厚度（毫米），**默认 `0.0`**；实际物理与元素减伤由材质单位抗性乘以厚度得出。
    - `materials`（`string[]`，可选）：该部位参与防护计算的材质 ID 列表。

### 使用回调与内置动作

想在玩家（或 NPC）按下 `a` 激活物品时执行自定义 Lua 逻辑，先用 `ccb.runtime.handler` 注册命名回调，再在物品上调用 `:on_use` 绑定：

```lua
-- 先注册命名回调（版本 1）：返回值代表实际扣除的充能数（0 表示不耗电）
ccb.runtime.handler("my_fold_baton", function(ctx)
    if not ctx:require_wielded() then return 0 end -- 未手持时自动弹出原生提示并中止
    ctx:message("你甩手收起了战术甩棍。", "info")
    -- 原地变形为折叠态物品（active = false 不启动持续耗电；变形后旧 ctx.item 立即失效）
    ctx:transform(ccb.services.types.id("item", "my_shock_baton_folded"), false)
    return 0
end, 1)

local active_baton = content.Item { id = "my_shock_baton_open", copy_from = "my_shock_baton" }
active_baton:clear_use_actions() -- 先清空从父物品继承来的旧激活菜单项
active_baton:on_use("my_fold_baton", content.text("收起甩棍"), content.text("折叠回便携状态"))
content.add(active_baton)
```

`:on_use` 与回调上下文 `ItemUseContext`（`ctx`）的完整契约：

- `:on_use(handler_id, label?, description?, options?)`：
    - `handler_id`（`string`，**必填**）：同一 Mod 通过 `ccb.runtime.handler` 注册的非空回调 ID。
    - `label`（`string | LocalizedText`，可选）：物品动作菜单显示的按钮名；**省略时默认显示 `handler_id`**。建议包一层 `content.text(...)` 支持语言热切换。
    - `description`（`string | LocalizedText`，可选）：物品详情页展示的动作说明。
    - `options`（`ItemUseActionOptions`，可选）：`id` 可显式指定动作槽 ID（最长 128 字符，仅限小写字母、数字、`_` 和 `:`）；`ammo_scale`（非负整数）指定激活前引擎预检所需充能的倍率。
- **回调函数参数 `ctx`（`ItemUseContext`）**：
    - 只读属性：`ctx.character`（实际使用者的 `GameHandle`，可能是玩家或 NPC；若地图机制在无角色情况下触发动作则为 `nil`，**引擎绝不会悄悄替换成玩家角色**）、`ctx.item`（当前被使用的精确物品实例 `GameHandle`）、`ctx.item_id`（物品类型字符串 ID）、`ctx.player_name`（使用者名字或 `nil`）、`ctx.position`（使用位置的现实气泡坐标）、`ctx.item_position`（物品绝对地图坐标）、`ctx.charges`（当前剩余充能）、`ctx.damage_level`（离散损坏等级）。
    - 上下文方法：`ctx:message(text, severity?)`（仅当使用者为玩家时输出消息，无角色时安全空操作，默认 `'neutral'`）、`ctx:require_wielded()`（检查使用者是否正手持该物品，未手持时自动弹出原生提示并返回 `false`）、`ctx:expand_text(text)`（展开片段与对话标签）、`ctx:transform(target_game_id, active?)`（原地把当前物品变形为目标 `GameId<item>`，`active` 默认 `false`，变形后旧 `ctx.item` 句柄立即失效）。
    - **生命周期与返回值**：`ctx` 是借用型临时对象，函数返回后立即失效，**严禁存入模块全局变量**。返回值应为非负整数，代表本次激活实际扣除的充能数（不扣充能返回 `0`）。
- **常用零脚本内置动作构建器**：如果不需要自定义 Lua 逻辑，`ItemDefinition` 还直接提供 `:transform_on_use(opts)`（带耗时、点火或充能检查的原生变形）、`:deploy_furniture(furn_id)`（展开为家具）、`:deploy_appliance(item_id)`（部署家电）、`:deploy_monster(opts)`（放出无人机/宠物）、`:place_trap(opts)`（布置陷阱）、`:firestarter(opts)`（生火工具）、`:capture_creature(max_size)`（捕兽笼）、`:reveal_map(opts)`（揭示大地图）、`:cast_spell(opts)`（激活施法）、`:teach_spells(spells)` 与 `:book(opts)` / `:martial_arts_manual()`（技能书与武术秘籍）。若继承自原版带动作的物品，先调 `:clear_use_actions()` 即可一键清空父级动作。

---

## 合成拆解与地形建造

### 复用材料清单

多个合成配方或地形建造共用的耗材、工具和工具品质，可以先抽成一份独立的 `ccb.content.Requirement`，避免在每处重复抄写替代品列表：

```lua
-- 定义可被多个配方与地形建造共享的材料/工具需求包（name 禁用 plural_text）
local req_wiring = content.Requirement {
    id = "my_req_wiring",
    name = content.text("基础布线工具组"),
}
-- 耗材二选一：4 根金属线 或 6 根导线
req_wiring:component_any {
    { id = "wire", count = 4 },
    { id = "cable", count = 6 },
}
-- 耗电工具二选一：扣除 10 点电烙铁或内置焊机充能（注意 charges 与 count 不可写在同一项内）
req_wiring:tool_any {
    { id = "soldering_iron", charges = 10 },
    { id = "integrated_welder", charges = 10 },
}
req_wiring:quality("SCREW", 1, 1) -- 另需 1 件至少 1 级拧螺丝品质的工具
content.add(req_wiring)
```

`RequirementDefinition` 方法与使用边界：

- `content.Requirement { id?, name? }`：独立注册时填唯一 `id`（`name` 拒绝 `plural_text`）；若仅传给 `Construction` 的内联 `requirements` 字段，可省略 `id`。
- `:component(item_id, count, is_req?)` 与 `:component_any(choices)`：前者要求固定一种材料；后者传入非空稠密数组，玩家凑齐其中**任意一项**即可（每项 `{ id = "...", count = 1, requirement = false }`，`count` **默认 `1`**；当 `requirement = true` 时把 `id` 当作嵌套的另一份 `Requirement` 展开）。注意 `Requirement` 的材料项**没有** `recoverable` 字段，也不设 128 项上限。
- `:tool(item_id, count, is_req?)`、`:tool_charges(item_id, charges, is_req?)` 与 `:tool_any(choices)`：`:tool` 检查持有件数且不消耗，`:tool_charges` 消耗指定电量/充能；在 `:tool_any` 的同一个候选条目里，**`count`（默认 `1`）与 `charges` 互斥，同时填写会直接报错**。
- `:quality(quality_id, level, count)` 与 `:quality_any(choices)`：要求 `count` 件具备至少 `level` 级品质的工具（`:quality_any` 候选项的 `level` 与 `count` 均**默认 `1`**）。
- **跨 Mod 合并需求包**：想往原版或其他 Mod 已有的需求包（如焊接或缝纫需求组）里追加替代工具/材料，调用 `content.merge_requirement(patch_def, alternatives_def?)`，其中第二个参数是无 `id`、无 `name` 的补充候选项构建器。

### 合成配方与专长书籍

CCB **没有** `define_recipe` 静态函数，所有合成配方统一在 `main.lua` 中使用 `ccb.content.Recipe { ... }` 构建并通过 `ccb.content.add(...)` 提交：

```lua
local craft_jacket = content.Recipe {
    id = "my_hazmat_jacket", result = "my_hazmat_jacket",
    category = "CC_ARMOR", subcategory = "CSC_ARMOR_TORSO",
    skill = "tailor", difficulty = 5,
    duration_moves = 18000, -- 制作耗时 18,000 行动点（标准速度下 180 秒 / 3 分钟）
    -- 注意 autolearn 默认为 true！仅限看书或拆解学习的配方务必显式设为 false
    autolearn = false, reversible = true, disassembly_moves = 6000,
}
craft_jacket:requires_skill("fabrication", 3) -- 附加副技能门槛：制造 3 级
craft_jacket:requirement("my_req_wiring", 1) -- 复用 1 份布线需求包
craft_jacket:quality("SEW", 2, 1)
craft_jacket:component_any { { id = "kevlar_plate", count = 2 } }
craft_jacket:component_any {
    { id = "neoprene", count = 4 },
    -- recoverable = false 表示若用塑料布替代制作，日后拆解时无法回收该材料（默认 true）
    { id = "plastic_sheet", count = 6, recoverable = false },
}
content.add(craft_jacket)
```

还可以在提交前继续链式配置专长惩罚、配方书收录、副产物、批量折扣与完工回调：

```lua
-- 克隆本 Mod 当前事务中早先暂存的配方，补充进阶制造规则后再用 edit() 写回
local edit_jacket = content.edit_recipe("my_hazmat_jacket")
edit_jacket:proficiency("prof_polymer_working", {
    required = false, -- false 允许未掌握专长时强行开工，但耗时乘 1.5 倍且承受 0.5 技能惩罚
    time_multiplier = 1.5,
    skill_penalty = 0.5,
})
edit_jacket:book("textbook_tailor", 4, { hidden = false }) -- 裁缝 4 级时可从裁缝教科书习得
edit_jacket:learn_by_disassembly("tailor", 4)
edit_jacket:byproduct("rag", 2) -- 每次完工额外产出 2 块碎布副产物
edit_jacket:batch_discount(30, 5) -- 批量制作达 5 件时最多节省 30% 时间
edit_jacket:on_complete("my_on_jacket_crafted")
content.edit(edit_jacket)
```

`Recipe` 构造选项与链式方法的精确默认值和避坑要点：

- **高频踩坑：`autolearn` 默认是 `true`！** 只要你不显式写 `autolearn = false`，角色主技能达到 `difficulty` 时就会自动学会该配方。凡是希望仅限翻阅配方书（`:book(...)`）、拆解学习（`:learn_by_disassembly`）或脚本解锁的配方，**务必显式写上 `autolearn = false`**（彻底禁止写进已学列表则用 `never_learn = true`）。
- **核心构造默认值**：
    - `category` / `subcategory`：普通配方省略时分别**默认 `"CC_OTHER"` 与 `"CSC_OTHER_OTHER"`**；仅 `uncraft = true` 的拆解配方默认为空字符串 `""`。
    - `difficulty` **默认 `0`**，`duration_moves` **默认 `100`**，`result_multiplier`（单次产出倍数）**默认 `1`**，`activity_level`（体力消耗系数）**默认 `1.0`**。
    - `reversible` **默认 `false`**；一旦设置了大于 `0` 的 `disassembly_moves`（拆解耗时），`reversible` 会**自动开启为 `true`**，直接复用本配方中 `recoverable ~= false` 的材料生成可逆拆解。
    - 容器包装：`container` 指定装入容器 ID（填了即自动开启 `contained = true`），`sealed` **默认 `true`**；`character_resources = { mana = 0, stamina = 0 }` 可扣除制作时的法力或耐力。
    - 无实体产出脚本配方：省略 `result` 并填写 `name`、`:on_complete("handler_id")` 与 `scripted_output = true`，即可把制作结果完全交给 Lua 回调发放。
- **链式方法全集**：
    - `:component(id, count, is_req?, recoverable?)` / `:component_any(choices)`：与 `Requirement` 的区别有两点——一是 `:component_any` 和 `:tool_any` 的候选数组限制为 **1–128 项**；二是每项支持 `recoverable`（布尔，**默认 `true`**，设为 `false` 时拆解无法回收该耗材）。
    - `:requires_skill(skill_id, level)` 与 `:requires_stat(stat_name, min)`：追加副技能门槛或四维属性门槛（`"strength"` / `"dexterity"` / `"intelligence"` / `"perception"`，传 `0` 清除门槛）。
    - `:proficiency(prof_id, options?)`：关联制作专长。`required` **默认 `false`**（设为 `true` 则未掌握专长禁止开工），`time_multiplier` **默认 `0.0`**，`learning_time_multiplier` **默认 `1.0`**，另可设 `skill_penalty` 与 `max_experience_turns`。
    - `:book(book_item_id, skill_level?, options?)`：把配方写进指定书籍物品（对应原版 JSON 的 `book_learn`）。`skill_level` 省略（内部传 `-1`）时自动按书籍与配方难度决定解锁等级；`options` 支持 `{ name = ..., hidden = false }`。
    - `:learn_automatically(skill_id, level)` 与 `:learn_by_disassembly(skill_id, level)`：自定义多技能自动习得条件（调用后会自动把 `autolearn` 设为 `true`）或拆解反推配方的技能门槛。
    - `:byproduct(item_id, count)` / `:byproducts_from_group(group_id)` / `:result_charges(charges)`：固定副产物、按掉落组随机抽取副产物，或覆盖主产物的初始充能/份数。
    - `:batch_discount(max_percent, at_batch)` / `:batch_setup(setup_moves, max_batch?)` / `:step(step_opts)`：配置批量制作时间折扣、共享准备工序或分段多工序（含 `attention = "unattended"` 离人发酵/烘烤工序）。
    - `content.retire_recipe(id, result)`：在后续版本废弃旧配方时使用，保留存档查找兼容性但从制作列表中退役。

### 独立拆解配方

对于无法合成、只能在世界里捡到并拆解的物品，或者拆解回收物与合成耗材不对称的装备，单独创建一个 `uncraft = true` 的 `Recipe`：

```lua
-- uncraft = true 表示仅写入拆解表（按 result 物品作为拆解目标，无需填 category）
local uncraft_baton = content.Recipe {
    id = "my_shock_baton_uncraft",
    result = "my_shock_baton",
    uncraft = true,
    skill = "fabrication",
    difficulty = 2,
    duration_moves = 900, -- 拆解耗时 900 行动点（9 秒）
}
uncraft_baton:quality("SCREW", 1, 1)
uncraft_baton:component("steel_chunk", 1) -- 拆解固定回收 1 块钢块与 2 块废金属
uncraft_baton:component("scrap", 2)
-- upsert_uncraft 可安全新增或按加载顺位覆盖原版/前序 Mod 同物品的既有拆解方案
content.upsert_uncraft(uncraft_baton)
```

- `uncraft = true`：将该条目写入引擎拆解字典（以 `result` 物品 ID 为拆解目标键），不会出现在合成菜单中，且无需填写 `category` 与 `subcategory`。
- `content.add` vs `content.upsert_uncraft`：若目标物品此前没有任何拆解定义，用 `content.add(uncraft_baton)` 即可；若原版或前序 Mod 已经为 `result` 定义过拆解方案（包括 `reversible = true` 生成的方案），用 `content.upsert_uncraft(uncraft_baton)` 可按加载顺位安全覆盖而不会报重复定义错误。

### 建造分组与施工蓝图

世界地图上的地形与家具施工菜单（`*` 键）由两层构成：`ConstructionGroup` 定义菜单里显示的施工名称，`Construction` 定义每一条具体的前置地形、技能、工具品质、耗材与完工地形：

```lua
-- 用 upsert_construction_group 注册施工菜单分组，方便多工序或多 Mod 共享同一分组名
local group = content.ConstructionGroup {
    id = "my_build_purifier_pad",
    name = content.text("浇筑净水信标混凝土基座"), -- 仅接受单数 text
}
content.upsert_construction_group(group)

local build = content.Construction {
    id = "my_constr_purifier_pad",
    group = "my_build_purifier_pad",
    category = "CONSTRUCT",
    post_terrain = "t_concrete", -- 完工后将目标格替换为混凝土地面（f_* 前缀则生成家具）
    byproducts = "trash_forest", -- 完工后按物品组刷出清理杂物
    duration_moves = 12000, -- 施工耗时 12,000 行动点（2 分钟）
    activity_level = 1.5, -- 体力消耗强度倍率（默认 1.0）
}
build:requires_skill("fabrication", 2)
build:pre_terrain("t_dirt") -- 仅允许在泥土地格上动工
build:precheck("check_empty") -- 要求目标格无障碍物与生物占据
build:using_requirement("my_req_wiring", 1)
content.add(build)
```

建造系统的关键字段与静态写法对比：

- `ConstructionGroup` + `content.upsert_construction_group(group)`：`name` 省略时**默认等于 `id`**（拒绝 `plural_text`）。推荐始终用 `upsert_construction_group` 注册分组，方便多个施工阶段（例如“草地挖基坑 → 泥地浇混凝土”）或多个可选 Mod 共享同一个菜单分组而不冲突。
- `Construction { ... }` 构造字段：
    - `id` 与 `group` **必填**；`category` 为施工分类标签（如 `"CONSTRUCT"`、`"FURN"`、`"REPAIR"`、`"UTILITY"`）。
    - `post_terrain`（`string`，可选）：完工后生成的地形（`t_*`）或家具（`f_*`）ID；引擎会根据前缀自动识别是地形还是家具。
    - `duration_moves` **默认 `0`**，`activity_level` **默认 `1.0`**，`byproducts` 可填完工后在脚下生成的物品掉落组（`ItemGroup`）ID，`pre_note` 可附加施工提示文本。
    - `requirements`：可传入一份未填 `id` 的内联 `content.Requirement {}` 构建器，无需单独全局注册一份 `Requirement`。
- `Construction` 链式条件：`:requires_skill(skill_id, level)` 设置多项技能要求；`:using_requirement(req_id, multiplier)` 引用已注册的公用 `Requirement`；`:pre_terrain(ter_or_furn_id)` 限定施工前该格必须是什么地形或家具；`:pre_flag(flag_id, force_terrain?)` 与 `:post_flag(flag_id)` 按地形/家具标签筛选或打标；`:precheck(name)` 调用引擎内置场地检查（如 `"check_empty"`、`"check_support"`、`"check_deconstruct"`）。
- **在 `*.data.lua` 中静态定义**：纯静态建造条目也可以在 `*.data.lua` 中直接调用 `ccb.content.define_construction { id = ..., group = ..., duration = "30 m", skill = "fabrication", difficulty = 2, pre_terrain = { "t_dirt", "t_grass" }, post_terrain = "t_concrete", pre_checks = { "check_empty" }, components = { { { id = "concrete", count = 5 } } } }`，适合无需动态拼装的大批量建筑表。

> **下一步参考**：完整物品、配方与建造类签名可查阅 [内容定义 API 字典](../reference/content.md)，运行时背包增删与物品属性读取见 [物品、背包与交易服务](../reference/services-items.md)。想给本页创建的工具加上充能冷却、状态效果、法术命中与跨存档定时脉冲，请继续阅读 [做道具、法术和效果](active-items-buffs-and-tasks.md)。
