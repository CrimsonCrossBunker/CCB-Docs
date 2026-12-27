---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.weapons-guns-and-ammo
title: 武器、枪械与弹药弹匣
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
- data/mods/Lua_First_Example/content/items_and_tools.lua
source_symbols:
- AmmunitionType
- AmmoEffect
- GunMod
- magazine_well
- melee_damage
source_queries: []
source_fingerprint: 86575adc32842c3b5ecd05bc0a322dd6ec99c0c11a446f65a80afe525cde39f6
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: db53bf201221136eb2a3b43b4ed4c49540c745bde8660431497cff1f29f367d3
prerequisites:
- mods.content-data-lua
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
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/weapons-guns-and-ammo/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/weapons-guns-and-ammo/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/weapons-guns-and-ammo/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/weapons-guns-and-ammo/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/items_and_tools.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.weapons-guns-and-ammo%29%3A+&body=Document+ID%3A+mods.weapons-guns-and-ammo%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 武器、枪械与弹药弹匣

在[普通物品、工具与批量配置](content-data-lua.md)中，我们掌握了物品的基础物理尺寸、材质与多语言文本。进入战斗领域后，一把趁手的武器远不止一个伤害数字：近战兵器的挥砍耗时由重量和体积共同决定，命中率取决于握柄与重心分布，流派联动依赖武器分类与暴击技法；而一套完整的枪械系统更需要将“弹药族、子弹实体、弹道特效、供弹弹匣、枪身弹道与导轨配件”严丝合缝地串联起来。

本章系统拆解近战与投掷兵器、内置弹仓与可拆卸弹匣枪械、自定义口径与爆炸燃烧特效、弹匣弹链以及瞄具消音器等枪械配件的完整制作流程，并演示如何在运行时读取武器的实际伤害与弹药余量。查阅全量字段签名时，请配合翻阅 **[内容定义字典](../api/lua/v1/reference/content.md)**、**[物品、背包与交易](../api/lua/v1/reference/services-items.md)** 与 **[战斗、怪物与法术](../api/lua/v1/reference/services-combat.md)**。

## 武器与弹道数据机制

动手编写武器前，先理清 CCB 引擎在加载期如何组装武器与弹药数据，以及两条定义入口各自适合什么场景：

1. **链式构建器（`main.lua` 及其子模块中的 `ccb.content.Item`、`AmmunitionType`、`AmmoEffect`、`WeaponCategory`）**：所有物理量使用**精确原生整数单位**（克 `g` / 毫克 `mg`、毫升 `ml`、毫米 `mm`、美分 `cents`、回合 `turns`）。适合制作挂载了 `:on_use` 主动技能的特殊近战兵器、利用 `:impact_policy` 触发 Lua 脚本的特种弹道特效、使用 `:magazine_ammo` 与 `:magazine_pocket` 组装的弹匣，以及通过 `copy_from` 为现有枪械追加口袋、故障或附魔。
2. **有序静态数据（`*.data.lua` 中的 `ccb.content.define_item` 与 `define_ammunition_type`）**：物理量使用可读的**带单位字符串**（如 `"1150 g"`、`"38 cm"`、`"20 L"`）。完整的枪械弹道配置表 `gun = { ... }` 与枪械改装件配置表 `gunmod = { ... }` 均位于 `define_item` 中——注意引擎**没有**单独的 `ccb.content.GunMod` 构造器，瞄具、消音器与下挂榴弹发射器本质上都是带有 `gunmod` 子表的物品定义。

一套可正常装填开火的自定义枪械，在底层通过四层 ID 环环相扣：

- **弹药族（`AmmunitionType`）**：声明口径家族代号（如 `"sample_caseless_9mm"`）及默认代表弹药 ID，不代表具体某颗子弹。
- **弹道特效（`AmmoEffect`）**：声明命中或飞行途中的燃烧火焰、曳光烟迹、破片爆炸、电磁脉冲或自定义 Lua 回调（如 `"SAMPLE_INCENDIARY_AP"`）。
- **子弹物品（带 `ammunition` 的 `Item`）**：玩家真正揣在兜里的子弹，归属于某个弹药族，携带基础伤害、护甲穿透、射程、散布、退壳物品 ID 与弹道特效数组。
- **供弹具与枪械（带 `magazine` / `gun` 的 `Item`）**：可拆卸弹匣用 `MAGAZINE` 口袋收纳对应弹药族的子弹；枪身通过 `gun.ammunition` 声明兼容口径，并用 `MAGAZINE_WELL`（弹匣井）接收可拆卸弹匣，或直接用内置 `MAGAZINE` / `:ammo_pocket` 口袋容纳散装弹药。

所有静态定义都会在 Mod 加载事务结束时集中校验引用完整性：任何未注册的材质、技法或弹药族都会立刻报错并中止加载，绝不会带着残缺数据进入存档；而在 `world_ready` 之后的运行期脚本中，所有实体查询都必须通过 `GameHandle:is_valid()` 与 `CcbResult.ok` 双重校验。

## 近战与投掷武器

任何物品只要声明了合理的近战伤害、长度与握持平衡度，角色拿在手里就能成为近战武器。引擎会根据物品的重量（每 65 克左右增加耗时）和体积（每 65 毫升左右增加耗时）自动推算单次挥击消耗的行动点，无需也无法手动硬编码普攻攻速。

### 近战伤害与命中模型

