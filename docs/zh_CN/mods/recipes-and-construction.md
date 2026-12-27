---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.recipes-and-construction
title: 合成配方、拆解与建造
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
- data/mods/Lua_First_Example/content/recipes_and_crafting.lua
source_symbols:
- Requirement
- Recipe
- Construction
- CcbRecipesApi
- CcbCraftingApi
source_queries: []
source_fingerprint: b4342c5c7ac26c6c557c7ceb4d3886a895008b835afe54ed7a26d2feda27a662
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ab3ac81813f9521d2239c68ad4918ae3d9aa8c6d029eb324d8eae6a70b4f4967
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/recipes-and-construction/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/recipes-and-construction/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/recipes-and-construction/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/recipes-and-construction/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/recipes_and_crafting.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/recipes_and_crafting.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.recipes-and-construction%29%3A+&body=Document+ID%3A+mods.recipes-and-construction%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 合成配方、拆解与建造

制造与建造把零散的废土物资串联成完整的生存循环：玩家收集零件、凑齐工具品质、翻阅技能书或拆解旧装备来解锁合成表，再通过建造菜单把空地改造成工作台、水培架、插电家电或载具起架。

本章系统讲解可复用需求包 `ccb.content.Requirement`、合成与拆解配方 `ccb.content.Recipe`、原版配方废弃与修改、地形家具与家电建造蓝图 `ccb.content.Construction`，以及游戏运行期动态查配方、验材料、教配方和启动制作的三个核心接口模块：`ccb.services.recipes`、`ccb.services.requirements` 与 `ccb.services.crafting`。

## 制造与建造如何运作

动手写配方之前，先厘清引擎对静态制造数据与运行期制作动作的五条底层规则：

- **加载注册与事务回滚**：`ccb.content.Requirement`、`Recipe`、`ConstructionGroup`、`Construction`（以及 `.data.lua` 中的 `ccb.content.define_construction` 与 `define_recipe_category`）全部在 Mod 数据加载期完成注册与校验。若引用了不存在的物品、技能或非法的负数份量，当前定义会报错并安全回滚，不会向原版配方字典留下半截脏数据。
- **配方唯一 ID 与多路线后缀**：在旧式 JSON 中，同一产物的多条配方依赖隐式的 `id_suffix` 拼接；而在 CCB Lua 中，每条 `ccb.content.Recipe` 都直接显式填写全局唯一的 `id` 与目标物品 `result`。想给 `"water_clean"` 增加多条不同工艺的合成路线时，直接把 `id` 起名为 `"my_mod_water_clean_solar"`、`"my_mod_water_clean_chemical"` 并指向同一个 `result = "water_clean"` 即可，清晰且绝不撞名。
- **时间与行动点换算**：`Recipe` 与链式 `Construction` 构建器统一使用原生行动点 `duration_moves`（角色基础速度为 `100` 时，`100` 行动点等于 `1` 回合即 `1` 秒，`6000` 行动点等于 `1` 分钟）；而在有序数据文件 `.data.lua` 的 `define_construction` 中，可直接填写 `"6 m"`、`"2 h"` 这类带单位时长字符串。
- **制作库存覆盖范围**：运行期检查材料或启动合成时，引擎自动汇总角色的**制作视野库存**——不仅包含身上背包与手持物，还包含周围可触及地面格、工作台和载具货舱内的工具与原料。
- **运行期显式句柄与结果检查**：`ccb.services.recipes`、`requirements` 与 `crafting` 的所有查询和写入都必须显式传入存活的角色 `GameHandle`（先测 `character:is_valid()`，绝不隐式默认为主角），配方与技能参数统一用 `ccb.services.types.id(...)` 包装，并在读取返回值前检查 `res.ok`。

## 可复用的材料与工具需求包

当十几条电子配方或木工建造蓝图都需要“任意焊接工具 + 焊锡 + 基础螺丝刀品质”时，不用在每条配方里重复抄写三遍。先把这组公共条件打包成一个 `ccb.content.Requirement`，后续任何配方、多阶段工序、建造工程甚至伤口处置方案都能按倍率直接复用它。

### 定义与合并需求包

在 `Requirement`（以及下文 `Recipe`）里，工具与原料遵循一条直观的**“跨调用相与、同列表相或”**规则：每一次调用 `:quality_any`、`:tool_any` 或 `:component_any` 都会新增一组**必须同时满足**的条件；而同一次 `*_any` 数组内部列出的多个条目则是**任选其一即可**的替代品。

