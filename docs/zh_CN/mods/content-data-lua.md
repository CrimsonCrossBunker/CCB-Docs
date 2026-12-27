---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.content-data-lua
title: 普通物品、工具与批量配置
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
translation_source_fingerprint: f4b41b960bf25f45e0923317b654681fdb94dc39ca1f016496b0e4cab5537c91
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

# 普通物品、工具与批量配置

在快速入门里，我们用 `ccb.content.Item` 亲手拼出了第一件带自定义脚本的吊坠。当你的 Mod 准备一口气加入几十种制作零件、电池充能工具、自定义背包分类，甚至进一步扩展整套枪械、护甲、配方与怪物图鉴时，声明式的 `*.data.lua` 有序数据文件会让你事半功倍。

本章重点讲透 `.data.lua` 在引擎内部的加载与缓存原理、多语言文本与物理量纲单位换算（`ccb.services.units`）、基础材料与充能工具的完整定义、自定义物品分类与动态刷新倍率（`ccb.services.item_categories`），并梳理装备、配方、怪物、法术、地形与载具在静态数据层的通用写法与后续专题章节入口。需要查阅全部字段签名时，可随时对照 **[定义游戏内容](../api/lua/v1/reference/content.md)**、**[物品、背包与交易](../api/lua/v1/reference/services-items.md)** 与 **[常用写法速查](../api/lua/v1/cheatsheet.md)**。

## 有序数据加载机制

在规范的 CCB Mod 中，静态资产与动态逻辑分为两层有序配合：

1. **有序静态数据（`*.data.lua`）**：在游戏加载原版与各 Mod 数据的同一趟扫描中，按目录与文件名的字典序自动执行。每个 `ccb.content.define_*` 调用都会直接编译成高速原生记录并写入二进制缓存，天然支持跨文件 `copy_from` 继承、延迟 ID 结算与原版微调。
2. **主入口脚本（`main.lua` 及其 `require` 的 `.lua` 模块）**：在有序静态数据加载完毕后运行，负责注册 `ccb.runtime.handler` 回调函数、构建物品分类 `ccb.content.ItemCategory` 与合成配方 `ccb.content.Recipe`，以及挂载带自定义 Lua `:on_use` 的主动物品。

要启用 `.data.lua` 自动扫描，只需在根目录 `mod.lua` 里打开 `ordered_data_files = true`：

```lua
local ccb = require("ccb")

-- 返回 Mod 元数据清单，并开启 data/ 子目录下的 *.data.lua 自动扫描
return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("荒野补给扩展包"),
    version = "0.1.0",
    dependencies = { "ccb" },
    -- 按相对路径的 UTF-8 字节序自动加载所有 *.data.lua 文件
    ordered_data_files = true,
    -- 只在 data/ 子目录中扫描静态数据，把 runtime/ 逻辑脚本彻底隔开
    data_path = "data",
}
```

这两个元数据开关决定了引擎去哪里按什么顺序读文件：

- `ordered_data_files`（`boolean`，默认 `false`）：设为 `true` 后，引擎会递归扫描所有以 `.data.lua` 结尾的文件，并按相对路径的 UTF-8 字节序依次执行（例如 `01_templates.data.lua` 一定先于 `02_tools.data.lua`）。普通 `.lua` 文件**不会**被当作有序数据自动运行，可放心留给 `main.lua` 按需 `require`。
- `data_path`（`string`，可选）：省略时从 Mod 根目录开始扫描 `.data.lua`；填为 `"data"` 时只扫描 `my_content_mod/data/` 子目录。注意 `entry`（默认 `"main.lua"`）与 `require(...)` 模块查找始终以 Mod 根目录为基准。
- **保持 `.data.lua` 纯净可缓存**：在 `.data.lua` 顶部只需写一句 `local ccb = require("ccb")`，直接声明 `ccb.content.define_*` 表。尽量不要在 `.data.lua` 里 `require` 外部动态模块，这样引擎就能直接命中编译好的静态数据缓存，大幅加快二次启动速度（详见[Mod 目录与加载规则](layout-and-loading.md)）。

## 多语言文本标记

为了让你的 Mod 能直接提取 `.po` 词条做多语言本地化，静态定义中的名称与简介都推荐使用 `ccb.content` 的三个延迟翻译函数包裹：

```lua
local ccb = require("ccb")

-- 单数文本：text(原文, 可选语境)，用于简介、分类名与无需区分单复数的名称
local title = ccb.content.text("ceramic filter")
local season = ccb.content.text("spring", "season")

-- 可计数物品名称：plural_text(单数, 复数, 可选语境)，堆叠多个时英文界面会自动切换复数
local core_name = ccb.content.plural_text("filter core", "filter cores")
local cell_name = ccb.content.plural_text("charge", "charges", "battery")

-- 不导出到翻译词条表的内部开发说明文字
local dev_note = ccb.content.text_without_extraction("Debug prototype item.")
```

