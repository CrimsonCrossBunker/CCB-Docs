---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.effects-mutations-and-bionics
title: 状态效果、突变与仿生插件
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
- data/mods/Lua_First_Example/content/mutations_and_traits.lua
source_symbols:
- EffectType
- CcbEffectsApi
- Mutation
- CcbMutationsApi
- CcbBionicsApi
source_queries: []
source_fingerprint: 66f3dc35413a03e48bfd8cfb9d251d79d0ababff9774d8604f26cb4ad8af1c05
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b0e4c227e2c7812c7c725d2d016555b02d357200c44532eadc75be2300e0e4cb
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/effects-mutations-and-bionics/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/effects-mutations-and-bionics/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/effects-mutations-and-bionics/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/effects-mutations-and-bionics/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/mutations_and_traits.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/mutations_and_traits.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.effects-mutations-and-bionics%29%3A+&body=Document+ID%3A+mods.effects-mutations-and-bionics%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 状态效果、突变与仿生插件

在大灾变的生存循环里，角色身上的能力与异常状态由三套互补的子系统共同驱动：按回合衰减的**状态效果**、改写生理构造的**突变与特质**，以及共享体内电容池的**仿生插件**。

动手编写前，建议把对应的参考手册放在手边随时检索：[内容定义字典](../api/lua/v1/reference/content.md) · [角色、状态与进化服务](../api/lua/v1/reference/services-characters.md) · [返回值契约与排错](../api/lua/v1/reference/services-contracts.md)。

## 三套角色状态机制

初学者最容易纠结的问题是：“我想给玩家加一个新能力，该做成状态效果、特质还是仿生插件？”对照引擎底层的数据模型，三者的边界非常清晰：

| 维度 | 状态效果 | 突变与特质 | 仿生插件 |
| --- | --- | --- | --- |
| **挂载对象** | 任意生物 `Creature`（主角、NPC 与怪物均可） | 仅角色 `Character`（主角与 NPC） | 仅角色 `Character`（主角与 NPC） |
| **作用粒度** | 全身或单个身体部位（如左臂流血、躯干绷带） | 角色全局特质集合，支持互斥分组与进化树 | 独立安装实例（每个实例拥有唯一整数 `uid`） |
| **生命周期** | 随时间倒计时或按刻度逐级衰减 | 持久保留，可通过诱变剂进化或净化剂洗除 | 经手术或脚本安装，消耗毫焦/千焦电能或燃料 |
| **加载期注册** | `ccb.content.EffectType` | `Mutation` / `define_mutation` / `MutationCategory` / `MutationType` | `ccb.content.Bionic` + `define_item` 安装包 |
| **运行期服务** | `ccb.services.effects` | `ccb.services.mutations` | `ccb.services.bionics` |

编写这三套系统时，需要遵守四条全平台通用的底层规则：

- **静态注册与运行期读写严格分离**：所有 `ccb.content.*` 构建器与 `.data.lua` 中的 `define_*` 函数只能在 Mod 加载阶段调用，并由引擎做原子事务校验——哪怕只有一个引用的附魔或前置特质 ID 拼写错误，当前 Mod 暂存的全部定义都会干净回滚，不会污染原版注册表。而 `ccb.services.*` 只能在 `world_ready` 之后的命名 `ccb.runtime.handler` 回调中调用。
- **句柄与类型化 ID 校验**：运行期操作实体前务必检查 `handle:is_valid()`；所有服务参数中的效果、身体部位、特质与义体代号都通过 `ccb.services.types.id(kind, value)` 构造强类型 `GameId`，并在修改后检查返回信封 `res.ok`。
- **精确数值单位**：状态效果的静态时长与衰减周期以**回合**（`turns`，`1` 标准回合 = `1` 秒）为单位，运行期传入 `ccb.services.time.duration(n, unit)`；仿生插件的静态能耗统一使用**毫焦**（`millijoule`，`1,000,000 mJ = 1 kJ`），运行期电能读写则通过 `ccb.services.units.new("energy", value, unit)` 在 `"millijoule"`、`"joule"` 与 `"kilojoule"` 之间无损换算。
- **从传统 JSON 迁移的字段命名提醒**：CCB Lua 构建器统一采用语义完整的英文全称（例如用 `maximum_intensity` 而非 `max_intensity`，用 `intensity_decay_step` 而非 `int_decay_step`，用 `activation_energy_millijoules` 而非 `act_cost`），切勿照搬旧版 JSON 缩写键名。

## 定义状态效果

无论是喝下药剂后的限时亢奋、肢体中毒流血，还是怪物光环叠加的麻痹，都通过 `ccb.content.EffectType` 构建并交给 `ccb.content.add`（或允许按加载顺序覆盖同名效果的 `ccb.content.upsert_effect_type`）注册。

### 强度叠层与属性修正

下面的示例在 `main.lua`（或其引入的模块）中注册了一个最高 `3` 层、每 `30` 回合自动退化 `1` 层的肾上腺镇痛状态，同时提升移动速度与力量并压制疼痛：