在 `ccb.content.Item` 上，通过 `:melee_damage` 叠加钝击（`"bash"`）、斩击（`"cut"`）或刺击（`"stab"`）通道，并用四维结构表 `melee_accuracy` 让引擎按人体工学公式自动推算命中修正：

```lua
local ccb = require("ccb")
local axe = ccb.content.Item {
    id = "sample_breach_axe",
    name = ccb.content.plural_text("tactical breaching axe", "tactical breaching axes"),
    description = ccb.content.text("A compact forged-steel tomahawk balanced for pry work and close combat."),
    symbol = "/",
    color = "dark_gray",
    longest_side_mm = 420, -- 最长边 420 mm（42 cm），决定能否塞入斧套与背包
    melee_accuracy = { grip = "weapon", length = "short", surface = "line", balance = "good" },
    weapon_categories = { "HAND_AXES" },
    techniques = { "WBLOCK_1", "BRUTAL" },
}
axe:mass_grams(980)       -- 重量 980 g，决定挥砍耐力消耗与基础行动点
axe:volume_ml(650)        -- 体积 650 ml
axe:price_cents(14500)    -- 灾变前标价 145.00 USD（14500 美分）
axe:material("steel", 3)
axe:melee_damage("bash", 12)
axe:melee_damage("cut", 22)
axe:flag("DURABLE_MELEE") -- 耐打不易崩口，且兼容腰间斧套
axe:flag("SHEATH_AXE")
ccb.content.add(axe)
```

近战数值、命中维度与常用标签的核心规则如下：

- **伤害通道方法**：
    - `item:melee_damage(damage_type, amount)`：设置或累加指定原生伤害类型（常见为 `"bash"`、`"cut"`、`"stab"`，注意斩击与刺击在同一把武器上通常二选一）的基础伤害数值。
    - `item:clear_melee_damage()`：清空从 `copy_from` 继承来的全部近战伤害，方便彻底重做伤害构成。
    - `item:adjust_melee_damage { factors = ..., bonuses = ... }`：继承父级武器后按比例缩放（`factors = { cut = 1.2 }`，未写出类型默认乘 `1`）并叠加偏移（`bonuses = { bash = 3 }`，未写出类型默认加 `0`）。
    - 在 `.data.lua` 的 `define_item` 中，直接写 `melee_damage = { bash = 12, cut = 22 }` 即可。
- **结构化命中 `melee_accuracy` 与固定值 `melee_to_hit`（二者互斥，不可同时填写）**：
    - `grip`（握持感，默认 `"weapon"`）：可选 `"bad"`（滑手无处着力）、`"none"`（普通杂物）、`"solid"`（趁手工具杆）、`"weapon"`（正规武器握把）。
    - `length`（武器臂展，默认 `"hand"`）：可选 `"hand"`（拳套匕首）、`"short"`（单手斧剑）、`"long"`（长杆双手兵器）。
    - `surface`（打击接触面，默认 `"any"`）：可选 `"point"`（枪尖刺剑，要求精准对点）、`"line"`（刀刃斧刃，需对齐刃口）、`"any"`（锤头棍棒）、`"every"`（怎么砸都中）。
    - `balance`（重心平衡，默认 `"neutral"`）：可选 `"clumsy"`（笨重失衡）、`"uneven"`（头重脚轻）、`"neutral"`（均衡）、`"good"`（配重精良）。
    - 在 `.data.lua` 的 `define_item` 中，对应的字段名为 `accuracy`，既可传上述四维表，也可直接传整数（如 `accuracy = 1`）。
- **常用近战耐久、长柄与刀鞘标签（`:flag(...)` / `flags`）**：
    - 耐久度：`"DURABLE_MELEE"`（坚固耐用，大幅降低劈砍受损率）、`"FRAGILE_MELEE"`（脆弱易碎）、`"UNBREAKABLE_MELEE"`（近战永不磨损）。
    - 隔格攻击与持握：`"REACH_ATTACK"`（按 `f` 或移动键可隔 1 格刺击，总触及 2 格）、`"REACH3"`（需配合 `"REACH_ATTACK"`，触及延伸至 3 格）、`"POLEARM"` / `"SPEAR"`（长柄反骑兵与架枪机制）、`"ALWAYS_TWOHAND"`（强制双手持握）。
    - 快速拔插挂载：`"SHEATH_KNIFE"`（匕首鞘）、`"SHEATH_SWORD"`（剑鞘）、`"SHEATH_AXE"`（斧套）、`"BELT_CLIP"`（腰带挂扣）。

### 武器分类与武术技法

为了让自定义武器能享受对应武术流派的招式加成（详见[法术系统与武术流派](spells-and-martial-arts.md)），并关联专属战斗专长，需要使用 `weapon_categories` 与 `techniques`。如果原版分类不够用，还可以用 `ccb.content.WeaponCategory` 注册全新的武器大类：

