---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.spells-and-martial-arts
title: 法术系统、附魔与武术流派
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
- data/mods/Lua_First_Example/content/magic_and_spells.lua
source_symbols:
- Spell
- Enchantment
- CcbSpellsApi
- MartialArt
- CcbMartialArtsApi
source_queries: []
source_fingerprint: 9d782c68ee17ab8c90fb119460c1277077788a5f8845bbc533553d603126b7c9
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 6db77035902c1c4c9937c7b98570ac7b768dff01b088bd02c09c7f5496c81826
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/spells-and-martial-arts/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/spells-and-martial-arts/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/spells-and-martial-arts/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/spells-and-martial-arts/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/magic_and_spells.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/magic_and_spells.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.spells-and-martial-arts%29%3A+&body=Document+ID%3A+mods.spells-and-martial-arts%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 法术系统、附魔与武术流派

无论是奥术火球、消耗仿生电能的电磁脉冲、穿在身上就能反弹近战伤害的遗物护符，还是闪避反击行云流水的古武术，在 CCB 引擎底层都建立在一套高度互通的能力框架之上：**法术与魔法体系**负责主动释放与落点结算，**附魔**负责被动属性乘区与受击/周期触发，**武术流派与招式**则接管近战格挡、步法态势与特殊击退擒拿。

编写本章涉及的内容与脚本时，推荐同步查阅：[内容定义字典](../api/lua/v1/reference/content.md) · [战斗、怪物与法术服务](../api/lua/v1/reference/services-combat.md) · [角色、状态与进化服务](../api/lua/v1/reference/services-characters.md)。

## 超凡能力与近战格斗机制

在动手写第一条法术或拳法前，先理清这三套子系统的协同关系、加载分工与数值单位：

- **三者如何互相嵌套调用**：
    - **法术（`Spell`）**不仅能由玩家主动吟唱，还是附魔周期光环（`:every`）、附魔近战反击（`:hit_you` / `:hit_me`）、仿生插件激活效果（`Bionic:activation_spell`）以及物品激活（`Item:cast_spell`）的通用“技能载荷”。
    - **附魔（`Enchantment`）**可以同时挂在物品（`:passive_enchantment`）、突变特质（`enchantments`）、仿生插件（`Bionic:enchantment`）和状态效果（`EffectType:enchantment`）上，统一汇总角色的速度、四维、护甲减伤与环境发光发烟。
    - **武术与招式（`MartialArt` & `Technique`）**既能在 `.data.lua` 中用声明式态势增益（`static_buffs`、`onhit_buffs` 等）编写完整流派，也能挂载命名 Lua 回调在暴击、闪避、击杀或招式命中瞬间触发自定义脚本。
- **`.data.lua` 声明式定义与 `main.lua` 构建器的选型**：
    - 批量编写带 `copy_from` 继承链的法术库，或需要配置完整武术态势增益（`static_buffs` / `onmove_buffs` / `ondodge_buffs`）的流派时，优先放在开启了 `ordered_data_files = true` 的 `*.data.lua` 文件中，调用 `define_magic_type`、`define_spell`、`define_technique`、`define_martial_art` 与 `set_martial_art_handler`。
    - 少量紧密绑定运行时回调的法术、魔法体系和附魔，也可直接在 `main.lua` 中通过 `ccb.content.MagicType`、`Spell`、`Enchantment`、`Technique`、`MartialArt` 构建并交给 `ccb.content.add`（或覆盖同名的 `upsert_spell` / `upsert_enchantment`）提交。
- **关键时间与能量单位**：
    - 法术吟唱耗时 `base_casting_time` 以**原生行动点（moves）**为单位：角色速度为 `100` 时，`100` 行动点等于 `1` 标准回合（`1` 秒）。
    - 法术持续时间 `min_duration` / `max_duration` 同样采用**百分之一回合（行动点刻度）**：例如 `6000` 代表持续 `60` 回合（`1` 分钟）。
    - 只读求值回调限制：`MagicType` 的升级经验/失败率公式、`Enchantment` 的动态数值公式以及 `Technique:active_when` 条件判定均在**只读求值期**运行（甚至会在读档重建角色属性缓存时调用），严禁在里面刷怪或改背包；任何修改世界的操作都必须放进法术 `:lua_impact`、武术阶段回调或主动动作脚本中。

## 魔法体系与施法公式

如果你不想沿用原版默认魔力规则，而是想打造一套“消耗仿生电能或体力、按自定义平方根曲线升级、施法失败时冒出电火花”的全新超凡体系，可以先注册一个 `ccb.content.MagicType`（有序数据文件中对应 `ccb.content.define_magic_type`）：

```lua
local ccb = require("ccb")

-- 注册互为逆运算的升级经验曲线与施法失败反噬回调
ccb.runtime.handler("my_mod_cyber_lvl_for_xp", function(p)
    -- 每累计 100 * N^2 点经验升至第 N 级（必须返回非负等级）
    return math.floor(math.sqrt(math.max(0, p.experience or 0) / 100))
end)
ccb.runtime.handler("my_mod_cyber_xp_for_lvl", function(p)
    return (p.level or 0) * (p.level or 0) * 100
end)
ccb.runtime.handler("my_mod_cyber_backfire", function()
    ccb.services.message("神经回路过载，逸散的电弧灼痛了指尖！", "bad")
end)
```