```lua
local ccb = require("ccb")

-- 定义最高 3 层的增益效果：第 1 层的名称与简介直接写在构造表中
local stim = ccb.content.EffectType {
    id = "my_mod_combat_surge",
    name = ccb.content.text("肾上腺激增 I"),
    description = ccb.content.text("心跳加速，痛觉迟钝。"),
    rating = "good",
    maximum_intensity = 3,          -- 叠层上限（默认 1）
    intensity_add_value = 1,        -- 重复施加时每次叠加 1 层
    intensity_decay_tick = 30,      -- 每 30 回合（30 秒）触发一次强度衰减
    intensity_decay_step = -1,      -- 每次衰减降低 1 层（原生默认值为 -1）
    maximum_duration_turns = 300,   -- 最长持续 300 回合（5 分钟）
}
-- 按顺序追加第 2 层与第 3 层的显示名称和提示消息
stim:name(ccb.content.text("肾上腺激增 II")):name(ccb.content.text("肾上腺激增 III"))
stim:apply_message(ccb.content.text("一股热流涌向四肢！"), "good")
-- 1 层提供 +10 速度，每多 1 层额外 +5 速度（3 层共 +20）
stim:modifier("speed", "amount", { base = 10, per_intensity = 5 })
stim:modifier("strength", "amount", { base = 1, per_intensity = 1 })
ccb.content.add(stim)
```

`ccb.content.EffectType` 构造表常用字段与默认值如下：

| 字段 | 类型 | 默认值与说明 |
| --- | --- | --- |
| `id` | `string` | **必填**。全局唯一的状态效果代号 |
| `name` / `description` | `string \| LocalizedText` | 第 `1` 层强度的名称与描述；第 `2..N` 层通过链式调用 `:name(...)` 与 `:description(...)` 依次追加 |
| `speed_name` | `string \| LocalizedText` | 角色属性面板“速度构成”列表中显示的来源标签 |
| `rating` | `'neutral' \| 'good' \| 'bad' \| 'mixed'` | 默认 `'neutral'`；决定提示消息颜色与正负面状态归类 |
| `apply_message` / `remove_message` | `string \| LocalizedText` | 挂上效果与效果消失时在日志栏打印的单条玩家提示 |
| `maximum_intensity` | `integer` | 默认 `1`；允许叠加的最大强度层数（正整数） |
| `maximum_effective_intensity` | `integer` | 默认 `0`（不额外封顶）；限制实际参与属性加成计算的层数上限 |
| `maximum_duration_turns` | `integer` | 默认 `31536000`（`1` 年回合数）；单次或叠加后的最大剩余回合数 |
| `duration_add_percent` | `integer` | 默认 `100`；重复施加同种效果时，新持续时间按多少百分比累加到旧时长上 |
| `intensity_add_value` | `integer` | 默认 `0`；重复施加时额外增加的强度层数 |
| `intensity_duration_turns` | `integer` | 默认 `0`；设为正数时，由剩余总时长按该步长自动折算当前强度 |
| `intensity_decay_tick` | `integer` | 默认 `0`（不按固定刻度掉层）；每隔多少回合执行一次强度步进 |
| `intensity_decay_step` | `integer` | 默认 `-1`（每次掉 `1` 层）；可设为正数实现随时间恶化的潜伏感染 |
| `intensity_decay_removes` | `boolean` | 默认 `false`；设为 `true` 时，强度掉到 `1` 层以下会直接移除整个效果 |
| `main_parts_only` | `boolean` | 默认 `false`；设为 `true` 时，按部位施加会自动归并到主肢体（如手掌归并到手臂） |
| `pain_sizing` / `hurt_sizing` | `boolean` | 默认 `false`；是否按受影响生物的体型缩放疼痛与直接伤害 |
| `show_in_info` / `show_intensity` | `boolean` | `show_in_info` 默认 `false`（是否在角色详情展示），`show_intensity` 默认 `true` |

链式属性修正 `:modifier(kind, action, options)` 的参数规则：

- `kind`：支持四维与速度（`'strength'`、`'dexterity'`、`'intelligence'`、`'perception'`、`'speed'`）、战斗与恢复（`'dodge'`、`'hit'`、`'bash'`、`'cut'`、`'stamina'`、`'healing'`、`'healing_head'`、`'healing_torso'`）、生理指标（`'pain'`、`'hurt'`、`'painkiller'`、`'sleepiness'`、`'hunger'`、`'thirst'`、`'focus'`、`'radiation'`、`'stimulant'`、`'health'`、`'cough'`、`'vomiting'`）。
- `action`：四维属性、速度与治疗量固定填 `'amount'`；疼痛、伤害、咳嗽与呕吐等周期触发项还支持 `'minimum'`、`'maximum'`、`'tick'`（触发间隔回合）、`'chance_numerator'` 与 `'chance_denominator'`。
- `options`（`EffectModifierOptions`）：包含 `base`（第 `1` 层基础值，默认 `0`）、`per_intensity`（第 `2` 层起每层的递增值，默认 `0`），以及目标拥有抗性时生效的 `resisted_base` 和 `resisted_per_intensity`。

### 免疫抗性与互斥驱散

除了直接加减属性，状态效果还能在原生结算阶段自动驱散冲突效果、拦截后续异常或绑定被动附魔：

