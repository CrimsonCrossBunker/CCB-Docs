---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.editing-vanilla-and-i18n
title: 修改原版与多语言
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
- data/lua/reference/ccb_platform_api_v1.json
- src/scripting/lua_platform/runtime/transaction_lifecycle.cpp
source_symbols:
- edit_item
- upsert_item
- retire_recipe
- plural_text
- CcbPlatformTextApi
source_queries: []
source_fingerprint: 2ca636ca97b2aa3fe3e8cfdf7f78d52b9dbe73745d39febbcf0cf25447783e45
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e3841846c3df17672835eb39d6d956768fbed0610aa05e2c0e7a7f0362f432c9
prerequisites:
- mods.layout-and-loading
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/editing-vanilla-and-i18n/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/editing-vanilla-and-i18n/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/editing-vanilla-and-i18n/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/editing-vanilla-and-i18n/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/reference/ccb_platform_api_v1.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1.json
- path: src/scripting/lua_platform/runtime/transaction_lifecycle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/runtime/transaction_lifecycle.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.editing-vanilla-and-i18n%29%3A+&body=Document+ID%3A+mods.editing-vanilla-and-i18n%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 修改原版与多语言

很少有 Mod 是从零凭空造出一整座游戏的。绝大多数时候，你真正想做的是：拿原版撬棍派生一把更轻的合金撬棍、给原版丧尸加上新抗性、往搜刮掉落表里塞进新工具、隐藏一条破坏平衡的原版配方，并让你的 Mod 在中文、英文等不同语言界面下都能地道显示。

如果直接复制整段原版数据硬改，不仅每次游戏更新都会丢失上游平衡改动，两个 Mod 同时改到同一件物品时还会互相覆盖。本章系统讲解 CCB 的原型继承（`copy_from`）、分层注册与修补动词（`edit_*`、`replace`、`upsert_*`、`extend_*`、`retire_recipe`），以及从静态文本标记到运行时 `gettext` 翻译提取、编译 `.mo` 语言包的完整多语言流程。

## 继承覆写与多语言机制总览

在动手写补丁与翻译之前，先掌握引擎底层处理原型覆盖和文本翻译的四条基本规律：

- **按加载顺位确定性合并**：所有继承与覆写都严格沿着 `mod.lua` 解析出的加载顺序依次套用。只有把目标 Mod（例如核心包 `"ccb"` 或前置扩展包）写进 `dependencies`，你才能在自己的事务里安全继承或替换它的定义。
- **省略即继承、显式即覆盖**：在补丁与 `copy_from` 构建器中，凡是**未传入**的字段都会保留父原型原有的值（包括父原型已绑定的多语言 `LocalizedText` 对象）；一旦你显式传入了新数值、空表或普通字面字符串，新值就会覆盖父字段并计入静态内容指纹。
- **静态延迟翻译与运行时即时查找分离**：注册物品、技能等静态定义时，使用 `ccb.content.text` 与 `ccb.content.plural_text` 生成不可变的 `LocalizedText` 标记对象，由引擎在界面渲染或语言切换时动态重译；而在 `world_ready` 之后的活跃回调里拼接动态提示时，则调用 `ccb.services.translate`、`translate_plural`、`format` 与 `ccb.services.text.expand_for` 即时查询当前语言目录。
- **校验失败整批回滚**：无论是 `copy_from` 指向了不存在的父 ID、`replace` 找不到原版目标，还是误把复数文本传给了只收单数的 `description` 字段，候选内容事务都会报错并完整回滚。

## 使用继承派生与微调原型

当你希望保留原版某件装备、怪物或法术 90% 的手感，只改动少数几个数值或材质时，使用 `copy_from` 派生新 ID（或配合 `abstract = true` 先建一套不刷新的公共抽象模板）是最省力、最耐版本更新的做法。

### 派生新物品与比例偏移调整

在 `main.lua` 的链式构建器 `ccb.content.Item` 中，传入 `copy_from = "父物品ID"` 即可完整继承父物品的口袋、护甲、旗标、工具品质和价格。在此基础上，你不必手动口算原版重量再填死绝对值，而是可以直接调用 `:adjust_measurements`、`:adjust_melee_damage`、`:adjust_quality` 与按材质密度自动折算重量的 `:replace_material`：

```lua
local ccb = require("ccb")

-- 基于原版撬棍（crowbar）派生一把高碳钢战术撬棍，未声明的体积与基础工具属性自动继承
local prybar = ccb.content.Item {
    id = "cleanwater_tactical_prybar",
    copy_from = "crowbar",
    name = ccb.content.plural_text("tactical prybar", "tactical prybars", "cleanwater_item"),
    description = ccb.content.text("采用高碳钢锻造并做防滑减重处理的改良撬棍。", "cleanwater_desc"),
    color = "dark_gray",
}
-- 先按比例把质量缩减到 85%（截断为毫克整数），并给灾变前标价增加 2500 美分（+$25.00）
prybar:adjust_measurements {
    mass_milligrams = { factor = 0.85 },
    price_cents = { offset = 2500 },
    melee_to_hit = { offset = 1 },
}
-- 近战钝击伤害乘以 1.15 倍后再额外加 2 点，同时把继承的撬动（PRY）品质等级提升 1 级
prybar:adjust_melee_damage { factors = { bash = 1.15 }, bonuses = { bash = 2 } }
prybar:adjust_quality("PRY", 1)
-- 将普通钢替换为高碳钢，引擎会根据两种材质的相对密度再次自动修正物品质量
prybar:replace_material("steel", "hc_steel")
ccb.content.add(prybar)
```