```lua
local ccb = require("ccb")
-- 注册新武器分类，并绑定使用该类兵器时需要习得的战斗专长
local cat = ccb.content.WeaponCategory {
    id = "SAMPLE_SHOCK_BATONS",
    name = ccb.content.text("shock batons"), -- 仅接受单数文本，传 plural_text 会报错
}
cat:proficiency("prof_police_baton")
ccb.content.add(cat)

-- 基于原版伸缩警棍派生，替换技法并赋予骑乘冲锋伤害倍率
local baton = ccb.content.Item {
    id = "sample_cavalry_baton",
    copy_from = "baton-extended",
    name = ccb.content.plural_text("heavy shock baton", "heavy shock batons"),
    weapon_categories = { "BATONS", "SAMPLE_SHOCK_BATONS" },
    techniques = { "WBLOCK_2", "RAPID", "SWEEP" },
    remove_techniques = { "WBLOCK_1" },
    minimum_skills = { melee = 2 }, -- 技能不足 2 级时承受额外命中与伤害惩罚
}
baton:mounted_charge { max_steps = 4, damage_type = "bash", multiplier_per_step = 0.10, max_multiplier = 1.4 }
ccb.content.add(baton)
```

武器分类、技法与骑乘冲锋参数说明：

| 字段或方法 | 默认值与取值范围 | 作用与注意事项 |
| --- | --- | --- |
| `weapon_categories` | 省略时继承父级 | 字符串数组（如 `"KNIVES"`、`"LONG_SWORDS"`、`"SPEARS"`），供武术流派与条件判定匹配 |
| `techniques` | 省略时继承父级 | 整体替换武器自带的武术技法数组，如 `"WBLOCK_1"`..`"WBLOCK_3"`（武器格挡）、`"RAPID"`（快攻减半耗时）、`"SWEEP"`（扫堂击倒）、`"BRUTAL"`（击退震晕）、`"PRECISE"`（暴击眩晕）、`"WIDE"`（横扫多目标）、`"IMPALE"`（穿刺流血） |
| `remove_techniques` | 空 | 在继承或替换后剔除指定的旧技法 ID |
| `minimum_skills` | 省略时继承父级 | `Item` 中写 `{ melee = 2 }`；`.data.lua` 中写 `{ { id = "melee", count = 2 } }` |
| `:mounted_charge(opts)` | `damage_type = "stab"` | 配置骑乘冲锋：`max_steps`（最大助跑格数，必填）、`damage_type`（`"stab"`/`"cut"`/`"bash"`）、`multiplier_per_step`（`0..0.5`，默认 `0.10`）、`max_multiplier`（`1..2`，默认 `1.5`）；清除继承用 `:clear_mounted_charge()` |

### 投掷伤害与投射修正

普通物品投掷出去时，引擎默认按重量推算钝击伤害。若想制作飞刀、标枪，或是手持投石索、掷矛器这类“手持时能强化投射物射程与威力”的辅助投射器，可分别调用 `:throwing_damage` 与 `:throw_correction`：

```lua
local ccb = require("ccb")

-- 1. 定义破甲飞镖：显式指定投掷刺击伤害、护甲穿透与 85% 战后回收率
local dart = ccb.content.Item {
    id = "sample_steel_plumbata",
    name = ccb.content.plural_text("weighted war dart", "weighted war darts"),
    symbol = "/",
    longest_side_mm = 280,
    stackable = true,
    stack_size = 5,
    throwing_recovery_chance = 85, -- 投出落地后有 85%（0..100）概率完好保留不损毁
}
dart:mass_grams(210)
dart:volume_ml(180)
dart:material("steel", 2)
dart:flag("THROW_WEAPON")
dart:throwing_damage {
    { type = "stab", amount = 18, armor_penetration = 6 },
    { type = "bash", amount = 5 },
}
ccb.content.add(dart)
```

如果制作的是手持投射器（例如战术投石器，手持它再投掷石块或飞镖时享受射程和伤害乘区），则在投射器 `Item` 上调用 `item:throw_correction { ... }`：

- `:throwing_damage(entries)`：接收 `ItemDamageEntry[]` 有序数组（传空表 `{}` 恢复引擎按重量自动推算）。每项支持 `type`（必填伤害类型）、`amount`（默认 `0`）、`armor_penetration`（固定穿甲，默认 `0`）、`armor_multiplier` / `damage_multiplier` / `constant_armor_multiplier` / `constant_damage_multiplier`（默认均为 `1`）。在 `.data.lua` 中对应字段为 `thrown_damage`（其中穿甲键名为 `penetration`）。
- `:throw_correction(options)`：配置手持该物品时对投射物的加成（传 `nil` 清除继承配置）。通过 `allowed_ammo`（允许的弹药族数组）或 `required_flags`（二维标签合取/析取列表）筛选兼容弹丸，配合 `min_mass_milligrams`、`max_mass_milligrams`、`max_volume_ml`、`max_length_mm` 限制弹丸尺寸，并用 `full_bonus_skill`（吃满增益所需的投掷技能等级）以及 `damage_multiplier`、`range_multiplier`、`dispersion_multiplier`、`stamina_multiplier`、`speed_multiplier`（默认均为 `1`）精细调节投射表现。

## 枪械与远程武器

远程武器（手枪、步枪、霰弹枪、弓弩、能量步枪与榴弹发射器）统一在 `*.data.lua` 中通过 `ccb.content.define_item` 的 `gun` 子表结合 `pockets` 定义。引擎计算最终一枪的弹道时，会将**枪身 `gun` 属性、枪内当前子弹 `ammunition` 属性以及已安装配件 `gunmod` 修正值**三者叠加结算。

### 可拆卸弹匣枪械

