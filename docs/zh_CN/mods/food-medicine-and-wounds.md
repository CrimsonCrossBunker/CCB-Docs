---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.food-medicine-and-wounds
title: 食物医药、生理与伤口医疗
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
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
source_symbols:
- CcbNeedsApi
- CcbMoraleApi
- CcbVitaminsApi
- CcbAddictionsApi
- CcbPlatformWoundsApi
source_queries: []
source_fingerprint: 448640614834e1e256a9388ea36ec79f7d89f8d2c679b47a7a8950ca562c3f9e
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4f9a63107967b748afa3a7837c0f3cfd2639b7679d51803cddc1deb18d7464a4
prerequisites:
- mods.scripting-and-services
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/food-medicine-and-wounds/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/food-medicine-and-wounds/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/food-medicine-and-wounds/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/food-medicine-and-wounds/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.food-medicine-and-wounds%29%3A+&body=Document+ID%3A+mods.food-medicine-and-wounds%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 食物医药、生理与伤口医疗

在大灾变的世界里，“活下去”远不止盯紧一条总血槽：吃进肚子的口粮要经过胃囊消化才转化为体脂储备（千卡），长期啃压缩饼干会诱发维生素缺乏症，止痛药与兴奋剂伴随着耐受与戒断反应，而战斗留下的肢体大出血、深部感染、骨折与撕裂伤更需要分部位精准包扎和手术处置。

本章从静态可食用物与医疗耗材的定义讲起，逐一拆解自定义使用回调与份数扣除机制，并完整演练运行期五大生存与医疗接口模块：`ccb.services.needs`、`ccb.services.morale`、`ccb.services.vitamins`、`ccb.services.addictions` 与 `ccb.services.wounds`。

## 代谢、医药与伤情如何运作

在动手编写口粮、药剂和手术脚本前，先掌握 CCB 生理与伤情系统的四条核心设计原则：

- **加载期静态定义与运行期状态分离**：食物营养表、绷带止血系数、新型情绪 `MoraleType`、自定义维生素或毒素 `Vitamin`、成瘾类型 `AddictionType` 以及具体伤口 `Wound` 与处置方案 `WoundFix`，全部在 Mod 加载期完成注册校验（任何非法单位或未知引用都会原子回滚）；进入世界 `world_ready` 之后，才由 `ccb.services.*` 读写具体角色身上的实时生理数值。
- **胃部饱腹感与长期卡路里储备是两套账**：角色面板上的“饥饿”同时取决于胃囊当前填充度（`hunger` 与胃内未吸收热量 `gut_calories`）和全身长期能量储备（`stored_kcal`，健康成年人基准值约 `55000` 千卡）。脚本若只想塞饱肚子应调胃容量接口，想治疗极度消瘦则应直接增减 `stored_kcal`。
- **肢体医疗分三层协同管理**：
    1. **分部位血量与骨折**：每个身体部位（如 `"torso"`、`"head"`、`"arm_l"`、`"leg_r"`）独立计算当前血量与上限；四肢血量归零即进入骨折瘫痪状态，需佩戴带 `"SPLINT"` 标志的夹板缓慢愈合。
    2. **常见医疗状态效果**：流血（`"bleed"`）、丧尸咬伤（`"bite"`）、深部感染（`"infected"`）、已包扎（`"bandaged"`）与已消毒（`"disinfected"`）均作为绑定在特定 `body_part` 上的状态效果运作。
    3. **独立具名伤口实例**：淤青、烧灼伤、弹片嵌留等带独立疼痛衰减与愈合进度的创伤，则由 `ccb.services.wounds` 按精确部位列表管理。
- **句柄校验与结果信封**：所有运行期生存与医疗接口都不存在“默认改主角”的隐式捷径——调用前务必校验 `character:is_valid()`，用 `ccb.services.types.id(...)` 构造强类型 ID，并在读取 `res.value` 前判断 `res.ok`。

## 定义食物、饮品与医疗耗材

在 CCB 中，口粮、饮料、药片和绷带本质上都是挂载了可食用槽位或医疗动作的物品。批量声明静态食品推荐写在 `.data.lua` 的 `ccb.content.define_item` 中（直接支持 `"250 ml"`、`"14 d"` 等带单位字符串）；若要搭配自定义 Lua 回调，则可在 `main.lua` 模块里用 `ccb.content.Item` 链式构建器装配。

### 口粮、饮品、腐败与烟熏寄生虫属性

无论走 `.data.lua` 还是链式构建器，可食用物都分为三大类：固体食物 `"FOOD"`、液体饮品 `"DRINK"` 与医药品 `"MED"`。下面在 `.data.lua` 中定义一款既能生吃充饥、又能挂上烟熏架熏制保存的野战腌肉条，并演示维生素、寄生虫风险与成瘾潜力的完整写法：