```lua
local ccb = require("ccb")

-- 定义一个可被多条净水设备配方按倍率复用的公共焊接需求包
local weld_req = ccb.content.Requirement {
    id = "req_cleanwater_field_welding",
    name = ccb.content.text("野外防漏焊接耗材"),
}
-- 品质需求：身边至少有 1 把达到 FINE_BOLT 1 级的扳手或套筒工具（不消耗）
weld_req:quality("FINE_BOLT", 1, 1)
-- 工具二选一：消耗电焊机 15 点电量，或消耗烙铁 25 点电量
weld_req:tool_any {
    { id = "welder", charges = 15 },
    { id = "soldering_iron", charges = 25 },
}
-- 耗材二选一：消耗 2 块废金属，或消耗 1 块钢块
weld_req:component_any {
    { id = "scrap", count = 2 },
    { id = "steel_chunk", count = 1 },
}
ccb.content.add(weld_req)
```

`ccb.content.Requirement` 的构建器方法与合并接口完整说明如下：

| 方法或函数 | 参数与默认值 | 用途与注意事项 |
| --- | --- | --- |
| `ccb.content.Requirement(opts)` | `id?`（字符串，内联构建时可省略）、`name?`（单数文本，传 `plural_text` 会被拒绝） | 创建一个独立可复用需求包或供 `Construction` 内联使用的匿名需求包。 |
| `:quality(id, level, count)` | `id` 工具品质 ID、`level` 正整数等级、`count` 正整数把数 | 要求制作范围内存在指定数量、达到该品质等级的工具，工具本身不会被消耗。 |
| `:quality_any(choices)` | `{ { id, level = 1, count = 1 }, ... }` 非空稠密数组 | 多种工具品质任选其一即可满足（例如切割或精细切割二选一）。 |
| `:tool(id, count, requirement?)` | `id` 物品 ID、`count` 把数、`requirement` 默认 `false` | 要求持有指定工具实例且**不消耗**耐久或电量；`requirement = true` 时把 `id` 当作另一条 `Requirement` 嵌套展开。 |
| `:tool_charges(id, charges, requirement?)` | `id` 工具 ID、`charges` 正整数消耗量 | 每次制作实际扣除该工具对应的电池电量、燃气或燃料份数。 |
| `:tool_any(choices)` | `{ { id, count = 1, charges?, requirement? }, ... }` | 一组可互换工具；填 `charges` 表示消耗充能，不填则按 `count` 检查不消耗实例。 |
| `:component(id, count, requirement?)` | `id` 原料 ID、`count` 消耗数量、`requirement` 默认 `false` | 每次制作实际扣除的单个必选原材料。 |
| `:component_any(choices)` | `{ { id, count = 1, requirement? }, ... }` | 一组可互换原材料（最多 128 项），玩家或脚本可从满足数量的候选中择一消耗。 |
| `ccb.content.edit_requirement(id)` | 本 Mod 早先暂存的需求包 `id` | 取出同一加载轮次中由本 Mod 定义的需求包副本做追加修改，再交回 `ccb.content.edit`。 |
| `ccb.content.merge_requirement(def, alt?)` | `def` 主需求包、`alt?` 无 `id` 的追加候选构建器 | 按 Mod 加载顺序新建或修改既有需求包：`def` 中非空的组会替换旧组，`alt` 按组序号往原版需求包里平滑追加新的替代工具或原料。 |

## 合成配方与进阶工序

有了公共需求包，就可以用 `ccb.content.Recipe` 定义玩家在制作界面（默认快捷键 `&`）中看到的合成配方。若你的 Mod 想新增自定义制作主分类标签页，也可先用 `ccb.content.RecipeCategory`（或在 `.data.lua` 中调用 `ccb.content.define_recipe_category`）注册 `CC_*` 分类与 `CSC_*` 子分类。

### 基础配方与产出包装

下面的例子为大容量净水滤芯注册一条完整的化学合成配方，并将成品自动装入密封塑料罐内产出：