编写可翻译字段时有四条核心边界（完整提取与 `.po` 编译流程见[修改原版与多语言](editing-vanilla-and-i18n.md)）：

- **普通字符串照样合法**：直接写 `"filter core"` 不会报错，只是该字面量不会被翻译提取工具收录。
- **`plural_text` 仅限支持计数的名称字段**：物品在背包堆叠成 4 个时，英文界面会从 `"1 filter core"` 切换为 `"4 filter cores"`，因此 `define_item` 的 `name` 支持传入 `plural_text`。若直接以中文作为源文本，写 `text("陶瓷滤芯")` 即可。
- **简介与不可数名称严禁传 `plural_text`**：所有 `description` 字段，以及物品分类标题、载具、载具零件、NPC 职业、大地图地形的 `name` / `header` 字段，都**只接受单数文本**。误传 `plural_text` 会在加载期直接报错拦截。
- **运行时动态拼句**：在游戏运行期回调里拼接带数字的提示时，改用 `ccb.services.translate(text, context?)` 与 `ccb.services.translate_plural(singular, plural, count, context?)`。

## 精确单位换算与计算

在 `.data.lua` 的 `define_item` 表里，你可以直接写 `"120 g"`、`"1.5 L"`、`"18 cm"`、`"15 USD"` 这类简写字符串；而在 `main.lua` 使用 `ccb.content.Item` 构建器（要求传入整数克 `mass_grams`、整数毫升 `volume_ml`、整数美分 `price_cents`）、配置材质燃料热值（整数千焦 `energy_kj`）或在运行时读取仿生电量与气温快照时，使用 `ccb.services.units` 能彻底告别手乘 `1000` 乘错数量级的隐患。

`ccb.services.units` 在加载期和运行期均可直接调用，生成的 `UnitValue` 对象内置严格的量纲检查与整数无损换算：

```lua
local ccb = require("ccb")

-- 创建质量 UnitValue（底层以毫克 milligram 为整数基准存储），支持 + / - 与 :scale 倍率运算
local body_mass = ccb.services.units.new("mass", 1.2, "kilogram")
local cap_mass = ccb.services.units.new("mass", 50, "gram")
-- 换算为整数克（1250 g），可直接传给 Item 构建器的 :mass_grams(...)
local mass_grams = math.floor((body_mass + cap_mass):value("gram"))

-- 将 1.5 升容量放大 2 倍后换算为整数毫升（3000 ml），用于 :volume_ml(...)
local volume_ml = math.floor(
    ccb.services.units.new("volume", 1.5, "liter"):scale(2):value("milliliter")
)

-- 将 450000 焦耳换算为千焦（450 kJ），常用于核验仿生储能或燃料热值
local energy_kj = ccb.services.units.new("energy", 450000, "joule"):value("kilojoule")

-- 将换算好的克与毫升安全填入构建器草稿（价格 1200 美分 = 12 美元）
local canister = ccb.content.Item {
    id = "sample_measured_canister",
    name = ccb.content.text("标准计量储液罐"),
    description = ccb.content.text("额定能量折合 " .. energy_kj .. " kJ 的标准耐压罐。"),
}
canister:mass_grams(mass_grams)
canister:volume_ml(volume_ml)
canister:price_cents(math.floor(ccb.services.units.new("money", 12, "dollar"):value("cent")))
ccb.content.add(canister)
```

`ccb.services.units` 与 `UnitValue` 的全部方法、量纲清单与报错边界如下：

- **工厂与自省函数**：
    - `ccb.services.units.new(kind, value, unit)`：按物理量纲 `kind`、数值 `value` 与单位全称 `unit` 构造 `UnitValue`。注意这里单位名写**英文单数全称**（如 `"gram"`、`"milliliter"`、`"kilojoule"`），不同于 `.data.lua` 字符串里的缩写 `"g"` / `"ml"`。
    - `ccb.services.units.kinds()`：返回引擎支持的全部 11 种量纲名称数组。
    - `ccb.services.units.units(kind)`：返回指定量纲下全部合法单位名数组（例如传入 `"mass"` 返回 `{ "gram", "kilogram", "milligram" }`）。
- **`UnitValue` 实例属性与运算**：
    - `u.kind` 与 `u.canonical_unit`：只读字符串，返回量纲名与底层基准单位（例如质量为 `"milligram"`，体积为 `"milliliter"`，能量为 `"millijoule"`）。
    - `u:value(unit)`：把当前值换算为同量纲下的目标单位数值（如 `:value("gram")`、`:value("milliliter")`、`:value("kilojoule")`、`:value("celsius")`）。
    - `u:add(other)` / `u + other`、`u:subtract(other)` / `u - other`、`u:scale(factor)`、`u:compare(other)`（返回 `-1`、`0` 或 `1`）以及 `==` / `<` / `<=` 比较运算符。不同量纲之间相加或比较会直接报错，彻底杜绝把体积当重量相加。
    - `u:is_integral()`：整数基准量纲在构造与 `:scale` 缩放时，要求折算到底层基准单位后**必须能精确表示为整数**（例如 `"0.5 milligram"` 无法化为整数毫克，会直接报错拒绝），不会悄悄吞掉精度。

