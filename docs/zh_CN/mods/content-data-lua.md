---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.content-data-lua
title: 添加物品、配方与怪物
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
translation_source_fingerprint: 52849bc764ebf383f41815fab155a4d894fdaf0c7c1383e828d10ef6543bf726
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

# 添加物品、配方与怪物

在上一章里，我们用 `ccb.content.Item` 亲手拼出了第一件带自定义脚本的吊坠。当你的 Mod 准备一口气加入几十种口粮、武器、防弹背心、储物水壶、新怪物和法术，或者想按比例微调原版装备时，声明式的 `*.data.lua` 有序数据文件会让你事半功倍。

本章系统讲解 `.data.lua` 在引擎内部的加载原理、带单位数值的书写规范、`copy_from` 模板继承与原版微调手法，并逐一拆解物品、怪物、法术、特质、地形、载具以及配套合成配方的全部常用字段与避坑要点。需要查阅某个冷门字段的完整签名时，可随时对照 **[内容定义字典](../api/lua/v1/reference/content.md)** 与 **[常用写法速查](../api/lua/v1/cheatsheet.md)**。

## 有序数据加载机制

在大型 Mod 里，我们把代码清晰地分成两层，让静态数据与运行时脚本各司其职：

1. **有序静态数据（`*.data.lua`）**：在游戏加载原版与各 Mod 数据的同一趟扫描中，按目录与文件名的字典序自动执行。每个 `ccb.content.define_*` 调用都会直接编译成高速原生数据记录并写入二进制缓存，天然支持跨文件 `copy_from` 继承、延迟引用结算与原版覆盖。
2. **主入口脚本（`main.lua` 及其 `require` 的 `.lua` 模块）**：在有序静态数据加载完毕后运行，负责注册 `ccb.runtime.handler` 回调函数、构建合成配方 `ccb.content.Recipe`，以及定义挂载了自定义 Lua `:on_use` 或 `:on_tick` 的特殊物品。

要启用 `.data.lua` 自动扫描，只需在根目录 `mod.lua` 里打开 `ordered_data_files = true`：

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_content_mod",
    name = ccb.content.text("荒野补给扩展包"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
    data_path = "data",
}
```

这两个元数据开关决定了引擎去哪里按什么顺序读文件：

- `ordered_data_files`（`boolean`，默认 `false`）：设为 `true` 后，引擎会自动递归扫描所有以 `.data.lua` 结尾的文件，并按相对路径的 UTF-8 字节序依次执行（例如 `01_templates.data.lua` 一定先于 `02_weapons.data.lua`）。普通 `.lua` 文件**不会**被当作有序数据自动扫描，因此可放心留给 `main.lua` 按需 `require`。
- `data_path`（`string`，可选）：省略时从 Mod 根目录开始扫描 `.data.lua`；若填为 `"data"`，则只扫描 `my_content_mod/data/` 子目录，把静态资产与 `runtime/` 脚本彻底隔开。注意 `entry`（默认 `"main.lua"`）与 `require(...)` 模块查找始终以 Mod 根目录为基准。
- **保持 `.data.lua` 纯净可缓存**：在 `.data.lua` 文件顶部只需写一句 `local ccb = require("ccb")`。尽量不要在 `.data.lua` 中 `require` 外部动态模块，这样引擎就能直接复用编译好的静态数据缓存，大幅加快二次启动速度。

## 多语言文本标记

为了让你的 Mod 能够被翻译成多种语言，静态定义中的名称与简介都推荐使用 `ccb.content` 提供的三个延迟翻译构造函数包裹：

```lua
local ccb = require("ccb")

-- 单数文本：text(原文, 语境?)
local title = ccb.content.text("ceramic filter")
local season = ccb.content.text("spring", "season")

-- 区分单复数的名称：plural_text(单数, 复数, 语境?)
local core_name = ccb.content.plural_text("filter core", "filter cores")
local cell_name = ccb.content.plural_text("charge", "charges", "battery")