接着创建 `MagicType` 构建器，绑定能量源、封魔标记与上述回调并提交：

```lua
local cyber = ccb.content.MagicType {
    id = "magic_my_cybermancy",
    energy = "mana",                    -- 消耗资源类型：mana / bionic / stamina / hp / vitamin / none
    energy_color = "c_light_cyan",      -- 界面能量数值显示颜色
    cannot_cast_message = "电磁静默力场阻断了你的神经协议！",
    failure_cost_fraction = 0.5,        -- 施法失败时仍扣除 50% 能量消耗
    failure_experience_fraction = 0.25, -- 施法失败时仍给予 25% 练习经验
}
-- 拥有 SILENT_AURA 标记时禁魔，并绑定经验升级对与失败副作用
cyber:cannot_cast_when("SILENT_AURA")
cyber:progression("my_mod_cyber_lvl_for_xp", "my_mod_cyber_xp_for_lvl")
cyber:on_failure("my_mod_cyber_backfire")
ccb.content.add(cyber)
```

`MagicType`（及 `define_magic_type`）的核心参数与回调契约：

- **能量池与施法限制**：
    - `energy`（`define_magic_type` 中为 `energy_source`）：可选 `'mana'`、`'stamina'`、`'bionic'`、`'hp'`、`'vitamin'` 或 `'none'`（默认 `'none'`）；选 `'vitamin'` 时必须同步指定 `vitamin = "<维生素ID>"`。
    - `max_book_level`：限制通过阅读法术书最高能把该体系法术练到几级（省略则不额外设限）。
    - `:cannot_cast_when(flag_id)`（`define_magic_type` 中为 `cannot_cast_flags`）：当施法者身上带有指定角色标记时禁止施放该体系法术，并提示 `cannot_cast_message`。
- **自定义公式回调**：
    - `:progression(level_for_exp_handler, exp_for_level_handler)`：必须成对提供且互为逆运算，分别接收 `{ magic_type_id, spell_id, phase, input, experience, caster }` 与 `{ ..., level, caster }` 并返回非负数值。
    - `:casting_experience(handler_id)`、`:failure_chance(handler_id)`（返回 `0..1` 之间的失败概率）、`:failure_cost(handler_id)`、`:failure_experience(handler_id)` 与失败副作用回调 `:on_failure(handler_id)`。

## 定义法术与落点回调

法术既可以使用引擎内置的高速原生效果（如范围伤害、治疗、召唤、地形转换、生成地面烟火场），也可以把每一格命中点交给 Lua 脚本自由发挥。

### 声明式法术与等级成长

在 `*.data.lua` 中使用 `ccb.content.define_spell` 定义一门随等级提升伤害、射程与爆炸半径，并在升满后自动领悟进阶法术的冲击波：

```lua
local ccb = require("ccb")

ccb.content.define_spell {
    id = "my_mod_arc_pulse",
    name = ccb.content.text("净水电弧脉冲"),
    description = ccb.content.text("向前方扇形区域释放高压电弧，麻痹并击伤敌群。"),
    magic_type = "magic_my_cybermancy",
    spell_class = "NONE",                  -- 学派特质 ID；填 "NONE" 表示无门派限制
    energy_source = "MANA",                -- 消耗魔力（亦可选 BIONIC / STAMINA / HP / NONE）
    shape = "cone", effect = "attack", damage_type = "electric",
    valid_targets = { "hostile", "ground" },
    difficulty = 4, max_level = 15,        -- 施法难度 4，最高可修习至 15 级
    min_damage = 12, damage_increment = 3.5, max_damage = 65,
    min_range = 4,   range_increment = 0.4,  max_range = 10,
    min_aoe = 2,     aoe_increment = 0.2,    max_aoe = 5,
    base_casting_time = 150, casting_time_increment = -4, final_casting_time = 90,
    base_energy_cost = 80,   energy_increment = -2,       final_energy_cost = 50,
    extra_spells = { { spell = "my_mod_arc_aftershock", self = false } },
    learned_spells = { { spell = "my_mod_thunder_lance", level = 10 } },
    flags = { "LOUD", "SOMATIC", "RANDOM_DAMAGE" },
}
```

`define_spell` 与 `ccb.content.Spell` 构建器的核心参数对照表：