| 量纲 `kind` | 底层基准单位 `canonical_unit` | `ccb.services.units.new` 与 `:value` 支持的单位全称 |
| --- | --- | --- |
| `"mass"` | `"milligram"`（整数） | `"milligram"`、`"gram"`、`"kilogram"` |
| `"volume"` | `"milliliter"`（整数） | `"milliliter"`、`"liter"` |
| `"length"` | `"millimeter"`（整数） | `"millimeter"`、`"centimeter"`、`"meter"` |
| `"energy"` | `"millijoule"`（整数） | `"millijoule"`、`"joule"`、`"kilojoule"` |
| `"power"` | `"milliwatt"`（整数） | `"milliwatt"`、`"watt"`、`"kilowatt"` |
| `"money"` | `"cent"`（整数） | `"cent"`、`"dollar"` |
| `"memory"` | `"kilobyte"`（整数） | `"kilobyte"`、`"megabyte"` |
| `"temperature"` | `"kelvin"`（浮点） | `"celsius"`、`"fahrenheit"`、`"kelvin"` |
| `"angle"` | `"radian"`（浮点） | `"degree"`、`"radian"` |
| `"sound"` / `"specific_energy"` | `"decibel"` / `"joule_per_gram"`（浮点） | `"decibel"` / `"joule_per_gram"` |

## 定义日常物品与工具

在 `.data.lua` 中，无论你要做制作材料、杂物零件还是电动工具，统一调用 `ccb.content.define_item { ... }`，并根据功能组合对应的子配置表。

### 基础材料与通用物品

我们先从最常见的净水陶瓷滤芯零件写起：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中静态注册一件可堆叠的净水器滤芯零件
ccb.content.define_item {
    id = "sample_filter_core",
    category = "spare_parts",
    name = ccb.content.plural_text("filter core", "filter cores"),
    -- description 只接受单数文本，误传 plural_text 会在加载期直接报错
    description = ccb.content.text("A replaceable porous ceramic core for water purifiers."),
    -- .data.lua 支持直观的带单位简写：120 克、150 毫升、最长边 12 厘米
    mass = "120 g",
    volume = "150 ml",
    length = "12 cm",
    -- 灾变前标价 15 美元，灾变后以物易物估值 3 美元
    price = "15 USD",
    survival_price = "3 USD",
    -- 声明每 4 个滤芯共享上方 150 ml 的标称堆叠体积
    stack_size = 4,
    materials = { "ceramic", { id = "plastic", portions = 1 } },
    symbol = "o",
    color = "light_cyan",
    flags = { "TRADER_AVOID" },
}
```

所有 `define_item` 条目共享以下基础字段：

| 字段 | 类型 | 默认值、合法单位与说明 |
| --- | --- | --- |
| `id` | `string` | **必填**。全游戏唯一的物品或抽象模板代号 |
| `abstract` | `boolean` | 设为 `true` 时只注册为供 `copy_from` 继承的母模板，不会在游戏里刷出实物 |
| `copy_from` | `string` | 继承已有物品或模板的全部属性，当前表里写出的字段会覆盖父级同名字段 |
| `name` | `string \| LocalizedText` | 显示名称；省略时继承 `copy_from` 或回退为 `id` |
| `description` | `string \| LocalizedText` | 物品说明；**仅接受单数文本** |
| `category` | `string` | 背包分组分类 ID（如 `"spare_parts"`、`"tools"`、`"food"`、`"weapons"`）；省略时引擎按子类型自动归类 |
| `mass` | `string` | 带单位重量，支持 `"mg"`、`"g"`、`"kg"`（如 `"50 mg"`、`"120 g"`、`"2 kg"`） |
| `volume` | `string` | 带单位体积，支持 `"ml"`、`"L"`（如 `"250 ml"`、`"2 L"`） |
| `length` | `string` | 最长边尺寸，支持 `"mm"`、`"cm"`、`"m"`；决定这件物品能否塞进刀鞘或狭窄口袋 |
| `price` / `survival_price` | `string` | 灾变前标价与灾变后生存交易价，支持 `"cent"`、`"USD"`（如 `"50 cent"`、`"15 USD"`） |
| `materials` | `table` | 材质列表，可混写字符串 `"ceramic"` 或带比例权重的 `{ id = "steel", portions = 3 }` |
| `symbol` / `color` | `string` | 字符图标（无继承时默认 `"?"`）与颜色名（如 `"light_gray"`、`"brown"`、`"yellow"`） |
| `looks_like` | `string` | 贴图回退 ID；还没画专属贴图时填一件外观相近的原版物品 ID 即可借用图标 |
| `phase` | `string` | 物态：`"solid"`（默认固体）、`"liquid"`（液体）、`"gas"`（气体）、`"plasma"` |
| `stackable` / `stack_size` | `boolean` / `integer` | 是否可合并堆叠，以及上述 `volume` 体积对应的堆叠份数 |
| `flags` | `string[]` | 原生标签数组，如 `"NO_SALVAGE"`、`"WATER_DISSOLVE"`、`"FIREWOOD"` |

### 充能工具与品质等级

一把电动多功能工具通常由两部分组成：**工具品质等级**（决定它能不能拧螺丝、切割金属、当锅煮水）与**电量及电池插槽**（决定它装什么电池、激活一次耗多少电）。

先声明兼容原版轻型电池的可拆卸插槽 `battery_well`，再组装完整的手持紫外消毒棒：

```lua
-- 声明容量上限 50 ml 的可拆卸电池仓，默认预装一节轻型电池
local battery_well = {
    kind = "MAGAZINE_WELL",
    magazine_well = "50 ml",
    allowed_flags = { "MAG_COMPACT" },
    allowed_items = { "light_battery_cell", "light_plus_battery_cell" },
    default_magazine = "light_battery_cell",
}
```

```lua
local ccb = require("ccb")