现代步枪与手枪大多采用“枪身声明 `MAGAZINE_WELL`（弹匣井）口袋 + 插入独立可拆卸弹匣”的结构。下面定义一把支持半自动与三连发切换、自带四处配件导轨槽位的模块化卡宾枪：

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_carbine_9mm",
    name = ccb.content.plural_text("modular 9mm carbine", "modular 9mm carbines"),
    description = ccb.content.text("A lightweight closed-bolt carbine chambered in 9mm with full accessory rails."),
    mass = "2450 g", volume = "2200 ml", length = "68 cm", price = "950 USD",
    materials = { "steel", "plastic" }, symbol = "(", color = "dark_gray", flags = { "NEVER_JAMS" },
    -- 声明弹匣井口袋：刷出新枪时默认自带 allowed_items 列表第 1 个弹匣
    pockets = { { kind = "MAGAZINE_WELL", capacity = "2 L", mass_limit = "3 kg", holster = true, rigid = true,
                  allowed_items = { "sample_mag_9mm_30", "glockmag" } } },
    gun = {
        skill = ccb.content.text("smg", "gun_type_type"), ammunition = { "9mm" },
        damage = { type = "bullet", amount = 4, penetration = 2 }, range = 4, recoil = 30,
        dispersion = 140, sight_dispersion = 30, durability = 8, barrel_length = "32 cm",
        reload_time = 100, chamber_capacity = 1, bolt_hold_open = true, -- 闭膛 +1 发与空仓挂机
        modes = {
            { id = "DEFAULT", label = ccb.content.text("semi-auto"), quantity = 1 },
            { id = "AUTO", label = ccb.content.text("3-rd burst"), quantity = 3, rpm = 750 },
        },
        mod_locations = { { id = "sights", count = 1 }, { id = "muzzle", count = 1 }, { id = "rail", count = 1 }, { id = "underbarrel", count = 1 } },
    },
}
```

`gun`（`StaticItemGun`）最常用的弹道、供弹与机械结构字段如下：

| 字段 | 类型与单位 | 默认规律与核心机制说明 |
| --- | --- | --- |
| `skill` | `string \| LocalizedText` | 对应射击技能（`"pistol"`、`"smg"`、`"rifle"`、`"shotgun"`、`"launcher"`、`"archery"`）；推荐写 `ccb.content.text("rifle", "gun_type_type")` 以同步兼容配件 `targets` 匹配 |
| `ammunition` | `string[]` | 兼容的弹药族 ID 数组（一把左轮可同时写 `{ "38", "357mag" }` 兼容两种口径） |
| `damage` | `StaticItemDamage` | 枪身对弹丸伤害与穿甲的修正（可为正数长枪管增益或负数短管折损），支持单表或数组 |
| `range` / `recoil` | `integer` | 额外射程修正（格）与额外后坐力修正（通常枪身靠重量自然抵消子弹后坐力，此处填 `0` 或微调） |
| `dispersion` / `sight_dispersion` | `integer` | 枪管机械散布与自带铁瞄散布（单位均为角分 MOA，数值越小精度越高） |
| `handling` / `durability` | `integer` | 操控性（越高越快稳住连发后坐力）与耐久等级（`1..10`，影响卡壳率与近战砸人损毁率） |
| `loudness` / `reload_time` | `integer` | 枪口噪音修正（负值自带消音效果）与装填单发/换匣的基础行动点耗时 |
| `barrel_length` / `barrel_volume` | `string` | 带单位枪管长度（如 `"45 cm"`，配合子弹分段枪管伤害表计算初速加成）与锯短枪管上限容积 |
| `modes` | `StaticItemGunMode[]` | 射击模式列表：每项含 `id`、`label`、`quantity`（单次扣扳机发射发数）、`rpm`（连发射速）及可选 `flags`（如 `"MELEE"` 刺刀模式、`"NPC_AVOID"`） |
| `mod_locations` | `{ id, count }[]` | 各改装部位允许安装的配件槽位数（常见槽位有 `"sights"`、`"muzzle"`、`"rail"`、`"underbarrel"`、`"stock"`、`"grip"`、`"mechanism"`、`"barrel"`） |
| `built_in_mods` / `default_mods` | `string[]` | 不可拆卸的内置配件列表，以及世界中新刷出该枪时默认附带的可拆卸配件列表 |
| `open_bolt` / `chamber_capacity` | `boolean` / `integer` | `open_bolt = true` 为开膛待击（无膛内 +1 发）；闭膛枪设 `chamber_capacity = 1` 支持膛内 +1 发，配合 `bolt_hold_open = true` 实现空仓挂机 |
| `energy_drain` / `ammo_per_shot` | `string` / `integer` | 激光/电磁枪每发额外消耗的电池能量（如 `"15 kJ"`），以及每枪消耗的弹药充能数（默认 `1`） |
| `heat_per_shot` / `cooling` / `overheat_threshold` | `number` | 持续连发温升机制：每发产热、每回合散热与触发过热故障的温度阈值 |

### 内置弹仓与弹匣井

并不是所有枪械都插拔独立弹匣。泵动霰弹枪、转轮手枪、栓动步枪和单发榴弹枪使用**固定内置弹仓**：在 `.data.lua` 里同时设置 `gun.clip_size` 与一个 `kind = "MAGAZINE"` 的刚性口袋；而在 `main.lua` 用 `ccb.content.Item` 派生或改装现有武器时，则可以调用 `:ammo_pocket` 或 `:magazine_well`：

```lua
local ccb = require("ccb")
-- 在 .data.lua 中定义内置 6 发管式弹仓的泵动霰弹枪（逐发塞入霰弹，无需外部弹匣）
ccb.content.define_item {
    id = "sample_trench_shotgun",
    name = ccb.content.plural_text("purifier trench shotgun", "purifier trench shotguns"),
    description = ccb.content.text("A rugged pump-action 12-gauge shotgun with a 6-shell underbarrel tube."),
    mass = "3400 g", volume = "2800 ml", length = "98 cm", price = "620 USD",
    materials = { "steel", "wood" }, symbol = "(", color = "brown",
    flags = { "RELOAD_ONE" }, -- 每次按 r 逐发装填 1 颗霰弹，而非一次性填满整个弹仓
    pockets = { { kind = "MAGAZINE", ammunition = { shot = 6 }, rigid = true } },
    gun = {
        skill = ccb.content.text("shotgun", "gun_type_type"),
        ammunition = { "shot" },
        clip_size = 6,
        chamber_capacity = 1,
        reload_time = 95,
        dispersion = 320,
        durability = 9,
    },
}
```

如果是在 `main.lua` 中通过 `ccb.content.Item` 为继承来的武器重写供弹结构（记得传入 `replace_pockets = true` 清掉父级旧口袋），两个专用口袋构建器的分工十分明确：

```lua
local ccb = require("ccb")