| 字段（`Spell` 链式方法） | 默认值 / 单位 | 作用与成长规则 |
| --- | --- | --- |
| `shape` | `"line"` | 作用几何形状：`"blast"`（以目标格为中心的球/圆）、`"cone"`（扇形锥区）或 `"line"`（射线） |
| `effect` / `effect_data` | `"none"` | 原生法术动作，常用 `"attack"`（伤害/挂状态，`effect_data` 可填附加状态 ID）、`"recover_energy"`、`"spawn_item"`、`"summon"`、`"teleport_random"`、`"ter_transform"` |
| `valid_targets`（`:target(t)`） | 空数组（**必填**） | 允许命中的目标类别：`"self"`、`"ally"`、`"hostile"`、`"ground"`、`"item"`、`"vehicle"`、`"none"`；还可配 `targeted_species` / `ignored_species` / `affected_bodyparts` |
| `min_damage` / `damage_increment` / `max_damage` | `0` | `0` 级起始伤害、每升 `1` 级增量与封顶上限（治疗型 `"attack"` 可将伤害设为负数，或配合 `min_dot` / `min_pierce` 设置持续伤害与穿甲） |
| `min_range` / `range_increment` / `max_range` | `0`（地图格） | 施法射程成长曲线；对自身释放的法术保持 `0` 即可 |
| `min_aoe` / `aoe_increment` / `max_aoe` | `0`（格或角度） | `"blast"` 下为爆炸半径格数，`"cone"` 下为扇形张角，`"line"` 下为射线宽度 |
| `min_duration` / `duration_increment` / `max_duration` | `0`（`1/100` 回合） | 附加状态、召唤物或地面场的持续时长（`6000` = `60` 回合） |
| `base_casting_time` / `casting_time_increment` / `final_casting_time` | `0`（行动点） | 施法耗时曲线（`100` 行动点 ≈ `1` 秒；增量为负表示等级越高施法越快） |
| `base_energy_cost` / `energy_increment` / `final_energy_cost` | `0` | 每次施放消耗的能量值（魔力点数、体力值、生命值或仿生千焦/能量点） |
| `energy_source` / `magic_type` | 空 | 指定能量源（`"MANA"`、`"BIONIC"`、`"STAMINA"`、`"HP"`、`"NONE"`），或关联自定义 `magic_type` |
| `spell_class` / `skill` | `"NONE"` / `"spellcraft"` | `spell_class` 填门派特质 `Mutation` ID（习得时自动赋予该门派标记，无门派填 `"NONE"`） |
| `difficulty` / `max_level` | `0` | 影响施法失败率的难度等级与该法术的最高等级上限 |
| `extra_spells`（`Spell` 中为 `additional_spells` 或 `:extra_spell`） | 空数组 | 主法术结算后连带触发的衍生假法术列表 `{ spell, level?, max_level?, self?, trigger_once_in? }`（注意：CCB 不使用旧版 JSON 的 `extra_effects` 键名） |
| `learned_spells`（`:learn_spell(id, lvl)`） | 空数组 | 当本法术练到指定 `level` 时自动领悟的新法术（对应旧版 JSON 的 `learn_spells`） |
| `flags`（`:flag(id)`） | 空数组 | 常用标记：`"SILENT"`、`"LOUD"`、`"NO_HANDS"`、`"NO_LEGS"`、`"SOMATIC"`、`"VERBAL"`、`"CONCENTRATE"`、`"NO_FAIL"`、`"IGNORE_WALLS"`、`"RANDOM_DAMAGE"`、`"PERMANENT"` |

> 想制作让玩家阅读学习的法术卷轴或法术书？只需在定义物品时调用 `item:teach_spells({ "my_mod_arc_pulse" })`；想制作按下开关直接免失败瞬发法术的魔杖或手雷，则调用 `item:cast_spell({ spell = "my_mod_arc_pulse", level = 5, no_fail = true })`。

### 自定义法术落点脚本

当内置 `effect` 满足不了复杂机制（例如“命中敌人时吸取其体力反哺施法者”）时，在 `main.lua` 中使用 `ccb.content.Spell` 的 `:lua_impact(handler_id)`（或在 `define_spell` 中填 `impact_handler`），引擎就会对法术覆盖区域内的**每一个有效命中格**调用你的处理函数：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_siphon_impact", function(payload)
    -- payload 包含 caster、可选 target_creature、局部 target 坐标与当前法术 level
    local caster, victim = payload.caster, payload.target_creature
    if not caster or not caster:is_valid() then return end
    if victim and victim:is_valid() and victim ~= caster then
        -- 每命中一名有效目标，按法术等级为施法者回复体力
        ccb.services.needs.modify(caster, { stamina = 40 + (payload.level or 0) * 15 })
    end
end)

local siphon = ccb.content.Spell {
    id = "my_mod_stamina_siphon",
    name = ccb.content.text("生机虹吸"),
    description = ccb.content.text("抽取目标格生物的活力恢复自身体力。"),
    shape = "blast", energy_source = "MANA",
    base_energy_cost = 60, base_casting_time = 100,
    min_range = 6, max_range = 6, min_aoe = 1, max_aoe = 1, max_level = 10,
}
siphon:target("hostile"):lua_impact("my_mod_siphon_impact")
ccb.content.add(siphon)
```

除了逐格触发的 `:lua_impact`，若你只需要在整次施法结算时对中心落点跑**一次**回调，可改用 `:lua_effect(handler_id)`；若需要自定义施法前置条件与目标格过滤，还可链式绑定 `:caster_when(handler_id, fail_msg)` 与 `:target_when(handler_id, fail_msg)`。

## 被动加成与触发式附魔

`ccb.content.Enchantment` 是连接装备、特质、义体与法术的万能胶水。一个附魔包可以定义“生效穿戴位置（`has`）+ 激活条件（`condition`）”，并在满足条件时持续提供属性加减乘除、周期释放脉冲法术、在近战攻防瞬间触发反击法术，或者向四周散发烟雾微光粒子（`emitter`）：

```lua
local ccb = require("ccb")