```lua
local ccb = require("ccb")
ccb.content.define_item {
    id = "cleanwater_spiced_jerky",
    name = ccb.content.plural_text("spiced river jerky", "spiced river jerky"),
    description = ccb.content.text("Strips of cured fish seasoned with wild herbs. Best smoked before eating."),
    -- 单份包装重 160 克、体积 200 毫升、战后易货估值 400 美分（4 美元）
    mass = "160 g", volume = "200 ml", price = "6 USD", survival_price = "400 cent",
    symbol = "%", color = "brown", materials = { "flesh" },
    comestible = {
        kind = "FOOD",
        -- 一包 2 份；每份提供 280 千卡热量，咸味让解渴度 -6，心情 +4，健康 +1
        servings = 2, calories = 280, quench = -6, fun = 4, healthy = 1,
        -- 保质期 14 天，冰点 -4 摄氏度；生吃有 1/16 概率感染寄生虫，烟熏后产出熟鱼干
        shelf_life = "14 d", freezing_point = -4, parasites = 16,
        smoking_result = "fish_smoked",
        vitamins = { { id = "iron", amount = 8 }, { id = "vitB", amount = 12 } },
        addictions = { { id = "caffeine", potential = 2 } },
    },
}
```

如果改在 `main.lua` 中用链式构建器 `ccb.content.Item` 定义可食用物，则调用 `item:comestible { ... }` 与 `item:vitamin(id, amount)`。两种写法的字段精确对照与默认值如下：

| 功能维度 | `.data.lua`（`comestible` 表） | 链式构建器（`item:comestible`） | 单位、默认值与避坑说明 |
| --- | --- | --- | --- |
| 食用大类 | `kind = "FOOD" \| "DRINK" \| "MED"` | `type = "FOOD" \| "DRINK" \| "MED"` | 决定走“吃”、“喝”还是“服药/使用”菜单及进食提示音。 |
| 热量与解渴 | `calories`、`quench` | `calories`、`quench`（默认 `0`） | `calories` 为每份千卡（食物/饮品必填，药品默认 `0`）；`quench` 正数解渴、负数口干。 |
| 享乐与健康 | `fun`、`healthy` | `fun`、`healthy`（默认 `0`） | `fun` 决定进食后的心情加成或苦药惩罚；`healthy` 微调角色隐藏日常健康度。 |
| 份数与堆叠 | `servings`（配合顶层 `stack_size`） | `charges`、`stack_size` | 食物/饮品默认 `1` 份；`stack_size` 控制多少份占满该物品声明的一份 `volume`。 |
| 腐败保质期 | `shelf_life`（如 `"36 h"`、`"14 d"`） | `spoils_in_turns`（非负整数回合） | 链式构建器中 `0` 表示永不腐败；超过保质期后会腐烂贬值，甚至按 `rot_spawn` 滋生腐虫。 |
| 冰点温度 | `freezing_point`（摄氏度数值） | `freezing_point_celsius`（默认 `0`） | 单位为 `°C`。低于冰点的固体食物会冻硬难啃，饮品不装在加热容器里无法直接饮用。 |
| 维生素含量 | `vitamins = { { id, amount }, ... }` | 链式调用 `item:vitamin(id, amount)` | 每吃下 `1` 份向胃囊注入的维生素、过敏原或毒素单位数（`define_item` 还支持带质量单位字符串）。 |
| 寄生虫风险 | `parasites = 整数` | 通过 `copy_from` 继承或 `.data.lua` 声明 | `0` 为绝对安全；正整数 `N` 表示每吃一份有 `1 / N` 概率感染肠道或大脑寄生虫。 |
| 成瘾配置 | `addiction` 或 `addictions` + `addiction_potential` | 建议在 `.data.lua` 声明或回调调 `addictions.expose` | `addictions` 接收 `{ { id = "alcohol", potential = 6 }, ... }`，与单字符串 `addiction` 互斥。 |
| 烟熏与抽吸 | `smoking_result`、`tool` | 配合 `:activate_effects` 或 `.data.lua` | `smoking_result` 指定挂上烟熏架熏制后的产物 ID（或香烟燃尽留下的烟蒂 ID）；香烟可设 `tool = "lighter"` 要求点火器。 |

### 绷带消毒剂与药效激活

制作战地急救包、止血绷带、碘伏棉签或强效止痛针时，无需手写复杂的选部位界面——直接给 `ccb.content.Item` 挂上 `:heal(options)` 或 `:activate_effects(options)`，引擎就会自动接管肢体瞄准菜单、急救技能加成换算、药物耐受折扣与耗材份数扣除：

```lua
local ccb = require("ccb")
local gel = ccb.content.Item {
    id = "cleanwater_hemostatic_gel",
    name = ccb.content.plural_text("cleanwater hemostatic gel", "cleanwater hemostatic gels"),
    description = ccb.content.text("Sterile bio-polymer gel that seals bleeding wounds and disinfects bites."),
    symbol = "+",
}
-- 单支净重 45 克、体积 40 毫升、价值 1800 美分，内含 3 次医疗用量
gel:mass_grams(45):volume_ml(40):price_cents(1800)
gel:comestible { type = "MED", charges = 3 }
-- 挂载原生急救动作：消耗 250 行动点，兼具包扎、消毒、止血、咬伤清理与耗尽空管回收
gel:heal {
    move_cost = 250,
    bandages_power = 4, disinfectant_power = 4,
    bleed = 8, bite = 0.85, infect = 0.25,
    used_up_item = { id = "plastic_chunk", quantity = 1 },
}
ccb.content.add(gel)
```

