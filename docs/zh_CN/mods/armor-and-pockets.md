---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.armor-and-pockets
title: 护甲穿戴与多口袋容器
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
- armor_portion
- container_pocket
- CcbInventoryApi
- CcbEquipmentApi
- CcbItemsApi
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
translation_source_fingerprint: 305e8e04a4a4017820221d39d890b2dc58dee2ec7b4094fb1987677aaf3b6f3c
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/armor-and-pockets/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/armor-and-pockets/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/armor-and-pockets/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/armor-and-pockets/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/items_and_tools.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/items_and_tools.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.armor-and-pockets%29%3A+&body=Document+ID%3A+mods.armor-and-pockets%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 护甲穿戴与多口袋容器

在大灾变的生存环境中，一件好衣服既是抵御刀剑、弹片与酸雾的护甲，也是决定你能揣走多少罐头、弹匣和急救包的多口袋携行具。与早期只靠“全身总容积”粗略结算的系统不同，CCB 将穿戴防护拆解到具体的**子身体部位、穿戴层级与多层复合材质厚度**，并将每一只水壶、背包、枪套、弹药袋和平板电脑都建模为有序的**多口袋（Pocket）阵列**。

本章前半部分系统讲解贴身衣物、复合防弹背心、动力装甲与各类储物口袋的静态定义规律；后半部分进入运行期脚本，完整演示并拆解 **`ccb.services.items`**、**`ccb.services.inventory`** 与 **`ccb.services.equipment`** 三大核心模块的全部关键用法。查阅完整签名时，请配合对照 **[内容定义字典](../api/lua/v1/reference/content.md)**、**[物品、背包与交易](../api/lua/v1/reference/services-items.md)** 与 **[接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md)**。

## 穿戴层级与容器机制

在动手写防弹衣或背包脚本之前，先把握 CCB 处理服装、口袋与运行期物品实体的四条底层准则：

1. **静态构建与运行期操作的边界**：护甲覆盖部位、材质厚度与口袋容量结构属于静态原型数据，在 Mod 加载期通过 `*.data.lua` 的 `ccb.content.define_item`（使用 `"8 L"`、`"7 kg"` 等带单位字符串）或 `main.lua` 的 `ccb.content.Item` 构建器（使用 `ml`、`mg`、`mm` 精确整数）注册；而在 `world_ready` 之后的游戏过程中，查询背包、修补破损护甲、往物品上写自定义变量以及给角色穿脱装备，统一通过 `ccb.services` 下的三个子模块完成。
2. **三大运行期物品模块的分工**：
    - `ccb.services.items`：面向**具体单件物品句柄**（`GameHandle`，`kind == "item"`），负责读取快照、修改充能与耐久损伤、读写实例级持久化变量、切换标签与故障、翻页遍历口袋嵌套内容物（`items.page`），以及在两个持有者之间原子搬运物品（`items.transfer`）。
    - `ccb.services.inventory`：面向**角色整体物品栏**，负责快速判断手持与穿戴状态（`wielded`、`is_wearing`）、按类型或标签检索随身物品、发放或按条件扣除物资（`give`、`receive_item`、`consume`），以及弹出原生物品选择列表（`choose`）。
    - `ccb.services.equipment`：面向**角色装备槽变更**，以原子预检与自动回滚事务执行穿戴（`wear`）、持握（`wield`）、卸装（`unequip`）及收起当前武器（`stow_current_weapon`）。
3. **移动容器会立刻作废旧物品句柄**：在 CCB 中，物品实例存放在具体的持有者位置（`CcbItemHolder`：角色背包/穿戴/手持槽、地面格、外层容器的第 `N` 号口袋，或载具货舱）里。一旦调用 `items.transfer`、`items.transform`、`equipment.wear`、`equipment.wield` 或 `equipment.unequip` 提交了整件转移或变形，原有的输入 `GameHandle` **必定立即退役失效**（返回表中的 `source_handle_stale` / `old_handle_stale` 恒为 `true`），后续代码必须改用返回表里签发的新 `res.value.handle`！
4. **原子容量预检与回滚保证**：`items.transfer` 与 `equipment.wear` / `wield` / `unequip` 都会在真正改动状态前预检目标背包或口袋的容积、承重、最长边限制及堆叠冲突；任何一步不满足都会原样拒绝，绝不会把脱了一半的护甲弄丢。

## 服装与分部位护甲

一件物品只要拥有 `armor` 槽位与至少一段护甲分片（Portion），就能被角色穿在身上。引擎会根据每一片护甲覆盖的子部位、材质抗性乘以材质厚度（毫米 `mm`），实时结算物理减伤、环境抗性与肢体累赘度。

### 身体部位与复合材质