-- 基于原版手枪派生改口径型号，清空旧口袋后安装新弹匣井
local custom_pistol = ccb.content.Item {
    id = "sample_custom_pistol",
    copy_from = "glock_19",
    name = ccb.content.plural_text("converted tactical pistol", "converted tactical pistols"),
    replace_pockets = true, -- 先清空从 glock_19 继承来的原版弹匣井
}
custom_pistol:magazine_well {
    max_volume_ml = 500,           -- 容量上限 500 ml
    max_weight_milligrams = 800000, -- 承重上限 800 g（800,000 mg）
    rigid = true,
    holster = true,
    allowed_items = { "glockmag", "glockbigmag" }, -- 第 1 项 glockmag 会作为刷出时的默认弹匣
}
ccb.content.add(custom_pistol)
```

- `item:magazine_well(options)`：追加一个可拆卸弹匣井口袋（`MagazineWellDefinitionOptions`）。可通过 `allowed_items`（允许插入的弹匣物品 ID 数组，省略 `default_magazine` 时自动取第一项作为默认生成弹匣）或 `flags` / `allowed_flags` 限定弹匣规格。
- `item:ammo_pocket(ammo_type, capacity)`：向同一个刚性内置储弹口袋累加某种弹药族的容量（对同一 `Item` 连续调用多次会合并进同一个刚性弹仓口袋，例如既能装 `"38"` 又能装 `"357mag"`，且不会把该物品的原生子类型篡改成独立弹匣）。
- **栓动步枪漏夹弹出小技巧**：像莫辛纳甘或加兰德步枪那样支持桥夹/漏夹装填时，在内置弹仓口袋写上 `allowed_speedloaders = { "clip_id" }`；若使用 `MAG_EJECT` 漏夹，可在 `gun` 表中搭配 `clip_eject = "on_last_shot"` 与 `clip_eject_noise = ccb.content.text("ping!")` 还原打空弹夹清脆飞出的经典手感。

## 自定义弹药与弹道特效

想做全新的无壳穿甲弹、铝热燃烧弹、震撼闪光弹，或是命中敌人后自动触发一段自定义 Lua 战术脚本的智能追踪弹？我们需要先注册弹药族与弹道特效，再定义子弹物品。

### 弹药族与弹道特效

在 `main.lua`（或被它 `require` 的模块）中，用 `ccb.content.AmmunitionType` 注册新口径家族，再用 `ccb.content.AmmoEffect` 链式拼装飞行轨迹、落地爆炸、破片杀伤、地表火场以及命中 Lua 回调：

```lua
local ccb = require("ccb")

-- 1. 注册自定义 6.8mm 无壳弹药族（多个可选 Mod 共享同一口径时也可改用 upsert_ammunition_type）
ccb.content.add(ccb.content.AmmunitionType {
    id = "sample_68_caseless",
    name = ccb.content.text("6.8mm caseless"), -- 仅接受单数文本
    default_item = "sample_68_ap_inc",
})

-- 2. 注册弹丸命中后的自定义 Lua 策略回调
ccb.runtime.handler("sample_thermite_impact", function(impact)
    -- source 与 target 均为带代数保护的 GameHandle，命中地面空砖时 target 为 nil
    if impact.target and impact.target:is_valid() and impact.dealt_damage > 10 then
        ccb.services.messages.add("铝热弹芯在目标护甲表面剧烈烧蚀！", "good")
    end
end)

-- 3. 拼装弹道特效：飞行留烟迹 + 命中铺设火焰场 + 触发上述 Lua 回调
ccb.content.add(ccb.content.AmmoEffect { id = "SAMPLE_THERMITE_AP", trigger_chance = 100 }
    :trail { field = "fd_smoke", intensity_min = 1, intensity_max = 1, chance = 40 }
    :field_burst { field = "fd_fire", intensity_min = 1, intensity_max = 2, radius = 1, chance = 65 }
    :impact_policy("sample_thermite_impact"))
