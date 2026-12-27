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
translation_source_fingerprint: d360e0a1f025d550828f753a2fc9e6d5bb63e5b999e2a01391c3f96391d0ef34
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

# 使用 `.data.lua` 定义声明式内容

在 CCB Lua Platform v1 中，静态内容（物品、配方、怪物、法术、突变、地形/家具、载具等）都是通过 `ccb.content` 注册的类型化原生定义，而不是松散的 JSON 键树。

本章配套字典：[内容定义字典](../api/lua/v1/reference/content.md) · [速查表：内容构建器](../api/lua/v1/cheatsheet.md#content-builders-and-data-lua)。

## 两种内容注册方式

CCB 支持两种互补方式，它们进入同一条事务化原生注册管线：

| 方式 | 适用场景 | 启用方式 | 典型 API |
| --- | --- | --- | --- |
| **有序静态 `.data.lua`** | 大量声明式内容、跨 Mod 继承（`copy_from`）、与本体/联动目录按加载顺序交错覆盖 | 在 `mod.lua` 中设置 `ordered_data_files = true` | `ccb.content.define_item`、`define_monster`、`define_mutation`、`define_spell`、`define_terrain`、`define_furniture`、`define_vehicle`、`define_vehicle_part` 等 |
| **Builder 对象 (`main.lua` / `content/*.lua`)** | 链式构建、需要动态计算参数、或定义配方 (`Recipe`) 等专用对象 | 在 `main.lua` 或其 `require` 的模块中调用 | `ccb.content.Item { ... }` + `ccb.content.add(...)`、`ccb.content.Recipe { ... }`、`ccb.content.Monster { ... }`、`ccb.content.EffectType { ... }` 等 |

在 `mod.lua` 中开启有序 `.data.lua` 加载：

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("My Content Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
    -- 可选：data_path = "data", 指定相对于 Mod 根目录的有序数据目录
}
```

## 1. 物品（Item）

在 `.data.lua` 中使用 `ccb.content.define_item`：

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

若需要绑定 Lua 使用回调（`:on_use`）或链式修改，则在 `main.lua` / `content/*.lua` 中使用 Builder `ccb.content.Item`（见[上一章](./quickstart.md)）。

## 2. 配方（Recipe）

配方通过 `ccb.content.Recipe` 构建并用 `ccb.content.add` 提交（当前 `ccb_platform_v1.d.lua` 不提供 `define_recipe`，分类扩展使用 `define_recipe_category`）：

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

还可使用 `:quality(...)`、`:requires_skill(...)`、`:proficiency(...)`、`:byproduct(...)`、`:book(...)` 与 `reversible = true`（支持解体）等方法。

## 3. 怪物（Monster）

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

复杂行为树与自定义特殊攻击可搭配 `ccb.content.MonsterAttack`、`ccb.content.Species` 与 `ccb.content.Behavior`（参见 CCB 源码 `data/mods/Lua_First_Example/content/monsters_and_ai.lua`）。

## 4. 法术（Spell）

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

`impact_handler` 指向一个已通过 `ccb.runtime.handler` 注册的命名 Lua 回调。

## 5. 突变与特质（Mutation）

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

-- 继承并微调已有突变：
ccb.content.define_mutation {
    id = "ANIMALEMPATH",
    copy_from = "ANIMALEMPATH",
    starting_trait = true,
}
```

## 6. 地形与家具（Terrain / Furniture）

地形与家具共享基类 `StaticMapTileOptions`（支持 `id` / `abstract` / `copy_from`、`symbol`、`color`、`looks_like`、`connect_groups` 等）：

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
```

## 7. 载具与载具部件（Vehicle / Vehicle Part）

```lua
local ccb = require("ccb")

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

## 8. 继承与补丁：`copy_from`、`abstract`、`edit_*` 与 `extend_item_group`

- **`copy_from`**：静态 `define_*` 与 Builder `Item` 均支持从已有或抽象模板继承。**替换同名定义时**，传入与 `id` 相同的 `copy_from` 可基于前序原生定义增量修改。
- **`abstract = true`**（或 `abstract = "template_id"`，取决于具体 `Static*Options` 声明）：注册仅用于继承的模板，不会直接生成可拾取/生成的实体。
- **静态指纹规则**：省略字段会继承父定义的值；显式传入默认值会覆盖父定义并计入静态指纹。
- **跨 Mod 与本 Mod 补丁区别**：
  - `ccb.content.edit_item(id)`（以及 `edit_recipe`、`edit_mutation`、`edit_spell` 等）只克隆**本 Mod 在当前候选事务中已暂存**的定义。
  - `ccb.content.upsert(def)` / `upsert_item(def)` 在当前 Mod 加载位置新增或替换定义。
  - `ccb.content.extend_item_group(def)` 向既有物品组（原生或更早 Mod）追加条目，保留原有条目与默认概率，失败可回滚。

## 9. 静态内容国际化助手

CCB Platform v1 的 `ccb.content` 提供以下三个延迟翻译构造函数（与 `ccb_platform_v1.d.lua` 一致，gettext 上下文通过可选参数传入）：

```lua
-- 单数延迟翻译：text(source, context?)
name = ccb.content.text("filter core")
name = ccb.content.text("spring", "season")

-- 单复数延迟翻译：plural_text(singular, plural, context?)
name = ccb.content.plural_text("filter core", "filter cores")
name = ccb.content.plural_text("charge", "charges", "battery")

-- 不进入翻译提取目录的延迟翻译：text_without_extraction(singular, plural?, context?)
description = ccb.content.text_without_extraction("Internal debug tag.")
```

- 普通 Lua 字符串在支持 `LocalizedText` 的字段中保留字面值，不自动送入翻译目录。
- 说明字段（如 `description`）只接受单数形式，传入 `plural_text` 会被拒绝。
- 运行时拼接动态文本请使用 `ccb.services.translate(text, context?)` 与 `ccb.services.translate_plural(singular, plural, count, context?)`。
- 使用 `python3 tools/lua_api/extract_translations.py` 可从字面量调用中提取翻译模板。

下一步：**[第 3 章：用 `require("ccb")` 编写玩法逻辑](./scripting-and-services.md)**。