现代防弹背心往往由“全覆盖尼龙外衬 + 仅护住胸腹要害的硬质陶瓷插板”叠合而成。在 `*.data.lua` 的 `ccb.content.define_item` 中，通过 `armor.portions` 数组可以精确声明每块防护分片覆盖的大部位（`covers`）、细分子部位（`subparts`）以及每种材质各自的覆盖率与毫米厚度：

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "sample_ballistic_vest", category = "armor",
    name = ccb.content.plural_text("purifier plate carrier", "purifier plate carriers"),
    description = ccb.content.text("A rugged nylon tactical vest fitted with sintered ceramic torso plates."),
    mass = "4800 g", volume = "6500 ml", price = "850 USD",
    materials = { "nylon", "ceramic" }, symbol = "[", color = "dark_gray",
    flags = { "STURDY", "OUTER", "WATER_FRIENDLY" },
    armor = {
        warmth = 10,
        portions = {
            -- 躯干主防护片：1.2 mm 尼龙衬底 + 4.5 mm 硬质陶瓷板，空载累赘 6、塞满口袋上限 14
            { covers = { "torso" }, coverage = 90, vitals_coverage = 95, encumbrance = { 6, 14 },
              breathability = "SECOND_SKIN",
              materials = { { id = "nylon", coverage = 100, thickness = 1.2 }, { id = "ceramic", coverage = 85, thickness = 4.5 } } },
            -- 双肩护翼：只覆盖左右肩子部位，不拖累小臂与肘部灵活度
            { covers = { "arm_l", "arm_r" }, subparts = { "arm_shoulder_l", "arm_shoulder_r" },
              coverage = 80, melee_coverage = 75, ranged_coverage = 90, encumbrance = 2,
              materials = { { id = "nylon", coverage = 100, thickness = 1.5 } } },
        },
    },
}
```

分部位护甲的核心部位代号与覆盖字段说明：

| 字段 | 类型与默认值 | 作用与部位规则说明 |
| --- | --- | --- |
| `covers` | `string[]` | 覆盖的 12 个标准身体大部位：`"torso"`、`"head"`、`"eyes"`、`"mouth"`、`"arm_l"`、`"arm_r"`、`"hand_l"`、`"hand_r"`、`"leg_l"`、`"leg_r"`、`"foot_l"`、`"foot_r"`（也可设 `covers_all = true` 配 `covers_except`） |
| `subparts` | `string[]`（省略自动展开） | 限定精细子部位（如颈部 `"head_throat"`/`"head_nape"`、上臂 `"arm_upper_l"`/`"arm_upper_r"`、大腿 `"leg_upper_l"`）；在 `Item:armor_portion` 构建器中该键名为 `sub_parts` |
| `sided` | `boolean`（写在 `armor` 层） | 设为 `true` 时成为单侧护具（如单边枪套或单臂护甲），玩家可按 `a` 左右手/左右腿互换穿戴侧 |
| `coverage` | `integer`（默认 `0`） | `0..100` 命中拦截百分比；在 `.data.lua` 中还可单独拆分 `melee_coverage`（近战覆盖率）、`ranged_coverage`（远程弹道覆盖率）与 `vitals_coverage`（暴击要害保护率） |
| `materials` | 字符串或 `{ id, coverage, thickness }[]` | 复合材质栈：每种材质按自身抗性 × `thickness`（毫米）贡献减伤，`coverage` 决定命中该部位时有多少概率撞上这层插板 |
| `rigid_only` | `boolean` | 标识该分片为硬壳刚性甲片；同一子部位穿戴两件硬壳刚性护甲会产生刚性排斥冲突 |

### 穿戴层级与累赘保暖

在 CCB 中，同一身体部位在同一**穿戴层级**上叠加两件衣物会触发额外的同层拥挤累赘惩罚。引擎从内到外划分为七个穿戴层，既可在 `.data.lua` 分片的 `layers` 数组中指定，也可直接通过同名物品标签（`:flag(...)` / `flags`）声明：

- **标准穿戴四层（最常用）**：
    - `"SKINTIGHT"`（贴身内衣层）：保暖内衣、丝袜、潜水服、紧身战术衬衣。
    - `"NORMAL"`（常规衣物层，**未写任何层级标签时的默认层**）：T 恤、长裤、普通夹克、工作靴。
    - `"OUTER"`（外套重甲层）：风衣、防弹背心、外骨骼、重型头盔。
    - `"BELTED"`（外挂携行层）：背包、战术腰带、腿部快拔枪套、斜挎弹药带。
- **特殊层级**：`"PERSONAL"`（紧贴皮肤的内层生理光环/纹身层）、`"WAIST"`（腰带专属辅助层）与 `"AURA"`（最外层能量护盾或魔法力场层）。

当你在 `main.lua` 中需要创建带主动开关脚本（`:on_use` / `:on_tick`）的防护服或外置头盔时，改用 `ccb.content.Item` 的 `:armor(...)` 与 `:armor_portion(...)` 链式方法：

```lua
local ccb = require("ccb")
local hood = ccb.content.Item {
    id = "sample_purifier_hood", category = "armor",
    name = ccb.content.plural_text("sealed purifier hood", "sealed purifier hoods"),
    description = ccb.content.text("A rubberized chemical hood with polycarbonate visor and neck seal."),
    symbol = "[", color = "light_cyan", max_worn = 1, -- 同型号最多同时穿戴 1 件
}
hood:mass_grams(640)
hood:volume_ml(1200)
hood:price_cents(22000)
hood:material("neoprene", 2)
hood:material("plastic", 1)
hood:armor { warmth = 15, max_worn = 1 } -- 初始化护甲槽位并设保暖度 15
hood:armor_portion {
    covers = { "head", "eyes", "mouth" }, coverage = 100, encumbrance = 12,
    materials = { "neoprene", "plastic" },
    material_thickness = 2.0,      -- 平均材质厚度 2.0 mm（默认 0）
    environmental_protection = 12, -- 毒气、酸雨与粉尘环境防护值（默认 0）
}
hood:flag("OUTER")
hood:flag("VARSIZE") -- 允许裁缝改合身（FIT）降低累赘度
ccb.content.add(hood)
```

累赘度、气候调节与特种护甲标志的核心细节：

- **固定累赘 vs 容量动态累赘**：
    - 在 `Item:armor_portion` 中，`encumbrance` 为固定整数（默认 `0`），口袋装满后的额外累赘由各口袋上的 `volume_encumber_modifier`（默认 `1.0`，设为 `0` 则塞满也不加额外累赘）自动折算。
    - 在 `.data.lua` 的 `StaticItemArmorPortion` 中，`encumbrance` 既可填固定整数 `8`，也可填二元数组 `{ 4, 16 }`（空包时累赘 `4`，所有口袋装满时封顶 `16`），或配合 `volume_encumbrance`（每升内容物增加的累赘系数）与 `encumbrance_modifiers`（如 `"NONE"`、`"IMBALANCED"`）。
- **保暖、透气与环境防护**：
    - `warmth`（整数，新护甲默认 `0`）：御寒保暖值；夏季穿高保暖护甲会导致角色出汗过热掉速度。
    - `breathability`（`.data.lua` 分片字段）：排汗透气等级，常用取值有 `"IMPERMEABLE"`（完全闷汗，如橡胶服）、`"POOR"`、`"AVERAGE"`、`"GOOD"`、`"SECOND_SKIN"`（极致透气网眼）。
    - `environmental_protection` 与 `.data.lua` 的 `filtered_protection`：前者为无耗材常驻环境抗性，后者表示装上滤毒罐工作时的最高防毒等级。
- **动力装甲、天生护甲与合身改造**：
    - 动力装甲与集成护甲：在 `.data.lua` 的 `armor` 表设 `power_armor = true` 即可启用原生动力装甲排斥规则（不能与普通衣物混穿，除非衣物带 `"OVERSIZE"`）；生化插件或突变生成的不可脱卸天生甲则打上 `"INTEGRATED"`、`"NO_TAKEOFF"` 标签。
    - 常用穿戴标签：`"VARSIZE"`（支持量体改合身）、`"FIT"`（出厂即合身）、`"OVERSIZE"`（超大码，突变畸形肢体或动力甲外可穿）、`"STURDY"`（高耐久抗撕裂）、`"RAINPROOF"` / `"WATERPROOF"` / `"WATER_FRIENDLY"`（防雨 / 防水 / 湿水不减心情）、`"HOOD"` / `"COLLAR"` / `"POCKETS"`（头部没戴帽子、嘴部或手部空闲时自动提供额外保暖）、`"RESTRICT_HANDS"`（限制手指操作，穿戴时会自动挤下双手武器）。
    - 服装裁缝改装项：还可通过 `ccb.content.ClothingMod` 注册可缝制到衣物上的内衬或加固补丁（配合 `.data.lua` `armor.valid_mods`）。

## 多口袋容器与战术携行

无论是塑料水瓶、登山背包、快拔刀鞘、胸挂弹药包还是电子平板，在 CCB 中全部由物品身上的**口袋列表**驱动。

### 口袋顺序与通用储物袋

设计多口袋战术背心或背包时，最核心的一条铁律是：**口袋的声明顺序（或链式调用顺序）直接决定了物品自动入包的优先级！**

当玩家捡起一把匕首或一个备用弹匣时，引擎会按口袋数组从第 1 个口袋往后依次尝试装入，同时优先匹配带有专属白名单限制的口袋。因此，**务必先把快拔刀鞘、弹匣插袋、水壶仓这类高优专用小口袋写在前面，最后再写什么都能塞的大容量主背囊**——如果顺序反过来且没设白名单，刚捡起的备用弹匣就可能直接掉进耗时 400 行动点的主背囊深处！若用 `copy_from` 继承了原版背包并想重排口袋，记得在 `ccb.content.Item` 构造表传入 `replace_pockets = true` 清空继承口袋。

下面我们用 `ccb.content.Item:container_pocket` 打造一款三口袋野战医疗背包（外挂快拔剪刀鞘 + 刚性密封储水内胆 + 柔性扩容主医疗舱）：

```lua
local ccb = require("ccb")
-- 先定义外挂在 BELTED 携行层的医疗包本体尺寸（g/ml/美分）与躯干背带护甲片
local medpack = ccb.content.Item {
    id = "sample_field_medpack", category = "clothing",
    name = ccb.content.plural_text("purifier field medpack", "purifier field medpacks"),
    description = ccb.content.text("A rugged medic pack with an outer tool sheath, hydration bladder, and main cargo bay."),
    symbol = "[", color = "light_red",
}
medpack:mass_grams(950)
medpack:volume_ml(2500)   -- 空包初始体积 2500 ml（2.5 L）
medpack:price_cents(18000)
medpack:material("nylon", 3)
medpack:armor { warmth = 5 }
medpack:armor_portion { covers = { "torso" }, coverage = 40, encumbrance = 4, material_thickness = 1.0 }
medpack:flag("BELTED")
```

紧接着在提交 `ccb.content.add(medpack)` 之前，按“快拔鞘 → 刚性水袋 → 柔性主仓”的优先级顺序依次追加三个口袋：

```lua
-- 1 号口袋（最高优）：单件快拔刀鞘，仅限 SHEATH_KNIFE 刀具，拔出仅耗 30 行动点
medpack:container_pocket {
    max_volume_ml = 400, max_weight_milligrams = 800000, -- 承重 800 g（必填毫克整数！）
    max_item_length_mm = 260, holster = true, moves = 30, allowed_flags = { "SHEATH_KNIFE" },
}
-- 2 号口袋：1.5 L 刚性密封储水内胆，watertight = true 盛装液体，rigid = true 不撑大外体积
medpack:container_pocket {
    max_volume_ml = 1500, max_weight_milligrams = 2000000, watertight = true, rigid = true, moves = 80,
}
-- 3 号口袋：12 L 柔性扩容主储物仓，前 1000 ml 内容物隐藏在凹槽内不增加外体积
medpack:container_pocket {
    max_volume_ml = 12000, max_weight_milligrams = 18000000, max_item_length_mm = 450,
    magazine_well_ml = 1000, volume_encumber_modifier = 0.8, moves = 220,
}
ccb.content.add(medpack)
```

`:container_pocket`（以及 `.data.lua` 中 `pockets` 子表）的完整容量、密封与过滤参数对照表：

| `Item:container_pocket` 字段 | `.data.lua` `pockets` 对应键 | 默认值与单位 | 机制与常见踩坑点 |
| --- | --- | --- | --- |
| `max_volume_ml` | `capacity`（如 `"12 L"`） | `:container_pocket` **必填**（`ml`） | 口袋最大容积；单件物品上下限可用 `max_item_volume_ml` / `min_item_volume_ml` 限制 |
| `max_weight_milligrams` | `mass_limit`（如 `"18 kg"`） | `:container_pocket` **必填**（**毫克 `mg`**） | 注意单位是**毫克**（`1 kg = 1,000,000 mg`）！误填成克会导致连一片绷带都塞不进去 |
| `max_item_length_mm` / `min_item_length_mm` | `max_item_length` / `min_item_length` | 默认按容积立方根自动推算（`mm`） | 做长步枪袋、箭袋或撬棍挂环时**必须显式填大 `max_item_length_mm`**，否则长杆物品虽体积够小也会因超长被拒 |
| `moves` | `moves` | `100`（行动点） | 从该口袋取放物品的基础耗时：快拔枪套一般 `20`–`40`，战术胸挂 `60`–`80`，大背包 `200`–`400` |
| `rigid` | `rigid` | `false` | `true` 为硬壳箱/水壶（空满外体积恒定）；`false` 为软布袋（外体积随内容物乘以 `volume_multiplier` 动态膨胀） |
| `watertight` / `airtight` | `watertight` / `airtight` | `false` / `false` | `watertight = true` 允许盛装液体；`airtight = true` 允许盛装压缩气体。搭配 `open_container = true` 代表敞口水桶（塞进背包或翻倒会洒光！） |
| `holster` | `holster` | `false` | 设为 `true` 时该口袋最多只能装 **1 件物品**（或 1 叠可堆叠物），专用于枪套、刀鞘与单匣快拔袋 |
| `allowed_items` / `allowed_flags` / `allowed_materials` | 同名 | 无限制 | **白名单过滤**：一旦填写了任一白名单，只有匹配该物品 ID、携带对应标签（如 `"MAG_COMPACT"`、`"SHEATH_SWORD"`）或对应基础材质的物品才允许放入 |
| `forbidden` | `forbidden` | `false` | **禁止常规塞入**：设为 `true` 时对玩家日常装包彻底封闭，用于设备内部隐藏槽位 |
| `spoil_multiplier` / `sealed_spoil_multiplier` | `spoil_multiplier` / `sealed_data` | `1.0` / 无 | 保鲜盒或保温箱设小于 `1.0` 延缓食物腐败；提供 `sealed_spoil_multiplier` 后该容器可被罐装密封保存 |
| `weight_multiplier` / `volume_multiplier` | 同名 | `1.0` / `1.0` | 次元袋或减重背架可将内部物品折算重量/体积设为 `0.5` 等小于 `1` 的系数 |
| `fire_protection` / `transparent` | 同名 | `false` / `false` | 保护内部弹药在火场中不被殉爆，或透过透明瓶身直接看到内容物 |

### 弹药袋、电子存储与弹链

除了装杂物的 `:container_pocket`，`ccb.content.Item` 还提供了四种专门服务于散装子弹、电子软件文件与机枪弹链的口袋及动作方法：

```lua
local ccb = require("ccb")
-- 战术胸挂散弹带：用 :ammo_pocket 把多种口径累加到同一个刚性快捷储弹口袋中
local bandolier = ccb.content.Item {
    id = "sample_shotgun_bandolier",
    name = ccb.content.plural_text("tactical shell bandolier", "tactical shell bandoliers"),
    symbol = "[", color = "green",
}
bandolier:mass_grams(220)
bandolier:volume_ml(450)
bandolier:material("nylon", 2)
bandolier:armor { warmth = 0 }
bandolier:armor_portion { covers = { "torso" }, coverage = 15, encumbrance = 1 }
bandolier:flag("BELTED")
bandolier:ammo_pocket("shot", 24)         -- 可插 24 发 12 号霰弹
bandolier:ammo_pocket("signal_flare", 24) -- 或混装信号弹，且不把胸挂变成枪用 MAGAZINE 子类型
ccb.content.add(bandolier)
```

再看用于装载软件与电子配方文件的三防数据板（`:file_storage_pocket`）：

```lua
local ccb = require("ccb")
-- 三防战术数据板：提供 128 MB（131072 KB）电子软件与配方文件空间
local slate = ccb.content.Item {
    id = "sample_rugged_slate",
    name = ccb.content.plural_text("rugged field data-slate", "rugged field data-slates"),
    symbol = ";", color = "light_cyan",
}
slate:mass_grams(380)
slate:volume_ml(300)
slate:material("plastic", 2)
slate:file_storage_pocket {
    memory_kb = 131072, -- 电子存储上限（KB，非负整数，对应软件物品的 electronic_size_kb）
    max_volume_ml = 10, max_weight_milligrams = 10000, rigid = true,
}
ccb.content.add(slate)
```

四种专用构建方法的选型要点：

- `item:ammo_pocket(ammo_type, capacity)`：向同一个刚性储弹口袋累加按弹药族区分的正整数容量。最适合**猎枪子弹袋、手腕弹带或内置弹仓**，因为它不会修改该物品原有的服装或枪械子类型。若需要精细控制取弹耗时（如 `.data.lua` 中 `moves = 20`），可在 `.data.lua` 的 `pockets` 中写 `{ ammunition = { shot = 24 }, moves = 20 }`，或调用下方的 `:magazine_pocket`。
- `item:magazine_pocket(options)`：按调用顺序追加一个完整的原生弹匣口袋（必填 `ammo_capacities = { [ammo_type] = capacity }`，支持 `moves`、`rigid`、`allowed_speedloaders` 等全部 `ItemPocketOptions`），常与 `:magazine_ammo`、`:magazine_capacity` 搭配制作弹匣（详见[武器、枪械与弹药弹匣](weapons-guns-and-ammo.md)）。
- `item:file_storage_pocket(options)`：追加电子文件存储口袋（必填 `memory_kb` 非负整数千字节容量，搭配存储软件物品构造表中的 `electronic_size_kb`），用于 U 盘、智能手机、电子书阅读器与医疗扫描终端。运行时可用 `ccb.services.inventory.has_software(character, software_id, min_charges?, device_id?)` 一键检测角色身上的设备里是否装有目标软件！
- `item:assemble_ammo_belt(belt_item_id)`：挂载在金属散弹链节物品上，赋予玩家“将散装子弹与链节串成完整机枪弹链 `belt_item_id`”的原生交互动作。

## 运行时物品与装备脚本

静态护甲和背包进入游戏世界后，如何在角色按下开关、与工匠 NPC 对话、踩中机关或完成任务时动态修补装备、检索口袋内容、发放补给并自动穿脱护甲？下面我们逐一掌握 `ccb.services.items`、`ccb.services.inventory` 与 `ccb.services.equipment`。

### 读写物品与遍历口袋

`ccb.services.items` 专职处理已知句柄的具体物品实例。无论是修复破损防弹衣、给电子工具充电、在任务信物上写入跨存档序列号，还是递归扫描某个背包口袋里装了什么，都由它完成：

```lua
local ccb = require("ccb")
local items = ccb.services.items
local types = ccb.services.types