```lua
local ccb = require("ccb")
-- 注册净水试剂盒的合成配方；显式 id 可附带工艺后缀以区分同产物的其他路线
local filter_recipe = ccb.content.Recipe {
    id = "cleanwater_reagent_pack_lab",
    result = "water_clean",
    category = "CC_CHEM",
    subcategory = "CSC_CHEM_CHEM",
    skill = "cooking",
    difficulty = 3,
    -- 18000 行动点在基础速度 100 下对应 180 秒（3 分钟），activity_level 1.0 为轻度体力消耗
    duration_moves = 18000,
    activity_level = 1.0,
    autolearn = true,
    container = "bottle_plastic",
    sealed = true,
}
-- 每次制作产出 4 份净水，并将消耗掉的木炭标为拆解不可回收（recoverable = false）
filter_recipe:result_charges(4)
filter_recipe:component_any { { id = "water", count = 4 } }
filter_recipe:component("charcoal", 6, false, false)
ccb.content.add(filter_recipe)
```

`RecipeDefinitionOptions` 最常用的顶层配置项与默认值如下：

| 字段 | 类型与默认值 | 含义与边界说明 |
| --- | --- | --- |
| `id` | `string`（必填） | 全局唯一配方 ID。多条配方产出同一物品时直接给 `id` 加后缀（如 `_forge`、`_improvised`）。 |
| `result` | `string`（可选） | 产出物品 ID。仅当配合 `name`、`scripted_output = true` 与 `:on_complete` 做纯脚本配方时才省略。 |
| `result_multiplier` | `integer`（默认 `1`） | 整单产出的成品倍数（正整数）；若产物按份数计费，用 `:result_charges(n)` 设定单次产出的份数。 |
| `category` / `subcategory` | `string` | 制作主分类（如 `"CC_WEAPON"`、`"CC_FOOD"`、`"CC_CHEM"`、`"CC_OTHER"`）与对应 `CSC_*` 子分类。 |
| `skill` / `difficulty` | `string` / `integer` | 主技能 ID（如 `"fabrication"`、`"cooking"`、`"firstaid"`）与难度等级（`0` 到技能上限）。 |
| `duration_moves` | `integer`（非负） | 基础耗时行动点（`100` 行动点 = `1` 标准回合）。也可在构建后调 `:duration_moves(moves)` 覆盖。 |
| `activity_level` | `number`（正数） | 制作时的体力运动强度倍率，决定每回合耐力与卡路里消耗速率。 |
| `autolearn` / `never_learn` | `boolean`（默认 `false`） | `autolearn = true` 表示主技能达标自动学会；`never_learn = true` 禁止永久记忆（只能对着书做）。 |
| `reversible` / `disassembly_moves` | `boolean` / `integer` | `reversible = true` 允许按原配方反向拆解；填写正数 `disassembly_moves` 会自动开启可逆拆解并指定拆解耗时。 |
| `contained` / `container` / `sealed` | `boolean` / `string` / `boolean` | `contained = true` 套用物品默认容器；`container` 指定包装容器 ID；`sealed` 默认 `true` 自动封口。 |
| `character_resources` | `{ mana?, stamina? }` | 每次制作通过原生进度额外扣除的法力或耐力（非负整数）。 |
| `practice` | `boolean \| RecipePracticeOptions` | 练习配方配置：`{ min_difficulty, max_difficulty?, skill_limit? }`，让玩家消耗基础材料专练技能。 |

### 学习途径、专长、副产物与批量折扣

真实的高阶配方往往不止看单一主技能：它可能要求副技能与智力下限、藏在某本专业手册里、缺少专长时耗时翻倍、大批量制作时享受流水线省时折扣，还会顺带产出炉渣或空壳副产物：

```lua
local ccb = require("ccb")
local adv = ccb.content.Recipe {
    id = "cleanwater_membrane_cartridge",
    result = "water_purifier",
    category = "CC_ELECTRONIC",
    subcategory = "CSC_ELECTRONIC_PARTS",
    skill = "electronics",
    difficulty = 4,
    duration_moves = 36000,
    disassembly_moves = 9000,
}
-- 引用外部公共需求包（2 倍用量），并追加副技能与最低智力门槛
adv:requirement("req_cleanwater_field_welding", 2)
adv:requires_skill("mechanics", 2):requires_stat("intelligence", 9)
-- 书本学习、拆解领悟与专长加成：缺少该专长时耗时 ×1.5、有效技能 -1
adv:book("manual_electronics", 3):learn_by_disassembly("electronics", 4)
adv:proficiency("prof_plasticworking", { time_multiplier = 1.5, skill_penalty = 1.0 })
-- 批量折扣：一次做满 10 个最高可节省 50% 总耗时；每单额外产出 2 块塑料碎块
adv:batch_discount(50, 10):byproduct("plastic_chunk", 2)
ccb.content.add(adv)
```