-- 注册带常驻螺丝刀品质与耗电防眩目/紫外品质的电动工具
ccb.content.define_item {
    id = "sample_uv_wand",
    category = "tools",
    name = ccb.content.plural_text("UV sterilizer wand", "UV sterilizer wands"),
    description = ccb.content.text("Handheld ultraviolet lamp powered by standard light batteries."),
    mass = "260 g",
    volume = "300 ml",
    length = "24 cm",
    price = "65 USD",
    materials = { "plastic", "aluminum" },
    symbol = "/",
    color = "yellow",
    -- qualities 无需电量始终生效；charged_qualities 要求剩余电量至少够用一次（>= 5）
    qualities = { { id = "SCREW", level = 1 } },
    charged_qualities = { { id = "GLARE", level = 1 } },
    -- 使用外置电池仓供电时无需填 max_charges，每次激活消耗 5 点电量
    tool = { ammo_types = "battery", charges_per_use = 5 },
    pockets = { battery_well },
}
```

工具配置要点：

- `qualities`（数组）：无需耗电即可常驻提供的工具品质，每项 `{ id = "品质ID", level = 整数等级, speed = 制作速度倍率? }`（常见品质如 `"CUT"` 切割、`"HAMMER"` 锤击、`"SAW_M"` 锯金属、`"WRENCH"` 拧螺栓、`"BUTCHER"` 屠宰、`"COOK"` 烹饪）。如需新增全新工具品质代号，可在 `main.lua` 用 `ccb.content.ToolQuality { id = "...", name = ... }` 注册。
- `charged_qualities`（数组）：只有当工具剩余电量大于等于 `charges_per_use`（或持续激活供电）时才生效的品质，没电即自动失效。
- `tool` 子表：
    - `ammo_types`（`string | string[]`）：消耗的燃料或能源类型 ID（如 `"battery"`、`"gasoline"`）。
    - `max_charges` / `initial_charges`（`integer`）：不插外置电池、采用内置固定储量时的最大充能与初始充能；使用外置电池仓（`"MAGAZINE_WELL"`）时无需填 `max_charges`，容量由插入的电池决定。
    - `charges_per_use`（`integer`）：每次激活消耗的电量。
    - `turns_per_charge`（`integer`）与 `power_draw`（`string`，如 `"15 W"`）：开启后持续运作类工具（如手电筒、电烙铁）每点电量维持的回合数或功率消耗；外层配合 `revert_to = "关闭状态物品ID"` 可在电量耗尽时自动切回关闭状态。
- **原生动作 vs 自定义 Lua 动作**：原版自带的生火、照明、修补动作可直接在 `.data.lua` 写 `use_actions = { { kind = "firestarter", moves = 100 } }`；若要按 `a` 执行自定义 Lua 回调，可在 `main.lua` 用 `ccb.content.Item { id = "...", copy_from = "..." }` 搭配 `:on_use(...)` 与 `ccb.content.upsert_item` 挂载。

### 物品分类与刷新倍率

每个物品在背包分组面板里属于哪个标题栏、自动分拣到哪类物资区，以及在世界生成战利品时的**全局分类刷新倍率**，由两套互补接口共同管理：

1. **加载期定义新分类（`ccb.content.ItemCategory`）**：在 `main.lua` 中新建专属背包分组、设置排序顺位 `sort_rank`（数值越小越靠前）、初始刷新倍率 `spawn_rate`（非负倍数，默认 `1.0`）以及幸存者物资区自动分拣规则。注意 `header` 与 `noun` **只接受单数文本**。
2. **运行期动态读写分类刷新倍率（`ccb.services.item_categories`）**：在世界就绪后的事件或难度菜单回调中，按强类型 `GameId<item_category>`（通过 `ccb.services.types.id("item_category", "...")` 构造）查询或批量调整世界战利品分类的刷新倍率（合法范围 `0..1000000`）。

```lua
local ccb = require("ccb")