local aegis = ccb.content.Enchantment {
    id = "ench_my_cleanwater_aegis",
    has = "WORN",                   -- 仅穿戴在身上时生效（可选 HELD / WIELD / WORN）
    condition = "ALWAYS",           -- 满足位置即常驻激活（可选 ALWAYS / ACTIVE / INACTIVE）
    emitter = "emit_glimmer",       -- 持续在角色脚下散发原生微光场（关联 Emission ID）
}
-- 属性修正：add 为固定加值，multiply 为倍率修正（0.10 代表提升 +10%）
aegis:value("STRENGTH", { add = 2 })
aegis:value("SPEED", { multiply = 0.10 })
aegis:value("ARMOR_ALL", { add = 3 })
-- 按伤害类型减免 20% 斩击受击伤害（multiply = -0.20）
aegis:incoming_damage("cut", { multiply = -0.20 })
-- 每隔 20 回合对穿戴者自身释放一次 1 级净化恢复法术
aegis:every(20, { spell = "my_mod_stamina_siphon", level = 1, self = true })
-- 近战命中敌人时 1/3 概率对敌人劈下电弧；被敌人击中时必定对自己触发护盾
aegis:hit_you({ spell = "my_mod_arc_pulse", level = 2, self = false, trigger_once_in = 3 })
aegis:hit_me({ spell = "my_mod_arc_pulse", level = 1, self = true, trigger_once_in = 1 })
ccb.content.add(aegis)
```

定义好附魔后，只需在物品上调 `item:passive_enchantment("ench_my_cleanwater_aegis")`（或在特质、义体、状态效果中引用该 ID）即可立即生效。`ccb.content.Enchantment` 的完整配置能力如下：

- **生效位置 `has` 与触发条件 `condition`**：
    - `has`：默认 `"HELD"`（只要在背包、手持或穿戴均生效），另有 `"WIELD"`（必须握在手中）和 `"WORN"`（必须穿戴在身上）。对挂载在突变、义体或状态效果上的附魔，位置条件自动视同满足。
    - `condition`：默认 `"ALWAYS"`；设为 `"ACTIVE"` 时仅在宿主物品（如开启的手电筒）、主动突变或开关义体处于**开启状态**时生效，`"INACTIVE"` 则相反。
    - 动态脚本条件 `:active_when(handler_id)`：自动将 `condition` 设为 `"DIALOG_CONDITION"`。若该判定需要在读档重建缓存（`world_ready` 之前）运行，请在构造表中通过 `load_character_inputs = { pain = true, effects = { ... }, environment = { outside = true } }` 预先声明所需的离线快照字段！
- **数值加值与乘区（`values` 数组或链式方法）**：
    - `:value(target, { add?, multiply?, add_handler?, multiply_handler? })`（或构造表 `values = { { value = "SPEED", add = 10 }, ... }`）：常用 `target` 包括四维（`"STRENGTH"`、`"DEXTERITY"`、`"PERCEPTION"`、`"INTELLIGENCE"`）、行动与负重（`"SPEED"`、`"ATTACK_SPEED"`、`"MOVE_COST"`、`"CARRY_WEIGHT"`）、超凡能量（`"MAX_MANA"`、`"REGEN_MANA"`、`"CASTING_TIME_MULTIPLIER"`、`"BIONIC_POWER"`、`"POWER_TRICKLE"`）以及全局护甲与生存（`"ARMOR_ALL"`、`"MAX_HP"`、`"MAX_STAMINA"`、`"REGEN_STAMINA"`、`"DODGE_CHANCE"`、`"MELEE_DAMAGE"`、`"NIGHT_VIS"`、`"CLIMATE_CONTROL_HEAT"`）。
    - 细分攻防与技能修正：`:incoming_damage(damage_type, options)`（护甲前受击伤修正）、`:post_armor_damage(damage_type, options)`（护甲吸收后受击伤修正）、`:melee_damage(damage_type, options)`（近战附加伤害）、`:skill(skill_id, options)`、`:encumbrance(bodypart, options)`、`:max_hp(bodypart, options)`、`:limb_score(score_id, options)`。
    - 自定义键值 `:custom(key, options)`：供脚本在运行期通过 `ccb.services.characters.enchantment_value(character, key, base?)` 汇总读取自定义词条（手动改动外部变量后可调 `characters.recalculate_enchantments(character)` 强制刷新缓存）。
- **周期脉冲、攻防反击与光环赋予**：
    - `:every(turns, fake_spell)`（构造表中为 `intermittent_effects = { { frequency_turns = N, spell = { ... } } }`；注意 CCB 不使用旧版 JSON 的 `intermittent_activation` 写法）：每隔 `turns` 回合触发一次假法术表 `{ spell, level?, max_level?, self?, trigger_once_in?, trigger_message?, npc_trigger_message? }`。
    - `:hit_you(fake_spell)`（`hit_you_effect`）与 `:hit_me(fake_spell)`（`hit_me_effect`）：分别在携带者近战击中目标或被近战击中时按 `1 / trigger_once_in` 概率释放法术（`self = true` 打自己，`self = false` 打对方）。
    - `emitter`：持续释放已注册的地面场发射器（`Emission`）；此外 `:effect(effect_id, intensity)` 可常驻维持状态效果，`:mutation(trait_id)` 可临时赋予特质，`:vision(options)` 可定制红外/生命感知等特殊视觉。

## 运行时法术与魔力控制

在运行期脚本中，`ccb.services.spells` 管理角色的法术书、等级经验与魔力池；而真正让角色或怪物通过脚本释放法术，则可按场景选用**即时触发施法**（`ccb.services.characters.cast_spell`）或**压入行动队列施法**（`ccb.services.spells.queue_cast`）：

```lua
local ccb = require("ccb")
local types = ccb.services.types