```lua
local ccb = require("ccb")

local antidote = ccb.content.EffectType {
    id = "my_mod_purifier_shield",
    name = ccb.content.text("净水抗毒屏障"),
    description = ccb.content.text("纳米中和剂正在血液中循环，清除并阻断毒素。"),
    rating = "good",
    show_in_info = true,
}
-- 生效期间自动驱散已有的中毒状态，并阻挡新的中毒与感染判定
antidote:removes_effect("poison")
antidote:blocks_effect("poison"):blocks_optional_effect("fungus")
-- 赋予原生抗性标记，并关联一个同事务内定义的被动附魔
antidote:flag("EFFECT_IMPEDING_IMMUNE")
ccb.content.add(antidote)
```

`EffectTypeDefinition` 的关联、抗性与进阶链式方法汇总：

- **驱散与拦截**：
    - `:removes_effect(id)` / `:removes_optional_effect(id)`：效果生效期间自动移除指定的其他效果；跨可选 Mod 的效果 ID 请用 `*_optional_effect`，目标 Mod 未启用时会自动跳过而不报错。
    - `:blocks_effect(id)` / `:blocks_optional_effect(id)`：在该效果持续期间，阻止目标挂上被拦截的效果。
- **抗性与免疫来源**：
    - `:resist_trait(trait_id)` / `:resist_effect(effect_id)` / `:resist_optional_effect(effect_id)`：当受影响生物拥有指定特质或状态时，效果自动切入“被抵抗（resisted）”数值分支。
    - `:immune_character_flag(flag_id)` / `:immune_bodypart_flag(flag_id)`：拥有对应角色标记或肢体标记（例如机械义肢的免疫流血标记）时彻底免疫此效果。
- **消息序列与扩展联动**：
    - `:apply_message(text, rating)` / `:decay_message(text, rating)`：按强度 `1..N` 逐层配置挂上或退化时的彩色提示（优先级高于构造表里的单条 `apply_message`）；`:miss_message(text, weight)` 可为负面状态添加近战挥空原因。
    - `:enchantment(enchantment_id)`：挂载[附魔章节](spells-and-martial-arts.md)中的完整附魔包；`:limb_score(score_id, options)` 按比例缩放肢体评分；`:vitamin(vitamin_id, options)` 按周期增减体内维生素含量；`:on_hit_effect_duration(effect_id, multiplier, same_body_part?)` 缩放受击附加效果的持续时间。
    - 若需要微调当前 Mod 稍早前暂存的效果，可调用 `ccb.content.edit_effect_type(id)` 取回构建句柄继续追加配置。

## 运行时读写状态效果

进入游戏世界后，`ccb.services.effects` 可对任何存活生物（主角、NPC 或怪物）施加、查询、调层和清除效果。使用时尤其要注意**全身效果**与**分部位效果**的查询差异：

```lua
local ccb = require("ccb")
local types = ccb.services.types

ccb.runtime.handler("my_mod_apply_limb_treatment", function(context)
    local actor = context.character
    -- 任何运行期回调先校验生物句柄依然存活，防止跨帧失效
    if not actor or not actor:is_valid() then return 0 end
    local surge_id = types.id("effect", "my_mod_combat_surge")
    local bleed_id, left_arm = types.id("effect", "bleed"), types.id("body_part", "arm_l")
    -- 施加全身增益：持续 90 回合（1.5 分钟），初始直接挂到 2 层强度
    if ccb.services.effects.add(actor, surge_id,
        ccb.services.time.duration(90, "turns"), { intensity = 2 }).ok then
        -- 读取全身快照，查看实际结算后的强度与剩余回合数
        local snap = ccb.services.effects.get(actor, surge_id)
        if snap.ok then context:message("剩余回合：" .. snap.value.duration.turns, "good") end
    end
    -- 若左臂正在流血，则仅清除左臂上的流血实例，不影响其他部位
    if ccb.services.effects.has(actor, bleed_id, left_arm).value then
        ccb.services.effects.remove(actor, bleed_id, left_arm)
    end
    return 1
end, 1)
```

`ccb.services.effects` 全部核心函数的行为边界与部位语义如下：