-- 不导出到翻译表的内部调试文字：text_without_extraction(单数, 复数?, 语境?)
local dev_note = ccb.content.text_without_extraction("Debug prototype item.")
```

编写可翻译字段时有四条必须留心的规则：

- **普通字符串照样可用**：直接写 `"filter core"` 不会报错，只是该字符串会按字面原样输出，不会被翻译提取脚本收录。
- **`plural_text` 仅限支持计数的名称字段**：物品在背包堆叠成 4 个时，英文界面需要从 `"1 filter core"` 切换为 `"4 filter cores"`，因此 `define_item` 的 `name` 支持传入 `plural_text`。中文作者如果习惯以英文写源文本再配 `.po` 翻译，同样填好英文单复数即可；若直接写中文源文本，`text("陶瓷滤芯")` 已完全够用。
- **简介与固定名称严禁传 `plural_text`**：所有 `description` 字段，以及载具、载具零件、NPC 职业、大地图地形等不需要堆叠计数的 `name` 字段，都**只接受单数文本**。误传 `plural_text` 会立刻触发加载期错误（如 `item description does not accept plural text`）。
- **提取翻译与运行时拼句**：静态文件写好后，运行 `python3 tools/lua_api/extract_translations.py <mod_dir>` 即可一键导出翻译词条；若是在游戏运行时动态拼接带数字的句子，则改用 `ccb.services.translate(text, context?)` 与 `ccb.services.translate_plural(singular, plural, count, context?)`。

## 定义各类物品

在 `.data.lua` 中，无论你要做零件、饼干、扳手、防弹衣、水壶还是电动工具，统一调用 `ccb.content.define_item { ... }`，再根据用途填上对应的子配置表即可。与第 1 章的整数构建器不同，`define_item` 直接支持直观的**带单位字符串**（如 `"120 g"`、`"1.5 L"`、`"18 cm"`、`"15 USD"`）。

### 基础通用物品

我们先从最常见的制作材料或杂物零件写起：

```lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "sample_filter_core",
    category = "spare_parts",
    name = ccb.content.plural_text("filter core", "filter cores"),
    description = ccb.content.text("A replaceable porous ceramic core for water purifiers."),
    mass = "120 g",
    volume = "150 ml",
    length = "12 cm",
    price = "15 USD",
    survival_price = "3 USD",
    stack_size = 4,
    materials = { "ceramic", { id = "plastic", portions = 1 } },
    symbol = "o",
    color = "light_cyan",
    flags = { "TRADER_AVOID" },
}
```

所有物品共享以下基础字段：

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

### 食物饮料与药品

给 `define_item` 添上一张 `comestible` 子表，物品就变成了可食用的干粮、饮品或药剂：

```lua
local ccb = require("ccb")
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
        calories = 320,
        quench = -3,
        fun = 6,
        shelf_life = "90 days",
        vitamins = { { id = "iron", amount = 4 }, { id = "calcium", amount = 2 } },
    },
}
```

`comestible` 子表常用字段说明：

- `kind`（`string`）：消耗品大类，取值 `"FOOD"`（食物）、`"DRINK"`（饮品）或 `"MED"`（医药品）；使用 `copy_from` 时省略可继承父级类型。
- `servings`（`integer`）：单件物品包含的食用份数（充能数）。注意下方的热量、解渴和心情均**按单份结算**。
- `calories`（`integer`）：每份提供的千卡热量（药物无需热量时可填 `0`）。
- `quench`（`integer`）：解渴值；正数补水，负数代表干噎口渴（饼干填 `-3` 吃下去会略微口干）。
- `fun`（`integer`）与 `healthy`（`integer`）：食用后的心情加减值与隐性健康度修正；不填时沿用继承或默认 `0`。
- `shelf_life`（`string | integer`）：保质期时长，如 `"12 hours"`、`"14 days"`、`"90 days"`；省略则永不腐败。配合 `freezing_point`（摄氏度数值，如 `-4`）可控制结冰阈值。
- `stimulation`、`sleepiness`、`parasites`（`integer`）：兴奋剂强度、困意增减，以及寄生虫感染率（`0` 为绝对安全无寄生虫）。
- `addiction`（`string`）与 `addiction_potential`（`integer`）：成瘾类型 ID 与单次成瘾权重（需要配置多重成瘾时改用 `addictions = { { id = "caffeine", potential = 2 } }`，二者互斥）。
- `vitamins`（数组）：每份补充的维生素或过敏原列表，每项为 `{ id = "维生素ID", amount = 数值或带质量单位字符串 }`。
- `on_consume`（`string`）：在 `main.lua` 中通过 `ccb.runtime.handler` 注册的函数名，角色吃下或喝下前会先调用该回调。
- **做液体饮料的小技巧**：在外层加上 `phase = "liquid"` 与 `default_container = "bottle_plastic"`，生成的饮料就会自动装在塑料瓶里，而不会散落一地。

### 近战与投掷武器

任何物品只要配置了 `melee_damage`、合理的 `length` 与命中修正 `accuracy`，就能作为趁手的近战武器挥舞：

```lua
local ccb = require("ccb")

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
    melee_damage = { bash = 16 },
    accuracy = { grip = "weapon", length = "short", surface = "line", balance = "neutral" },
    techniques = { "WBLOCK_1", "BRUTAL" },
    weapon_categories = { "BLUDGEONS" },
    flags = { "DURABLE_MELEE", "BELT_CLIP" },
}
```

设计近战与投掷武器时的关键字段：

- `melee_damage`（映射表）：键为原生伤害类型 ID（常见有 `"bash"` 钝击、`"cut"` 斩击、`"stab"` 刺击），值为伤害点数，例如 `{ cut = 14, bash = 4 }`。注意 `"cut"` 与 `"stab"` 一般只选其一作为主刃伤。
- `accuracy`（整数或配置表）：近战命中修正。既可以直接填整数（如 `1`、`-2`），也可以填四维手感配置表让引擎自动推算命中值：
    - `grip`（握持感）：`"bad"`、`"none"`、`"solid"`、`"weapon"`（默认 `"weapon"`）。
    - `length`（有效臂展）：`"hand"`（默认）、`"short"`、`"long"`。
    - `surface`（打击接触面）：`"point"`（尖端）、`"line"`（刃线）、`"any"`（默认）、`"every"`。
    - `balance`（重心平衡）：`"clumsy"`、`"uneven"`、`"neutral"`（默认）、`"good"`。
- `techniques`（`string[]`）：武术与武器战技 ID 列表，如 `"WBLOCK_1"`（武器格挡）、`"SWEEP"`（扫堂击倒）、`"RAPID"`（快速连击）。
- `weapon_categories`（`string[]`）：所属武器流派分类（如 `"BLUDGEONS"`、`"KNIVES"`、`"LONG_SWORDS"`），决定能否触发对应武术招式。
- `thrown_damage` 与 `throwing_recovery_chance`：自定义投掷伤害数组（如 `{ { type = "stab", amount = 12 } }`）与投出后的完好回收概率（`0..100`）。
- 常用武器 `flags`：`"DURABLE_MELEE"`（耐敲不易损毁）、`"REACH_ATTACK"`（按 `f` 隔一格长柄刺击，搭配 `"REACH3"` 可达两格）、`"BELT_CLIP"` / `"SHEATH_SWORD"` / `"SHEATH_KNIFE"`（允许挂上工具腰带或插入刀剑鞘）。

### 穿戴护甲与衣物

CCB 采用精细的分部位、分材质层护甲模型。在 `armor` 子表里，外层填写整件衣服通用的保暖和防化属性，`portions` 数组则逐块描述躯干、四肢的覆盖率、累赘度与厚度：

先把躯干防护层单独写成一张清晰的分片表 `torso_portion`：

```lua
local torso_portion = {
    covers = { "torso" },
    layers = { "OUTER" },
    coverage = 85,
    encumbrance = { 6, 12 },
    breathability = "GOOD",
    materials = {
        { id = "canvas", coverage = 100, thickness = 1.5 },
        { id = "kevlar", coverage = 80, thickness = 2.0 },
    },
}
```

再把分片装进 `define_item` 的 `armor` 子表里完成注册：

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_field_vest",
    name = ccb.content.plural_text("purifier field vest", "purifier field vests"),
    description = ccb.content.text("Canvas utility vest reinforced with thin aramid plates."),
    mass = "1400 g",
    volume = "3500 ml",
    price = "120 USD",
    survival_price = "45 USD",
    materials = { "canvas", "kevlar" },
    symbol = "[",
    color = "dark_gray",
    flags = { "VARSIZE", "STURDY", "OUTER" },
    armor = {
        warmth = 15,
        environmental_protection = 2,
        portions = { torso_portion },
    },
}
```