ccb.runtime.handler("sample_maintain_gear", function(context)
    -- 校验使用者与当前激活物品句柄均存活有效
    if not context.character or not context.character:is_valid() or not context.item:is_valid() then return 0 end
    -- 清零物品损伤与老化度，充入 50 点电池电量，并写入跨存档持久化校准标记
    local upd = items.update(context.item, { damage = 0, degradation = 0, favorite = true })
    items.modify_battery_charges(context.item, 50)
    items.set_var(context.item, "calibration_mark", "MK-II")
    items.set_flag(context.item, types.id("json_flag", "WATERPROOF"), true)
    -- 分页查看该容器第 0 号口袋（0 基下标）内的嵌套物品
    local holder = { kind = "container_pocket", container = context.item, pocket_index = 0 }
    local page = items.page(holder, { page_size = 16 })
    if upd.ok and page.ok then
        context:message(string.format("保养完毕，首层口袋内共有 %d 件物品。", page.value.returned), "good")
    end
    return 0
end)
```

`ccb.services.items` 核心函数、持有者描述符与句柄生命周期速查：

| 函数 | 参数与默认值 | 返回值与关键行为说明 |
| --- | --- | --- |
| `items.snapshot(handle, relation_limit?)` | `relation_limit` 默认 `64`（上限 `256`） | 返回深拷贝纯数据快照 `CcbResult`（含 `id`、`name`、`weight`、`volume`、`condition`、`resources`、`classification`、材质/标签/故障/技法列表） |
| `items.update(handle, updates)` | `updates` 含 `charges`、`damage`、`degradation`、`burnt`、`favorite`、`active`、`browsed`、`rot` 或 `relative_rot` | 原地修改可变状态（`rot` 与 `relative_rot` 互斥），返回修改前后的 `before` / `after` 快照 |
| `items.modify_battery_charges(handle, delta)` | `delta` 正数充电、负数耗电 | 自动钳制在 `0..最大电池容量` 之间，`value` 含 `before` 与 `after` 电量 |
| `items.set_var` / `get_var` / `erase_var` | `key`（`1..128` 字节）；`value` 支持字符串、有限数字或 `abs_ms` `TripointCoord` | 实例级持久化变量。**注意**：读取不存在的键时 `get_var` 返回 `ok = false` 且 `error.code == "not_found"`，而非空值！ |
| `items.has_flag` / `set_flag` | `flag` 为 `types.id("json_flag", ...)` | 查询有效标签，或增删实例自有标签（静态原型自带标签不会被实例 `set_flag(..., false)` 抹除） |
| `items.set_fault` / `set_random_fault` | `fault`（`GameId<fault>`）或 `fault_type`（字符串），可选 `{ force, message, holder }` | 给护甲、枪械或引擎施加具体故障或同类随机故障 |
| `items.quality(handle, quality_id, strict?)` | `quality_id` 为 `types.id("quality", "CUT")` 等 | 查询该物品提供的工具品质等级整数（如切割、撬动、拧螺丝等级） |
| `items.on_map(center, min_dist, max_radius)` | `center` 为 `abs_ms` 坐标，同 Z 层正方形半径 | 一次性返回周围地面上所有顶层物品句柄数组 `GameHandle[]` |
| `items.page(holder, options?, cursor?)` | `options` 默认 `{ page_size = 64, max_depth = 8, recursive = true }` | 深度优先遍历持有者下的物品树；还可用快捷只读快照 `ccb.services.item_contents_snapshot(character, item_handle, offset?, limit?)` |
| `items.transfer(item, src_holder, dst_holder, qty?)` | `src_holder` 与 `dst_holder` 均为 `CcbItemHolder` | 在背包、地面格、容器口袋、载具货舱间原子搬运；**整件转移后源 `item` 句柄立即作废**，新句柄在 `res.value.handle` |
| `items.transform(handle, target_id, opts?)` | `target_id` 为 `GameId<item>`，可选 `{ carrier, active, browsed }` | 原地将物品变形为新类型；**旧句柄永远作废**（`old_handle_stale == true`），必须改用 `res.value.handle` |

构造 `CcbItemHolder`（供 `items.page`、`items.transfer` 与 `equipment.*` 使用）支持四种精确类型：

- 角色槽位：`{ kind = "character", character = char_handle, slot = "inventory" | "worn" | "wielded" }`
- 容器指定口袋：`{ kind = "container_pocket", container = item_handle, pocket_index = 0 }`（`0` 基口袋下标）
- 已加载地图格：`{ kind = "map_tile", tile = map_tile_token }`（由 `ccb.services.map` 签发的令牌，不接受裸坐标）
- 载具货舱部件：`{ kind = "vehicle_cargo", vehicle = veh_handle, part = part_handle }`

### 检索背包与收发物资

当脚本面向整个角色询问“身上有没有穿防毒面具”“够不够 3 节电池”“把奖励装进瓶子发给玩家”，或者需要按工具品质筛选随身工具时，调用 `ccb.services.inventory`：

```lua
local ccb = require("ccb")
local inv = ccb.services.inventory
local types = ccb.services.types

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    local cell_id = types.id("item", "lua_first_cleanwater_cell")
    local water_id = types.id("item", "water_clean")
    local bottle_id = types.id("item", "bottle_plastic")
    -- 前置校验并原子扣除 2 节电容电池（数量不足时 ok = false，绝不发生半截扣除）
    local cost = inv.consume(avatar, cell_id, 2)
    if cost.ok then
        -- 生成 2 份净水并自动装入新塑料瓶交付；背包装不下时安全掉落脚下地面
        local grant = inv.receive_item(avatar, water_id, 2, { container = bottle_id })
        if grant.ok then
            ccb.services.messages.add("净水补给已灌装交付：" .. grant.value.name, "good")
        end
    end