`ItemDefinition:heal` 与 `:activate_effects`（对应 `.data.lua` `use_actions` 中的 `kind = "heal"` 与 `kind = "consume_drug"`）核心参数：

- **直接回血与急救成长**：`limb_power` 设定四肢基础回血量（默认 `0`），`head_power` 默认取四肢的 80%，`torso_power` 默认取四肢的 150%；每级急救（`firstaid`）技能按 `limb_scaling`（默认基础值的 25%）追加治疗量。
- **包扎、消毒与感染拔除**：`bandages_power` 与 `disinfectant_power` 分别施加 `"bandaged"` 和 `"disinfected"` 强度（每级急救默认提升 25%）；`bleed` 削减流血强度；`bite`（`0..1` 浮点数）代表清洗丧尸咬伤发炎的成功率；`infect`（`0..1`）代表直接拔除深部感染的概率。
- **药物定时效果 `item:activate_effects { message, move_cost, effects, damage_over_time }`**：通过原生服药动作触发，自动附带药物耐受结算并扣除 1 份充能。`effects` 填 `{ { id = "pkill1", duration_turns = 240, intensity = 1 }, ... }`，`damage_over_time` 还可对指定 `bodyparts` 施加持续数回合的缓慢再生（负伤害）或毒伤。

### 自定义使用回调与份数扣除

当原生的回血和挂状态不够用——比如“注射前检查身上有没有配套电容电池、冷却期内拒绝使用且不扣药水份数、用完后把满针管变形为空针管”——就用 `item:on_use(handler_id, label?, description?, options?)`（或专在吃喝消化前触发的 `item:on_consume(handler_id, label?)`）绑定命名回调：

```lua
local ccb = require("ccb")

ccb.runtime.handler("cleanwater_use_emergency_autoinjector", function(context)
    local user = context.character
    -- 若物品在地面无主触发或角色句柄已失效，返回 0 表示本次不消耗任何份数
    if not user or not user:is_valid() then
        return 0
    end
    local needs_res = ccb.services.needs.get(user)
    if needs_res.ok and needs_res.value.stamina >= needs_res.value.stamina_max then
        context:message("你的耐力正处于巅峰，无需浪费急救注射器。", "info")
        return 0
    end
    -- 立即恢复 2500 点耐力并削减 15 点基础疼痛
    ccb.services.needs.modify(user, { stamina = 2500 })
    ccb.services.needs.modify_pain(user, -15)
    context:message("冰凉的净水电解液注入静脉，呼吸顿时顺畅！", "good")
    -- 返回正整数 1，通知引擎从当前医疗物品或工具中准确扣除 1 份用量
    return 1
end)
```

读懂 `ItemUseContext` 回调上下文与返回值契约：

- **返回值决定扣费**：返回 `0`（或 `nil`）代表操作取消或免耗材触发，物品剩余份数原封不动；返回正整数 `N` 则由引擎按原生规则扣除 `N` 份药量/电量（药品份数扣至 `0` 时自动销毁）。
- **`ItemUseContext` 常用字段与方法**：
    - `context.character`（`GameHandle?`）：实际使用该物品的角色句柄（兼容主角与 NPC；无角色地图触发时为 `nil`，绝不会偷偷拿主角顶替）。
    - `context.item`（`GameHandle`）、`context.item_id`（`string`）、`context.charges`（当前份数）、`context.damage_level`（破损等级）、`context.position`（使用格局部坐标）。
    - `context:message(text, severity?)`：仅当使用者是玩家时输出战报（`severity` 支持 `"good"`、`"bad"`、`"warning"`、`"info"`、`"neutral"`）。
    - `context:require_wielded()`：若角色未手持该物品则自动提示并返回 `false`。
    - `context:transform(target_game_id, active?)`：将当前使用的这件物品原地变形为另一物品（例如满注射器变空注射器），**注意变形后原先的 `context.item` 句柄立即作废**，切勿继续读写旧句柄。

## 读写饥渴、疲劳、疼痛与生存指标

`ccb.services.needs` 是掌控角色新陈代谢的总控台，涵盖饥饿、胃容积、卡路里、口渴、困倦、睡眠剥夺、耐力、专注力、疼痛、辐射与水下氧气。

下面的处理函数展示如何先读取完整代谢快照，再根据缺口一次性修补口渴、困倦、辐射与体脂热量：

