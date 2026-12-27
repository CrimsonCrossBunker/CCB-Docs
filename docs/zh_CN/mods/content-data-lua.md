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
translation_source_fingerprint: 74f55900d4c3355c5773424f19e87170358c0b3446bac563de98e9f959c86eee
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

想给游戏一口气添上几十件物品、食物、武器、怪物或法术？只要记住一条清爽的分工：

- **静态设定**（摆在游戏里的物品、怪物、地形、载具）放 `*.data.lua` 文件。
- **动态效果**（点一下物品发生什么、进世界发消息、定时任务）放 `main.lua`。

查全部字段时，随时翻 **[内容定义字典](../api/lua/v1/reference/content.md)** 和 **[速查表](../api/lua/v1/cheatsheet.md#content-builders-and-data-lua)**。

## 先在 `mod.lua` 里打开 `.data.lua` 开关

把 `ordered_data_files = true` 加进 `mod.lua`，游戏就会按文件名顺序自动读取你的 `*.data.lua` 文件：

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("My Content Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
}
```

- `ordered_data_files`（布尔值，可选，默认 `false`）：打开后按文件名顺序加载 `.data.lua`。
- `data_path`（字符串，可选）：只想扫描 Mod 下某个子目录（比如 `"data"`）时再填。

下面每种资产都拆成独立短例，你可以直接复制进任意 `.data.lua`（只有配方写在 `main.lua` 或它 `require` 的 `.lua` 文件里）。

## 1. 一件普通物品

`define_item` 用来定义常规物品；不填 `name` 时会沿用模板或以 ID 兜底，不填 `symbol` 时默认显示 `"?"`：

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

| 字段 | 必填？ | 默认值 / 说明 |
| --- | --- | --- |
| `id` | **必填** | 全游戏唯一的稳定代号 |
| `name` | 可选 | 单复数可用 `plural_text("单数", "复数")`；省略时沿用 `copy_from` 或默认名 |
| `description` | 可选 | 只接受单数文字，传 `plural_text` 会直接报错 |
| `mass` / `volume` / `price` | 可选 | 带单位的字符串（如 `"120 g"`、`"150 ml"`、`"15 USD"`） |
| `symbol` / `color` | 可选 | 字符图标（无继承时默认 `"?"`）与原生颜色名 |

想给物品绑自定义 Lua `:on_use` 按钮时，改在 `main.lua` 里用 `ccb.content.Item { ... }`（见[第 1 章](./quickstart.md)）。

## 2. 一份食物或饮料

在 `define_item` 里加上 `comestible` 表，它就变成能吃喝的消耗品：

```lua
local ccb = require("ccb")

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
```

- `comestible.kind`：可选 `"FOOD"`（食物）、`"DRINK"`（饮料）或 `"MED"`（药品）。
- `calories`（热量）、`quench`（解渴值，负数表示越吃越渴）、`fun`（心情加成），不填沿用继承或原生默认 `0`。
- `shelf_life`：保质期，直接写 `"90 days"` 这类带单位文字。

## 3. 一把近战武器

在 `define_item` 里加上 `melee_damage`，再配一个命中修正 `accuracy`：

```lua
local ccb = require("ccb")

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

- `melee_damage`：写伤害类型与数值，例如 `{ bash = 14 }` 或 `{ cut = 10, stab = 6 }`。
- `accuracy`（可选）：近战命中修正，省略时沿用 `copy_from` 或默认 `0`。

## 4. 一条合成配方（写在 `main.lua` 或普通 `.lua` 里）

配方需要用 `ccb.content.Recipe` 创建，再用 `ccb.content.add` 提交（当前没有 `define_recipe`；分类扩展用 `define_recipe_category`）：

```lua
local ccb = require("ccb")

local recipe = ccb.content.Recipe {
    id = "sample_filter_core",
    result = "sample_filter_core",
    skill = "fabrication",
    difficulty = 2,
    duration_moves = 1500,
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

- `category` / `subcategory`（可选）：默认 `"CC_OTHER"` 和 `"CSC_OTHER_OTHER"`。
- `difficulty`（可选，默认 `0`）、`duration_moves`（可选，默认 `100`）、`autolearn`（可选，默认 `true`）。
- `:component_any` / `:tool_any`：列表中任选一种材料或工具即可（这里是 2 个废金属 **或** 1 块钢）。
- 需要技能门槛、副产物、书籍或拆解时，可继续链式调用 `:quality(...)`、`:requires_skill(...)`、`:byproduct(...)`、`:book(...)` 或设置 `reversible = true`。

## 5. 一只新怪物

用 `copy_from` 借用原版丧尸的基础属性，只覆盖想改的部分最省力：

```lua
local ccb = require("ccb")

ccb.content.define_monster {
    id = "mon_sample_drone",
    copy_from = "mon_zombie",
    name = ccb.content.text("calibration drone"),
    description = ccb.content.text("A salvaged maintenance drone on patrol."),
    default_faction = "bot",
    vision_day = 24,
    vision_night = 8,
    aggression = 20,
    morale = 100,
}
```

- `id`（**必填**）：怪物唯一 ID。
- `copy_from`（可选）：填 `"mon_zombie"` 就会继承原版血量、速度和尺寸，省掉几十个重复字段。
- 想加自定义攻击或 AI，可配合 `ccb.content.MonsterAttack`、`Species` 和 `Behavior`（现成范例见 CCB `data/mods/Lua_First_Example/content/monsters_and_ai.lua`）。

## 6. 一个新法术

法术静态属性放 `.data.lua`，命中后的效果交给 `main.lua` 里注册的 `impact_handler`：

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

- `id` 或 `abstract`（二选一，**必填**）：普通法术填 `id`，只作继承母模板填 `abstract`。
- `shape`：`"blast"` 表示以目标为中心扩散；`valid_targets` 控制可施放对象。
- `impact_handler`（可选）：填写你在 `main.lua` 用 `ccb.runtime.handler` 注册的函数名。

## 7. 一个突变或开局特质

`define_mutation` 既能做随机突变，也能做创建角色时选的开局特质：

```lua
local ccb = require("ccb")

ccb.content.define_mutation {
    id = "SAMPLE_KEEN_EAR",
    name = ccb.content.text("Keen Ear"),
    description = ccb.content.text("You notice faint machinery hums early."),
    points = 1,
    valid = true,
    purifiable = true,
}
```

- `points`（整数，可选）：选它消耗的创建点数（填负数就是给点数的负面特质）。
- `valid`（布尔值，可选）：设为 `true` 才允许通过突变获得。
- `purifiable`（布尔值，可选）：设为 `true` 才能用净化剂移除；省略字段均沿用 `copy_from` 或原生默认。

## 8. 地形、家具、载具零件与整车

这四类同样各自独立定义，按需抄用即可。

### 地形（`define_terrain`）

```lua
local ccb = require("ccb")

ccb.content.define_terrain {
    id = "t_sample_grating",
    copy_from = "t_metal_floor",
    name = ccb.content.text("perforated grating"),
    move_cost = 2,
    transforms_into = "t_floor",
}
```

- `move_cost`：踩过这格的移动消耗；`transforms_into`：被破坏后变成哪种地形。未填字段沿用 `t_metal_floor`。

### 家具（`define_furniture`）

```lua
local ccb = require("ccb")

ccb.content.define_furniture {
    id = "f_sample_terminal",
    copy_from = "f_console",
    name = ccb.content.text("diagnostic console"),
    move_cost_mod = 4,
    required_strength = 6,
}
```

- `move_cost_mod`：额外增加的移动消耗；`required_strength`：拖动它所需的最小力量。未填字段沿用 `f_console`。

### 载具零件（`define_vehicle_part`）

```lua
local ccb = require("ccb")

ccb.content.define_vehicle_part {
    id = "sample_cargo_bin",
    copy_from = "trunk",
    name = ccb.content.text("reinforced cargo bin"),
    description = ccb.content.text("A bolted metal cargo bin."),
    categories = { "cargo" },
    location = "center",
    durability = 200,
    size = "150 L",
}
```

- `categories` / `location`：零件分类与安装位置层；`durability`：耐久；`size`：货舱容积。

### 整车（`define_vehicle`）

```lua
local ccb = require("ccb")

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

- `mounts` 像搭积木：每一项 `{ x, y, parts = { ... } }` 按安装顺序决定该格装哪些零件（可选 `z` 字段指定多层甲板）。

## 偷个懒：用 `copy_from` 微调原版内容

不必从头重抄几十个字段，给原版条目打小补丁只要 6 行：

```lua
local ccb = require("ccb")

ccb.content.define_mutation {
    id = "ANIMALEMPATH",
    copy_from = "ANIMALEMPATH",
    starting_trait = true,
}
```

- **`copy_from` 填别的 ID**：克隆模板，只改你写出来的字段。
- **`copy_from` 填自己的 `id`**：原地微调原版（或前面加载的 Mod）的同名条目。
- **`abstract = true`**：做只供继承、不刷进世界的母模板（部分类型如法术、载具写作 `abstract = "模板ID"`）。
- **三种常用小工具**：
  - `ccb.content.edit_item(id)`（另有 `edit_mutation`、`edit_spell` 等）：修改**自己 Mod** 前面刚添加的条目。
  - `ccb.content.upsert_item(def)`：在你当前 Mod 加载位置新增或替换一条物品。
  - `ccb.content.extend_item_group(def)`：往原版掉落表里**追加**新物品，不冲掉原有条目。

## 让文字支持多语言：`ccb.content.text(...)`

想让别人把你的 Mod 翻译成其他语言？用下面三个自带函数包住静态文字（需要区分语境时，把上下文填进最后一个参数即可）：

```lua
-- 单数文字：text(原文, 上下文?)
name = ccb.content.text("filter core")
name = ccb.content.text("spring", "season")

-- 单复数文字：plural_text(单数, 复数, 上下文?)
name = ccb.content.plural_text("filter core", "filter cores")
name = ccb.content.plural_text("charge", "charges", "battery")

-- 不导出到翻译清单的内部文字：text_without_extraction(单数, 复数?, 上下文?)
description = ccb.content.text_without_extraction("Internal debug tag.")
```

- 普通引号字符串也能写，只是不会自动进翻译表。
- `description` 这类长说明只接受单数文字，传 `plural_text` 会触发报错（如 `item description does not accept plural text`）。
- 游戏运行时动态拼出的句子，改用 `ccb.services.translate(text, context?)` 和 `ccb.services.translate_plural(singular, plural, count, context?)`。
- 准备导出翻译清单时运行 `python3 tools/lua_api/extract_translations.py <mod_dir>`。

内容备齐了！下一章让物品和游戏世界真正动起来：**[第 3 章：写使用效果、回血与选项弹窗](./scripting-and-services.md)**。