end
```

若需要按工具品质（如 2 级以上撬动 `PRY`）从角色全身物品中筛选工具句柄，将 `inv.carried_items` 与 `items.quality` 组合即可：

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    local carried = ccb.services.inventory.carried_items(avatar)
    local pry_id = ccb.services.types.id("quality", "PRY")
    -- 遍历随身全部物品句柄，检查哪件物品具备 2 级以上撬动品质
    for _, h in ipairs(carried.ok and carried.value or {}) do
        local q = ccb.services.items.quality(h, pry_id)
        if q.ok and q.value >= 2 then
            ccb.services.message("随身携带有高等级破拆工具！")
            break
        end
    end
end
```

`ccb.services.inventory` 按高频用途分为四组，使用时务必区分清它们的边界差异：

- **穿戴与手持快速判定**：
    - `inv.wielded(character)`：直接返回当前物理手持物品的 `GameHandle`（空手时 `value` 为 `nil`）；搭配 `inv.weapon_state(character)` 可只读探查 `{ armed, can_stow, can_drop, id?, uid? }`，搭配 `inv.wielded_matches(character, criterion)` 可按 `json_flag`、`weapon_category`、`skill`、`ammunition` 或 `material` 一键匹配手中武器。
    - `inv.is_wearing(character, item_id)`：精确判断 `outfit::worn` 中是否正穿着指定 `GameId<item>`（手持或塞在包里均不算）。
    - `inv.has_worn_flag(character, flag_id, body_part_id?)`：检查身上已穿戴装备是否带有指定标签（如 `"RAD_RESIST"`、`"GAS_PROOF"`），还可通过第 3 参限定只查覆盖某个具体身体部位（如 `types.id("body_part", "mouth")`）的穿戴物！
    - `inv.worn_items(character)` 与 `ccb.services.equipment_snapshot(character, limit?)`：前者返回全部直接穿戴装备的实时 `GameHandle[]` 数组，后者返回有界纯数据快照。