ccb.runtime.handler("my_mod_empower_and_cast", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local pulse_id = types.id("spell", "my_mod_arc_pulse")
    -- 未学会则无视前置直接传授至 3 级；已学会则追加 250 点熟练经验
    if not ccb.services.spells.knows(actor, pulse_id).value then
        ccb.services.spells.learn(actor, pulse_id, { force = true, level = 3 })
    else
        ccb.services.spells.gain_experience(actor, pulse_id, 250)
    end
    -- 查询当前魔力值；满 40 点则扣除 40 点并立即触发一次瞬发脉冲
    local mana = ccb.services.spells.mana(actor)
    if mana.ok and mana.value.current >= 40 then
        ccb.services.spells.modify_mana(actor, -40)
        ccb.services.characters.cast_spell(actor, pulse_id,
            { min_level = 3, hit_self = false, message = "护符共鸣，电弧顺着掌心炸开！" })
    end
    return 1
end, 1)
```

`ccb.services.spells` 与施法相关服务的完整功能清单：

- **学习、遗忘与查询法术书**：
    - `knows(character, spell_id)` / `can_learn(character, spell_id)`：返回 `CcbResult<boolean>`。
    - `learn(character, spell_id, { force?, level?, experience? })`：习得法术（`force = true` 可跳过门派冲突等前置限制）；`forget(character, spell_id)` 遗忘已知法术。
    - `get(character, spell_id)` / `list(character, { offset?, limit?, query? })`：读取角色当前已掌握法术的等级与经验快照；查静态注册定义则用 `definition(spell_id)` 与 `definitions(options?)`。
    - 学派统计：`count(character, school_trait_id?)` 统计已知法术数量，`school_level(character, school_trait_id)` 取该学派最高有效等级，`level_sum(character, school_trait_id?, min_level?)` 累加有效等级总和。
- **等级、经验与临时施法修正**：
    - 精确设值与累加：`set_level(character, spell_id, level)`（传负数会直接遗忘该法术，非负数可直接学会但不会自动附赠学派特质）、`gain_levels(character, spell_id, delta)`、`set_experience(character, spell_id, exp, native_assignment?)`（默认要求已学会且范围 `0..1000000000`）、`gain_experience(character, spell_id, amount)`，以及纯计算函数 `experience_for_level(spell_id, level)`。
    - 批量与动态偏移：`adjust_school_levels(character, school_id, delta)` 批量升降整系法术等级；`set_level_adjustment(character, amount, spell_id?)` 与 `set_school_level_adjustment(character, school_id, amount)` 设置等级补正；`adjust_casting(character, property, amount, filter_options?)` 可按单法术、学派或标记白名单临时微调 `'casting_time'`、`'damage'`、`'cost'`、`'aoe'`、`'range'`、`'difficulty'` 等 `11` 项施法参数！
- **魔力池读写**：
    - `mana(character)`：返回 `{ current, maximum }` 两个整数。
    - `set_mana(character, amount)` / `modify_mana(character, signed_delta)`：按常规边界设置或增减当前魔力；若需允许超出上限的超载魔力值，调用 `set_mana_raw(character, amount)`。
- **脚本触发施法的两种方式**：
    - **即时触发（推荐用于物品特效、被动触发与事件）**：`ccb.services.characters.cast_spell(character, spell_id, { min_level?, max_level?, hit_self?, target?, targeted?, message?, npc_message? })`（传明确 `target = TripointCoord` 可免交互定点轰炸，传 `targeted = true` 则拉起玩家选格瞄准器，二者互斥；怪物施法对应 `ccb.services.monsters.cast_spell`）。
    - **排入角色正式施法队列**：`ccb.services.spells.queue_cast(character, spell_id, target_coord)`，走完整的吟唱读条、能量扣除与失败判定（配合 `set_casting_ignore(character, true)` 可临时豁免静音/束缚等施法限制）。

## 武术流派与格斗招式

近战格斗由**招式（`Technique`）**与**流派（`MartialArt`）**两层组成：招式定义单次出招的暴击条件、击退眩晕、横扫范围或擒拿动作；流派则把一组招式、肢体格挡率、允许使用的武器类别与各种步伐/受击态势增益（Buff）打包成一套完整武学。

### 定义招式与流派态势增益

当流派包含多层叠加的移动、命中、闪避或击杀增益时，最推荐在 `*.data.lua` 中使用 `ccb.content.define_technique` 与 `ccb.content.define_martial_art` 一步到位声明：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中定义暴击触发的横扫击退招式：前方三格（wide）、1.3 倍钝击、击退 1 格并眩晕 2 回合
ccb.content.define_technique {
    id = "tec_my_tide_breaker",
    name = ccb.content.text("破浪崩拳"),
    messages = { "你借势轰出破浪崩拳，震飞了%s！", "<npcname>一记崩拳震退了%s！" },
    crit_tec = true,
    unarmed_allowed = true,
    melee_allowed = true,
    aoe = "wide",
    knockback_dist = 1,
    stun_dur = 2,
    down_dur = 1,
    mult_bonuses = { { stat = "damage", type = "bash", scale = 1.3 } },
}
```