```lua
local ccb = require("ccb")
ccb.runtime.handler("cleanwater_metabolic_stabilize", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    -- 读取分离式生理快照：涵盖口渴、耐力、氧气、储备千卡与辐射值
    local snap = ccb.services.needs.get(actor)
    if not snap.ok then return 0 end
    -- 批量施加有符号差值：口渴与困倦越低越清爽，耐力与氧气越高越充沛
    ccb.services.needs.modify(actor, {
        thirst = -60, sleepiness = -40, radiation = -25,
        stamina = 1500, oxygen = 20,
    })
    -- 若长期热量储备低于健康线（约 55000 千卡），直接补充 600 千卡且不计疲劳惩罚
    if snap.value.stored_kcal < snap.value.healthy_kcal then
        ccb.services.needs.modify_calories(actor, 600, true)
    end
    return 1
end)
```

`ccb.services.needs` 核心函数分类速查：

| 类别 | 函数签名 | 作用、数值方向与关键细节 |
| --- | --- | --- |
| 综合快照与批量修改 | `needs.get(character)` | 返回 `CcbCharacterNeedsSnapshot`：`hunger`、`thirst`、`sleepiness`、`sleep_deprivation`、`stamina`/`stamina_max`、`oxygen`/`oxygen_max`、`stored_kcal`/`healthy_kcal`/`kcal_percent`、`focus`/`effective_focus`、`radiation`、`painkiller`、`stimulant`、`morale`、`daily_health`。 |
| 批量增量与绝对赋值 | `needs.modify(character, deltas)` / `needs.set(character, values)` | 支持字段：`hunger`、`thirst`、`sleepiness`、`sleep_deprivation`、`stamina`、`focus`、`radiation`、`painkiller`、`oxygen`、`stimulant`。注意饥渴、困倦、辐射**数值越大越难受**（恢复请传负增量）；耐力、专注、氧气**数值越大越充沛**。 |
| 体脂与胃囊热量 | `needs.modify_calories(char, delta, ignore_weariness?)` / `set_calories(char, kcal)` | 按千卡增减或直接设定全身储能；胃囊内待消化热量用 `get_gut_calories`、`set_gut_calories`、`modify_gut_calories`；按比例填胃用 `fill_stomach(char, fraction, kcal_per_ml)`；查每日收支账单用 `daily_calories(char, day?, kind?)`。 |
| 疼痛与缓释镇痛 | `needs.modify_pain(char, delta)` / `modify_raw_pain(char, delta)` | `modify_pain` 走角色原生痛觉抗性规则，`modify_raw_pain` 无视抗性直接改裸痛觉；跨怪物通用的基础痛觉可用 `get_base_pain` / `set_base_pain` / `modify_base_pain`；`relieve_pain(char, amount, effect_id, dur)` 先扣基础疼痛再把余额转入镇痛效果。 |
| 睡眠、健康与催吐 | `needs.fall_asleep(char, dur)` / `modify_sleep` / `reset_sleep` / `vomit(char)` | `fall_asleep` 让角色睡指定 `TimeDuration`；`reset_sleep` 可重置 `'daily'`、`'continuous'` 或 `'all'` 睡眠计数；`modify_health` / `set_health` 调整 `lifestyle` 与 `daily_health`；`vomit` 立即触发原生呕吐清空胃容物。 |

## 情绪类型与士气加减

士气不仅决定角色能否安心制作高难度配方和专注练级，也是塑造废土叙事氛围的利器。你可以先用 `ccb.content.MoraleType` 注册专属心情词条，再在运行期用 `ccb.services.morale` 精确控制加成幅度、上限与衰减曲线：

```lua
local ccb = require("ccb")
-- 在内容注册阶段（如 main.lua）新增一条支持可选 %s 物品名占位的自定义情绪类型
ccb.content.add(ccb.content.MoraleType {
    id = "morale_cleanwater_tea_ceremony",
    text = ccb.content.text("品尝了甘甜清冽的净水茶饮"),
    permanent = false,
})
```

注册好情绪词条后，即可在运行期回调中调用 `ccb.services.morale.add` 叠加心情加成并指定衰减时间线：

```lua
local ccb = require("ccb")
-- 在运行期回调里挂上单次 +10、最高叠加到 +18、持续 120 分钟（60 分钟后开始衰减）的好心情
ccb.runtime.handler("cleanwater_sip_tea_morale", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local m_id = ccb.services.types.id("morale", "morale_cleanwater_tea_ceremony")
    local res = ccb.services.morale.add(actor, m_id, 10, 18, {
        duration = ccb.services.time.duration(120, "minute"),
        decay_start = ccb.services.time.duration(60, "minute"),
        capped = true,
    })
    if res.ok then
        context:message("热茶驱散了阴霾，当前该项士气净加成：" .. tostring(res.value.after), "good")
    end
    return 1
end)
```

情绪构建器与运行时士气接口要点：