如果你在 `*.data.lua` 有序数据文件里使用 `ccb.content.define_item`，同样可以通过 `inheritance` 子表一次性完成增（`add`）、删（`remove`）、比例缩放（`scale`）与加减偏移（`offset`）：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中先注册 abstract = true 的抽象背心模板（不会在地图刷新生成）
ccb.content.define_item {
    id = "cleanwater_vest_base",
    abstract = true,
    name = ccb.content.plural_text("cleanwater vest", "cleanwater vests", "cleanwater_item"),
    symbol = "[",
    color = "cyan",
    mass = "900 g",
    volume = "2500 ml",
    price = "60 USD",
    flags = { "STURDY", "WATER_FRIENDLY" },
}

-- 继承抽象模板，按 1.2 倍放大重量与价格，并追加保暖偏移与腰部外挂旗标
ccb.content.define_item {
    id = "cleanwater_winter_vest",
    copy_from = "cleanwater_vest_base",
    name = ccb.content.plural_text("insulated cleanwater vest", "insulated cleanwater vests", "cleanwater_item"),
    inheritance = { scale = { mass = 1.2, price = 1.2 }, offset = { warmth = 15 }, add = { flags = { "BELTED" } } },
}
```

物品继承与相对微调接口的关键结算顺序和单位规则：

- **结算先后次序**：在 `ItemDefinition` 中，引擎固定先取 `copy_from` 基础度量（或当前草稿显式设定的 `mass_grams` / `volume_ml`），再执行 `:adjust_measurements` 比例或偏移修正（缩放结果向整数基准单位截断），**最后**按调用顺序依次应用 `:replace_material(original, replacement)` 的材质密度比修正质量。
- **比例与偏移二选一**：`:adjust_measurements` 支持 `mass_milligrams`（毫克）、`volume_ml`（毫升）、`longest_side_mm`（毫米）、`price_cents`（美分）、`price_postapoc_cents`（灾变后美分）和 `melee_to_hit`（命中加值）六个槽位；每个子表只能在正数乘数 `factor` 与整数偏移 `offset` 之间**二选一**，同时传或全空都会在加载期报错。
- **近战伤害先乘后加**：`:adjust_melee_damage { factors = ..., bonuses = ... }` 在显式 `:melee_damage` 之后运行，对每种伤害类型先乘 `factors`（未列出默认 `1`），再加 `bonuses`（未列出默认 `0`），并套用原生近战舍入规则。
- **品质等级偏移**：`:adjust_quality(id, level_offset)` 在保留原有作业速度倍率的前提下增减已继承或已暂存的工具品质等级（如 `+1` 或 `-1`）。

### 清空继承列表与移除标志

继承现成原型时，父物品身上往往带着你不想要的旧口袋、旧主动技能、旧电子使用动作或特殊旗标。不要试图往 `:flag("")` 传空字符串——CCB 在构造表与链式方法上都提供了专门的清理开关：

```lua
local ccb = require("ccb")