`armor` 与每个 `portions` 分片的配置规则：

- 外层 `warmth`（`integer`）：保暖值；`environmental_protection` / `filtered_protection`（`integer`）：环境危害（毒气、酸液等）防护等级。
- 外层 `sided`（`boolean`）：设为 `true` 表示单侧穿戴物（如单边护膝、单肩枪套），玩家可在左右肢之间换边穿戴；`power_armor`（`boolean`）标记动力甲；`valid_mods`（`string[]`）列出允许缝制的衣物改造。
- 分片 `covers`（`string[]`）：覆盖的主身体部位 ID（如 `"torso"`、`"head"`、`"eyes"`、`"mouth"`、`"arm_l"`、`"arm_r"`、`"hand_l"`、`"hand_r"`、`"leg_l"`、`"leg_r"`、`"foot_l"`、`"foot_r"`）；需要精确到子部位时加填 `subparts`。
- 分片 `layers`（`string[]`）：穿戴层级，从内到外依次为 `"PERSONAL"`、`"SKINTIGHT"`（贴身）、`"NORMAL"`（常规）、`"WAIST"`（腰带）、`"OUTER"`（外套）、`"BELTED"`（背负挂具）。同一部位同一层叠穿两件会额外产生冲突累赘！记得与外层 `flags` 中的层级标签保持一致。
- 分片 `coverage`（`0..100`）：基础受击覆盖百分比；还可细分 `melee_coverage`、`ranged_coverage` 与 `vitals_coverage`（要害覆盖率）。
- 分片 `encumbrance`（整数或二元数组）：固定累赘填整数（如 `6`）；带储物口袋的背心或背包推荐填 `{ 空载累赘, 满载累赘 }`（如 `{ 6, 12 }`），引擎会随口袋装填比例平滑插值。
- 分片 `materials`：按真实毫米厚度计算抗性，每项 `{ id = "材质ID", coverage = 覆盖百分比, thickness = 毫米厚度 }`。若整片材质厚度统一，也可只在外层或分片填 `thickness = 2.0` 复用物品的 `materials`。
- 常用衣物 `flags`：`"VARSIZE"`（可裁缝合身以降低累赘）、`"STURDY"`（耐撕扯）、`"WATERPROOF"`（防水不湿身）、`"RAINPROOF"`（防雨）、`"PADDED"`（自带舒适内衬）。

### 储物口袋与容器

无论是背包、水壶、箭袋还是战术枪套，在 CCB 里都统一通过 `pockets = { ... }` 数组声明——一件战术背心完全可以同时拥有 2 个杂物大袋、1 个防水水袋仓和 1 个快拔手枪套：