`RecipeDefinition` 链式进阶方法速查：

- **复合门槛与自动领悟**：
    - `:requires_skill(skill_id, level)`：追加副技能门槛；若想让主副技能同时达标才自动学会配方，改用 `:learn_automatically(skill_id, level)` 逐项声明各技能阈值。
    - `:requires_stat(name, minimum)`：限制制作者的四维属性下限，`name` 取 `"strength"`、`"dexterity"`、`"intelligence"` 或 `"perception"`（传 `0` 可清除门槛）。
    - `:requirement(requirement_id, multiplier)`：引入一条已注册的 `Requirement` 并将其内部所有原料与充能乘以正整数 `multiplier`。
- **书籍、拆解学习与专长**：
    - `:book(item_id, skill_level?, options?)`：把配方写进指定书籍物品，`skill_level` 省略时沿用书籍与配方默认等级；`options` 支持 `{ name = ..., hidden = true }`（隐藏配方不会在书本简介目录里提前剧透，读懂后才浮现）。
    - `:learn_by_disassembly(skill_id, level)`：当角色对应技能达标并亲手拆解该成品时，自动学会这条合成配方。
    - `:proficiency(prof_id, options?)`：关联制作专长。`options` 支持 `required`（`true` 时缺专长直接禁止制作）、`time_multiplier`、`skill_penalty`、`learning_time_multiplier` 与 `max_experience_turns`。
- **批量省时、副产物、多阶段与完成回调**：
    - `:batch_discount(maximum_percent, at_batch)` 与 `:batch_setup(setup_moves, max_batch?)`：取代旧式 JSON 的 `batch_time_factors` 数组。前者按百分比曲线在达到 `at_batch` 批量时给出最高 `maximum_percent`% 的时间减免；后者把准备工序（`setup_moves`）平摊到同一批最多 `max_batch` 件产品上。
    - `:byproduct(item_id, count)` / `:byproducts_from_group(item_group_id)`：每次合成额外掉落固定数量的副产物，或从指定物品组随机抽取副产物。
    - `:step(options)`：把配方拆成多个原生工序阶段（每个阶段拥有独立的 `name`、`duration_moves`、`activity_level`、`tools`、`qualities`，甚至可设 `attention = "unattended"`、`max_time_turns` 与 `grace_period_turns` 实现离开灶台也能继续发酵或熬煮的无人值守阶段）。
    - `:on_complete(handler_id)`：绑定 `ccb.runtime.handler` 注册的命名回调，在合成完成瞬间触发自定义逻辑。

## 拆解配方与修改原版配方

并不是所有物品都能靠一句 `reversible = true` 搞定拆解。战利品里捡到的军用无人机根本没有玩家合成配方；还有些装备合成时要消耗胶水和焊锡，拆开时只能回收半数金属骨架——这就需要独立的拆解配方，以及安全废弃或微调既有配方的手段。

### 独立拆解配方

给 `ccb.content.Recipe` 传入 `uncraft = true`，它就会被送入引擎专属的**拆解字典**而非合成菜单。此时 `result` 填的是**被拆解的目标物品 ID**，而 `:component` / `:component_any` 填的是**拆解成功后返还给玩家的材料**，`:tool_any` / `:quality` 则是拆解所需的工具：

```lua
local ccb = require("ccb")

-- 为战利品电容电池定义独立拆解规则（uncraft = true 写入原生拆解表）
local cell_uncraft = ccb.content.Recipe {
    id = "lua_first_cleanwater_cell_uncraft",
    result = "lua_first_cleanwater_cell",
    uncraft = true,
    skill = "electronics",
    difficulty = 1,
    -- 拆解耗时 600 行动点（约 6 秒）
    duration_moves = 600,
}
-- 拆解必须手头有螺丝刀品质（等级 1）
cell_uncraft:quality("SCREW", 1, 1)
-- 拆开后固定返还 1 块废金属和 1 份电子废料（每次 :component 调用对应一项必返物）
cell_uncraft:component("scrap", 1)
cell_uncraft:component("e_scrap", 1)
-- 若原版或其他前置 Mod 已为该物品定义过拆解表，用 upsert_uncraft 安全覆盖
ccb.content.upsert_uncraft(cell_uncraft)
```

编写拆解逻辑时注意三个细节：