- **背包检索与库存盘点**：
    - 获取句柄数组：`inv.carried_items(character)`（手持 + 穿戴 + 所有嵌套内容物）、`inv.items_of_type(character, item_id, shuffle?)`（精确匹配某物品 ID 的全部实例句柄）、`inv.items_with_flag(character, flag_id)`。
    - 布尔与资源统计：`inv.contains(character, item_handle)`（确认某精确句柄是否归该角色持有）、`inv.has_type(character, item_id)`、`inv.has_items(character, item_id, count, charges)`、`inv.has_items_sum(character, entries)`（加权替代清单，连同角色阵营周围载具货舱一并统计）、`inv.resources(character, item_id, qty)`、`inv.category_count(character, category_id)`、`inv.has_software(character, software_id, min_charges?, device_id?)`。
- **发放物资（`give` 与 `receive_item` 的关键区别！）**：
    - `inv.give(character, item_id, qty, opts?)` 与 `inv.give_group(character, group_id, opts?)`：**只往背包口袋里塞**（`opts` 支持 `container` 和 `flags`），一旦口袋容量或承重塞满就立即停止生成，在 `value.added` 与 `value.rejected` 中如实报告，**绝不往地上掉东西**，并返回新入包物品的 `handle` 列表 `value.items`。
    - `inv.receive_item(character, item_id, qty, opts?)` 与 `inv.receive_group(character, group_id, opts?)`：走原生任务领奖通道 `i_add_or_drop`（`opts` 支持 `force_equip = true` 优先尝试直接穿戴/持握，以及 `container`），**背包装不下时会自动掉落在角色脚下地面**，确保剧情关键道具绝不因满包而凭空蒸发。
