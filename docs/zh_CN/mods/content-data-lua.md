---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.content-data-lua
title: 使用 .data.lua 定义声明式内容
language: zh_CN
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/content/cleanwater_charm.lua
- data/mods/Lua_First_Example/content/items_and_tools.lua
- data/mods/Xedra_Evolved/mod.lua
- data/mods/Xedra_Evolved/items/resources.data.lua
source_symbols:
- CcbPlatformContent.define_item
- CcbPlatformContent.define_monster
- CcbPlatformContent.define_mutation
- CcbPlatformContent.define_spell
- CcbPlatformContent.define_terrain
- CcbPlatformContent.define_furniture
- CcbPlatformContent.define_vehicle
- CcbPlatformContent.text
- CcbPlatformContent.plural_text
- ordered_data_files
source_queries: []
source_fingerprint: 79b18957e0f9cce869ec19229e16a4a052fe958e98c96dcdf1dd693bc6927d9f
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5825a5de55b09bec96db7719862d234ae89bb33e333afd27949d9bc48cce55ab
prerequisites:
- mods.quickstart
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/content-data-lua/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/content-data-lua/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/content-data-lua/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/content-data-lua/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/cleanwater_charm.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/cleanwater_charm.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/items_and_tools.lua
- path: data/mods/Xedra_Evolved/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Xedra_Evolved/mod.lua
- path: data/mods/Xedra_Evolved/items/resources.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Xedra_Evolved/items/resources.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.content-data-lua%29%3A+&body=Document+ID%3A+mods.content-data-lua%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 使用 `.data.lua` 批量加内容

想给游戏一口气添上几十件新物品、好吃的食物、趁手的武器、新怪物和酷炫法术？最清爽的做法是记住一句话：

- **静态配置**（新物品、食物、武器、怪物、地形、载具）放 `.data.lua` 文件。
- **动态效果**（点一下物品发生什么、进入世界发消息、每回合倒计时）放 `main.lua`（上一章已经写过了）。

想查某个类型的全部可选字段，随时翻 **[内容定义字典](../api/lua/v1/reference/content.md)** 和 **[速查表](../api/lua/v1/cheatsheet.md#content-builders-and-data-lua)**。

## 先在 `mod.lua` 里打开 `.data.lua` 开关

把 `ordered_data_files = true` 加进 `mod.lua`，游戏就会按文件名顺序自动读取你的 `*.data.lua`：

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("My Content Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
    -- 可选：data_path = "data"，指定只读取 Mod 目录下的某个子文件夹
}
```

下面每个例子都可以直接复制到任意 `.data.lua` 文件里（只有配方写在 `main.lua` 或它 `require` 的 `.lua` 文件里）。

## 1. 一件普通物品

```lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "sample_filter_core",
    category = "spare_parts",
    name = ccb.content.plural_text("filter core", "filter cores"),
    description = ccb.content.text("A replaceable ceramic core for water purifiers."),
    mass = "120 g",
    volume = "150 ml",
    price = "15 USD",
    stack_size = 4,
    materials = { "ceramic" },
    symbol = "o",
    color = "light_cyan",
}
```

- `id`：全游戏唯一的代号。
- `name`：物品名称；`plural_text("单数", "复数")` 在英文下会自动区分 `1 filter core` 和 `3 filter cores`。
- `mass` / `volume` / `price`：直接写带单位的文字，比如 `"120 g"`、`"150 ml"`、`"15 USD"`，不用自己换算。
- 如果想给物品绑上自定义 Lua 使用效果（`:on_use`），就在 `main.lua` 里用上一章的 `ccb.content.Item { ... }`。

## 2. 食物和近战武器

在 `define_item` 里加上 `comestible` 就是食物/饮料，加上 `melee_damage` 就是武器：

```lua
local ccb = require("ccb")

-- 一块顶饱又解压的坚果饼干
ccb.content.define_item {
    id = "sample_nut_biscuit",
    name = ccb.content.plural_text("nut biscuit", "nut biscuits"),
    description = ccb.content.text("Crisp, filling, and surprisingly tasty."),
    mass = "80 g",
    volume = "120 ml",
    price = "4 USD",
    symbol = "%",
    color = "brown",
    comestible = {
        kind = "FOOD",
        calories = 320,
        quench = -2,
        fun = 6,
        shelf_life = "90 days",
    },
}