- **可逆配方里的不可回收耗材**：如果使用的是普通合成配方加 `reversible = true`，只需在胶水、净水、煤炭这类一次性耗材的 `:component(id, count, req, recoverable)`（或 `:component_any` 条目）里显式设 `recoverable = false`（默认为 `true`），拆解成品时就不会凭空把烧掉的木炭吐回来。
- **`add` 与 `upsert_uncraft` 的抉择**：为你自己 Mod 新增的独有物品写拆解时，`ccb.content.add(cell_uncraft)` 即可；如果你想改写原版物品或前置可选 Mod 已注册物品的拆解产出，必须调 `ccb.content.upsert_uncraft(cell_uncraft)`，它会按 Mod 加载顺序用非空需求组精准替换旧拆解定义。
- **拆解分类可省略**：独立拆解配方不会出现在合成菜单里，因此 `category` 与 `subcategory` 可以完全省略。

### 废弃原版配方与同包二次编辑

在大型平衡性或世界观大修 Mod（如科幻外星殖民或原始荒野模式）中，经常需要关掉某些原版配方，或者对本 Mod 前面刚暂存的配方追加材料：

```lua
local ccb = require("ccb")

-- 按 Mod 加载顺序安全废弃原版木棒配方，同时保留其 ID 与产物映射以免旧存档报错
ccb.content.retire_recipe("cudgel", "cudgel")

-- 取出本 Mod 在当前加载轮次中早先暂存的配方副本，追加一项工具要求后写回
local patched = ccb.content.edit_recipe("cleanwater_reagent_pack_lab")
patched:quality("CHEM", 2, 1)
ccb.content.edit(patched)
```

区分这两种修改操作的作用边界非常重要：

- **废弃原版或前置 Mod 配方 `ccb.content.retire_recipe(id, result)`**：第一个参数是原版配方 ID，第二个参数是它对应的产物物品 ID。废弃后的配方会从制作列表与自动学习池中隐藏（等价于打上 `obsolete = true`），但底层字典仍保留该 ID，因此老存档里正在半途制作的队列或旧查询不会崩溃。若想“修改原版配方成本”，标准做法就是先 `retire_recipe` 退役原版配方，再用新 `id`（如 `"my_mod_cudgel_rebalanced"`、`result = "cudgel"`）注册你的替代配方。
- **同 Mod 内二次编辑 `ccb.content.edit_recipe(id)`**：只能编辑**本 Mod 在同一加载候选事务中早先暂存**的配方（供模块化子脚本按条件增补步骤或书籍出处），修改完后调用 `ccb.content.edit(patched)` 提交。对原版配方直接调 `edit_recipe` 会因所有权不同而被拒绝。

## 地形、家具与家电建造蓝图

当合成出来的不再是塞进背包的小物件，而是要落在地砖上的净水工作台、加固金属墙、插电太阳能板甚至新载具底盘时，就轮到**建造系统**（游戏内默认按 `*` 打开建造菜单）登场了。

### 建造分组与有序建造定义

建造菜单采用两层组织结构：`ConstructionCategory` 决定顶部标签页（可直接填原版的 `"CONSTRUCT"`、`"FURN"`、`"APPLIANCE"`、`"REPAIR"`、`"DIG"`、`"OTHER"`，也可用 `ccb.content.ConstructionCategory` 新建标签页）；`ConstructionGroup` 则是玩家在菜单里看到的具体工程条目（如“搭建净水实验台”）。同一个 `group` 下可以挂载多条分步 `Construction`——例如“先在草地上挖浅坑，再在浅坑上浇筑水泥基座”，引擎会自动根据目标地砖当前的 `pre_terrain` 匹配对应的施工阶段。

在 `.data.lua` 有序数据文件中，推荐先注册 `ConstructionGroup`（或在入口脚本用 `ccb.content.upsert_construction_group` 共享注册），再用声明式的 `ccb.content.define_construction` 编写施工条件：

```lua
local ccb = require("ccb")

-- 在 .data.lua 中声明在室内地板上拼装固定式净水实验台的建造蓝图
ccb.content.define_construction {
    id = "constr_cleanwater_bench",
    group = "build_cleanwater_bench",
    category = "FURN",
    required_skills = { { "fabrication", 2 }, { "mechanics", 1 } },
    -- .data.lua 支持直观的时长字符串，这里表示基础施工 20 分钟
    duration = "20 m",
    activity_level = "MODERATE_EXERCISE",
    -- 仅允许在空白地面（无已有家具阻挡）且带有室内平坦地面标志的格子施工
    pre_checks = "check_empty",
    pre_flags = "FLAT",
    post_terrain = "f_cleanwater_bench",
    qualities = { { { id = "HAMMER", level = 2 }, { id = "WRENCH", level = 1 } } },
    components = {
        { { "2x4", 4 }, { "plank", 4 } },
        { { "pipe", 2 } },
        { { "nail", 12, "LIST" } },
    },
}
```