我们先定义一只 `1000 ml` 的硬壳密封水壶内胆，再将它挂进水壶物品的 `pockets` 数组：

```lua
local flask_pocket = {
    kind = "CONTAINER",
    capacity = "1000 ml",
    mass_limit = "2 kg",
    max_item_length = "20 cm",
    moves = 80,
    rigid = true,
    watertight = true,
    airtight = true,
    spoil_multiplier = 0.5,
}
```

```lua
local ccb = require("ccb")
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
    pockets = { flask_pocket },
}
```

配置 `pockets` 时最核心的字段与常见踩坑点：

- `kind`（`string`）：口袋类型。普通储物与装液体填 `"CONTAINER"`；插弹匣的插槽填 `"MAGAZINE_WELL"`；自身直接装子弹/电池的内置仓填 `"MAGAZINE"`；存电子软件的存储卡槽填 `"E_FILE_STORAGE"`（搭配 `memory_capacity = "16 GB"`）。
- **容积与承重三要素**（`"CONTAINER"` 必填）：`capacity`（最大容积，如 `"1000 ml"` 或 `"15 L"`）、`mass_limit`（最大承重，如 `"2 kg"`）以及 `max_item_length`（能塞进该口袋的最长物品长度，如 `"20 cm"`——如果不填或填得太短，长棍和步枪就塞不进去）。
- `moves`（`integer`）：从这个口袋取出物品消耗的行动点。贴身快拔枪套通常填 `20`–`40`，双肩大背包主仓通常填 `100`–`300`。
- **硬壳与密封开关**：
    - `rigid`（`boolean`）：设为 `true` 表示硬壳容器（水壶、铁盒），装满东西后外部总体积固定不变；设为 `false`（默认软布袋）时，空袋体积很小，装东西后总体积会随内容物膨胀。
    - `watertight` / `airtight`（`boolean`）：不把 `watertight` 设为 `true`，口袋是装不进水或药液的！装压缩气体则需 `airtight = true`。
    - `open_container`（`boolean`）：设为 `true` 代表敞口杯碗，一旦塞进背包就会洒出来。
    - `holster`（`boolean`）：设为 `true` 时该口袋最多只允许放 1 件物品，适合刀鞘与枪套。
- **减重、压缩与保鲜系数**：`weight_multiplier`、`volume_multiplier`、`spoil_multiplier`（小数，默认均为 `1.0`；填 `0.5` 代表腐败速度减半）。需要像罐头一样“封口保鲜、开封后恢复常速腐败”，可加 `sealed_data = { spoil_multiplier = 0.05 }` 并配合外层 `sealed_container = true`。
- **白名单限制**：`allowed_flags`（如 `{ "SHEATH_KNIFE" }` 只准插匕首）、`allowed_items`（指定物品 ID 列表）、`allowed_materials`（指定材质）。

### 充能工具与等级

一把电动多功能工具往往包含两部分属性：**工具品质等级**（决定它能不能拧螺丝、切割金属、当锅煮水）和**电量与充能槽**（决定它装什么电池、用一次耗多少电）：

先声明兼容轻型电池的电池插槽 `battery_well`，再组装完整的紫外消毒棒：

```lua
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
    qualities = { { id = "SCREW", level = 1 } },
    charged_qualities = { { id = "GLARE", level = 1 } },
    tool = { ammo_types = "battery", charges_per_use = 5 },
    pockets = { battery_well },
}
```

工具配置要点：

- `qualities`（数组）：无需耗电即可常驻提供的工具品质，每项 `{ id = "品质ID", level = 整数等级, speed = 制作速度倍率? }`（常见品质如 `"CUT"` 切割、`"HAMMER"` 锤击、`"SAW_M"` 锯金属、`"WRENCH"` 拧螺栓、`"BUTCHER"` 屠宰、`"COOK"` 烹饪）。
- `charged_qualities`（数组）：只有当工具剩余电量大于等于 `charges_per_use`（或持续激活供电）时才生效的品质，没电即自动失效。
- `tool` 子表：
    - `ammo_types`（`string | string[]`）：消耗的燃料或能源类型 ID（如 `"battery"`、`"gasoline"`）。
    - `max_charges` / `initial_charges`（`integer`）：不插外置电池、采用内置固定储量时的最大充能与初始充能；使用外置电池仓（`"MAGAZINE_WELL"`）时无需填 `max_charges`，容量由插入的电池决定。
    - `charges_per_use`（`integer`）：每次激活消耗的电量。
    - `turns_per_charge`（`integer`）与 `power_draw`（`string`，如 `"15 W"`）：开启后持续运作类工具（如手电筒、电烙铁）每点电量维持的回合数或功率消耗；外层配合 `revert_to = "关闭状态物品ID"` 可在电量耗尽时自动切回关闭状态。