-- 继承原版手电筒（heavy_flashlight）外壳做一件纯装饰模型灯，清空原有的使用动作、口袋与导电旗标
local prop_lamp = ccb.content.Item {
    id = "cleanwater_display_flashlight",
    copy_from = "heavy_flashlight",
    name = ccb.content.plural_text("display flashlight shell", "display flashlight shells", "cleanwater_item"),
    -- replace_pockets = true 会先清空从父物品继承来的电池仓口袋，再应用本草稿新增的口袋
    replace_pockets = true,
    -- default_container = "null" 可显式取消从父物品继承的默认外包装容器
    default_container = "null",
    -- countdown_turns = 0 可显式关闭继承来的倒计时触发间隔
    countdown_turns = 0,
}
-- 清空继承的全部旗标与主动激活菜单，再重新打上安全的展示品旗标
prop_lamp:clear_flags()
prop_lamp:clear_use_actions()
prop_lamp:clear_tick_actions()
prop_lamp:flag("TRADER_KEEP")
ccb.content.add(prop_lamp)
```

常用的“清空或局部剔除继承内容”方式汇总如下：

| 目标属性 | `ccb.content.Item` 链式或构造选项写法 | `*.data.lua`（`define_item`）写法 |
| --- | --- | --- |
| **清空全部旗标** | 调用 `item:clear_flags()` 后重加所需 `:flag(...)` | `flags = {}` 显式替换，或在 `inheritance.remove.flags` 按名剔除 |
| **只删某几个旗标/材质** | 用 `clear_flags()` 重建，或走 `.data.lua` 局部剔除 | `inheritance = { remove = { flags = { "FILTHY" }, materials = { "cotton" } } }` |
| **重置或剔除工具品质** | 构造表设 `replace_qualities = true` 清空重配，或 `remove_qualities = { "CUT" }` 按名移除；`charged_qualities = {}` 清空耗电品质 | `inheritance = { remove = { qualities = { "CUT" } } }` |
| **剔除武术招式** | 构造表传 `techniques = { ... }` 整表替换，或 `remove_techniques = { "WBLOCK_1" }` 局部移除 | `techniques = { ... }` 替换或 `inheritance.add.techniques` 追加 |
| **清空继承的储物/弹匣口袋** | 构造表设 `replace_pockets = true` | 重新提供 `pockets = { ... }` 列表 |
| **清空近战伤害/骑乘冲锋/投掷修正** | `item:clear_melee_damage()`、`item:clear_mounted_charge()`、`item:throw_correction(nil)` | `mounted_charge = false` 移除继承的骑乘冲锋配置 |
| **清空主动使用与每回合动作** | `item:clear_use_actions()`、`item:clear_tick_actions()` | 显式覆盖 `use_actions` / `tick_actions` |

### 继承怪物与法术模板

怪物（`define_monster` / `ccb.content.Monster`）与法术（`define_spell` / `ccb.content.Spell`）同样完整支持原型继承。在 `*.data.lua` 中，`define_monster` 提供与物品结构一致的 `inheritance`（`add`、`remove`、`scale`、`offset`）以及关闭进化链的 `upgrade = false`；而 `define_spell` 则支持用 `abstract = "模板ID"` 建立法术基类，再用 `copy_from` 与 `extend_flags` 派生进阶法术：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中继承原版丧尸（mon_zombie），放大 1.4 倍血量、叠加护甲并移除复活旗标与进化链
ccb.content.define_monster {
    id = "mon_cleanwater_brine_zombie",
    copy_from = "mon_zombie",
    name = ccb.content.text("盐化丧尸", "cleanwater_monster"),
    description = ccb.content.text("表皮覆盖着坚硬盐壳的丧尸，行动略缓但不再死灰复燃。", "cleanwater_monster_desc"),
    -- 设为 false 可显式移除从原版丧尸继承来的随时间进化（upgrade）配置
    upgrade = false,
    inheritance = {
        scale = { hp = 1.4, speed = 0.9 },
        offset = { melee_skill = 1, armor = { bash = 4, cut = 6 } },
        add = { flags = { "NO_BREATHE", "ACIDPROOF" } },
        remove = { flags = { "REVIVES" } },
    },
}
```

法术则可以先用 `abstract` 定义不对外学习的公共基类，再用 `copy_from` 与 `extend_flags` 派生高阶法术：

```lua
local ccb = require("ccb")

-- 先定义抽象法术基类（仅设 abstract 不设 id），再派生一发免手势高阶净水冲击
ccb.content.define_spell {
    abstract = "cleanwater_pulse_base",
    name = ccb.content.text("净水脉冲模板"),
    description = ccb.content.text("净水学派冲击法术公共基类。"),
    effect = "attack", shape = "blast", valid_targets = { "hostile" },
    damage_type = "cold", flags = { "LOUD", "SOMATIC" },
}
ccb.content.define_spell {
    id = "cleanwater_greater_pulse",
    copy_from = "cleanwater_pulse_base",
    name = ccb.content.text("强效净水脉冲", "cleanwater_spell"),
    min_damage = 25, max_damage = 65, max_level = 10,
    -- extend_flags 在保留父模板 flags 的同时追加新旗标（直接设 flags 则为整表替换）
    extend_flags = { "NO_HANDS" },
}
```

使用怪物与法术继承时注意两点细节：

- `StaticMonsterInheritance` 中，`scale` 支持按比例缩放 `hp`、`speed`、`morale`、`melee_skill`、`dodge`、`attack_cost`、`vision_day`、`vision_night`、`aggression`、`regenerates`、`mass`、`volume`、`armor` 与 `melee_damage`；`remove` 除了能删 `flags`、`species`、`categories`、`anger_triggers`，还能直接按名称数组 `attacks = { "BITE" }` 或 `weakpoints = { ... }` 剔除继承的特殊攻击与弱点。
- 在 `define_spell` 中，直接写 `flags = { ... }` 会替换父模板的旗标列表，而写 `extend_flags = { ... }` 则在保留父模板旗标的基础上追加新旗标。

## 原位修补替换与跨 Mod 兼容

除了派生全新 ID，Mod 开发中更常见的需求是**直接修改已存在的定义**——比如给原版手表挂一个新按键功能、微调本 Mod 前面模块刚注册的配方、让两个可选扩展包安全共用同一个状态效果或建造分组，或者把一条破坏玩法的原版合成配方隐藏掉。

CCB 为不同的**所有权边界**设计了语义分明的注册动词，绝不混用：