`define_construction`（`StaticConstructionOptions`）核心字段速查：

| 字段 | 类型 | 说明与常见写法 |
| --- | --- | --- |
| `id` / `group` | `string`（必填） | `id` 为单条建造阶段唯一代号；`group` 指向 `ConstructionGroup` ID，决定菜单显示名。 |
| `category` | `string`（可选） | 建造分类标签，如 `"FURN"`、`"CONSTRUCT"`、`"APPLIANCE"`、`"OTHER"`。 |
| `required_skills` | `{ { skill_id, level }, ... }` | 多技能门槛列表；单技能也可简写 `skill = "fabrication", difficulty = 2`。 |
| `duration` / `activity_level` | `string` | 带单位时长（如 `"15 m"`、`"1 h"`）与体力强度枚举（如 `"LIGHT_EXERCISE"`、`"MODERATE_EXERCISE"`）。 |
| `pre_terrain` / `post_terrain` | `string \| string[]` / `string` | 施工前要求的地形或家具 ID（`t_*` 或 `f_*` 均可）与完工后生成的目标地形或家具 ID。 |
| `pre_flags` / `post_flags` | `string \| string[]` | 施工前地砖必须具备的标志（如 `"FLAT"`、`"DIGGABLE"`；传 `{ flag = "...", force_terrain = true }` 可强制只测底层地形），以及完工后附加的标志。 |
| `pre_checks` | `string \| string[]` | 内置选址校验器，最常用 `"check_empty"`（格子无阻碍物）、`"check_support"`、`"check_deconstruct"`。 |
| `qualities` / `tools` / `components` | 二维替代数组 | 外层数组每项是一组必选条件（AND），内层数组是可互换替代项（OR），如 `{ { { "plank", 4 }, { "2x4", 4 } } }`。 |
| `using_requirements` | `string \| 数组` | 直接按倍率引用公共 `Requirement`，如 `{ { "req_cleanwater_field_welding", 1 } }`。 |
| `byproducts` | `string \| 数组` | 完工或拆墙时顺带掉落的物品组 ID 或具体物品数量表。 |
| `pre_note` / `dark_craftable` | `string \| LocalizedText` / `boolean` | 施工条件旁显示的额外提示文字；`dark_craftable = true` 允许在全黑环境下摸黑施工。 |

### 家电与载具起架及链式建造构建器

除了摆设普通家具与砌墙，CCB 的建造系统还直接承担**电网家电落地**与**新载具起架**两项高频功能；同时，如果你在 `main.lua` 动态逻辑里组装蓝图，也可以使用链式构建器 `ccb.content.Construction`：

```lua
local ccb = require("ccb")
-- 先注册跨可选 Mod 安全共享的建造菜单组
ccb.content.upsert_construction_group(ccb.content.ConstructionGroup {
    id = "place_cleanwater_appliance",
    name = ccb.content.text("安装净水高压泵站"),
})
-- 用链式构建器创建一条带内联匿名 Requirement 的建造蓝图（36000 行动点 = 6 分钟）
local inline_req = ccb.content.Requirement {}
inline_req:quality("WRENCH", 1, 1):component("water_purifier", 1)
local build_pump = ccb.content.Construction {
    id = "constr_cleanwater_pump_inline",
    group = "place_cleanwater_appliance",
    category = "APPLIANCE",
    post_terrain = "f_cleanwater_bench",
    requirements = inline_req,
    duration_moves = 36000,
    activity_level = 1.0,
}
build_pump:requires_skill("mechanics", 2):precheck("check_empty"):pre_flag("FLAT")
ccb.content.add(build_pump)
```

根据玩家体验选择最顺手的家具、家电与载具落地方式：