-- 一根顺手的加强扳手
ccb.content.define_item {
    id = "sample_heavy_wrench",
    name = ccb.content.plural_text("heavy wrench", "heavy wrenches"),
    description = ccb.content.text("Good for loose bolts and uninvited zombies."),
    mass = "950 g",
    volume = "500 ml",
    price = "25 USD",
    materials = { "steel" },
    symbol = ";",
    color = "light_gray",
    melee_damage = { bash = 14 },
    accuracy = 1,
}
```

- `comestible.kind` 可以是 `"FOOD"`（食物）、`"DRINK"`（饮料）或 `"MED"`（药品）。
- `calories` 是热量，`quench` 是解渴值（负数表示吃了会口渴），`fun` 是吃下去的心情加成，`shelf_life` 支持直接写 `"90 days"` 这样的时长。
- `melee_damage` 写伤害类型和数值（比如 `{ bash = 14 }` 或 `{ cut = 10, stab = 6 }`）；`accuracy` 是命中修正。

## 3. 一条合成配方（写在 `main.lua` 或普通 `.lua` 里）

配方需要通过 `ccb.content.Recipe` 创建再用 `ccb.content.add` 提交（当前没有 `define_recipe`，分类扩展用 `define_recipe_category`）：

```lua
local ccb = require("ccb")

local recipe = ccb.content.Recipe {
    id = "sample_filter_core",
    result = "sample_filter_core",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 2,
    duration_moves = 1500,
    autolearn = true,
}
recipe:component_any {
    { id = "scrap", count = 2 },
    { id = "steel_chunk", count = 1 },
}
recipe:tool_any {
    { id = "hammer", count = 1 },
    { id = "rock", count = 1 },
}
ccb.content.add(recipe)
```

- `component_any`：括号里任选一种材料就够（2 个废金属 **或** 1 块钢）。
- `tool_any`：有任意一把工具就行（锤子 **或** 石头）。
- 想加技能要求、副产物、参考书或允许拆解，还可以用 `:quality(...)`、`:requires_skill(...)`、`:proficiency(...)`、`:byproduct(...)`、`:book(...)` 和 `reversible = true`。

## 4. 一只新怪物

```lua
local ccb = require("ccb")

ccb.content.define_monster {
    id = "mon_sample_drone",
    copy_from = "mon_zombie",
    name = ccb.content.text("calibration drone"),
    description = ccb.content.text("A salvaged maintenance drone running simple patrol loops."),
    default_faction = "bot",
    vision_day = 24,
    vision_night = 8,
    aggression = 20,
    morale = 100,
}
```

- `copy_from = "mon_zombie"` 让我们直接借用丧尸的基础身材和属性，只改想改的部分。
- 想做自定义特殊攻击或更聪明的行为，可以配合 `ccb.content.MonsterAttack`、`ccb.content.Species` 和 `ccb.content.Behavior`（游戏源码 `data/mods/Lua_First_Example/content/monsters_and_ai.lua` 里有现成范例）。

## 5. 一个新法术

```lua
local ccb = require("ccb")

ccb.content.define_spell {
    id = "sample_pulse_ping",
    shape = "blast",
    name = ccb.content.text("Acoustic Ping"),
    description = ccb.content.text("Emits a harmless diagnostic pulse."),
    flags = { "SILENT", "NO_EXPLOSION_SFX" },
    valid_targets = { "self", "hostile", "ally" },
    min_range = 0,
    min_aoe = 1,
    max_aoe = 1,
    max_level = 1,
    base_casting_time = 75,
    impact_handler = "sample_pulse_impact",
}
```

- `shape = "blast"` 表示以目标为中心扩散；`valid_targets` 控制能对着谁施放。
- `impact_handler` 填写你在 `main.lua` 里用 `ccb.runtime.handler` 注册的函数名，法术命中时就会运行它。

## 6. 一个突变或开局特质

```lua
local ccb = require("ccb")

ccb.content.define_mutation {
    id = "SAMPLE_KEEN_EAR",
    name = ccb.content.text("Keen Ear"),
    description = ccb.content.text("You notice faint machinery hums sooner than most."),
    points = 1,
    valid = true,
    purifiable = true,
}
```

- `points = 1` 表示选它要花 1 个创建点数（填负数就是给玩家加点数的负面特质）。
- `valid = true` 允许突变获得，`purifiable = true` 表示可以用净化剂消掉。

## 7. 新地形、新家具与小推车

```lua
local ccb = require("ccb")