- **扣除、移交与交互式挑选**：
    - `inv.consume(character, item_id, count?, charges?)`：带前置库存核验的静默原子扣除，不够时直接返回 `ok = false`（`insufficient_items` / `insufficient_charges`），不会扣一半也不会弹窗。
    - `inv.remove_type(character, item_id)`（清空全身所有同 ID 物品）、`inv.consume_sum(character, entries)`（按比例扣减多选替代材料）、`inv.hand_in`（销毁上交并生成提示词）与 `inv.transfer_by_type(src_char, dst_char, item_id, count)`（跨角色实际移交物品并变更阵营所有权）。
    - `inv.choose(character, candidates, title?)`、`choose_many`、`choose_map`、`choose_many_map`：传入候选 `GameHandle[]` 数组，弹出原生单选或多选物品挑选界面（仅做选择，不会自动删改物品）。

### 原子穿脱与武器收纳

最后，当脚本需要让主角或同伴 NPC 自动穿上刚发给他的护甲、拔出背包里的备用武器，或者把身上穿的装备安全脱回背包时，调用 `ccb.services.equipment`。

`equipment.wear`、`equipment.wield` 与 `equipment.unequip` 全部采用**显式槽位持有者 + 原子回滚事务**设计：如果穿上新装备时因动力甲排斥、同部位硬甲冲突或 `"RESTRICT_HANDS"` 顶掉了原有装备/双手武器，所有被挤下来的装备都会自动安置进你指定的 `displaced_destination` 背包槽位，并在 `res.value.displaced` 中返回它们的新句柄；一旦背包空间装不下被挤掉的旧装备，整笔穿戴事务会干脆利落地回滚失败！