```

若你偏好在 `.data.lua` 中声明纯静态口径族，也可直接调用 `ccb.content.define_ammunition_type { id = "sample_68_caseless", name = ccb.content.text("6.8mm caseless"), default_item = "sample_68_ap_inc" }`。

`ccb.content.AmmoEffect { id = ..., trigger_chance? = 0..100 }` 支持的全部链式特效方法如下：

| 链式方法 | 核心配置字段与约束 | 弹道表现说明 |
| --- | --- | --- |
| `:trail(opts)` | `field`（必填场地 ID）、`intensity_min`（默认 `1`）、`intensity_max`、`chance`（`0..100`） | 弹丸飞掠过的沿途格子按概率留下烟雾、电弧或发光轨迹 |
| `:field_burst(opts)` | `field`、`intensity_min`（默认 `1`）、`intensity_max`、`radius`、`height`、`chance`、`passable_only`、`footprint` | 在落点周围爆开一片火焰（`"fd_fire"`）、毒雾、酸液或电浆场地 |
| `:on_hit(opts)` | `effect`（状态效果 ID）、`duration_turns`（回合数）、`intensity`、`touch_skin`（布尔值） | 直接给被命中的生物挂上流血、中毒、麻痹等状态；`touch_skin = true` 要求击穿护甲接触皮肤才生效 |
| `:area_effect(opts)` | `effect`、`duration_turns`、`intensity_min`/`max`、`radius`、`chance`、`hits_min`/`max` 或 `all_body_parts` | 对落点半径范围内的生物批量施加状态效果 |
| `:explosion(opts)` | `power`（必填非负威力）、`distance_factor`（`0..1` 衰减率）、`max_noise`、`fire`（布尔值）、`light` | 在落点产生高爆冲击波 |
| `:shrapnel(opts)` | `casing_mass`、`fragment_mass`（正数单块破片质量）、`recovery`（`0..100`）、`drop`（掉落物品 ID） | 高爆破片杀伤；**必须在 `:explosion(...)` 之后调用**，否则加载期会直接报错 |
| `:flashbang()` / `:emp()` / `:foamcrete()` | 无参数 | 附加原生闪光震撼致盲致聋、电子设备瘫痪（EMP）或速凝泡沫混凝土封堵效果 |
| `:spell(spell_id, opts?)` | `opts = { level? = integer, self? = boolean }`；搭配 `:cast_spells_on_miss(true)` 控制脱靶是否仍施法 | 命中时在落点（或 `self = true` 时在射手身上）释放指定法术 |
| `:impact_policy(handler_id)` | 传入 `ccb.runtime.handler` 注册的名称；回调收到 `AmmoImpactPolicyPayload` | 回调载荷含 `ammo_effect_id`、`dealt_damage`（实际造成伤害）、`source`（射手句柄或 `nil`）、`target`（受击者句柄或 `nil`）、`position` 与 `absolute_position`（`TripointCoord`） |

### 子弹物品与弹壳回收

注册好弹药族和弹道特效后，就可以定义具体的子弹或箭矢物品了。在 `.data.lua` 中使用 `define_item` 的 `ammunition` 子表可以完整配置退壳、弹头回收与散弹分片：

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_68_ap_inc",
    category = "ammo",
    name = ccb.content.plural_text("6.8mm thermite-AP round", "6.8mm thermite-AP rounds"),
    description = ccb.content.text("Caseless tungsten-core ammunition tipped with a reactive thermite cap."),
    mass = "11 g",     -- 单发质量 11 g
    volume = "200 ml", -- 注意：按充能堆叠的子弹，此处体积对应一整盒 stack_size（40 发）的总体积！
    price = "60 USD",
    stack_size = 40,
    materials = { "steel", "powder" },
    symbol = "=",
    color = "yellow",
    ammunition = {
        type = "sample_68_caseless",
        count = 40, -- 世界上默认刷出一盒时的初始发数
        damage = { type = "bullet", amount = 34, penetration = 14 },
        range = 36, dispersion = 35, recoil = 1150, loudness = 155,
        effects = { "COOKOFF", "INCENDIARY", "SAMPLE_THERMITE_AP" },
    },
}
```

如果是在 `main.lua` 中通过 `ccb.content.Item` 微调或新建弹药，也可以直接调用 `item:ammunition { type = "sample_68_caseless", count = 40, stack_size = 40, dispersion = 35, recovery_chance = 0, damage = { { type = "bullet", amount = 34, armor_penetration = 14 } } }`（未填的弹道与特效字段会自动保留 `copy_from` 的继承值）。

编写子弹与箭矢时最容易踩的三个细节：

- **`volume` 代表一整叠 `stack_size` 的体积**：如果你把 `volume` 写成单颗子弹的 `"5 ml"` 而 `stack_size` 设为 `1`，刷出 40 发就会占 200 ml；但如果你把 `volume` 写成 `"200 ml"` 却忘了设 `stack_size = 40`，40 发子弹就会膨胀成恐怖的 8 升！务必保证 `volume` 与 `stack_size` 配套。
- **退壳 `casing` 与箭矢回收 `drop` / `recovery_chance`**：有壳火药弹填 `casing = "9mm_casing"`，开火后会在射手脚下或弹壳袋里生成空弹壳；弩箭与弓箭不填 `casing`，而是填 `recovery_chance = 85`（或 `drop = "broken_arrow", drop_chance = 0.25`）让箭矢落在目标格供战后捡回。
- **霰弹枪多弹丸**：做鹿弹或飞镖霰弹时，填上 `projectile_count = 9`、`shot_spread = 3` 与单颗弹丸伤害 `shot_damage = { type = "bullet", amount = 6 }`，贴脸命中即可打出多颗弹丸散射检定。