- **`ccb.content.MoraleType { id, text, permanent? }`**：`text` 是玩家在心情面板（`v`）看到的描述，可包含一个 `%s` 占位符用来嵌入关联物品名；`permanent` 默认为 `false`（随时间自然衰减）。同包二次修改可调 `ccb.content.edit_morale_type(id)`。
- **`ccb.services.morale.add(character, id, bonus, max_bonus, options?)`**：
    - `id` 为 `GameId<morale>`；`bonus` 为单次增减幅度（负值即为负面沮丧情绪），`max_bonus` 为多次触发时的叠加上限（负情绪填负上限）。
    - `options` 可选表：`duration`（总持续时长，默认 `1` 小时）、`decay_start`（开始线性衰减的时间点，默认 `30` 分钟）、`capped`（默认 `false`，走原生平方根递减叠加规则；设 `true` 按硬上限截断）。返回 `res.value.before` 与 `res.value.after`。
- **移除与全局查询**：`ccb.services.morale.remove(character, id)` 会一次性清除该情绪类型下的所有实例并返回 `{ before, after, changed }`；若想读取角色当前总士气或清空全身所有情绪，可配合调用 `ccb.services.needs.morale(character, optional_id?)` 与 `ccb.services.needs.clear_morale(character)`。

## 维生素、毒素积累与缺乏症

CCB 的 `Vitamin` 子系统远不止用来做“维 C 防败血病”——它实际上是引擎内置的**通用长周期代谢计数器**！无论是微量营养素（`'vitamin'`）、重金属与真菌慢性毒素（`'toxin'`）、药物血药浓度（`'drug'`），还是神秘辐射污染进度条（`'counter'`），都可以注册为 `ccb.content.Vitamin`，交由引擎按固定回合节拍自动消耗、衰减转化并挂卸缺乏或过量状态效果。

先看如何在加载期定义一种会随人体代谢缓慢排出的净水纳米螯合剂指标：

```lua
local ccb = require("ccb")

-- 定义一种上限 1200、每 300 回合（5 分钟）自动代谢排出 1 单位的药物浓度指标
local chelate = ccb.content.Vitamin {
    id = "vit_cleanwater_chelate",
    name = ccb.content.text("纳米螯合剂血药浓度"),
    kind = "drug",
    excess = "nanite_overload_symptom",
    minimum = 0,
    maximum = 1200,
    -- rate_turns 为正数表示每隔这么多回合自动消耗 1 单位；负数则自动生成 1 单位
    rate_turns = 300,
}
-- 浓度进入 800..1200 区间时自动给角色挂上 excess 指定的过载症状（分多档强度也可连续调）
chelate:excess_range(800, 1200)
ccb.content.add(chelate)
```

进入运行期后，使用 `ccb.services.vitamins` 查询定义、诊断缺乏或过载阶段（`severity`），或直接用解毒剂改写体内含量：

```lua
local ccb = require("ccb")

ccb.runtime.handler("cleanwater_check_and_flush_toxin", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then
        return 0
    end
    local vit_id = ccb.services.types.id("vitamin", "vit_cleanwater_chelate")
    local st = ccb.services.vitamins.get(actor, vit_id)
    if not st.ok then
        return 0
    end
    -- severity 非 0 说明已踏入缺乏区间（负数）或过量区间（正数）
    if st.value.severity > 0 or st.value.amount > 400 then
        ccb.services.vitamins.modify(actor, vit_id, -400)
        ccb.services.vitamins.reset_daily(actor, vit_id)
        context:message("透析滤芯清除了过量的螯合剂残留！", "good")
        return 1
    end
    context:message("当前血药浓度安全：" .. tostring(st.value.amount), "info")
    return 0
end)
```

`Vitamin` 构建器与 `ccb.services.vitamins` 全部接口一览：

| 接口或构建器方法 | 参数与含义 | 返回值与关键规则 |
| --- | --- | --- |
| `Vitamin` 构建器附加方法 | `:deficiency_range(start, finish)`、`:excess_range(start, finish)`、`:decays_into(other_vit_id, rate)`、`:weight_micrograms(ug)`、`:flag("NO_DISPLAY")` | `deficiency` / `excess` 填关联的 `EffectType` ID；`rate_turns == 0` 表示不随时间自然增减。 |
| `vitamins.definitions(opts?)` / `definition(id)` | `opts` 支持 `offset`、`limit`、`query`、`order`（`"id"` 或 `"native"`）；`id` 为 `GameId<vitamin>` | 直接返回分离式定义表（无需拆 `CcbResult`），含 `minimum`、`maximum`、`rate`、`deficiency_effect`、`excess_effect`、`decays_into`。 |
| `vitamins.get(character, id)` | 读取指定角色体内已吸收的单项维生素状态 | 返回 `CcbResult`，`value` 含 `amount`、`minimum`、`maximum`、`severity`（症状严重档位）、`daily_actual`、`daily_estimated`、`rate`。 |
| `vitamins.list(character, opts?)` | `opts` 支持 `offset`、`limit`、`query` | 分页列出该角色全身所有已注册维生素与毒素的实时快照。 |
| `vitamins.modify(character, id, delta)` / `set(character, id, amount)` | 增减或直接设定体内已吸收含量（自动按 `minimum..maximum` 钳制） | 返回 `CcbResult`。若想读写刚吃下去尚未消化的**胃内维生素**，请调 `needs.get_gut_vitamin` / `modify_gut_vitamin`。 |
| `vitamins.reset_daily(character, id)` | 清零该项维生素当天的摄入统计账本 | 返回 `CcbResult`，适合体检终端或代谢重置药剂。 |