| 函数签名 | 部位与参数规则 | 返回值（均包裹于 `CcbResult`） |
| --- | --- | --- |
| `add(creature, effect, duration, options?)` | `duration` 为 `TimeDuration`（传 `0` 或负数也会先挂上并在下次原生结算时过期）；`options` 支持 `body_part`（省略表示全身）、`intensity`（默认 `0` 走原生叠层规则）、`permanent`（默认 `false`）、`force`（默认 `false`，设为 `true` 无视免疫强行施加） | 成功挂上或刷新后 `ok = true` |
| `has(creature, effect, body_part?, intensity?)` | **省略 `body_part` 时匹配任意部位或全身**（`bp_null` 语义）；传入 `intensity` 时要求当前层数 ≥ 该阈值 | `value` 为 `boolean` |
| `exact_intensity(creature, effect, body_part?)` | 精确读取某个具体部位的层数；**省略 `body_part` 时仅查全身效果**（不会误匹配到左臂上的同名效果） | `value` 为整数层数，未挂上时为 `nil` |
| `get(creature, effect, body_part?)` | 读取独立快照 `CcbEffectSnapshot`，含 `intensity`、`effective_intensity`、`duration`（通过 `.turns` 或 `:value("seconds")` 取数值）、`permanent`、`body_part` 等 | 存在时 `ok = true, value = 快照`；**不存在时返回 `ok = false` 且 `error.code == "not_found"`** |
| `update(creature, effect, options)` | 原地更新已有效果的 `duration`、`intensity`、`permanent`、`body_part` 或 `force` | 修改后的状态结果 |
| `adjust_intensity(creature, effect, delta, body_part?)` | 按有符号整数 `delta`（如 `+1` 或 `-1`）增减指定效果的当前层数 | 调整后的结果 |
| `remove(creature, effect, body_part?)` | 传入 `body_part` 仅移除该肢体上的实例；**省略 `body_part` 会一次性清除全身所有部位的同名效果** | `value` 为 `boolean`（是否实际移除了至少一个实例） |
| `remove_with_pain_delta(character, effect, delta, options?)` | 在同一个痛觉反应域内移除效果并同步增减 `delta` 点疼痛（仅限 `Character`；`options` 支持 `body_part` 与 `exact_base`） | `value` 为 `boolean` |
| `list(creature, limit?)` | 分页枚举该生物当前生效的全部状态快照 | `value` 为分页表（含 `items`、`total`） |

## 定义突变树与进化阈值

相比临时状态效果，突变（`Mutation`）会长期改变角色的解剖结构、饮食习性、天生护甲甚至主动技能。在 CCB 中，你既可以在 `main.lua` 用链式构建器 `ccb.content.Mutation` 拼装带脚本回调的特质，也可以在有序 `.data.lua` 文件中调用 `ccb.content.define_mutation` 利用 `copy_from` 批量编写庞大进化树。

### 互斥分组、路线与阈值特质

设计一条完整的进化路线通常由三个构件组成：

1. **互斥槽位 `MutationType`**：比如“皮肤表层”槽位。凡是归入同一个 `MutationType` 的多个特质天生互斥，进化出新皮肤时会自动顶掉旧皮肤。
2. **进化类别 `MutationCategory`**：定义诱变剂路线名称、饮用诱变剂时的提示语、关联的诱变剂维生素 ID、冲击阈值的最低维生素需求（默认 `2200`）以及对应的**阈值特质 ID**（`threshold_mutation`）。
3. **进化阈值特质**：CCB **没有**单独的 `MutationThreshold` 类——阈值本身就是一个把 `threshold = true`、`valid = false`（禁止普通随机诱变直接抽中）和 `purifiable = false`（突破后不可被净化剂洗掉）打开的 `Mutation`！只要在 `MutationCategory` 的 `threshold_mutation` 里指向它的 `id`，后续的深层特质就能把该阈值列为前置门槛：

```lua
local ccb = require("ccb")

-- 注册“皮肤改造”互斥分组，防止鳞片与甲壳同时留在身上
ccb.content.add(ccb.content.MutationType { id = "MY_DERMAL_SLOT" })
-- 注册阈值标记特质：threshold=true 声明突破分水岭，valid=false 禁止普通随机抽中
ccb.content.add(ccb.content.Mutation {
    id = "THRESH_CLEANWATER",
    name = ccb.content.text("净水共生体"),
    description = ccb.content.text("你的细胞已彻底适应高纯度纳米共生结构。"),
    points = 1, threshold = true, valid = false, purifiable = false,
})
-- 注册进化路线并绑定阈值特质 ID，冲击阈值至少需要 2200 单位诱变维生素
ccb.content.add(ccb.content.MutationCategory {
    id = "CLEANWATER_CAT",
    name = ccb.content.text("净水进化"),
    threshold_mutation = "THRESH_CLEANWATER",
    threshold_minimum = 2200,
    mutagen_message = ccb.content.text("清冽的凉意顺着血管蔓延全身。"),
    memorial_message = "突破了人类与净水共生体的界限。",
})
```

### 主动特质、天生长甲与天生攻击

有了类别与阈值，我们再来定义一个带前置条件（`prereq`）、突破要求（`threshold_requirement`）、冲突消除（`cancel`）、后续进化指向（`lead_to`）以及主动开关回调的深层突变：

```lua
local ccb = require("ccb")

local carapace = ccb.content.Mutation {
    id = "MY_NANO_CARAPACE",
    name = ccb.content.text("活性晶格甲壳"),
    description = ccb.content.text("皮肤表面覆满半透明晶格，可消耗体力激发硬化脉冲。"),
    points = 4,                        -- 创角点数评估（正面为正，负面为负）
    visibility = 5, ugliness = 2,      -- 外观显眼度与怪异度（影响 NPC 反应）
    purifiable = true,                 -- 允许被净化剂洗除（默认 true）
    active = true, activation_cost = 15,
    consumes_stamina = true,           -- 消耗体力（亦可选 consumes_kcal / consumes_mana）
    cooldown_turns = 30,               -- 主动激活冷却 30 回合
    activation_stays_on = true,        -- 开启后保持常驻激活态，直至再次关闭
    on_activate = "my_mod_carapace_on",
}
-- 绑定所属路线、互斥分组、前置特质、阈值门槛、互斥旧特质与下一阶进化方向
carapace:relationship("category", "CLEANWATER_CAT"):relationship("type", "MY_DERMAL_SLOT")
carapace:relationship("prereq", "THICKSKIN"):relationship("threshold_requirement", "THRESH_CLEANWATER")
carapace:relationship("cancel", "FLIMSY"):relationship("lead_to", "MY_APEX_SHELL")
```