```lua
local ccb = require("ccb")
local inv, equip, types = ccb.services.inventory, ccb.services.equipment, ccb.services.types

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- 构造主角背包持有者描述符，既作取衣源位置，也作被顶替旧装备的安置目标
    local inv_holder = { kind = "character", character = avatar, slot = "inventory" }
    local given = inv.give(avatar, types.id("item", "sample_purifier_hood"), 1)
    if given.ok and given.value.added == 1 then
        local raw_handle = given.value.items[1].handle
        -- 原子穿戴头罩：提交后 raw_handle 立即失效，后续操作必须改用 worn.value.handle！
        local worn = equip.wear(avatar, raw_handle, inv_holder, inv_holder)
        if worn.ok then
            local live_hood = worn.value.handle
            ccb.services.messages.add(string.format("已穿戴 %s（顶替 %d 件）", worn.value.item.name, worn.value.displaced_count), "good")
            local _ = live_hood
        end
    end
end
```

若要安全卸下武器或脱掉身上的护甲，请对照 `ccb.services.equipment` 四个函数的精确契约选型：

```lua
local ccb = require("ccb")
local inv = ccb.services.inventory
local equip = ccb.services.equipment

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    -- 先用只读 weapon_state 确认当前持武且背包确实装得下（can_stow == true），再安全收枪
    local st = inv.weapon_state(avatar)
    if st.ok and st.value.armed and st.value.can_stow then
        local stowed = equip.stow_current_weapon(avatar)
        if stowed.ok then
            ccb.services.message("已将武器收起（执行路径：" .. stowed.value.path .. "）。")
        end
    end
end
```