## 成瘾类型、渴求与戒断控制

当你的 Mod 引入新型兴奋剂、镇静剂或超凡魔药时，可以用 `ccb.content.AddictionType`（或在 `.data.lua` 中调用 `ccb.content.define_addiction_type`）定义专属成瘾类型，甚至挂载自定义 Lua 戒断发作回调；运行期则通过 `ccb.services.addictions` 查询渴求状态、增加暴露强度或彻底戒除毒瘾。

下面先定义一个带自定义戒断发作策略的成瘾类型，再编写一支能平复渴求并逐步削减成瘾深度的脱敏药剂：

```lua
local ccb = require("ccb")
-- 注册戒断发作回调；返回布尔值表示本轮是否产生了可感知的发作效果
ccb.runtime.handler("cleanwater_stim_withdrawal_tick", function(payload)
    if not payload.character or not payload.character:is_valid() then return false end
    -- 成瘾强度越高，戒断发作时额外扣除的专注力越多
    ccb.services.needs.modify(payload.character, { focus = -(payload.intensity * 2) })
    return true
end)
-- 在内容注册期创建成瘾类型（默认平复期 1800 回合）并绑定上面的发作回调
local stim_add = ccb.content.AddictionType {
    id = "add_cleanwater_neurostim",
    name = "神经兴奋剂戒断",
    type_name = "神经兴奋剂",
    description = "剧烈偏头痛与注意力涣散让你迫切渴望下一支神经兴奋剂。",
    sated_turns = 1800,
    satisfying_effects = { "stim" },
}
stim_add:tick_policy("cleanwater_stim_withdrawal_tick")
ccb.content.add(stim_add)
```

在运行期使用 `ccb.services.addictions` 检查角色是否正处于戒断期（`withdrawing`）并实施干预：

```lua
local ccb = require("ccb")
ccb.runtime.handler("cleanwater_cure_neurostim_craving", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local add_id = ccb.services.types.id("addiction", "add_cleanwater_neurostim")
    local st = ccb.services.addictions.get(actor, add_id)
    if not st.ok or not st.value.present then
        context:message("你体内没有任何神经兴奋剂依赖症状。", "info")
        return 0
    end
    -- 若成瘾较浅（强度 <= 3）直接彻底根除；否则将强度减 2 并给予 3600 回合平复期
    if st.value.intensity <= 3 then
        ccb.services.addictions.remove(actor, add_id)
        context:message("脱敏疗程结束，你彻底摆脱了兴奋剂成瘾！", "good")
    else
        ccb.services.addictions.set(actor, add_id, { intensity = st.value.intensity - 2, sated = 3600 })
        context:message("戒断手抖暂时平息，成瘾深度明显减轻。", "good")
    end
    return 1
end)
```

`ccb.services.addictions` 完整接口速查：

| 函数签名 | 参数说明 | 返回结构与实战说明 |
| --- | --- | --- |
| `addictions.definitions(opts?)` / `definition(id)` | `opts` 支持 `offset`、`limit`、`query`；`id` 为 `GameId<addiction>` | 直接返回已注册成瘾类型定义快照，用于图鉴或自动医疗舱列表展示。 |
| `addictions.list(character, opts?)` | 枚举角色身上当前存在的所有成瘾条目 | 返回 `CcbResult`，`value.items` 按成瘾 ID 字典序排列。 |
| `addictions.get(character, id)` | 查询单项成瘾实时状态 | `value` 含 `present`、`intensity`、`active`（达到最低生效阈值）、`minimum_active_intensity`、`maximum_intensity`、`sated`（`TimeDuration?`）及布尔值 `withdrawing`（当 `sated < 0` 回合时为 `true`，代表正发作渴求）。 |
| `addictions.expose(character, id, strength)` | `strength` 为 `0..100000` 暴露强度 | 按角色原生体质与成瘾抗性投骰累积成瘾，无需自己硬算概率。 |
| `addictions.set(character, id, adjustments)` | `{ intensity?, sated? }` | 精确改写目标成瘾强度等级或平复剩余滴答数。 |
| `addictions.remove(character, id)` | 移除指定成瘾 | 立即根除该项成瘾，安全无副作用。 |
| `addictions.run_effect(character, id)` | 立即执行一次戒断发作效果 | 适合噩梦事件或精神攻击强制诱发一次戒断症状。 |

## 肢体血量、流血感染骨折与具体伤口

最后来到生存医疗最硬核的环节：按身体部位精准诊断并救治角色。正如开篇所述，完整的战地外科脚本通常会把**具体具名伤口**（`ccb.services.wounds`）、**肢体血量与骨折**（`ccb.services.characters`）以及**流血/咬伤/感染/包扎/消毒状态**（`ccb.services.effects`）结合起来使用。