接着在同一构建句柄上叠加分部位天生护甲、内置护甲物品、被动附魔以及 `1/10` 概率触发的近战尖刺追击，最后提交注册：

```lua
-- 为躯干直接提供 6 点斩击与 4 点钝击天生抗性，并关联内置护甲与被动附魔
carapace:armor("torso", "cut", 6.0):armor("torso", "bash", 4.0)
carapace:relationship("integrated_armor", "integrated_chitin_armguard")
carapace:relationship("enchantment", "ench_my_cleanwater_aegis")
-- 近战时每 10 次攻击有 1 次概率用躯干晶刺追加 8 点刺击伤害
carapace:attack {
    player_message = ccb.content.text("你的甲壳晶刺狠狠扎进了%s！"),
    npc_message = ccb.content.text("<npcname>的甲壳晶刺扎伤了%s！"),
    body_part = "torso", chance = 10,
    base_damage = { { damage_type = "stab", amount = 8 } },
}
ccb.content.add(carapace)
```

`ccb.content.Mutation`（以及有序数据文件 `ccb.content.define_mutation`）的核心能力面对照：

- **基础点数与获取范围**：
    - `points`（默认 `0`）、`vitamin_cost`（诱变消耗维生素，默认 `100`）、`visibility`（默认 `0`）、`ugliness`（默认 `0`）。
    - `starting_trait`（默认 `false`，创角可选）、`purifiable`（默认 `true`）、`valid`（默认 `true`，允许诱变池抽取）、`threshold`（默认 `false`）、`profession`（默认 `false`，职业专属背景特质）。
- **进化树连线（`Mutation:relationship(kind, id)` 或 `define_mutation` 同义数组字段）**：
    - 前置与门槛：`"prereq"`（对应 `prerequisites` 第一组前置，满足其一即可）、`"prereq2"`（`secondary_prerequisites` 第二组前置，需同时满足一组 1 和一组 2）、`"threshold_requirement"`（`threshold_requirements` 要求的阈值特质）。
    - 互斥与演进：`"type"`（`types` 互斥槽位）、`"cancel"`（`cancels` 获得时自动顶掉的冲突特质）、`"replace_with"`（`replacements`）、`"lead_to"`（`additions` 解锁的下一阶特质）、`"category"`（`categories` 所属进化路线）。
- **主动激活与资源消耗**：
    - `active = true` 开启主动能力；配合 `starts_active`、`activation_cost`、`cooldown_turns`（`define_mutation` 中为 `cooldown`）与 `consumes_kcal` / `consumes_thirst` / `consumes_sleepiness` / `consumes_mana` / `consumes_stamina`。
    - 脚本回调：`on_activate` 与 `on_deactivate` 接收 `MutationActivationPayload`（含 `payload.character` 与 `payload.mutation`）；在 `Mutation` 构建器中若想让 `on_activate` 执行完后特质保持开启状态，需设 `activation_stays_on = true`（在 `define_mutation` 中对应 `activation_setup_only = true`，且额外支持周期回调 `on_process`）。
    - 衍生动作：还可通过 `spawn_item`（激活生成物品）、`ranged_mutation`（激活发射远程变形武器）或 `:transform({ target = "...", message = "...", active = true, moves = 100 })` 实现形态切换。
- **身体护甲、内置装备、天生攻击与附魔**：
    - `:armor(bodypart, damage_type, amount)`：直接为身体部位叠加原生抗性；若想套用一件完整护甲物品的覆盖层与口袋规则，使用 `:relationship("integrated_armor", item_id)`（或 `integrated_armor = { ... }`），并可配 `destroys_gear` / `restricts_gear` 处理穿戴冲突。
    - `:attack({ player_message = ..., npc_message = ..., body_part = ..., chance = 8, base_damage = ... })`（或 `attacks = { ... }`）：近战时按 `1/chance` 概率触发爪击、尾扫或尖牙追击。
    - `:relationship("enchantment", enchantment_id)`（或 `enchantments = { ... }`）：直接复用附魔系统的属性乘区、受击反伤与环境光环；`:integer_value("bionic_slot_bonus", bodypart, slots)` 还能增减部位的义体槽位上限。

## 运行时操控突变与特质

在事件、对话或物品脚本中，`ccb.services.mutations` 提供了从“直接赋予固定特质”到“模拟喝下某系诱变剂自然进化”的全套接口：