接着在同一份 `*.data.lua` 中定义武术流派，挂载肢体格挡、兼容武器类别以及常驻、移动、命中、闪避、击杀等态势增益：

```lua
-- 开启手臂/腿部格挡，允许使用长棍与警棍，并配置常驻守势与闪避加速增益
ccb.content.define_martial_art {
    id = "style_my_cleanwater_flow",
    name = ccb.content.text("净水流战技"),
    description = ccb.content.text("讲究卸力化劲与借势反击的近身流派，徒手或持棍皆可施展。"),
    initiate = { "你沉肩敛息，摆出净水流架势。", "<npcname>摆出了沉稳的净水流架势。" },
    primary_skill = "unarmed", learn_difficulty = 5,
    arm_block = 2, leg_block = 4, arm_block_with_bio_armor_arms = true,
    weapon_category = { "QUARTERSTAVES", "BATONS" },
    techniques = { "tec_my_tide_breaker" },
    static_buffs = { {
        id = "buff_cw_static", name = "静水守势", description = "常驻 +2 命中与 +1 闪避次数。",
        unarmed_allowed = true, melee_allowed = true, bonus_dodges = 1,
        flat_bonuses = { { stat = "hit", scale = 2.0 } },
    } },
    ondodge_buffs = { {
        id = "buff_cw_dodge", name = "顺水推舟", description = "闪避后 2 回合内速度 +10。",
        unarmed_allowed = true, melee_allowed = true, buff_duration = 2, max_stacks = 2,
        flat_bonuses = { { stat = "speed", scale = 10.0 } },
    } },
}
```

招式与流派的全部常用配置维度梳理如下：

- **招式 `define_technique` / `ccb.content.Technique` 核心能力**：
    - **触发时机与解围**：`crit_tec`（仅暴击自动触发，与主动菜单激活互斥）、`crit_ok`（允许暴击时触发）、`defensive`、`dodge_counter`（闪避反击）、`block_counter`（格挡反击）、`grab_break`（挣脱擒抱）、`miss_recovery`（挥空耗时减半）、`disarms` / `take_weapon`（缴械/夺刃）、`side_switch`（绕背换位）、`wall_adjacent`（贴墙限定）、`reach_tec` / `reach_ok`（长柄远距刺击）。
    - **硬控、击退与范围（AoE）**：`down_dur`（击倒回合）、`stun_dur`（眩晕回合）、`knockback_dist`（击退格数）、`knockback_spread`（偏角随机度）、`knockback_follow`（跟步追击），以及 `aoe` 范围横扫形状（如 `"wide"` 前方三格横扫、`"impale"` 贯穿或 `"spin"` 周身旋风）。
    - **主动招式与空手擒拿**：设 `manual_activation = true` 可将招式放入玩家主动战技菜单，搭配 `cooldown_seconds`（`0..86400` 秒）或 `cooldown_turns`；进一步设置 `grapple_action = "hold" | "drag" | "throw"`（需配合 `strictly_unarmed = true`、`grapple_power`、`grapple_stamina` 与 `grapple_cooldown_turns`）即可实现锁喉压制、拖拽位移与过肩摔投！
    - **数值加成**：`define_technique` 支持按属性/技能缩放的 `flat_bonuses` 与 `mult_bonuses` 及命中附带状态 `effects`；`ccb.content.Technique` 构建器则提供 `:damage_multiplier(dmg_type, mult)`（`(0, 10]`）、`:move_cost_multiplier(mult)`、`:accuracy_bonus(bonus)`（`[-20, 20]`）、`:requires_skill(skill, lvl)`、`:weapon_category(cat)` 与把新招式直接塞进已有流派的 `:style(style_id)`。