| 注册方式 | 目标所有权要求 | 行为语义与适用场景 |
| --- | --- | --- |
| `ccb.content.add(def)` | 目标 ID 尚未存在 | **纯新增**；若原版、前置 Mod 或本包已注册同名 ID，直接报错回滚 |
| `ccb.content.edit_*(id)` + `ccb.content.edit(def)` | **本 Mod 当前事务内**早前已暂存的定义 | **包内克隆回改**；克隆本包前序模块刚暂存的草稿做二次修改，写回原暂存槽位 |
| `copy_from = "同ID"` + `ccb.content.replace(def)` | 原版或前置依赖 Mod **必须已存在**同名定义 | **原位继承覆写**；以上一顺位同名定义为基底打补丁并替换它（目标不存在则报错） |
| `ccb.content.upsert(def)` / `ccb.content.upsert_*(def)` | 任意（存在或不存在均可） | **有则改、无则加**；多个可选联动 Mod 共享同一定义 ID 时互不冲突 |
| `extend_item_group` / `extend_monster_group` / `merge_requirement` / `patch_*` | 原版或前置 Mod 已存在的分组/职业/需求 | **非破坏性增量追加**；只往既有掉落组、刷怪组、合成需求或侧边栏追加条目，不冲掉他方贡献 |
| `ccb.content.retire_recipe(id, result)` | 原版或前置 Mod 已存在的配方 | **安全废弃配方**；按加载顺序隐藏配方并关闭自动学习，保留存档查找兼容性 |

### 回改本 Mod 草稿与修补原版条目

很多初学者第一次看到 `ccb.content.edit_item(id)`、`edit_monster(id)`、`edit_recipe(id)`、`edit_spell(id)` 等 120 多个 `edit_*` 函数时，容易误以为它们用来直接打开原版 JSON 条目。实际上，**`edit_*` + `ccb.content.edit(draft)` 专门用于模块化回改本 Mod 自己在当前事务里早先暂存的定义**（例如 `content/base_items.lua` 先提交了标准数值，开启困难子模块 `content/hardcore.lua` 时再克隆出来提高配方难度）；如果对原版或其他 Mod 的 ID 调用 `edit_item`，引擎会明确报错 `edit_item requires an item staged earlier by this Mod`。

那么，**怎样在不重抄几百行属性的前提下原地修补原版或前置依赖 Mod 的物品与掉落表？** 标准做法是：**令 `id` 与 `copy_from` 同时指向该原版 ID，只写你要增改的字段或回调，最后用 `ccb.content.replace` 提交**；对于物品掉落组和怪物组，则用 `ccb.content.extend_item_group` / `extend_monster_group` 无损追加：

```lua
local ccb = require("ccb")

-- 先在本 Mod 事务中暂存一条基础净水片配方（600 moves 在 100 速度下等于 6 秒）
local base_rec = ccb.content.Recipe {
    id = "cleanwater_tablet_craft",
    result = "water_clean",
    skill = "cooking",
    difficulty = 1,
    duration_moves = 600,
}
base_rec:component("water", 1)
ccb.content.add(base_rec)

-- edit_recipe 克隆本 Mod 刚暂存的同 ID 草稿，修改后必须配对调用 ccb.content.edit 写回原位
local tuned_rec = ccb.content.edit_recipe("cleanwater_tablet_craft")
tuned_rec:duration_moves(900)
tuned_rec:requires_skill("firstaid", 1)
ccb.content.edit(tuned_rec)
```

相对地，修补原版物品与原版搜刮掉落组时，分别使用同名 `copy_from` + `replace` 与 `extend_item_group`：

```lua
local ccb = require("ccb")

-- 用同名 copy_from + replace 原位修补原版计算器手表，未提及的属性完整保留
local watch = ccb.content.Item { id = "calculator_watch", copy_from = "calculator_watch" }
watch:flag("BELTED")
ccb.content.replace(watch)

-- 向原版生存工具掉落组（tools_survival）无损追加条目，不覆盖原版与其他 Mod 的既有掉落
local loot_patch = ccb.content.ItemGroup { id = "tools_survival", kind = "distribution" }
loot_patch:item("water_clean", 15)
ccb.content.extend_item_group(loot_patch)
```

除了上面的通用模式，CCB 还为几类最容易发生多 Mod 踩踏的系统提供了专用的原位修补函数：

- `ccb.content.extend_item_group(group)` 与 `ccb.content.extend_monster_group(group)`：向既有同类型（`collection` 或 `distribution`）物品组或怪物刷新组追加新条目，不改变原组弹药/弹匣默认装填率，事务失败时自动回退到追加前边界。
- `ccb.content.merge_requirement(definition, alternatives?)`：新建或按大类合并可复用合成需求（`Requirement`）；可选的第二个无 ID `Requirement` 构建器会按组下标往现有材料/工具组里塞入可互换的替代品（例如让所有需要“焊接工具”的原版配方都能接受你的新等离子焊笔）。
- `ccb.content.bind_monster_death(monster_id, handler_id)`：不重定义原版怪物属性，直接为原版怪物挂载一个 Lua 死亡回调（同一事务内每个怪物 ID 限绑一次）。
- `ccb.content.patch_profession(id, options)` 与 `ccb.content.patch_overmap_terrain(options)`：局部修正既有职业的男女显示名/移除旗标，或在有序数据中批量修补大地图地形属性。
- `ccb.content.extend_sidebar(id, children)` 与 `ccb.content.append_speech_pool(pool)`：向原版侧边栏无损追加自定义状态栏控件，或向既有语音池追加台词。