-- 1. 加载期：注册自定义背包分类 "purifier_gear"，设置排序权重与默认战利品分拣区
local cat = ccb.content.ItemCategory {
    id = "purifier_gear",
    header = ccb.content.text("净水器材"),
    noun = ccb.content.text("净水器材"),
    sort_rank = -15,
    spawn_rate = 1.0,
    zone = "LOOT_TOOLS",
}
-- 带有 TRADER_KEEP 标签的本类物品优先分拣到自定义物资区
cat:priority_zone("LOOT_CUSTOM", { "TRADER_KEEP" }, false)
ccb.content.add(cat)

-- 2. 运行期：在开新档时读取原版零件倍率，并原子批量调整多类物资刷新率
ccb.runtime.handler("my_mod_tune_loot_rates", function(event)
    if not (event and event.new_game) then return end
    local parts_id = ccb.services.types.id("item_category", "spare_parts")
    local gear_id = ccb.services.types.id("item_category", "purifier_gear")

    -- 查询当前分类刷新倍率；先检查 res.ok 再读取 res.value，避免无效分类导致异常
    local cur = ccb.services.item_categories.spawn_rate(parts_id)
    if not cur.ok then return end

    -- 批量提交最多 256 条不重复分类倍率（全部校验通过后才一次性生效）
    local batch = ccb.services.item_categories.set_spawn_rates {
        { id = parts_id, spawn_rate = cur.value * 1.25 },
        { id = gear_id, spawn_rate = 1.5 },
    }
    if not batch.ok then return end
end, 1)

ccb.runtime.on("world_ready", "my_mod_tune_loot_rates")
```

`ccb.services.item_categories` 的三个运行期方法与返回值契约：

- `spawn_rate(id)`：传入 `ccb.services.types.id("item_category", "分类ID")`，返回 `CcbResult`；成功时 `res.value` 为当前浮点刷新倍率。
- `set_spawn_rate(id, rate)`：将单个已有分类的运行期刷新倍率设为 `0..1000000` 之间的有限数（`0` 代表停止该分类自然刷出）；成功时 `res.value` 包含 `{ id, before, after, changed }`。
- `set_spawn_rates(updates)`：接收 `1..256` 项无重复分类的紧凑数组 `{ { id = GameId, spawn_rate = 倍率 }, ... }`。引擎会在真正写入前先校验每一项 ID 和数值范围，任何一项非法都会整批拒绝，不会留下一半改完的状态；成功时 `res.value` 包含 `{ items, count }`。

## 装备、口粮与配方速览

同样基于 `define_item` 与 `ccb.content.Recipe`，你可以在 `.data.lua` 和 `main.lua` 中快速搭出食物、武器、护甲、容器与合成配方。这里先给出最核心的最小模板，完整的深度机制请直接进入对应专题章节。

### 口粮与医药初探

给 `define_item` 添上 `comestible` 子表即可做出干粮、饮品或药剂（完整维生素、成瘾、寄生虫、腐败冷冻与肢体伤口治疗详见 **[食物医药、生理与伤口医疗](food-medicine-and-wounds.md)**）：

```lua
local ccb = require("ccb")

-- 定义一包分 2 份食用的高热量坚果饼干；热量、解渴与心情均按单份结算
ccb.content.define_item {
    id = "sample_nut_biscuit",
    name = ccb.content.plural_text("nut biscuit", "nut biscuits"),
    description = ccb.content.text("Crisp vacuum-packed ration biscuit rich in calories and iron."),
    mass = "80 g",
    volume = "120 ml",
    price = "4 USD",
    materials = { "wheat", "nut" },
    symbol = "%",
    color = "brown",
    comestible = {
        kind = "FOOD",
        servings = 2,
        -- 每份提供 320 千卡热量；quench 为负数（-3）代表干粮吃下后略微口干
        calories = 320,
        quench = -3,
        fun = 6,
        shelf_life = "90 days",
        vitamins = { { id = "iron", amount = 4 }, { id = "calcium", amount = 2 } },
    },
}
```

### 近战与远程武器初探

配置 `melee_damage`、`length`、`accuracy` 与 `techniques` 即可把物品变成趁手兵器（长柄隔格攻击、远程枪械、弹道散布、射击模式、改装槽位与定制弹药弹匣详见 **[武器、枪械与弹药弹匣](weapons-guns-and-ammo.md)**）：

```lua
local ccb = require("ccb")