```lua
local ccb = require("ccb")
local types = ccb.services.types

ccb.runtime.handler("my_mod_trigger_cleanwater_evolution", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local cat_id = types.id("mutation_category", "CLEANWATER_CAT")
    local thresh_id, shell_id = types.id("mutation", "THRESH_CLEANWATER"), types.id("mutation", "MY_NANO_CARAPACE")
    -- 统计角色在净水路线中已拥有的特质数（owned_only 必须显式传 true）
    local count_res = ccb.services.mutations.category_count(actor, cat_id, "ALL", true)
    if ccb.services.mutations.has(actor, thresh_id).value then
        -- 已突破阈值：缺甲壳则直接赋予，随后将其切换到激活状态
        if not ccb.services.mutations.has(actor, shell_id).value then
            ccb.services.mutations.grant(actor, shell_id)
        end
        ccb.services.mutations.set_active(actor, shell_id, true)
    elseif count_res.ok then
        -- 未突破阈值：沿净水路线执行一次自然诱变（use_vitamins=false 免扣体内维生素）
        ccb.services.mutations.mutate_category(actor, cat_id, false)
    end
    return 1
end, 1)
```

`ccb.services.mutations` 常用方法速查与易错点：

- **查询特质、类别进度与阈值状态**：
    - `has(character, mutation_id)`：检查是否拥有指定特质（**判断角色是否已突破某系进化阈值，同样是传该系的阈值特质 `GameId` 调 `has`**）。若只需按裸字符串快速查缓存，可用 `has_id_text(character, raw_str)`。
    - `get(character, mutation_id)` / `list(character, { offset?, limit?, query? })`：读取单个或全部已生效特质的独立状态快照（含当前激活态与外观变体 `variant`）。
    - `category_count(character, category_id, count_type?, owned_only?)`：`count_type` 支持 `"POSITIVE"`、`"NEGATIVE"`、`"ALL"`（默认 `"ALL"`）。**切记：`owned_only` 默认是 `false`（统计该类别在注册表里的总定义数），想查角色身上已持有多少个该系特质必须显式传 `true`！**
    - `is_purifiable(character, mutation_id)` / `set_purifiable(character, mutation_id, bool)`：读写该角色身上某特质的动态可净化覆盖标记（不会突破静态定义本身的不可净化限制）。
- **直接赋予与移除（适合固定奖励或剧情洗点）**：
    - `grant(character, mutation_id, variant?)`：赋予永久特质并触发获得事件，**不会**自动清除同 `MutationType` 的旧特质；已拥有时返回错误码 `"already_present"`。
    - `replace(character, mutation_id, variant?)`：先清掉所有共享互斥 `MutationType` 的冲突特质，再静默写入目标特质。
    - `remove(character, mutation_id)`：按永久特质语义移除并同步触发失去特质事件（若目标并非永久特质则返回 `"not_permanent"`）；静默擦除可用 `erase(character, mutation_id)`。
    - 批量清理：`remove_category(character, category_id)` 一键移除某条进化路线下的全部特质；`remove_type(character, type_string)` 按互斥分组名清空对应槽位特质。
- **按进化树规则自然诱变（适合药剂与辐射事件）**：
    - `mutate_category(character, category_id?, use_vitamins?, true_random?)`：按指定路线的权重和前置树随机进化一步；**注意 `use_vitamins` 默认为 `true`**，如果角色体内没有攒够对应的诱变维生素会直接无事发生，剧情强制进化请传 `false`！
    - `mutate_towards(character, mutation_id, category_id?, use_vitamins?)`：自动顺着前置链条朝目标特质推进一级（缺前置先补前置，前置齐备再上目标）。
    - `mutate(character, true_random_chance?, use_vitamins?)`：触发全局随机诱变。
- **开关主动特质**：
    - `set_active(character, mutation_id, active, retrigger?)`：把已拥有的主动永久特质切换为开启（`true`）或关闭（`false`）；默认幂等，若已是目标状态则跳过，只有 `retrigger = true` 时才会重复扣费并重跑回调。底层强制触发一次原生开关动作则用 `invoke_activation(character, mutation_id, active)`。

## 定义仿生插件与安装物

与突变不同，一套可在游戏世界中搜刮并躺上自动手术台（Autodoc）安装的仿生插件（CBM），在数据上由**“安装后的体内能力定义”**与**“手术前的无菌模块物品”**两半配对组成。

### 义体能力与能耗参数

体内能力通过 `ccb.content.Bionic` 构建。所有电能字段统一以**毫焦（`millijoule`，简称 `mJ`）**为整数单位：`1 J = 1,000 mJ`，`1 kJ = 1,000,000 mJ`。下面我们定义一个既扩容 `50 kJ` 体内电容、又支持燃烧乙醇发电或开关开启环境防护的复合义体：

```lua
local ccb = require("ccb")

local filter_cbm = ccb.content.Bionic {
    id = "bio_my_cleanwater_core",
    name = ccb.content.text("净水微聚变滤芯"),
    description = ccb.content.text("植入胸腔的微型供电与血液过滤核心，启动时维持全身防毒。"),
    capacity_energy_millijoules = 50000000,    -- 提供 50 kJ（50,000,000 mJ）电容上限
    activation_energy_millijoules = 2000000,   -- 每次按下开关消耗 2 kJ 启动电能
    over_time_energy_millijoules = 500000,     -- 开启期间每个计费周期消耗 0.5 kJ
    charge_time_turns = 10,                    -- 每 10 回合结算一次维持能耗或燃料发电
    fuel_options = { "chem_ethanol" },         -- 支持消耗体内乙醇燃料桶发电
    fuel_efficiency = 0.45,                    -- 主动燃料转电能效率 45%
    canceled_mutations = { "ASTHMA" },         -- 安装成功时自动治愈冲突的哮喘特质
    included_bionics = { "bio_purifier_sub" }, -- 附带自动一并安装的子插件 ID
}
-- 占用躯干 4 个义体槽位，并在开启期间赋予角色防毒气标记
filter_cbm:occupies("torso", 4):flag("BIONIC_TOGGLED", "always")
ccb.content.add(filter_cbm)
```