ccb.content.define_terrain {
    id = "t_sample_grating",
    copy_from = "t_metal_floor",
    name = ccb.content.text("perforated grating"),
    move_cost = 2,
    transforms_into = "t_floor",
}

ccb.content.define_furniture {
    id = "f_sample_terminal",
    copy_from = "f_console",
    name = ccb.content.text("diagnostic console"),
    move_cost_mod = 4,
    required_strength = 6,
}

ccb.content.define_vehicle_part {
    id = "sample_cargo_bin",
    copy_from = "trunk",
    name = ccb.content.text("reinforced cargo bin"),
    description = ccb.content.text("A bolted metal cargo bin with moderate durability."),
    categories = { "cargo" },
    location = "center",
    durability = 200,
    size = "150 L",
}

ccb.content.define_vehicle {
    id = "sample_cart",
    name = ccb.content.text("Utility Cart"),
    mounts = {
        { x = 0, y = 0, parts = { "frame", "seat", "sample_cargo_bin" } },
        { x = 0, y = -1, parts = { "frame", "wheel" } },
        { x = 0, y = 1, parts = { "frame", "wheel" } },
    },
}
```

- `mounts` 就像搭乐高：每个 `{ x, y, parts = { ... } }` 决定车上那一格装哪些零件。

## 8. 偷个懒：用 `copy_from` 直接改原版内容

不必每次都从零填满几十个字段，学会 `copy_from` 能省掉九成力气：

```lua
local ccb = require("ccb")

-- 把原版“动物亲和”特质改成开局就能选
ccb.content.define_mutation {
    id = "ANIMALEMPATH",
    copy_from = "ANIMALEMPATH",
    starting_trait = true,
}
```

顺便记住 4 个实用小技巧：

- **`copy_from` 写别人的 ID**：复制一份原版模板，只改你写出来的那几个字段，没写的自动沿用原版。
- **`copy_from` 写自己的 ID**：就像上面例子那样，直接对原版（或排在前面的 Mod）做小微调。
- **`abstract = true`**：做一个“只给别人抄、不会真的刷进游戏”的母模板（部分类型写作 `abstract = "template_id"`，按字典提示填即可）。
- **改本 Mod / 改其他 Mod 的三种小工具**：
  - `ccb.content.edit_item(id)`（还有 `edit_recipe`、`edit_mutation`、`edit_spell` 等）：只用来修改**你自己的 Mod 前面刚加过**的内容。
  - `ccb.content.upsert(def)` / `upsert_item(def)`：在你当前 Mod 的加载位置新增或覆盖一条内容。
  - `ccb.content.extend_item_group(def)`：往原版或别的 Mod 的掉落表里**追加**你的新物品，不冲掉原来的东西。

## 9. 让文字支持多语言：`ccb.content.text(...)`

想让别人把你的 Mod 翻译成中文、英文、日文？用下面三个自带函数包住静态文字（需要区分语境时，把上下文直接填在最后一个参数里）：

```lua
-- 普通单数文字：text(原文, 上下文?)
name = ccb.content.text("filter core")
name = ccb.content.text("spring", "season")

-- 区分单复数的文字：plural_text(单数, 复数, 上下文?)
name = ccb.content.plural_text("filter core", "filter cores")
name = ccb.content.plural_text("charge", "charges", "battery")

-- 暂时不想导进翻译列表的文字：text_without_extraction(单数, 复数?, 上下文?)
description = ccb.content.text_without_extraction("Internal debug tag.")
```

- 普通引号字符串也可以直接写，只是不会自动进翻译列表。
- `description` 这类长说明只收单数文字，别传 `plural_text`。
- 运行时动态拼出来的提示语，用 `ccb.services.translate(text, context?)` 和 `ccb.services.translate_plural(singular, plural, count, context?)`。
- 等 Mod 写完准备找人翻译时，跑一下 `python3 tools/lua_api/extract_translations.py` 就能把所有要翻译的句子导出来。

内容备齐了！下一章让物品和游戏世界真正动起来：**[第 3 章：写使用效果、回血与选项弹窗](./scripting-and-services.md)**。