### 跨 Mod 安全覆写与合并

假设你发布了两款可以独立启用、也可以同时勾选的姐妹 Mod（例如“净水武器包”和“净水装甲包”），它们都需要用到同一个自定义 JSON 旗标 `"CLEANWATER_SEALED"`、同一个建造菜单分组 `"cleanwater_purifier_build"` 和同一个护盾法术。如果两边都写 `ccb.content.add`，玩家同时勾选两个包就会因为 ID 重复报错；如果后一个包写 `ccb.content.replace`，玩家只勾选后一个包时又会因为前置定义不存在报错。

这时就该使用**“不存在则新增、已存在则在当前加载顺位平滑覆写”**的 `ccb.content.upsert(definition)` 以及 10 个专用 `upsert_*` 注册函数：

```lua
local ccb = require("ccb")

-- 无论前置联动 Mod 是否已声明该共享旗标，upsert_json_flag 都能安全新增或更新它
local shared_flag = ccb.content.JsonFlag {
    id = "CLEANWATER_SEALED",
    info = ccb.content.text("这件装备带有净水防腐蚀密封涂层。", "cleanwater_flag"),
}
shared_flag:conflicts_with("FILTHY")
ccb.content.upsert_json_flag(shared_flag)

-- 多个子包共用建造分组或怪物定义时，用 upsert_construction_group 与通用 upsert 消除冲突
local build_grp = ccb.content.ConstructionGroup {
    id = "cleanwater_purifier_build",
    name = ccb.content.text("装配净水过滤站", "cleanwater_build"),
}
ccb.content.upsert_construction_group(build_grp)
local drone = ccb.content.Monster { id = "mon_cleanwater_drone", copy_from = "mon_eyebot", hp = 60 }
ccb.content.upsert(drone)
```

`ccb.content` 下除通用 `ccb.content.upsert(definition)` 外的 10 个专用 `upsert_*` 函数清单：

- **物品与制造体系**：`upsert_item(item_def)`、`upsert_item_group(group_def)`、`upsert_json_flag(flag_def)`、`upsert_ammunition_type(ammo_def)`（保留后续 JSON 叠加层字段）、`upsert_uncraft(recipe_def)`（专用于 `uncraft = true` 的拆解配方，允许跨 Mod 调整同一成品的拆解回收表）、`upsert_construction_group(cg_def)`。
- **战斗、状态与超凡能力**：`upsert_spell(spell_def)`、`upsert_enchantment(ench_def)`、`upsert_effect_type(eff_def)`、`upsert_emission(em_def)`。

### 安全废弃原版合成配方

当你的大修 Mod 打算用一套更严谨的多步净水工艺取代某条原版简易配方时，**切勿尝试把原版配方 ID 从内存里彻底抹除**——已学会该配方的老存档角色或引用该配方的原生查找表一旦找不到配方记录，就会产生异常告警。

调用 `ccb.content.retire_recipe(id, result)`（或在新建 `ccb.content.Recipe` 时传入 `obsolete = true`）会按当前 Mod 的加载顺位把目标配方标记为废弃态：它会立刻从玩家合成菜单、书籍解锁展示与自动学习列表中消失，同时完整保留 `(id, result)` 映射供旧存档平稳兼容：

```lua
local ccb = require("ccb")

-- 按加载顺序安全废弃原版简易净水配方（必须同时指明配方 ID 与对应的原产出物品 ID）
ccb.content.retire_recipe("water_clean", "water_clean")

-- 紧接着注册一条需要沸水工具品质与制造技能的全新替代配方（使用独立后缀 ID 区分）
local new_purify = ccb.content.Recipe {
    id = "water_clean_pressurized",
    result = "water_clean",
    category = "CC_FOOD",
    subcategory = "CSC_FOOD_DRINKS",
    skill = "cooking",
    difficulty = 2,
    -- 基础耗时 1500 行动点（标准速度下约 15 秒）
    duration_moves = 1500,
    autolearn = true,
}
new_purify:component("water", 1)
new_purify:quality("BOIL", 2, 1)
ccb.content.add(new_purify)
```

## 静态内容与运行时多语言

CCB 的多语言体系基于工业标准的 GNU `gettext`（`.pot` 模板 → `.po` 译文 → `.mo` 二进制语言目录），与主游戏近十万条原生词条共用同一套底层翻译缓存与复数语法引擎。只要你在写代码时区分好“静态定义标记”和“运行时即时翻译”，玩家即使在游戏进行中途切换界面语言，所有名称与提示也能无缝切换。