`ccb.content.Bionic` 关键字段、链式方法与被动/主动判定规则：

| 字段或链式方法 | 默认值 / 单位 | 用途与避坑说明 |
| --- | --- | --- |
| `capacity_energy_millijoules` | `0`（毫焦） | 为角色增加的体内电能上限（`100,000,000` 即 `100 kJ`） |
| `activation_energy_millijoules` | `0`（毫焦） | 激活瞬间扣除的电能（对应旧版 JSON 的 `act_cost`）；另有 `deactivation_energy_millijoules` 与触发式 `trigger_energy_millijoules` |
| `over_time_energy_millijoules` | `0`（毫焦） | 持续开启期间每个周期扣除的维持电能（对应旧版 JSON 的 `power_cost`） |
| `charge_time_turns` | `0`（回合） | 维持扣电或燃料发电的结算间隔回合数（对应旧版 JSON 的 `time`） |
| **被动义体 vs 可开关义体** | 自动推导 | 不带 `"BIONIC_TOGGLED"` / `"BIONIC_WEAPON"` 标记、无开关能耗、无 `toggled_pseudo_items` 且无 `activation_spell` 的义体即为**常驻被动义体**；反之会出现在玩家的义体开关菜单中（可配 `activated_on_install = true` 安装即开启） |
| `fuel_options` / `:fuel(mat_id)` | 空数组 | 可转化为电能的燃料材质 ID；配合 `fuel_efficiency`、`passive_fuel_efficiency`、`is_remote_fueled` 与产热开关 `exothermic_power_gen` |
| `canceled_mutations` / `:cancel_mutation(id)` | 空数组 | 手术安装该义体时**自动清除**的突变特质 |
| `mutation_conflicts` / `:conflict_mutation(id)` | 空数组 | 身上存在这些特质时**禁止安装**该义体；另有拆卸时补发特质的 `give_mutation_on_removal` |
| `included_bionics` / `:include_bionic(id)` | 空数组 | 安装父义体时免槽位一并安装的子功能模块（子模块自身需设 `included = true`） |
| `occupied_bodyparts` / `:occupies(bp, slots)` | 空数组 | 占用指定身体部位的义体槽位数（当开启部位槽位限制规则时生效） |
| `:armor(bp, dmg_type, amount)` | 无 | 提供义体皮下护甲；另可用 `:environment_protection(bp, amount)` 与 `:encumbers(bp, amount)` |
| `:enchantment(id)` / `:passive_item(id)` / `:toggled_item(id)` | 无 | 挂载被动附魔、常驻伪物品工具，或开启时生成的内置工具/武器（武器型义体还可设 `fake_weapon`） |
| `:flag(flag_id, state)` | `"always"` | `state` 可选 `"always"`（常驻）、`"active"`（仅开启时赋予角色）或 `"inactive"`（仅关闭时赋予） |
| `upgraded_bionic` / `:available_upgrade(id)` | 空 | 声明该义体是哪款旧型号的升级版，以及它后续可升级为哪些新型号 |

### 配套无菌安装物品

仅有 `Bionic` 定义时，你已经可以通过脚本直接把义体装进角色体内；若希望玩家能在实验室搜到对应的无菌 CBM 盒并去手术台安装，只需在 `.data.lua` 中补一条与该义体同 `id` 的 `ccb.content.define_item` 记录，并填好 `bionic` 子表：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中定义与 bio_my_cleanwater_core 同 ID 的实物 CBM 包装盒
ccb.content.define_item {
    id = "bio_my_cleanwater_core",
    copy_from = "bionic_general",
    name = ccb.content.plural_text("净水微聚变滤芯 CBM", "净水微聚变滤芯 CBM"),
    description = ccb.content.text("密封在无菌包装内的胸腔义体模块，需通过自动手术台植入。"),
    price = "4500 USD",
    survival_price = "1200 USD",
    bionic = {
        difficulty = 6,   -- 手术安装难度等级（影响医疗/电子学成功率）
        upgrade = false,  -- 是否属于覆盖旧型号的升级组件
    },
}
```

## 运行时管理义体与电能

在运行期回调中，`ccb.services.bionics` 负责查询体内电容池、增减千焦/毫焦电能、免手术安装或拆卸义体，以及按实例 `uid` 远程开关和配置单个义体：

```lua
local ccb = require("ccb")
local types, units = ccb.services.types, ccb.services.units