-- 定义一把兼具钝击伤害、格挡战技与腰带挂扣的重型管钳
ccb.content.define_item {
    id = "sample_heavy_wrench",
    name = ccb.content.plural_text("heavy pipe wrench", "heavy pipe wrenches"),
    description = ccb.content.text("Forged steel wrench equally suited for rusted valves and skulls."),
    mass = "1150 g",
    volume = "550 ml",
    length = "38 cm",
    price = "28 USD",
    survival_price = "12 USD",
    materials = { "steel" },
    symbol = ";",
    color = "light_gray",
    -- 16 点基础钝击伤害，配合四维手感表由引擎自动推算近战命中加值
    melee_damage = { bash = 16 },
    accuracy = { grip = "weapon", length = "short", surface = "line", balance = "neutral" },
    techniques = { "WBLOCK_1", "BRUTAL" },
    weapon_categories = { "BLUDGEONS" },
    flags = { "DURABLE_MELEE", "BELT_CLIP" },
}
```

### 分层护甲与多口袋容器初探

通过 `armor` 分部位材质厚度表与 `pockets` 口袋数组，可以组合出防弹背心、硬壳水壶与战术背包（穿戴层级冲突、子部位覆盖率、动态插值累赘、防水气密密封罐与快拔枪套详见 **[护甲穿戴与多口袋容器](armor-and-pockets.md)**）：

```lua
local ccb = require("ccb")

-- 定义一只 1000 ml 硬壳（rigid = true）且防水气密的保温水壶
ccb.content.define_item {
    id = "sample_steel_canteen",
    name = ccb.content.plural_text("insulated canteen", "insulated canteens"),
    description = ccb.content.text("A rigid stainless-steel flask that keeps clean water fresh."),
    mass = "320 g",
    volume = "1250 ml",
    length = "22 cm",
    price = "22 USD",
    materials = { "steel", "plastic" },
    symbol = ")",
    color = "light_cyan",
    pockets = {
        {
            kind = "CONTAINER",
            -- 容量、最大承重与最长物品尺寸三要素必填；必须开启 watertight 才能装液体
            capacity = "1000 ml",
            mass_limit = "2 kg",
            max_item_length = "20 cm",
            moves = 80,
            rigid = true,
            watertight = true,
            airtight = true,
            spoil_multiplier = 0.5,
        },
    },
}
```

### 合成与拆解配方初探

在 `main.lua` 中使用 `ccb.content.Recipe` 可以确保所有 `.data.lua` 与前置 Mod 的物品、品质、专长与书籍均已就绪（批量折扣、专长惩罚、配方书学习、`uncraft = true` 专属拆解表以及实地墙体/家具建造工程详见 **[合成配方、拆解与建造](recipes-and-construction.md)**）：

```lua
local ccb = require("ccb")

-- 在 main.lua 中为滤芯注册需要切割品质、焊枪电量与副技能的合成配方
local filter_recipe = ccb.content.Recipe {
    id = "sample_filter_core",
    result = "sample_filter_core",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_PARTS",
    skill = "fabrication",
    difficulty = 3,
    -- 1800 行动点约合标准速度下 18 秒；设正数 disassembly_moves 会自动开启反向可拆解
    duration_moves = 1800,
    autolearn = false,
    disassembly_moves = 600,
}
-- 达到制造 4 级自动领悟，或翻阅机械手册在 2 级提前照书制作
filter_recipe:learn_automatically("fabrication", 4)
filter_recipe:book("manual_mechanics", 2)
filter_recipe:requires_skill("survival", 2)
filter_recipe:quality("CUT", 1, 1)
filter_recipe:tool_charges("welder", 10)
filter_recipe:component("ceramic", 2)
-- 胶带属于一次性耗材，设 recoverable = false 防止拆解时凭空返还胶带
filter_recipe:component_any {
    { id = "plastic_chunk", count = 2 },
    { id = "duct_tape", count = 15, recoverable = false },
}
ccb.content.add(filter_recipe)
```

## 模板继承与掉落扩展

写 Mod 时最忌讳把原版几百行属性整段复制粘贴过来——一旦游戏本体调整了基础平衡，硬拷贝条目就会脱节。CCB 提供了非侵入式的 `copy_from` 增量继承与掉落组追加工具（更深入的原版覆盖顺序与多 Mod 兼容技巧见 **[修改原版与多语言](editing-vanilla-and-i18n.md)**）。

### 克隆模板与原版微调

在 `.data.lua` 中，`copy_from` 配合 `inheritance` 子表可以精确增删集合元素或按倍率缩放原版数值：

```lua
local ccb = require("ccb")