- **在建造菜单里安装电网家电**：在 `.data.lua` 的 `define_construction` 中设置 `category = "APPLIANCE"`、`components = { { { "你的家电原型物品ID", 1 } } }`、`pre_checks = "check_empty"`，并把完工动作设为 `completion_actions = "done_appliance"`（无需填 `post_terrain`），完工后即会在目标格生成可接入基地电网与电池阵列的原生家电实体。
- **从背包直接一键展开家具或家电**：如果不想让玩家翻建造菜单，而是像折叠椅或立式冰柜一样在背包里按 `a` 激活物品直接摆放，只需在物品定义上调用 `item:deploy_furniture("f_你的家具ID")` 或 `item:deploy_appliance("你的家电物品ID")`（详见[添加物品、配方与怪物](content-data-lua.md)）。
- **在建造菜单里新建载具底盘**：在 `define_construction` 中设置 `vehicle_start = true` 并配合内置载具起架完工动作，即可让玩家消耗车架材料在空地上直接开启一辆自定义新载具的拼装流程。

## 运行时配方查询、材料校验与启动制作

当玩家与基地工程终端对话、完成专属支线任务获赠秘传蓝图、或是使用自动化工作台脚本时，我们需要在运行期回调里动态读写角色掌握的配方、诊断还缺哪些零件，甚至直接帮主角启动批量制作。这一整套流程由 `ccb.services.recipes`、`ccb.services.requirements` 与 `ccb.services.crafting` 协同完成。

### 查询与增删角色已学配方

`ccb.services.recipes` 负责检索配方库、评估特定角色此刻是否具备制作条件，以及永久教会或遗忘配方：

```lua
local ccb = require("ccb")

ccb.runtime.handler("cleanwater_grant_blueprint", function(context)
    local actor = context.character
    -- 任何运行期服务调用前都先核验角色句柄依然存活有效
    if not actor or not actor:is_valid() then
        return 0
    end
    local rec_id = ccb.services.types.id("recipe", "cleanwater_membrane_cartridge")
    local known_res = ccb.services.recipes.knows(actor, rec_id)
    if known_res.ok and not known_res.value then
        -- 永久教会角色该配方（遵循配方自身的 never_learn 限制）
        local learn_res = ccb.services.recipes.learn(actor, rec_id)
        if learn_res.ok and learn_res.value.changed then
            context:message("你研读了芯片图纸，掌握了净水膜滤芯的制造工艺！", "good")
            return 1
        end
    end
    context:message("你早已熟记这份滤芯图纸了。", "info")
    return 0
end)
```

`ccb.services.recipes` 全部函数与返回结构说明：

| 函数签名 | 核心参数与过滤项 | 返回值（`CcbResult` 或布尔值） |
| --- | --- | --- |
| `recipes.get(character, id, batch?)` | `id` 为 `GameId<recipe>`，`batch` 默认 `1` | `value` 为配方详情快照，含 `result`、`difficulty`、`time`、`books`、`proficiencies` 及完整的 `availability` 状态表（`known`、`has_required_skills`、`has_required_proficiencies`、`has_materials`、`has_morale`、`craftable`、`startable`）。 |
| `recipes.list(character, options?)` / `recipes.all(character, options?)` | `options` 支持 `offset`、`limit`、`batch`、`known`、`craftable`、`include_obsolete`、`skill`（`GameId<skill>`）、`result`（`GameId<item>`）、`flag` | `value` 为分页表 `CcbRecipePage`（`items`、`total`、`returned`、`has_more`）。调 `recipes.limits()` 可查看分页上限。 |
| `recipes.by_skill(skill, character, opts?)` | `skill` 为 `GameId<skill>`（注意技能参数在前） | 按主技能分页筛选角色对应的配方列表。 |
| `recipes.by_flag(flag, character, opts?)` | `flag` 为配方标志字符串 | 按原生配方标志筛选分页；单条标志测试可直接调 `recipes.has_flag(id, flag)`（直接返回 `boolean`）。 |
| `recipes.knows(character, id)` | 查询角色**永久学会**状态 | `value` 为 `boolean`。仅身边放着参考书但尚未背下来的配方会返回 `false`。 |
| `recipes.learn(character, id)` / `recipes.forget(character, id)` | 永久学会或遗忘单条配方 | `value` 为 `{ changed = boolean, known = boolean }`。设了 `never_learn = true` 的配方调 `learn` 不会变为已学会。 |
| `recipes.forget_category(character, category, subcategory?)` | `category` 为 `GameId<crafting_category>` | 批量遗忘指定大类（或收窄到某个 `CSC_*` 子类）下的已学配方，返回 `forgotten_count`、`known_before`、`known_after`。 |

> [!TIP]
> 想做成“盲盒图纸卷轴——从一串候选配方里随机挑一条玩家还没学会的教给他”？不用自己手写循环抽签，直接调用 `ccb.services.progression.grant_random_missing(character, "recipe", { rec_id_1, rec_id_2, ... })` 即可一次搞定。