ccb.runtime.handler("my_mod_boost_and_activate_cbm", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local cbm_id, uid = types.id("bionic", "bio_my_cleanwater_core"), nil
    -- 若尚未安装该义体，直接植入并从返回快照中取出唯一整数 uid
    if not ccb.services.bionics.has(actor, cbm_id).value then
        local inst = ccb.services.bionics.install(actor, cbm_id)
        if inst.ok then uid = inst.value.uid end
    end
    -- 读取电容摘要，注入 25 kJ（25,000,000 mJ）电能并按上限封顶后写回
    local sum = ccb.services.bionics.summary(actor)
    if sum.ok and sum.value.has_capacity then
        local target = sum.value.power + units.new("energy", 25, "kilojoule")
        if target > sum.value.maximum_power then target = sum.value.maximum_power end
        ccb.services.bionics.set_power(actor, target)
    end
    if uid then ccb.services.bionics.activate(actor, uid) end
    return 1
end, 1)
```

使用 `ccb.services.bionics` 时请掌握以下接口分工与关键细节：

- **读取与改写体内电能（`UnitValue` 换算）**：
    - `summary(character)`：无需遍历实例列表即可一步拿到 `{ installed_count, has_capacity, power, maximum_power }`。其中 `power` 与 `maximum_power` 是能量单位对象 `UnitValue`：调 `sum.value.power:value("kilojoule")` 可读出千焦浮点数，调 `:value("millijoule")` 或 `:value("joule")` 可读出毫焦/焦耳，且直接支持 `+`、`-`、`<`、`==` 运算！
    - `set_power(character, energy_unit_value)`：将角色当前储电直接设为目标 `UnitValue`（必须用 `ccb.services.units.new("energy", 数值, "kilojoule" | "joule" | "millijoule")` 构造，不可直接传裸数字）。
- **安装与卸载的两套粒度**：
    - 按实例精确控制：`install(character, bionic_id)` 校验重复限制并返回新实例快照（含 `uid`）；`list(character, limit?)` 与 `get(character, uid)` 查看已安装实例（含 `uid`、`id`、`active`、`activatable`、`powered`、`included`、`auto_shutdown`）；`remove(character, uid)` 卸载指定 `uid` 的实例（注意：`included = true` 的附属子义体不能单独卸载，必须卸载其父义体的 `uid`）。
    - 按类型快捷增删：`has(character, bionic_id)` 判断是否装有某型号；`grant(character, bionic_id)` 与 `remove_type(character, bionic_id)` 按原生玩法规则直接赋予或移除第一个匹配的型号实例。
    - 随机补齐未拥有能力：若想从一组候选突变、法术、配方或义体池中随机抽取一项角色尚未拥有的能力赋予他，还可调用 `ccb.services.progression.grant_random_missing(character, "bionic", { id1, id2, ... })`（同样支持 `"mutation"`、`"spell"` 与 `"recipe"`）。
- **开关、节能配置与机械义肢维修**：
    - `activate(character, uid)` / `deactivate(character, uid)`：**入参是具体实例的整数 `uid` 而非 `GameId`**！若只知道型号 ID，先调 `bionics.list(character)` 找到对应条目的 `item.uid`。
    - `configure(character, uid, { auto_shutdown?, safe_fuel_threshold?, show_sprite? })`：脚本化调整义体的低电量自动关机、安全燃料余量百分比与外观贴图显示。
    - `quote_limb_repairs(character)` 与 `repair_limbs(character)`：查询并执行受损仿生义肢的修复。
- **拦截手术与监听状态变化事件**：若想在玩家躺上手术台或尝试安装 CBM 前做前置拦截（例如要求先完成某项支线任务才能植入禁忌义体），只需订阅 `ccb.runtime.on("game:befor_installs_cbm", handler_id)` 并在回调里 `return false` 即可无损取消手术；而在特质或义体发生增删后刷新自定义缓存，则可监听 `ccb.runtime.on("character_conditions_changed", handler_id)`（详见[原生钩子与游戏事件](native-hooks-and-events.md)）。

## 延伸阅读与接口字典

掌握了状态效果、突变与仿生插件后，你可以继续探索相邻的角色战斗与超凡能力章节，或直接查阅完整参数字典：

- **相邻专题教程**：
    - [法术系统、附魔与武术流派](spells-and-martial-arts.md)：为状态效果、突变与义体编写配套的被动属性附魔、受击反伤光环、自定义法术与近战武术。
    - [食物、药物与伤口护理](food-medicine-and-wounds.md)：把自定义状态效果与维生素接入药品、绷带、成瘾品和肢体创伤系统。
    - [护甲、服装与储物口袋](armor-and-pockets.md)：设计可作为突变 `integrated_armor` 内置护甲的防护部件。
    - [给游戏写逻辑](scripting-and-services.md) · [原生钩子与游戏事件](native-hooks-and-events.md)：深入掌握 `ccb.tasks` 定时脉冲与 `game:befor_installs_cbm` 等生命周期事件。
- **API 参考字典对应分卷**：
    - [内容定义字典](../api/lua/v1/reference/content.md)：`EffectType`、`Mutation`、`MutationCategory`、`MutationType`、`Bionic` 与 `define_mutation` 全字段签名。
    - [角色、状态与进化服务](../api/lua/v1/reference/services-characters.md)：`ccb.services.effects`、`ccb.services.mutations`、`ccb.services.bionics` 与 `ccb.services.progression` 完整函数卡片。
    - [时间、弹窗与通用工具](../api/lua/v1/reference/services-utility.md)：`ccb.services.types`、`ccb.services.time` 与 `ccb.services.units` 能量/时长单位换算手册。