-- 原地微调原版净水（id 与 copy_from 相同）：保留原版维生素与液体属性，仅增补标签并上调交易价
ccb.content.define_item {
    id = "water_clean",
    copy_from = "water_clean",
    name = ccb.content.plural_text("clean water", "clean water"),
    inheritance = {
        -- 向父级原有 flags 追加标签，而不是覆盖清空父级数组
        add = { flags = { "TRADER_KEEP" } },
        -- 将灾变后生存交易价按 1.5 倍缩放
        scale = { survival_price = 1.5 },
    },
}
```

三种常用继承模式与 `inheritance` 四类增量操作：

- **抽母模板（`abstract = true`）**：把同系列 10 件装备的公共材质、分类和基础标签写进一条 `abstract = true` 的虚拟条目，子条目只需 `copy_from = "my_gear_base"`。（注意在 `define_spell`、`define_terrain`、`define_furniture`、`define_vehicle` 中，抽象模板写作 `abstract = "模板ID"` 并省略 `id`。）
- **克隆派生（`copy_from = "父级ID"` 且 `id` 不同）**：完整继承原版或前序条目属性，仅用显式写出的新字段覆盖差异。
- **原地微调（`id` 与 `copy_from` 相同）**：按当前 Mod 的加载顺位给原版或前置依赖 Mod 的同名条目打增量补丁。
- **`inheritance` 四大算子**（支持 `define_item` 与 `define_monster`）：`add`（追加 `flags`、`materials`、`qualities`、`techniques`、`vitamins`）、`remove`（移除指定项）、`scale`（按倍率缩放数值，如 `mass = 0.8`）与 `offset`（加减偏移，如 `mass = "50 g"`、`warmth = 5`）。

### 编辑草稿与扩展掉落组

分清 `ccb.content` 下四组名字相近的修改接口，能避开绝大部分加载期报错：

| 接口名称 | 适用对象与精确使用阶段 |
| --- | --- |
| `copy_from = "..."` | 在 `.data.lua` 的 `define_*` 或 `main.lua` 构建器中继承**原版、前置 Mod 或本 Mod** 已有条目 |
| `ccb.content.edit_item(id)` 等 `edit_*` | 仅在 `main.lua` 当前事务内重新打开**本 Mod 自己刚刚暂存**的构建器草稿；对原版或其他 Mod 的 ID 调用会报错拒绝 |
| `ccb.content.upsert_item(draft)` 等 `upsert_*` | 在 `main.lua` 按本 Mod 加载顺位提交完整构建器草稿：ID 不存在则新增，原版或前置 Mod 已存在同名 ID 则替换 |
| `ccb.content.extend_item_group(group)` / `extend_monster_group(group)` | 往原版已有的战利品掉落组或刷怪组里**无损追加**新权重条目，绝不抹掉原版与其他 Mod 的内容 |

想让新做的滤芯自然刷新在世界各地的“生存工具”掉落池里，在 `main.lua` 用 `extend_item_group` 追加几行即可（掉落组分布模式、怪物群落与大地图尸潮详见 **[怪物、掉落表与大地图尸潮](monsters-loot-and-hordes.md)**）：

```lua
local ccb = require("ccb")

-- 打开一个与原版 "tools_survival" 同名的分布型（distribution）掉落组补丁草稿
local loot_patch = ccb.content.ItemGroup {
    id = "tools_survival",
    kind = "distribution",
}
-- 以权重 15 追加新滤芯，并用 extend_item_group 无损并入原版掉落池
loot_patch:item("sample_filter_core", 15)
ccb.content.extend_item_group(loot_patch)
```

## 其他静态资产速览

除了物品与工具，`.data.lua` 还提供了一致的 `ccb.content.define_*` 入口来批量声明怪物、法术、突变特质、地形家具与载具原型。下面给出各类的核心写法模板及对应进阶章节。

### 怪物与法术模板

在 `.data.lua` 中，用 `define_monster` 借用相近原版怪物的骨架快速定制巡逻无人机，再用 `define_spell` 声明随等级成长的范围法术并把命中回调 `impact_handler` 交给 `main.lua`：

- 怪物特殊攻击、效用 AI 行为树、解剖收获与尸潮控制详见 **[怪物、掉落表与大地图尸潮](monsters-loot-and-hordes.md)**。
- 法术等级成长公式、逐格命中回调、常驻装备附魔与武术招式详见 **[法术系统、附魔与武术流派](spells-and-martial-arts.md)**。

```lua
local ccb = require("ccb")

-- 继承原版搜索机器人骨架，覆写阵营、45 点生命值、速度（100 为常人基准）与三类护甲减免
ccb.content.define_monster {
    id = "mon_sample_drone",
    copy_from = "mon_manhack",
    name = ccb.content.text("calibration patrol drone"),
    description = ccb.content.text("A hovering maintenance sphere scanning for water leaks."),
    default_faction = "bot",
    symbol = "e",
    color = "light_cyan",
    hp = 45,
    speed = 115,
    melee_skill = 4,
    melee_dice = 2,
    melee_sides = 4,
    melee_damage = { { type = "cut", amount = 4 } },
    dodge = 3,
    armor = { bash = 6, cut = 10, bullet = 8 },
    vision_day = 28,
    vision_night = 12,
    aggression = 10,
    morale = 100,
}