### 标记静态名称与单复数文本

在 `mod.lua`、`*.data.lua` 与 `main.lua` 的 `ccb.content.*` 构建器中，**如果直接传入普通 Lua 字符串（如 `name = "water filter"`），构建器会将其视作字面固定文本，不做多语言切换**（唯一的例外是 `*.data.lua` 中部分 `define_*` 声明式字段会被提取脚本按规则自动扫描，但显式包装始终最清晰稳妥）。

要让静态定义支持延迟翻译，请使用 `ccb.content` 提供的三个 `LocalizedText` 构造函数：

```lua
local ccb = require("ccb")

-- 物品名称支持按数量变化单复数，使用 plural_text 分别给出英文单数、英文复数与语境标签
local cartridge = ccb.content.Item {
    id = "cleanwater_filter_cartridge",
    name = ccb.content.plural_text(
        "cleanwater filter cartridge",
        "cleanwater filter cartridges",
        "cleanwater_item"
    ),
    -- 注意：description 说明字段严格只接受单数文本，必须用 content.text，误传 plural_text 会报错
    description = ccb.content.text(
        "Filled with activated carbon and silver-ion resin to purify tainted water.",
        "cleanwater_desc"
    ),
    symbol = "=",
    color = "light_blue",
}
-- 重量 220 克，体积 250 毫升
cartridge:mass_grams(220):volume_ml(250)
ccb.content.add(cartridge)
```

三个静态本地化函数的精确规则与常见边界：

| 函数签名 | 返回值与适用位置 | 参数约束与易错红线 |
| --- | --- | --- |
| `ccb.content.text(text, context?)` | 返回单数 `LocalizedText`；适用于所有 `description`、技能名称与等级说明、界面控件 `label`、区域说明以及单复数同形的物品名 | `text` 必须非空，且 `text` 与 `context` 均严禁包含 `NUL`（`\0`）字节；推荐用英文作源语言字符串以便多语种协作翻译 |
| `ccb.content.plural_text(singular, plural, context?)` | 返回带复数形态的 `LocalizedText`；适用于背包/地面按数量计数的 `Item.name`、`BodyPart` / `SubBodyPart` 复数名等 | `singular` 与 `plural` 均须非空且不含 `NUL`；**严禁传给 `Item.description`、`ModDefinition.description`、`Skill`、`Widget.label`、`ZoneType` 等单数字段**（加载期会直接拒绝并回滚） |
| `ccb.content.text_without_extraction(singular, plural?, context?)` | 返回运行时依然查询译文目录、但**不会被提取工具写入 `.pot` 模板**的 `LocalizedText` | 适合直接复用原版主游戏已翻译好的现成词条，或标记无需交给译者翻译的内部测试条目 |

### 运行时翻译格式化与语境消歧

当世界就绪（`world_ready`）进入事件、物品激活或对话回调后，静态 `LocalizedText` 不能再用来拼接动态句子。运行期文本处理由 `ccb.services` 顶层的三个翻译格式化函数与 `ccb.services.text.expand_for` 共同完成：

- **语境消歧（`pgettext` 语义）**：英文里同一个词在不同位置往往对应截然不同的中文译法（例如 `"Charge"` 既可能是电池的“充能”，也可能是骑兵的“冲锋”；`"Light"` 既可能是重量的“轻型”，也可能是“点亮”）。给 `ccb.services.translate(text, context)` 传入第二个参数 `context`（对应 `gettext` 的 `msgctxt` / `pgettext`），就能彻底隔开同词异义。
- **动态单复数与位置参数格式化**：不同语种的语序和复数分档完全不同（例如俄语、波兰语有 3–4 档复数变化，日语和中文常需要调整主宾语次序）。先用 `ccb.services.translate_plural` 按数量取出模板，再交给支持 `%1$s`、`%2$d` **位置占位符**的 `ccb.services.format(template, args)` 填充参数，译者就能在不改代码的情况下自由调换占位符顺序。
- **原生片段与对话标签展开**：如果文本里包含 `<u_name>`、`<npc_name>` 或 `<my_snippet_category>` 等原生对话与随机片段标签，调用 `ccb.services.text.expand_for` 即可绑定实时说话人与对话对象句柄一次性展开。

```lua
local ccb = require("ccb")

-- 运行期组合使用语境消歧翻译、复数翻译、位置参数格式化与对话标签展开
ccb.runtime.handler("cleanwater_report_charge", function()
    local avatar = ccb.services.handles.avatar()
    if not avatar:is_valid() then
        return
    end
    -- 传入 context（"cleanwater_ui"）走底层 pgettext 语境查找，避免与"冲锋"撞词
    local badge = ccb.services.translate("Charge", "cleanwater_ui")
    local cells = 3
    -- 按 cells 匹配复数规则，再用 %1$s 与 %2$d 位置占位符方便不同语种调换词序
    local tmpl = ccb.services.translate_plural(
        "[%1$s] %2$d filter cell remains.", "[%1$s] %2$d filter cells remain.", cells, "cleanwater_status"
    )
    local line = ccb.services.format(tmpl, { badge, cells })
    -- expand_for 返回 CcbResult，展开 <u_name> 前先检查 expanded.ok
    local expanded = ccb.services.text.expand_for("<u_name>: " .. line, avatar, nil, nil, nil, false)
    if expanded.ok then
        ccb.services.message(expanded.value)
    end
end, 1)
```