- **原生动作 vs 自定义 Lua 动作**：如果只需原版自带的生火、变形、照明、修补动作，可直接在 `define_item` 里写 `use_actions = { { kind = "firestarter", moves = 100 } }`；如果想在按下 `a` 时执行你自己写的 Lua 代码，请在 `main.lua` 中使用 `ccb.content.Item` 构建器（支持 `:tool(...)`、`:quality(...)`、`:magazine_well(...)` 与 `:on_use(...)`）或者在 `.data.lua` 先定义静态模板，再在 `main.lua` 用 `ccb.content.Item { id = "...", copy_from = "..." }` 搭配 `ccb.content.upsert_item` 挂载 `:on_use`。

## 模板继承与改原版

写 Mod 时最忌讳把原版几百行属性整段复制粘贴过来——一旦游戏本体更新了基础数值，硬拷贝的条目就会脱节。CCB 提供了两套干净的非侵入式复用与补丁机制。

### 克隆模板与微调

在 `.data.lua` 中，`copy_from` 配合 `inheritance` 子表可以精确增删标签、缩放数值或给原版条目打增量补丁：

```lua
local ccb = require("ccb")

-- 原地微调原版净水：保留原版全部属性，只追加一条标签并微调生存价格
ccb.content.define_item {
    id = "water_clean",
    copy_from = "water_clean",
    name = ccb.content.plural_text("clean water", "clean water"),
    inheritance = {
        add = { flags = { "TRADER_KEEP" } },
        scale = { survival_price = 1.5 },
    },
}
```

三种继承模式与 `inheritance` 四大增量操作：

- **抽母模板（`abstract = true`）**：把你 Mod 里同系列 10 把武器的公共材质、分类和基础旗标写进一条 `abstract = true` 的虚拟物品里，子物品只需 `copy_from = "my_weapon_base"` 再填各自的伤害和名字。（注意：在 `define_spell`、`define_terrain`、`define_furniture`、`define_vehicle` 中，抽象模板写作 `abstract = "模板ID"`，此时省略 `id` 字段。）
- **克隆派生（`copy_from = "父级ID"`，且 `id` 不同）**：完整继承原版或前序条目的全部字段，只用你显式写出的新字段覆盖差异。
- **原地微调（`id` 与 `copy_from` 填同一个 ID）**：在不推翻原版定义的前提下，按 Mod 加载顺序给原版（或前置依赖 Mod）的同名条目打补丁。
- **`inheritance` 增量修改表**（支持物品与怪物，避免直接写 `flags = { ... }` 把父级原有标签整锅端掉）：
    - `add`：向父级集合追加 `flags`、`materials`、`qualities`、`techniques`、`vitamins`、`contamination` 等。
    - `remove`：从父级集合精确移除指定的 `flags`、`materials`、`qualities` 或 `vitamins`。
    - `scale`：按倍率缩放父级数值（如 `mass = 0.8`、`volume = 0.9`、`price = 2.0`、`melee_damage = { bash = 1.25 }`）。
    - `offset`：在父级数值基础上做加减偏移（如 `mass = "50 g"`、`warmth = 5`、`accuracy = 1`、`melee_damage = { cut = 3 }`）。

### 修改构建器与掉落表

在 `ccb.content` 里还有几组名字相近的编辑函数，搞清它们的适用边界能省掉 90% 的报错：

| 函数名 | 作用对象与精确使用时机 |
| --- | --- |
| `copy_from = "..."` | 在 `.data.lua` 的 `define_*`（或 `main.lua` 的构建器构造表）中继承**原版、前置 Mod 或本 Mod** 已有的条目 |
| `ccb.content.edit_item(id)`（及 `edit_monster`、`edit_recipe`、`edit_spell` 等） | 仅用于在 `main.lua` 当前事务中重新打开**本 Mod 自己在前面刚刚暂存**的构建器草稿；对原版或其他 Mod 的 ID 调用会直接报错拒绝 |
| `ccb.content.upsert_item(draft)`（及 `upsert`、`upsert_spell`、`upsert_effect_type` 等） | 在 `main.lua` 中按本 Mod 的加载顺位提交一条完整构建器草稿：若 ID 尚不存在则新增，若原版或前置 Mod 已存在同名 ID 则替换它 |
| `ccb.content.extend_item_group(group)` / `extend_monster_group(group)` | 往原版已有的战利品掉落组或刷怪组里**无损追加**新条目，保留原版与其他 Mod 已添加的所有内容 |

例如，想让你做的新滤芯自然刷新在世界各地的“生存工具”战利品掉落池里，千万不要覆盖整张表，在 `main.lua` 里用 `extend_item_group` 追加 6 行代码即可：

```lua
local ccb = require("ccb")

local loot_patch = ccb.content.ItemGroup {
    id = "tools_survival",
    kind = "distribution",
}
loot_patch:item("sample_filter_core", 15)
ccb.content.extend_item_group(loot_patch)
```

## 定义怪物与法术

除了物品之外，`.data.lua` 同样可以干净利落地批量注册新怪物与新法术。

### 静态怪物定义

写新怪物时，最稳妥的做法是用 `copy_from` 借用原版体型相近怪物的骨架，再覆盖阵营、视野、血量、护甲和掉落表：

```lua
local ccb = require("ccb")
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
```

`define_monster` 核心字段分组速查：