-- 声明最高 5 级的圆形范围（blast）声波法术；valid_targets 不含 "self" 可避免炸伤施法者自己
ccb.content.define_spell {
    id = "sample_pulse_ping",
    name = ccb.content.text("Acoustic Diagnostic Ping"),
    description = ccb.content.text("Sends a silent resonance wave that reveals and rattles targets."),
    shape = "blast",
    effect = "attack",
    damage_type = "bash",
    valid_targets = { "hostile", "ground" },
    flags = { "SILENT", "NO_HANDS", "NO_EXPLOSION_SFX" },
    max_level = 5,
    min_damage = 6,
    max_damage = 26,
    damage_increment = 4,
    min_range = 4,
    max_range = 12,
    range_increment = 2,
    -- 咏唱耗时 85 行动点（0.85 秒），消耗 40 点法力，命中格子时调用 main.lua 注册的回调
    base_casting_time = 85,
    base_energy_cost = 40,
    energy_source = "MANA",
    impact_handler = "sample_pulse_impact",
}
```

### 突变特质、地形家具与载具模板

角色创角特质（`define_mutation`）、室内外地形与可调查家具（`define_terrain` / `define_furniture`）以及载具零件与整车原型（`define_vehicle_part` / `define_vehicle`）同样可以直接放进 `.data.lua` 享受编译缓存：

- 状态效果、突变进化树、主动异能与仿生插件详见 **[状态效果、突变与仿生插件](effects-mutations-and-bionics.md)**。
- 局部地图坐标变换、运行时改地形家具与脚本化房间生成详见 **[局部地图、坐标与建筑生成](local-map-and-mapgen.md)**。
- 载具底盘拼装、油电货舱控制与近地轨道太空详见 **[载具改装与近地轨道太空](vehicles-and-space.md)**。

```lua
local ccb = require("ccb")

-- 定义消耗 2 点创角点数的正面开局特质，并与耳背/耳聋特质互斥
ccb.content.define_mutation {
    id = "SAMPLE_KEEN_EAR",
    name = ccb.content.text("Acoustic Sense"),
    description = ccb.content.text("Subtle hums of pumps and relays stand out clearly to you."),
    points = 2,
    starting_trait = true,
    valid = true,
    purifiable = true,
    categories = { "BIRD", "LUPINE" },
    cancels = { "BADHEARING", "DEAF" },
}

-- 定义底层钢格栅地板（move_cost = 2 即走一步耗 100 行动点；填 0 则为不可通行墙体）
ccb.content.define_terrain {
    id = "t_sample_grating",
    copy_from = "t_metal_floor",
    name = ccb.content.text("perforated steel grating"),
    move_cost = 2,
    transforms_into = "t_floor",
}

-- 定义摆在地板上的诊断终端家具，玩家按 e 调查时触发 main.lua 中的 examine_handler
ccb.content.define_furniture {
    id = "f_sample_terminal",
    copy_from = "f_console",
    name = ccb.content.text("purification diagnostic console"),
    move_cost_mod = 4,
    required_strength = 7,
    examine_handler = "sample_examine_terminal",
}

-- 先注册 180 升容量的主舱（center 层）载具货箱部件，再按先车架 frame 后配件的顺序拼出整车
ccb.content.define_vehicle_part {
    id = "sample_cargo_bin",
    copy_from = "trunk",
    name = ccb.content.text("bolted water-tank crate"),
    description = ccb.content.text("A reinforced cargo bay sized for standard water drums."),
    item = "steel_plate",
    location = "center",
    categories = { "cargo" },
    durability = 240,
    size = "180 L",
}

ccb.content.define_vehicle {
    id = "sample_utility_cart",
    name = ccb.content.text("Purifier Handcart"),
    mounts = {
        { x = 0, y = 0, parts = { "frame", "sample_cargo_bin", "hand_rims" } },
        { x = -1, y = 0, parts = { "frame", "wheel_caster" } },
    },
}
```

## 下一步学什么

掌握了 `.data.lua` 批量加载、工具定义、分类刷新倍率与 `ccb.services.units` 单位换算后，你可以按自己 Mod 的装备与世界设计方向直接深入以下四篇专题：

- **[武器、枪械与弹药弹匣](weapons-guns-and-ammo.md)**：深入近战战技、远程枪械参数、可拆卸弹匣、枪械配件改装槽与自定义弹药类型。
- **[护甲穿戴与多口袋容器](armor-and-pockets.md)**：精细配置分部位多层材质护甲、防水气密密封容器、快拔枪套刀鞘与背包累赘插值。
- **[合成配方、拆解与建造](recipes-and-construction.md)**：编写多阶制造专长、配方书解锁、专属拆解表以及改变地图地形家具的实地建造工程。
- **[怪物、掉落表与大地图尸潮](monsters-loot-and-hordes.md)**：打造带脚本技能与行为树的新怪物，定制分布与集合战利品掉落表，并操控大地图动态尸潮。