### 校验材料缺口与直接启动制作

想在自定义工作台界面里精确提示玩家“做 5 份滤芯还差哪几样工具或原料”，请调用 `ccb.services.requirements`；确认条件齐备后，调用 `ccb.services.crafting.start` 即可拉起原生制作活动：

```lua
local ccb = require("ccb")
ccb.runtime.handler("cleanwater_auto_craft_batch", function(context)
    local avatar = ccb.services.handles.avatar()
    -- crafting.start 仅接受主角句柄，先确保句柄有效
    if not avatar or not avatar:is_valid() then return 0 end
    local rec_id = ccb.services.types.id("recipe", "cleanwater_reagent_pack_lab")
    -- 先按批量 3 份检查主角制作视野内的工具、原料、技能与专长是否齐全
    local req_res = ccb.services.requirements.for_recipe(avatar, rec_id, 3)
    if not req_res.ok or not req_res.value.can_make then
        local missing = req_res.ok and req_res.value.missing_text or "未知材料"
        context:message("材料或工具不足，无法批量合成：\n" .. missing, "warning")
        return 0
    end
    -- 正式启动批量 3 份的原生制作流程；false 表示做完这批即停，不无限续做
    local start_res = ccb.services.crafting.start(avatar, rec_id, 3, false)
    if start_res.ok and start_res.value.craft_activity_active then
        context:message("净水实验台开始批量制备试剂！", "good")
    end
    return 0
end)
```

`ccb.services.requirements` 与 `ccb.services.crafting` 的关键接口与避坑要点：

- **`requirements.get(character, requirement_id, batch?)`**：检查一条独立注册的 `Requirement`（注意此处 `requirement_id` 传普通字符串 ID，如 `"req_cleanwater_field_welding"`；若 ID 不存在则 `value` 为 `nil`）。快照返回布尔值 `can_make`、格式化好的完整清单 `all_text`、缺失项说明 `missing_text`，以及分门别类的 `tools`、`qualities`、`components` 分组明细（每组均带 `satisfied` 布尔标记，每个候选条目均带 `available` 与按批量折算后的 `count_for_batch`）。
- **`requirements.for_recipe(character, recipe_id, batch?)`**：参数 `recipe_id` 传 `GameId<recipe>`，`batch` 取值范围 `1..1000`（默认 `1`）。除上述全部材料与工具明细外，还额外返回 `has_required_skills`、`has_required_proficiencies` 与去重组合数 `deduped_alternative_count`。此外还有分页枚举全部需求包的 `requirements.list(character, options?)` 与查上限的 `requirements.limits()`。
- **`crafting.start(character, recipe_id, batch?, continue_while_possible?)`**：
    - **仅限主角调用**：`character` 必须是当前存活的主角句柄（`ccb.services.handles.avatar()`）；若想指派随从或基地 NPC 干活，请改用 `ccb.services.activities.assign_npc_job`。
    - **批量与自动续做**：`batch` 范围 `1..1000`（默认 `1`）；`continue_while_possible` 默认 `false`，设为 `true` 时只要手头材料还够就会自动开启下一轮。
    - **检查 `craft_activity_active`**：当某组原料存在多种替代品（例如背包里既有干净水又有矿泉水瓶）时，引擎可能会弹出原生选材提示框；若玩家在选材框里按了取消，`start_res.ok` 依然为 `true`，但 `start_res.value.craft_activity_active` 会是 `false`，因此务必通过该字段确认制作活动是否真正挂到了角色身上。

## 相关教程与字典卷

- 上一篇基础数据教程：[添加物品、配方与怪物](content-data-lua.md) · 改写原版内容进阶：[修改原版与多语言翻译](editing-vanilla-and-i18n.md)
- 装备、武器与生存消耗品专题：[武器、枪械与弹药](weapons-guns-and-ammo.md) · [护甲与储物口袋](armor-and-pockets.md) · [食物医药、生理与伤口医疗](food-medicine-and-wounds.md)
- 地图家具与据点营地建设：[局部地图与地图生成](local-map-and-mapgen.md) · [NPC、派系与营地](npcs-factions-and-camps.md)
- 配套 API 字典卷：[内容定义字典](../api/lua/v1/reference/content.md) · [物品、背包、合成与交易接口](../api/lua/v1/reference/services-items.md) · [角色、生理、技能与状态接口](../api/lua/v1/reference/services-characters.md)