四个运行期文本接口的参数细节与报错边界：

- `ccb.services.translate(text, context?)`：在 `world_ready` 后按当前游戏语言查找译文，未命中时原样返回 `text`；空字符串 `""` 直接返回空串而不查表。
- `ccb.services.translate_plural(singular, plural, count, context?)`：`count` 必须是非负整数（且在平台 `size_t` 范围内，传入负数或含 `NUL` 字符串会报错）；无译文回退时，`count == 1` 返回 `singular`，其余数量（含 `0` 和 `2+`）返回 `plural`。
- `ccb.services.format(text, arguments)`：使用原生 `printf` 语法格式化字符串，`arguments` 必须是仅含 `string | number | boolean` 的 `1..N` 连续数组（无参数时传 `{}`）；占位符类型不匹配或字符串含 `NUL` 会直接报错提醒。若你改用标准 `string.format`，把翻译调用直接嵌在第一参数里（`string.format(ccb.services.translate("%d cells", "ctx"), n)`）还能让 `xgettext` 自动打上 `lua-format` 校验标记。
- `ccb.services.text.expand_for(text, speaker_handle?, interlocutor_handle?, item_id?, context?, fallback_to_avatar?)`：
    - `speaker_handle`（对话中的 `alpha` / `u`）若传 `nil`，则**必须**把第六个参数 `fallback_to_avatar` 设为 `true`，否则会抛参数错误；注意若传入了**已失效**的 `GameHandle`，引擎仍会安全返回 `ok = false` 而绝不会悄悄拿主角顶替。
    - `interlocutor_handle`（对话中的 `beta` / `npc`）与 `item_id`（物品标签关联 ID）均可传 `nil`；第五个参数 `context` 为键值上下文变量表（支持字符串、数字、布尔、`services.types.null`、`abs_ms` 三维坐标与无环数组）。
    - 返回 `CcbResult`，成功时 `res.value` 为展开后的字符串。

## 提取翻译模板与编译语言包

写好翻译标记后，无需启动游戏或实际运行任何 Lua 代码，直接用仓库自带的静态词法提取工具 `tools/lua_api/extract_translations.py`（底层驱动 GNU `xgettext`）就能生成标准 `.pot` 翻译模板。

### 规避单复数冲突警告与提取规则

在 GNU `gettext` 规范中，每条词条的唯一主键是 **`(msgctxt, msgid)` 二元组**（没有传 `context` 时，`msgctxt` 为空）。如果同一个 `(msgctxt, msgid)` 在你 Mod 的一处被当成纯单数提取（没有 `msgid_plural`），在另一处又被当成单复数词条提取（带有 `msgid_plural`），或者两处 `plural_text` 对同一个单数填了不同的复数拼写，`xgettext` 与 `msgcat` 合并时就会抛出经典的**单复数冲突警告**（`'msgid' ... is used without 'msgid_plural' and with 'msgid_plural'`），甚至导致其中一种形态丢失复数槽位！

最容易触发这类冲突的场景，就是某件物品名叫 `"water filter"`（提取为单复数词条），而你又在某个 UI 按钮标题里写了无语境的单数 `ccb.services.translate("water filter")`。遵循以下四条工程铁律即可彻底杜绝冲突与漏提：

1. **按用途划分 `context` 命名空间**：给物品名统一传 `"my_mod_item"`，给界面按钮与状态提示传 `"my_mod_ui"`。一旦 `msgctxt` 不同，`"water filter"` 在物品栏拥有单复数、在按钮上保持纯单数就完全合法且互不干扰。
2. **同一语境下保持单复数一致**：在同一 `context` 下，只要某个英文名词已经使用了 `plural_text("canister", "canisters", "my_mod_item")`，其他共享该语境的地方也应保持完全相同的单复数拼写；也要留意 `*.data.lua` 中 `define_item` 的字面量 `name` 会被提取器自动按单复数词条提取。
3. **保持完整函数名与字面量参数**：提取器通过静态词法分析扫描源码，**绝不执行 Lua**。请始终写出完整的 `ccb.content.text(...)`、`ccb.content.plural_text(...)`、`ccb.services.translate(...)` 或 `ccb.services.translate_plural(...)`（或 `content.*` / `services.*` 局部变量直调），不要把函数赋给自定义短别名 `local T = ...`，也不要在第一个参数里做动态字符串拼接。
4. **用 `-- TRANSLATORS:` 给译者留注释**：紧贴在翻译调用**正上方一行**的 `-- TRANSLATORS: ...` 注释会被自动收进 `.pot` 词条里，方便译者理解占位符含义；普通 `--` 代码注释则不会污染翻译模板。