### 自定义具体伤口与处置方案

如果你想为游戏加入“化学灼伤水疱”、“弹片嵌留”这类拥有独立疼痛区间、肢体动作惩罚、恶化转化概率和专属拔除手术的具体伤口，可在加载期组合使用 `ccb.content.Wound` 与 `ccb.content.WoundFix`：

```lua
local ccb = require("ccb")
-- 定义一种可由切割伤害诱发、降低手臂操作评分的具体伤口，单部位最多叠加 2 处
local shrapnel = ccb.content.Wound {
    id = "wound_cleanwater_alloy_shrapnel",
    name = ccb.content.text("合金弹片嵌留"),
    plural_name = "合金弹片嵌留",
    description = ccb.content.text("锋利的金属碎屑卡在肌肉浅层，每次发力都会带来刺痛。"),
    pain_min = 6, pain_max = 14,
    -- 自然愈合周期 14400..28800 回合（4..8 小时），受击伤害 8..40 时可触发
    healing_min_turns = 14400, healing_max_turns = 28800,
    damage_min = 8, damage_max = 40, per_part_limit = 2,
}
shrapnel:damage_type("cut"):limb_score("manip", 0.15):require_body_part_type("arm")
ccb.content.add(shrapnel)
```

有了伤口定义，紧接着用 `ccb.content.WoundFix` 注册配套的拔除手术方案（还可链式调用 `:requires(req_id, count)` 绑定消毒耗材包、`:proficiency` 绑定外科专长、`:adds` 转化为缝合术后伤口）：

```lua
local ccb = require("ccb")
-- 定义外科镊子取片处置方案：要求急救 2 级，耗时 120 回合，手术过程轻微损耗 2 点部位血量
local fix = ccb.content.WoundFix {
    id = "wound_fix_extract_alloy_shrapnel",
    name = ccb.content.text("夹出嵌留合金弹片"),
    description = ccb.content.text("用精细止血钳夹出碎屑并冲洗创口。"),
    success_message = ccb.content.text("你稳稳夹出了肌肉里的合金残片。"),
    duration_turns = 120,
    health_delta = -2,
}
fix:skill("firstaid", 2):removes("wound_cleanwater_alloy_shrapnel")
ccb.content.add(fix)
```

### 运行时具体伤口读写与热伤快照

在运行期回调中，`ccb.services.wounds` 负责读取精确部位上的伤口实例列表、增删伤口并自动重算角色感知疼痛，还提供一套专用于环境热灼伤或受击回溯的快照槽接口：

```lua
local ccb = require("ccb")

ccb.runtime.handler("cleanwater_autodoc_extract_wounds", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then
        return 0
    end
    local left_arm = ccb.services.types.id("body_part", "arm_l")
    local shrapnel_id = ccb.services.types.id("wound", "wound_cleanwater_alloy_shrapnel")
    -- 先查看左臂当前所有具体伤口及其愈合进度（0..1）
    local snap = ccb.services.wounds.snapshot(actor, left_arm)
    if snap.ok and #snap.value > 0 then
        -- 精确移除左臂上所有该类弹片伤口，引擎会自动同步刷新角色的感知疼痛值
        local rem = ccb.services.wounds.remove(actor, left_arm, shrapnel_id)
        if rem.ok and rem.value.changed then
            context:message("医疗舱机械臂成功从左臂取出了所有合金弹片！", "good")
            return 1
        end
    end
    return 0
end)
```

`ccb.services.wounds` 全部函数与安全边界说明：

| 函数签名 | 参数与回退策略 | 返回结构与用途 |
| --- | --- | --- |
| `wounds.snapshot(character, body_part)` | `body_part` 为 `GameId<body_part>`（精确匹配角色当前解剖部位，**不做邻近部位回退**） | `value` 为 `CcbPlatformWoundSnapshot[]`，每项含 `id`、`base_pain`、`current_pain`、`healing_time`、`healing_progress`、`healing_fraction`（`0..1`）。 |
| `wounds.count(character, wound, body_part?)` | `wound` 为 `GameId<wound>`；省略 `body_part` 时统计全身总数 | `value` 为匹配的伤口实例整数个数。 |
| `wounds.add(character, body_part, wound)` | 精确部位添加或加重一处伤口，严格遵守 `per_part_limit` | `value` 为 `{ changed, before, after }`；成功变更后会立即重算角色的感知疼痛派生状态。 |
| `wounds.remove(character, body_part, wound)` / `remove_all_parts(character, wound, body_part?)` | `remove` 清空指定部位上的该伤口；`remove_all_parts` 省略部位时一键清空全身该伤口 | `remove` 返回 `{ changed, before, after }`；`remove_all_parts` 返回布尔值表示是否有伤口被移除，并自动同步热伤痛觉。 |
| `wounds.add_unbounded(char, part, wound)` / `remove_all_direct(char, part, wound)` | 允许原生次优部位回退、绕过单部位上限且**不触发**痛觉同步的底层直写接口 | 仅在需要复刻特定底层迁移行为时使用；常规医疗脚本优先用上面的 `add` 与 `remove`。 |
| `wounds.save_thermal_snapshot(char, slot, include_hp?)` / `restore_thermal_snapshot(char, slot, opts?)` | `slot` 为命名槽字符串，`include_hp` 同时记录肢体血量基线 | 保存并回滚热灼伤与肢体血量状态（如防护力场抵消高温脉冲）；另有 `record_last_damage` 与 `revert_last_damage` 用于记录并撤销单次脚本伤害。 |