- **身份与外观**：`id`（必填）、`abstract`、`copy_from`、`name`、`description`（单数文本）、`symbol`、`color`、`looks_like`、`volume`（如 `"15 L"`）、`mass`（如 `"8 kg"`）、`body_type`（如 `"human"`、`"flying"`、`"spider"`）、`materials`（如 `{ "steel" }`）。
- **阵营、感官与情绪**：`default_faction`（怪物阵营 ID，如 `"zombie"`、`"bot"`、`"wildlife"`）、`species`（物种数组，如 `{ "ROBOT" }`）、`vision_day` / `vision_night`（白天与夜晚视距格数）、`aggression`（初始攻击性 `-100..100`，结合 `anger_triggers` 超过阈值即主动进攻）、`morale`（士气，低士气受创会逃跑）、`tracking_distance`、`pathing`（开门、爬楼梯、破障力量配置表）。
- **战斗与防御**：`hp`（总生命值）、`speed`（移动与行动速度，`100` 与常人持平）、`attack_cost`（单次普攻耗时，默认 `100`）、`melee_skill`（近战命中等级）、`melee_dice` 与 `melee_sides`（基础钝击骰子，如 `2d4`）、`melee_damage`（附加属性伤害数组）、`dodge`（闪避等级）、`armor`（按伤害类型映射的护甲减免表）、`regenerates`（每回合回血量）。
- **特殊技能、死亡与解剖**：`attacks`（特殊攻击引用或内联配置表，脚本化攻击可填 `kind = "scripted", action = "handler_id", cooldown = 5`）、`harvest`（屠宰拆解表 ID）、`dissect`（解剖收获表 ID）、`death = { drops = "掉落组ID", outcome = { corpse = "BROKEN", on_death = "死亡回调ID" } }`、`flags`（如 `"SEES"`、`"HEARS"`、`"ELECTRONIC"`、`"FLIES"`、`"NOHEAD"`）以及增量继承表 `inheritance`。
- 需要给怪物编写自定义效用行为树（Utility AI）时，可在 `main.lua` 中搭配 `ccb.content.Behavior` 与 `ccb.content.Monster`（完整示例见 CCB 源码 `data/mods/Lua_First_Example/content/monsters_and_ai.lua`）。

### 法术与命中回调

法术最经典的写法是“在 `.data.lua` 里用 `define_spell` 填好射程、范围、咏唱时间与升级成长，再通过 `impact_handler` 把命中那一刻的自定义逻辑交给 `main.lua`”：

```lua
local ccb = require("ccb")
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
    base_casting_time = 85,
    base_energy_cost = 40,
    energy_source = "MANA",
    impact_handler = "sample_pulse_impact",
}
```

`define_spell` 核心字段与数值规律：

- `id` 或 `abstract`（二选一，**必填**）：可施放的法术填 `id = "..."`；仅作派系公共母模板时填 `abstract = "模板代号"`。
- **形态与目标**：
    - `shape`（必填形态）：`"blast"`（目标点圆形扩散）、`"line"`（直线贯通）、`"cone"`（扇形锥面）、`"projectile"`（会被障碍物拦下的弹道）。
    - `valid_targets`（`string[]`）：允许命中的目标种类，常见取值 `"self"`、`"ally"`、`"hostile"`、`"ground"`、`"item"`、`"none"`。若希望范围爆炸打中地面与敌人但不炸伤自己，别把 `"self"` 放进去即可。
    - `effect`（`string`）：原生法术效果（如 `"attack"`、`"target_attack"`、`"spawn_item"`、`"teleport_random"`、`"recover_energy"`）；附属参数填在 `effect_data` 与 `damage_type`。
- **随等级成长的三元组（`min_*` / `max_*` / `*_increment`）**：伤害（`damage`）、射程（`range`）、作用半径（`aoe`）、持续时间（`duration`，单位为行动点/回合，`100` = 1 回合）、护甲穿透（`pierce`）与持续伤害（`dot`）均按 `当前值 = min + 等级 * increment` 计算，并自动钳制在 `min` 与 `max` 之间（治疗法术可将 `min_damage` / `max_damage` 设为负数）。需要动态公式时，任意数值字段都可替换为 `{ handler = "函数ID", fallback = 默认值 }`。
- **消耗、耗时与施法限制**：`max_level`（最高等级）、`difficulty`（施法难度）、`base_casting_time` / `final_casting_time` / `casting_time_increment`（咏唱耗时行动点）、`base_energy_cost` / `final_energy_cost` / `energy_increment`（能量消耗）、`energy_source`（`"MANA"`、`"STAMINA"`、`"BIONIC"`、`"HP"` 或 `"NONE"`），以及自定义魔法体系 `magic_type` 与职业互斥标签 `spell_class`。
- **Lua 扩展钩子**：`impact_handler` 会在法术覆盖到的每一个有效格子上触发（须在 `main.lua` 用 `ccb.runtime.handler` 注册同名函数）；`caster_when` 与 `target_when` 则可挂载自定义施法者/目标判定函数，搭配 `caster_condition_fail_message` 给出精准失败提示。

## 特质地形与载具