- **流派 `define_martial_art` / `ccb.content.MartialArt` 核心能力**：
    - **格挡与武器门槛**：`arm_block` / `leg_block`（解锁肢体格挡的技能等级门槛，兼容义肢可开 `arm_block_with_bio_armor_arms` / `leg_block_with_bio_armor_legs`）、`prevent_weapon_blocking`，以及四种武器策略开关：`strictly_unarmed`（仅限纯徒手或指虎类）、`strictly_melee`（必须持白名单近战武器）、`allow_all_weapons`（任何武器与徒手皆可）、`force_unarmed`（即使手握非流派物品也强制用拳脚出招），外加 `weapons`（具体物品 ID 白名单）和 `weapon_category`（武器大类白名单）。
    - **11 类原生态势增益数组（`define_martial_art` 专属）**：`static_buffs`（常驻架势）、`onmove_buffs`（移动后）、`onpause_buffs`（原地等待蓄力）、`onhit_buffs`（命中后）、`onattack_buffs`（挥击后）、`ondodge_buffs`（闪避后）、`onblock_buffs`（格挡后）、`ongethit_buffs`（受击后）、`onmiss_buffs`（挥空后）、`oncrit_buffs`（暴击后）与 `onkill_buffs`（击杀后）。每个 Buff 均可独立配置 `buff_duration`、`max_stacks`、`bonus_dodges`、`free_dodges`、`bonus_blocks`、`quiet`、`stealthy`、`flat_bonuses` 与 `mult_bonuses`。
    - **习得途径**：除了 `:autolearn(skill_id, level)` 达标自动领悟，还可在定义书籍物品时设置 `item:book({ martial_art = "style_my_cleanwater_flow", ... }):martial_arts_manual()` 制作武学秘籍。

### 流派阶段与招式触发回调

当你想在武术动作发生时联动自定义脚本（例如击杀敌人瞬间回复魔力，或者只在雨天户外才解锁某记杀招）时，CCB 提供了完整的双向命名回调钩子。

> **命名空间注意**：为 `.data.lua` 中已加载流派绑定阶段回调的函数位于 `ccb.content.set_martial_art_handler(style_id, phase, handler_id)`（在 `main.lua` 构建器对象上则是 `style:on(phase, handler_id)`），而回调函数本体照常注册在 `ccb.runtime.handler` 上！

```lua
local ccb = require("ccb")

-- 注册流派“击杀”阶段回调（收到 CcbMartialArtPhaseContext）与招式命中回调
ccb.runtime.handler("my_mod_flow_on_kill", function(ctx)
    if ctx.character and ctx.character:is_valid() then
        ccb.services.needs.modify(ctx.character, { stamina = 80 })
    end
end)
ccb.runtime.handler("my_mod_palm_on_apply", function(ctx)
    -- ctx 为 CcbTechniqueApplicationContext：命中有效目标时追加 2 回合眩晕
    if ctx.target and ctx.target:is_valid() then
        ccb.services.effects.add(ctx.target, ccb.services.types.id("effect", "stunned"),
            ccb.services.time.duration(2, "turns"))
    end
end)
-- 使用构建器创建招式与流派，通过 :on_apply 与 :on 直接挂载命名回调
local palm = ccb.content.Technique { id = "tec_my_pulse_palm", name = "净水震脉掌" }
palm:requires_skill("unarmed", 3):on_apply("my_mod_palm_on_apply")
local style = ccb.content.MartialArt { id = "style_my_pulse", name = "震脉劲" }
style:technique("tec_my_pulse_palm"):on("kill", "my_mod_flow_on_kill")
ccb.content.add(palm)
ccb.content.add(style)
```

若流派本身是在 `*.data.lua` 中用 `define_martial_art` 定义的（或者你想给原版流派如 `"style_karate"` 挂载自定义阶段逻辑），只需在 `.data.lua` 的该流派定义之后写一行：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中为已加载的流派绑定生命周期阶段回调（原生阶段结算后自动触发）
ccb.content.set_martial_art_handler("style_my_cleanwater_flow", "kill", "my_mod_flow_on_kill")
```

全部可用的流派与招式回调挂载点一览：

- **流派 11 个阶段（`:on(phase, handler_id)` / `ccb.content.set_martial_art_handler`）**：`phase` 支持 `"static"`、`"move"`、`"pause"`、`"hit"`、`"attack"`、`"dodge"`、`"block"`、`"gethit"`、`"miss"`、`"crit"` 与 `"kill"`，回调收到 `{ martial_art_id, phase, character }`。
- **招式条件与结算钩子**：
    - 激活可用性判定：`Technique:active_when(handler_id)` 收到只读 `CcbTechniqueConditionPayload`（含角色体力、行动点、武器、坐骑、姿态及可选目标快照 `target`）并返回布尔值；`define_technique` 的 `when` 字段则收到攻防体型力量对比 `CcbTechniqueCombatContext` 并返回布尔值。
    - 命中后效果：`:on_apply(handler_id)`（或 `define_technique` 的 `on_apply`）在每次连击结算完原生效果后触发，收到 `{ technique_id, attacker, target, repeat_index, repeat_count, total_damage, weapon_id }`。
    - 高级动态规划：主动招式还支持动态计算冷却秒数的 `:cooldown_duration(handler_id)`、骑乘冲锋倍率 `:charge_damage(handler_id)`、自定义擒拿消耗与摔投伤害的 `grapple_plan`，以及对相邻空地/门窗施展破障步法的 `position_plan`。

## 运行时切换流派与校验武器

在运行期脚本中，`ccb.services.martial_arts` 负责传授或移除流派、切换当前激活架势、设置“保持空手”，以及检查某把武器是否兼容指定流派：

```lua
local ccb = require("ccb")
local types = ccb.services.types