- `equip.wear(actor, item, source_holder, displaced_destination)`：原子穿戴 `item`（`source_holder` 的 `slot` 可为 `"inventory"`、`"worn"` 或 `"wielded"`；`displaced_destination` 必须为 `{ kind = "character", character = actor, slot = "inventory" }`）。提交后原句柄作废，新句柄位于 `value.handle`，被挤下的装备列表位于 `value.displaced`（每项含新的 `handle` 与 `item` 快照）。常见拒绝错误码有 `"already_equipped"`、`"cannot_wear"`、`"destination_rejected"`。
- `equip.wield(actor, item, source_holder, displaced_destination)`：原子切换手持武器，若角色原本手里正握着另一把物理武器，原武器会被安全转移至 `displaced_destination` 并出现在 `value.displaced` 中（若原武器带 `"NO_UNWIELD"` 或背包放不下，事务会以 `"cannot_unwield"` / `"destination_rejected"` 原样拒绝）。
- `equip.unequip(actor, item, destination_holder)`：原子脱下当前已穿戴的某件护甲，或卸下当前手持的某件武器，放入 `destination_holder`（角色 `"inventory"`）。这是**最安全的物理卸装方式**——遇到背包容量不足或 `"NO_TAKEOFF"` 诅咒/集成装备时绝不丢弃物品，而是保持原穿戴状态不变并返回 `"cannot_takeoff"` 或 `"destination_rejected"`。
- `equip.stow_current_weapon(actor)`：复刻玩家按下原生“收起武器”快捷键的分支顺序：若当前激活的是生化武器插件（如单分子剑 CBM），走 `"weapon_bionic"` 分支直接关闭插件；若是普通物理武器，走 `"remove_weapon_i_add"` 分支。**切记**：`stow_current_weapon` 自身不会预检背包剩余空间，若直接对塞不进任何口袋的长杆大枪调用物理收枪，底层 `i_add` 可能丢弃无法收纳的物品！因此在脚本中调用它之前，务必像上方示例那样先查 `inventory.weapon_state(actor).value.can_stow`，或者直接优先使用严格预检的 `equip.unequip`！

## 延伸阅读与关联字典

- **同组与进阶教程**：[普通物品、工具与批量配置](content-data-lua.md) · [武器、枪械与弹药弹匣](weapons-guns-and-ammo.md) · [合成配方、拆解与建造](recipes-and-construction.md) · [角色属性、技能与日常活动](scripting-and-services.md)
- **API 参考字典**：[内容定义字典](../api/lua/v1/reference/content.md) · [物品、背包与交易](../api/lua/v1/reference/services-items.md) · [接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md) · [常用写法速查](../api/lua/v1/cheatsheet.md)