除了物品、怪物与法术，`.data.lua` 还覆盖了角色构建、室内外场景与载具组装所需的静态类型。

### 突变与开局特质

`ccb.content.define_mutation` 既能制作创角界面可选的开局优缺点特质，也能制作辐射/血清诱发的进化突变：

```lua
local ccb = require("ccb")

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
```

- `points`（`integer`）：创角点数；正数为消耗点数的正面特质，负数为补偿点数的负面缺陷，纯剧情标记可填 `0`。
- `starting_trait`（`boolean`）：`true` 时出现在新建角色的优缺点列表里。
- `valid` 与 `purifiable`（`boolean`）：`valid = true` 允许在游戏过程中通过随机突变获得；`purifiable = true` 允许被净化剂洗掉（做不可逆的种族血统或阈后突变时设为 `false`）。
- 进阶联动：`categories`（所属突变树）、`prerequisites` / `threshold_requirements`（前置突变）、`cancels`（互斥顶替的特质）、`enchantments`（常驻属性加成附魔 ID 数组），以及主动开关型突变所需的 `active = true`、`cost`、`cooldown`、`consumes_calories` / `consumes_mana` 与 `on_activate` / `on_process` / `on_deactivate` Lua 处理函数。

### 地形与室内家具

地图每个格子由底层的**地形**（`define_terrain`，如地板、墙壁、水面）和摆在上面的**家具**（`define_furniture`，如操作台、柜子、床铺）叠合而成：

```lua
local ccb = require("ccb")

ccb.content.define_terrain {
    id = "t_sample_grating",
    copy_from = "t_metal_floor",
    name = ccb.content.text("perforated steel grating"),
    move_cost = 2,
    transforms_into = "t_floor",
}

ccb.content.define_furniture {
    id = "f_sample_terminal",
    copy_from = "f_console",
    name = ccb.content.text("purification diagnostic console"),
    move_cost_mod = 4,
    required_strength = 7,
    examine_handler = "sample_examine_terminal",
}
```

- **地形移动消耗 `move_cost`**：每 `1` 点代表 50 行动点；平坦室内地板通常填 `2`（走一步耗 100 行动点），灌木丛填 `4`–`8`，**填 `0` 则代表不可通行的实心墙体或高台**。
- **家具推拉与储物**：`move_cost_mod` 是在底层地形之上叠加的额外移动消耗（填 `-1` 表示彻底挡路不可踩上去）；`required_strength` 控制角色按 `G` 抓取拖动所需的最小力量（填 `-1` 焊死在地上不可拖动）；给货架或箱子加 `max_volume = "400 L"` 就能让它容纳大量物资。
- **互动与破坏**：支持 `open` / `close`（开关门/窗切换的目标 ID）、`transforms_into`、`bash`（砸毁掉落与抗打击阈值）、`deconstruct`（拆解返还）、`workbench`（手工台制作加速倍率）以及玩家按 `e` 调查格子时触发的自定义 Lua 回调 `examine_handler`！

### 载具零件与整车

先用 `define_vehicle_part` 注册能安装到车架上的新部件，再用 `define_vehicle` 像拼积木一样按局部坐标摆出一辆整车原型：