### 肢体血量、止血消毒与骨折夹板

当制作全自动手术床、纳米修复喷雾或剧情截肢/重伤机关时，将 `ccb.services.characters` 的分部位血量接口与 `ccb.services.effects` 的部位医疗效果组合起来，就能一步到位处理流血、丧尸咬伤、深部感染、包扎、消毒与骨折：

```lua
local ccb = require("ccb")
ccb.runtime.handler("cleanwater_trauma_pod_treat_limb", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local types = ccb.services.types
    local leg = types.id("body_part", "leg_l")
    -- 清除左腿的流血、咬伤与深部感染，并挂上持续 300 回合的已包扎与已消毒保护
    for _, bad in ipairs({ "bleed", "bite", "infected" }) do
        ccb.services.effects.remove(actor, types.id("effect", bad), leg)
    end
    local dur = ccb.services.time.duration(300, "turn")
    ccb.services.effects.add(actor, types.id("effect", "bandaged"), dur, { body_part = leg, intensity = 3 })
    ccb.services.effects.add(actor, types.id("effect", "disinfected"), dur, { body_part = leg, intensity = 2 })
    -- 检查左腿是否骨折（当前血量归 0）：若是则直接赋 10 点接骨，否则常规治疗 25 点
    local hp_res = ccb.services.characters.hp(actor, leg)
    if hp_res.ok and hp_res.value <= 0 then
        ccb.services.characters.set_hp(actor, leg, 10)
    else
        ccb.services.characters.heal(actor, leg, 25)
    end
    return 1
end)
```

肢体血量、部位伤害与常见医疗状态速查：

- **读取与改写单肢体血量（`ccb.services.characters`）**：
    - 查血量：`characters.hp(character, body_part)` 与 `characters.hp_max(character, body_part)` 读取单部位当前/最大血量；`characters.hp_group(character, "ALL" | "ALL_MAJOR" | "ALL_MINOR")` 读取主干或四肢总血量；`characters.pick_body_part(character, { wounded = true })` 可无弹窗随机挑出一个受伤主部位。
    - 治疗与扣血：`characters.heal(character, body_part, amount)`（`1..10000`，自动按上限截断并返回实际回复量 `healed`）与全身治疗 `characters.heal_all(character, amount)`；对指定部位造成护甲结算伤害用 `characters.damage(character, types.id("damage_type", "cut"), 12, { body_part = leg })`，全身扣血用 `characters.hurt_all(character, amount)`。
    - 骨折判定与直接接骨：非致命四肢（左右臂、左右腿）`hp` 降至 `0` 时即处于**骨折**状态，常规休息不会自然涨血，玩家必须穿戴覆盖该部位且带有 `"SPLINT"` 标志的护甲（夹板）才能随时间缓慢接骨；而在高阶手术舱脚本里，调用 `characters.set_hp(character, body_part, 10)` 可绕过常规治疗限制直接把血量拉回正数完成接骨。
- **五大原生部位医疗效果 ID（配合 `ccb.services.effects` 的 `body_part` 参数）**：
    - `"bleed"`：肢体流血（强度越高掉血与滴血地形越快，可用 `effects.adjust_intensity(actor, bleed_id, -2, part)` 减轻或 `remove` 彻底止血）。
    - `"bite"`：丧尸或野兽深咬伤，不及时用消毒剂清理会恶化转化为 `"infected"`。
    - `"infected"`：致命深部感染，持续发烧虚弱直至全身败血症，常规需抗生素或手术舱 `effects.remove` 拔除。
    - `"bandaged"` 与 `"disinfected"`：已包扎与已消毒状态，叠加在同一 `body_part` 上可显著倍增睡眠与休息期间的自然回血速率。

## 相关教程与字典卷

- 前置运行期脚本基础：[给游戏写逻辑](scripting-and-services.md) · 静态物品与多语言规范：[添加物品、配方与怪物](content-data-lua.md)
- 化学药剂合成与夹板护甲制作：[合成配方、拆解与建造](recipes-and-construction.md) · [护甲与储物口袋](armor-and-pockets.md)
- 状态效果、突变与生化插件进阶：[状态效果、突变与生化插件](effects-mutations-and-bionics.md)
- 配套 API 字典卷：[内容定义字典](../api/lua/v1/reference/content.md) · [角色、生理、技能与状态接口](../api/lua/v1/reference/services-characters.md) · [物品、背包、合成与交易接口](../api/lua/v1/reference/services-items.md)