ccb.runtime.handler("my_mod_adopt_and_check_style", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then return 0 end
    local style_id = types.id("martial_art", "style_my_cleanwater_flow")
    -- 先传授流派再切换（select 要求角色已学会该流派，否则抛出参数异常）
    if ccb.services.martial_arts.learn(actor, style_id).ok then
        ccb.services.martial_arts.select(actor, style_id)
        ccb.services.martial_arts.set_hands_free(actor, true)
    end
    -- 读取流派静态定义快照，核验某件武器 ID 是否在允许武器清单内
    local def = ccb.services.martial_arts.definition(style_id)
    local staff_ok = def.allow_all_weapons
    for _, item_id in ipairs(def.weapons.items) do
        if item_id.value == "q_staff" then staff_ok = true end
    end
    context:message("已切换至" .. def.name .. "，长棍许可：" .. tostring(staff_ok), "info")
    return 1
end, 1)
```

`ccb.services.martial_arts` 核心函数与注意事项：

| 函数签名 | 核心用途与常见坑点 |
| --- | --- |
| `learn(character, style_id)` | 让角色学会指定 `GameId<martial_art>`，返回 `{ changed, before, after }`（或 `{ changed, known }`） |
| `select(character, style_id)` | 切换当前激活架势并刷新常驻态势效果；**调用前必须确保角色已学会该流派**（先调 `learn` 或检查 `get(...).value.known`） |
| `current(character)` / `get(character, style_id)` | 读取当前选中或指定流派的角色状态快照（含 `id`、`name`、`known`、`selected`、`strictly_unarmed`、`strictly_melee`、`allow_all_weapons`、`force_unarmed`、`keep_hands_free`） |
| `list(character, { offset?, limit?, teachable_only? })` | 分页列出角色当前已掌握的全部武术流派状态 |
| `remove(character, style_id)` / `forget(character, style_id)` | 遗忘指定流派并清理关联态势（注意原版保底的 `"style_none"` 与 `"style_kicks"` 不可移除） |
| `set_hands_free(character, keep_hands_free)` | 开关徒手流派常用的“拾取物品时自动收进背包以保持双手空出”开关 |
| `trigger(character, trigger_name)` | 手动触发一次原生流派事件（如 `'onmove'`、`'onpause'`、`'onhit'`） |
| `definition(style_id)` / `definitions(options?)` | 读取流派静态规则快照，包含允许的具体武器分页 `def.weapons.items`（`GameId<item>[]`）、允许的武器类别分页 `def.weapon_categories.items`（`GameId<weapon_category>[]`）、流派招式列表 `def.techniques.items` 以及 `allow_all_weapons` / `force_unarmed` / `strictly_melee`，非常适合在脚本中判断武器兼容性 |
| `technique_state(character, tec_id)` | 无副作用地查询角色此刻能否发动某记主动招式，返回 `{ available, reason, base_cooldown_seconds, remaining_seconds }`；查招式静态描述则用 `technique_definition(tec_id)`、`technique_name(raw_id)` 与 `technique_description(raw_id)` |

## 延伸阅读与接口字典

打通法术、附魔与武术流派后，你可以将它们与武器锻造、状态突变和战斗事件钩子组合出极具深度的流派玩法：

- **相邻专题教程**：
    - [状态效果、突变与仿生插件](effects-mutations-and-bionics.md)：将本章的 `Enchantment` 与 `Spell` 挂载到多层状态效果、进化特质和开关义体上。
    - [近战武器、枪械与弹药](weapons-guns-and-ammo.md)：为自定义刀剑长柄武器配置 `weapon_categories`、`techniques` 与弹药命中法术 `AmmoEffect:spell`。
    - [护甲、服装与储物口袋](armor-and-pockets.md)：通过 `:passive_enchantment` 与 `:cast_spell` 打造穿戴生效的遗物防具与主动护符。
    - [给游戏写逻辑](scripting-and-services.md) · [原生钩子与游戏事件](native-hooks-and-events.md)：结合 `on_creature_melee_attacked` 等同步战斗钩子编写更精细的伤害结算。
- **API 参考字典对应分卷**：
    - [内容定义字典](../api/lua/v1/reference/content.md)：`MagicType`、`Spell`、`define_spell`、`Enchantment`、`Technique`、`define_technique`、`MartialArt`、`define_martial_art` 与 `set_martial_art_handler` 全参数表。
    - [战斗、怪物与法术服务](../api/lua/v1/reference/services-combat.md)：`ccb.services.spells`、`ccb.services.martial_arts` 与 `ccb.services.monsters.cast_spell` 完整函数卡片。
    - [角色、状态与进化服务](../api/lua/v1/reference/services-characters.md)：`ccb.services.characters.cast_spell`、`enchantment_value` 与 `recalculate_enchantments` 说明。