## 弹匣、弹链与枪械配件

### 可拆卸弹匣与弹链

独立弹匣本身也是一件物品：它既要声明弹匣子类型元数据，又要拥有一个真正存放子弹的 `MAGAZINE` 口袋。在 `main.lua` 中，用 `ccb.content.Item` 配合 `:magazine_ammo`、`:magazine_capacity` 与 `:magazine_pocket` 三步即可拼出一个标准 30 发弹匣；若要制作机枪可散弹链，还能为散装弹链节绑上 `:assemble_ammo_belt` 组装动作：

```lua
local ccb = require("ccb")
local mag = ccb.content.Item {
    id = "sample_mag_68_30",
    category = "magazines",
    name = ccb.content.plural_text("6.8mm 30-round polymer magazine", "6.8mm 30-round polymer magazines"),
    description = ccb.content.text("A translucent ribbed polymer box magazine for 6.8mm caseless rifles."),
    symbol = "#", color = "light_gray", longest_side_mm = 195,
}
mag:mass_grams(130)
mag:volume_ml(250)
mag:price_cents(3200)
mag:material("plastic", 3)
mag:material("steel", 1)
mag:magazine_ammo("sample_68_caseless", 30) -- 注册弹匣子类型接受的弹药族与容量
mag:magazine_capacity(30)                   -- 写入弹匣额定总容量
mag:magazine_pocket { ammo_capacities = { sample_68_caseless = 30 }, rigid = true }
mag:flag("MAG_COMPACT")                     -- 允许塞进常规胸挂的标准弹匣包
ccb.content.add(mag)
```

制作机枪使用的可散弹链时，再定义一枚挂载了 `:assemble_ammo_belt` 的金属弹链节物品，玩家在游戏内激活弹链节即可将散装子弹串成整条弹链：

```lua
local ccb = require("ccb")
-- 定义可散弹链节：玩家按 a 使用弹链节即可将散装子弹串成完整机枪弹链
local link = ccb.content.Item {
    id = "sample_belt_link_68",
    name = ccb.content.plural_text("6.8mm disintegrating belt link", "6.8mm disintegrating belt links"),
    symbol = ",",
    stackable = true,
    stack_size = 100,
}
link:mass_grams(4)
link:volume_ml(120) -- 100 枚弹链节共占 120 ml
link:material("steel", 1)
link:assemble_ammo_belt("sample_belt_68_100") -- 指向组装产出的弹链物品 ID
ccb.content.add(link)
```

如果是在 `.data.lua` 中定义弹匣或机枪弹链，只需在 `define_item` 里同时写 `pockets = { { kind = "MAGAZINE", ammunition = { sample_68_caseless = 100 }, rigid = false } }`（软质弹链设 `rigid = false` 使体积随余弹量动态增减）和 `magazine = { ammunition = { "sample_68_caseless" }, capacity = 100, count = 100, reload_time = 130, jam_multiplier = 1.0, linkage = "sample_belt_link_68" }`：开火时引擎每打出一发子弹，都会自动退出一枚 `linkage` 指定的金属弹链节！

### 瞄具、消音器与下挂件