```lua
local ccb = require("ccb")

-- 正确示范：物品名称使用 "cleanwater_item" 语境与 plural_text，与下方 UI 标题彻底隔离
local unit = ccb.content.Item {
    id = "cleanwater_filter_unit",
    name = ccb.content.plural_text("Purifier", "Purifiers", "cleanwater_item"),
    description = ccb.content.text("A compact membrane water purifier.", "cleanwater_desc"),
    symbol = "&",
}
unit:mass_grams(1200):volume_ml(1500)
ccb.content.add(unit)

ccb.runtime.handler("cleanwater_open_panel", function()
    -- TRANSLATORS: Window header title for the purifier maintenance menu (singular noun).
    local title = ccb.services.translate("Purifier", "cleanwater_ui")
    ccb.services.message(title)
end, 1)
```

### 生成词条与部署语言目录

准备好 GNU `gettext` 工具链（包含 `xgettext`、`msginit`、`msgmerge` 与 `msgfmt`）后，在你的 Mod 根目录下执行以下四步即可完成从提取到游戏内生效的闭环：

```sh
# 1. 在 Mod 根目录显式列出所有含文本的 Lua 文件，生成 .pot 模板（不遍历未列出的目录）
mkdir -p lang/po lang/mo/zh_CN/LC_MESSAGES
python3 /path/to/CCB/tools/lua_api/extract_translations.py \
  mod.lua main.lua data/02_items.data.lua runtime/radar.lua \
  --output lang/po/my_cleanwater_mod.pot

# 2. 首次创建简体中文 .po 译文文件（后续更新代码后改用 msgmerge -U 增量合并旧译文）
msginit --no-translator --locale=zh_CN \
  --input=lang/po/my_cleanwater_mod.pot \
  --output-file=lang/po/zh_CN.po

# 3. 翻译完 zh_CN.po 后，用 msgfmt -c 校验占位符与复数头并编译为二进制 .mo 目录
msgfmt -c -o lang/mo/zh_CN/LC_MESSAGES/my_cleanwater_mod.mo lang/po/zh_CN.po
```

打包与持续集成校验时的注意事项：

- **自动化防漏提检查**：在 CI 或提交前加上 `--check` 参数运行 `extract_translations.py ... --output lang/po/my_cleanwater_mod.pot --check`。该模式不会改写磁盘文件：模板已是最新时返回退出码 `0`，漏更过期返回 `1`，语法或提取异常返回 `2`。
- **外部用户 Mod 语言包固定路径**：对于放在游戏用户目录 `mods/<Mod目录>/` 下的外部 Mod，引擎原生语言扫描器会自动识别 `<Mod根目录>/lang/mo/<语言代码>/LC_MESSAGES/<ModID>.mo`（语言代码直接取自 `LC_MESSAGES` 的父文件夹名，如 `zh_CN`、`ja`、`ru`）。若是提交进 CCB 主仓库内置 `data/mods/` 的官方随附 Mod，则由仓库根目录的 `lang/update_pot.sh` 统一汇总进主游戏语言包。
- **安装或更新 `.mo` 后重启游戏**：编译好的 `.mo` 翻译目录在游戏启动或切换语言时载入内存；更新磁盘上的 `.mo` 文件后，重启游戏即可看到最新译文。

## 延伸阅读与接口字典

学完原型继承、跨 Mod 安全修补与多语言打包后，你可以继续查阅以下专题教程与 API 参考卷：

- **工程结构与加载事务回顾**：回到上一章 [Mod 目录与加载规则](layout-and-loading.md) 核对 `mod.lua` 字段与有序数据加载顺序。
- **各领域内容构建进阶**：继续阅读 [普通物品、工具与批量配置](content-data-lua.md)、[合成配方、拆解与建造](recipes-and-construction.md) 与 [编写对话、任务与地图生成](dialogue-and-mapgen.md)（了解对话描述表中的 `text_translation` 与 `gendered_line` 多语言写法）。
- **无窗口体检与排错**：阅读 [调试、热重载与自动化测试](debugging-and-testing.md)，用 `ccb_headless --check-mods` 快速验证所有继承与补丁事务。
- **查阅完整 API 字典分卷**：
    - [定义游戏内容](../api/lua/v1/reference/content.md)（全部 `ccb.content` 构建器、`define_*`、`edit_*`、`upsert_*`、`replace`、`retire_recipe` 与 `LocalizedText` 签名）
    - [游戏接口总览](../api/lua/v1/reference/services.md)（`ccb.services.translate`、`translate_plural` 与 `format` 顶层函数）
    - [NPC、派系与任务](../api/lua/v1/reference/services-npcs.md)（`ccb.services.text.expand_for` 与 `ccb.services.snippets` 文本片段展开）
    - [对话定义与条件动作](../api/lua/v1/reference/dialogue.md)（对话系统的延迟翻译标记与性别语境台词）
    - [常用写法速查](../api/lua/v1/cheatsheet.md)（高频代码片段一页速查）