```lua
local ccb = require("ccb")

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

- `define_vehicle_part` 常用字段：`item`（安装该部件需要消耗的基础物品 ID）、`location`（安装槽位层，同一格同一槽位不能重装两个零件，如 `"structure"` 车架层、`"center"` 主舱层、`"under"` 底盘车轮层、`"on_roof"` 车顶层）、`categories`（修车界面筛选分类）、`durability`（部件耐久血量）、`size`（货舱或油箱容积，如 `"180 L"`）、`power` / `epower` / `fuel_type`（引擎动力、电力收支与燃料 ID）以及 `requirements = { install = ..., removal = ..., repair = ... }`。
- `define_vehicle` 常用字段：`mounts` 数组按 `{ x, y, z?, parts = { ... } }` 逐格声明装车顺序（**必须先写 `"frame"` 等基础结构件，再写装在车架上的座椅、货箱或车轮**）；此外还支持 `item_spawns`（车内初始随机物资）、`drive_layout`（`"FWD"` / `"RWD"` / `"AWD"`）与 `curb_mass`（整备质量校准）。

## 配合主脚本写配方

当你在 `.data.lua` 里定义好了滤芯、饼干、扳手和防弹背心后，下一步就是让玩家能在制作菜单（`&`）里把它们做出来。

在 CCB 中，新增自定义制作分页可用 `.data.lua` 里的 `ccb.content.define_recipe_category`，而具体到每一条**合成与拆解配方**，则统一在 `main.lua`（或由 `main.lua` `require` 的 `content/recipes.lua` 模块）里通过 `ccb.content.Recipe` 构建并用 `ccb.content.add` 提交。这样设计的好处是：执行 `main.lua` 时，所有前置 Mod 与 `.data.lua` 里的物品、工具品质、专长（Proficiency）和配方书都已全部就位，跨文件引用绝不会因文件先后顺序漏单。

下面是一个涵盖多选材料、工具品质门槛、副技能、制造专长与配方书解锁的完整配方示例：

```lua
local ccb = require("ccb")
local filter_recipe = ccb.content.Recipe {
    id = "sample_filter_core",
    result = "sample_filter_core",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_PARTS",
    skill = "fabrication",
    difficulty = 3,
    duration_moves = 1800,
    autolearn = false,
    disassembly_moves = 600,
}
filter_recipe:requires_skill("survival", 2)
filter_recipe:quality("CUT", 1, 1)
filter_recipe:tool_charges("welder", 10)
filter_recipe:component("ceramic", 2)
filter_recipe:component_any {
    { id = "plastic_chunk", count = 2 },
    { id = "duct_tape", count = 15, recoverable = false },
}
ccb.content.add(filter_recipe)
```

我们还可以紧接着为它绑上自动学习门槛、配方书出处与批量制作加速（注意这些链式调用在实际代码里写在 `ccb.content.add(filter_recipe)` **之前**）：

```lua
-- 写在 ccb.content.add(filter_recipe) 之前：
filter_recipe:learn_automatically("fabrication", 4)
filter_recipe:book("manual_mechanics", 2)
filter_recipe:proficiency("prof_plasticworking", {
    required = false,
    time_multiplier = 1.5,
    skill_penalty = 0.5,
})
filter_recipe:batch_discount(40, 5)
```

如果某件战利品**不能手工合成，但允许玩家拆解出零件**，只需把 `uncraft = true` 传给 `ccb.content.Recipe` 即可注册专属拆解表：

```lua
local uncraft_drone = ccb.content.Recipe {
    id = "sample_broken_drone_uncraft",
    result = "broken_manhack",
    uncraft = true,
    skill = "electronics",
    difficulty = 2,
    duration_moves = 900,
}
uncraft_drone:quality("SCREW", 1, 1)
uncraft_drone:component("scrap", 3)
uncraft_drone:component("RAM", 1)
ccb.content.add(uncraft_drone)
```

`ccb.content.Recipe` 常用配置字段、精确默认值与构建器方法汇总：

| 字段或方法 | 默认值 | 用法与边界说明 |
| --- | --- | --- |
| `id` / `result` | `id` 必填 | 配方唯一 ID 与产出的物品 ID；搭配 `result_multiplier`（默认 `1`）或 `:result_charges(n)` 控制单次产量 |
| `category` / `subcategory` | `"CC_OTHER"` / `"CSC_OTHER_OTHER"` | 制作菜单主分类与子分类（当 `uncraft = true` 时默认为空串） |
| `skill` / `difficulty` | `""` / `0` | 主技能 ID 与难度等级；额外副技能用 `:requires_skill(skill_id, level)` 追加 |
| `duration_moves` | `100` | 基础制作耗时（行动点，`100` ≈ 1 秒）；批量折扣调 `:batch_discount(最大减免百分比, 达标批量数)` |
| `autolearn` | `true` | 默认达到 `difficulty` 即自动学会；若希望更高技能才自悟，设 `autolearn = false` 并调 `:learn_automatically(skill, lvl)` |
| `:book(book_id, level?, opts?)` | 无 | 让角色翻阅指定书籍达到技能等级后可抄录或照书制作（常配 `autolearn = false`） |
| `reversible` / `disassembly_moves` | `false` / `0` | 允许按原配方反向拆解；只要填了正数 `disassembly_moves`，`reversible` 会自动变为 `true` |
| `uncraft` | `false` | 设为 `true` 时不进合成菜单，专门注册进引擎拆解字典 |
| `container` / `sealed` | `""` / `true` | 为液体或散装成品自动套上指定容器（如 `"bottle_plastic"`），并默认密封 |
| `:component(id, count, req?, rec?)` | `rec = true` | 必选单一材料；`rec = false` 表示胶带、焊料这类拆解时不可回收的耗材 |
| `:component_any(choices)` | 无 | `1..128` 项多选一材料数组，每项 `{ id, count = 1, requirement?, recoverable = true }` |
| `:tool(id, n)` / `:tool_charges(id, c)` | 无 | 不消耗耐久的必备工具，或每次制作扣除 `c` 点电量/燃料的耗能工具 |
| `:tool_any(choices)` | 无 | 多选一工具列表，每项可填 `count`（不消耗）或 `charges`（消耗充能） |
| `:quality(id, level, count)` | 无 | 按工具品质匹配（如 `("HAMMER", 1, 1)` 代表任意 1 把具备 1 级锤击品质的工具） |
| `:requirement(req_id, mult)` | 无 | 直接复用一套公共 `Requirement` 材料工具包并乘以倍数 `mult` |
| `:proficiency(prof_id, opts?)` | 无 | 绑定制造专长；未掌握时按 `time_multiplier` 与 `skill_penalty` 折算耗时与成功率，边做边练 |

现在你已经掌握了全部主流静态资产的定义与打补丁技巧！下一章我们进入运行时世界，让脚本查找玩家、读写状态快照、安全加血上 Buff、保存跨存档数据、安排回合定时任务，并弹出联机与录像安全的交互菜单：**[给游戏写逻辑](./scripting-and-services.md)**。