枪械配件在 `*.data.lua` 中通过 `define_item` 的 `gunmod` 子表定义。配件通过 `location` 占用枪身 `mod_locations` 声明的同名槽位，并通过 `targets` 限定允许安装到哪些枪种上。更巧妙的是，如果你要制作一把**下挂榴弹发射器或下挂霰弹枪**，只需在同一件物品上同时声明 `gun` 与 `gunmod`，并加上 `subtype_order = { "gun", "gunmod" }`！

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_68_suppressor",
    name = ccb.content.plural_text("6.8mm baffle suppressor", "6.8mm baffle suppressors"),
    description = ccb.content.text("A titanium multi-baffle sound suppressor threaded for 6.8mm barrels."),
    mass = "360 g", volume = "280 ml", length = "17 cm", price = "540 USD",
    integral_volume = "220 ml", -- 安装到枪上后实际增加的额外体积（省略则按自身原体积计）
    materials = { "steel" }, symbol = ":", color = "dark_gray",
    gunmod = {
        location = ccb.content.text("muzzle"), -- 占用枪身 mod_locations 中的 "muzzle" 槽位
        targets = {
            ccb.content.text("smg", "gun_type_type"),
            ccb.content.text("rifle", "gun_type_type"),
        },
        install_time = "15 s",
        loudness_modifier = -42,   -- 降低 42 点开火噪音
        handling_modifier = 2,     -- 提升 2 点连发操控性
        dispersion_modifier = -5,  -- 微幅改善有效枪管散布
    },
}
```

`gunmod`（`StaticOrderedGunmod`）的全部常用改装能力一览：

- **安装槽位与枪种限制**：
    - `location`（`string | LocalizedText`）：安装位置名称（如 `"sights"`、`"muzzle"`、`"rail"`、`"underbarrel"`、`"stock"`、`"grip"`、`"mechanism"`、`"bore"`）。若目标枪械没有该槽位或剩余槽位数为 `0`，将无法安装。
    - `targets`（数组）：允许安装的枪械技能大类，务必使用带 `"gun_type_type"` 语境的 `ccb.content.text("rifle", "gun_type_type")`。还可在外层配 `compatible_ammo` 限定改装前的原枪口径。
    - `install_time`（带单位时长字符串，如 `"30 s"`、`"5 m"`）与外层 `minimum_skills`（如 `{ { id = "gun", count = 2 } }`）：安装耗时与最低技能门槛。
    - `integral_volume`、`integral_mass`、`integral_length`（写在物品外层）：装上枪后折算的紧凑体积、重量与增量长度（例如内嵌导轨红点镜常设 `integral_volume = "0 L"`）。
- **瞄具、消音器与枪机调校字段**：
    - 光学瞄具：`sight_dispersion`（覆盖瞄准散布，红点镜一般 `15`–`30`，高倍狙击镜可低至 `0`–`5`）、`aim_speed_modifier`（正数加快瞄准收束，高倍镜填负数体现近战开镜慢）、`field_of_view`（视野宽度），通常搭配外层 `flags = { "DISABLE_SIGHTS" }` 遮挡原厂铁瞄。
    - 枪口与弹道修正：`loudness_modifier`、`dispersion_modifier`、`damage_modifier`、`range_modifier`、`handling_modifier`、`reload_modifier`（百分比修正换匣速度）。
    - 简易消耗型消音器：外层加 `"CONSUMABLE"` 标签，并在 `gunmod` 中设 `consume_chance` 与 `consume_divisor` 控制每枪打坏消音器的概率。
- **扩展槽位、排斥规则与改口径弹匣转接座**：
    - `added_slots`（如 `{ { id = "rail", count = 2 } }`）：安装护木导轨后为枪械额外增加新槽位！
    - `incompatible_slots` / `incompatible_mods`：安装一体式消音枪管后封死原本的 `"muzzle"` 槽位，或与特定配件互斥。
    - `ammo_types` 与 `magazine_adapters`：改口径套件可用 `ammo_types = { "22" }` 替换宿主枪械口径，并用 `magazine_adapters = { { ammo_type = "22", magazines = { "ruger1022mag" } } }` 同步切换弹匣井接受的弹匣白名单！
    - 下挂武器与刺刀：近战刺刀设 `bayonet = true` 并配 `modes = { { id = "MELEE", label = ccb.content.text("bayonet"), quantity = 1, flags = { "MELEE" } } }`；下挂霰弹/榴弹枪则同时写 `gun = { ... }`、`gunmod = { location = ccb.content.text("underbarrel"), ... }` 与 `subtype_order = { "gun", "gunmod" }`。

最后，当你在运行期脚本（如武器主动技能、战术 HUD 或 NPC AI 检视）中需要动态读取手中武器的真实伤害、技法或剩余弹药时，可以直接调用 `ccb.services.items` 提供的只读检视函数：

```lua
local ccb = require("ccb")
local types = ccb.services.types

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- 读取主角当前物理手持的武器句柄；空手时 wielded.value 为 nil
    local wielded = ccb.services.inventory.wielded(avatar)
    if wielded.ok and wielded.value and wielded.value:is_valid() then
        local gun = wielded.value
        -- 计算计入当前膛内/匣内弹药后的远程总伤害（第 3 参 with_ammo 默认 true）
        local dmg = ccb.services.items.gun_damage(gun, nil, true)
        -- 检查当前弹药/电量是否至少够开火 3 次
        local enough = ccb.services.items.ammo_sufficient(gun, avatar, nil, 3)
        if dmg.ok and enough.ok then
            ccb.services.message(string.format("当前远程伤害 %.1f，够打三连发：%s", dmg.value, tostring(enough.value)))
        end
    end
end
```

- `ccb.services.items.melee_damage(handle, damage_type?)`：返回 `CcbResult`，读取该物品实例的近战伤害整数（传 `types.id("damage_type", "cut")` 查单项，传 `nil` 查全类型总和）。
- `ccb.services.items.gun_damage(handle, damage_type?, with_ammo?)`：返回 `CcbResult`，计算远程武器总伤害或单项伤害；`with_ammo` 省略默认为 `true`（连同当前装填子弹一起结算）。
- `ccb.services.items.has_ammo(item_handle, character)` 与 `ammo_sufficient(item_handle, character, method?, quantity?)`：判断武器/工具是否有可用弹药，或是否足以支撑指定 `method` 连续触发 `quantity`（默认 `1`）次。
- `ccb.services.items.has_technique(handle, technique_id)` 与 `set_technique(handle, technique_id, enabled)`：在运行时动态查询或为某把具体武器实例赋予/移除武术技法（如武器充能激活后临时解锁 `"SWEEP"` 技法！）。

## 延伸阅读与关联字典

- **同组与进阶教程**：[普通物品、工具与批量配置](content-data-lua.md) · [护甲穿戴与多口袋容器](armor-and-pockets.md) · [合成配方、拆解与建造](recipes-and-construction.md) · [法术系统与武术流派](spells-and-martial-arts.md)
- **API 参考字典**：[内容定义字典](../api/lua/v1/reference/content.md) · [物品、背包与交易](../api/lua/v1/reference/services-items.md) · [战斗、怪物与法术](../api/lua/v1/reference/services-combat.md) · [常用写法速查](../api/lua/v1/cheatsheet.md)
