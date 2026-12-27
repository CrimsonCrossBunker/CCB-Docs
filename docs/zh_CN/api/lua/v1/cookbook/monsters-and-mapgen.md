---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.monsters-and-mapgen
title: 做怪物、掉落和地图
language: zh_CN
status: active
doc_type: how-to
audiences:
- mod-author
- api-user
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/content/monsters_and_ai.lua
- data/mods/Lua_First_Example/content/environment_and_emissions.lua
- data/mods/dda/exodii_crash_mapgen.lua
source_symbols:
- define_monster
- define_monster_attack
- extend_item_group
- add_nested_mapgen
source_queries:
- on_postprocess
- spawns
- ScriptMapgenContext
source_fingerprint: 1794317f08f3005114749f31945c7b5eade3ac144f73234adc8d05796c9a94f8
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ebdad47725df25e4107403853757d22603f87e132f54c0d2d995c2e981bc1141
prerequisites:
- api.lua.platform-v1.overview
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/monsters-and-mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/monsters_and_ai.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/monsters_and_ai.lua
- path: data/mods/Lua_First_Example/content/environment_and_emissions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/environment_and_emissions.lua
- path: data/mods/dda/exodii_crash_mapgen.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/exodii_crash_mapgen.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.monsters-and-mapgen%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.monsters-and-mapgen%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 做怪物、掉落和地图

在 CCB 中，一只怪物从诞生、巡逻、攻击、掉落战利品到出现在自定义建筑里，由四套协同运作的机制组成：**怪物与阵营原型**、**物品与怪物组抽样**、**静态或脚本化地图生成**，以及**运行时动态刷怪服务**。本页系统讲清这些子系统的底层规则、数值模型、默认边界与常用写法。

---

## 加载阶段与分工

引擎按严格的两阶段顺序加载怪物与地图逻辑，写错阶段会直接触发事务拒绝：

| 阶段与文件 | 核心入口 | 适用场景与事务规则 |
| --- | --- | --- |
| 有序数据期 `*.data.lua` | `content.define_monster`、`define_monster_attack`、`define_mapgen_palette`、`define_mapgen` | 按 Mod 依赖顺序声明大批量静态原型、演化链与字符网格地图，直接参与原生继承结算。 |
| 脚本加载期 `main.lua` | `content.Monster`、`MonsterAttack`、`MonsterGroup`、`ItemGroup`、`add_nested_mapgen`、`add_update_mapgen` | 用链式构建器拼装原型，通过 `content.add` 或 `extend_item_group` 原子提交；任一步校验失败会整包回滚。 |
| 世界运行期 `world_ready` 之后 | `ccb.services.mapgen`、`ccb.services.spawns`、`ccb.services.monsters` | 在回调中动态刷怪、控制怪物阵营或将局部地图更新事务应用到指定大地图格。 |

所有构建器（如 `content.Monster { ... }`）在调用 `content.add(...)` 之前只存在于 Lua 内存中；同一个 Mod 事务内先创建的物种、阵营、攻击和解剖表可以直接被后续怪物引用，无需担心先后跨文件加载问题。完整构建器签名可随时查阅 [内容构建器字典](../reference/content.md)。

---

## 怪物原型与属性

一只完整的怪物原型通常绑定在**物种**（`Species`）与**怪物阵营**（`MonsterFaction`）之上，再叠加生命、速度、视觉、材质护甲与解剖掉落。

### 物种与怪物阵营

物种决定一类怪物的共性标签、流血场地以及愤怒或恐惧触发器；怪物阵营决定怪物对玩家、人类 NPC 和其他怪物派系的默认敌我态度。

```lua
local ccb = require("ccb")
local content = ccb.content

-- 定义机械守卫物种：默认不流血（bleeds = "fd_null"），受击激怒、遇火畏惧
local sp = content.Species { id = "MY_SYNTH_GUARD", footsteps = "轻微的伺服电机嗡鸣声。", bleeds = "fd_null" }
sp:flag("ELECTRONIC"):anger("HURT"):fear("FIRE")
content.add(sp)

-- 定义怪物阵营：继承 passive_machine 默认关系，对同类与机器人友好、对人类保持中立
local fac = content.MonsterFaction { id = "my_fac_sentry", base = "passive_machine" }
fac:attitude("friendly", "my_fac_sentry"):attitude("friendly", "bot"):attitude("neutral", "human")
content.add(fac)
```

`Species` 与 `MonsterFaction` 的核心配置规则如下：

- **`Species` 选项**：`id` 必填；`footsteps` 为玩家听见的脚步描述，不填默认 `"footsteps."`；`bleeds` 为受伤流血生成的场地类型 ID，不填默认 `"fd_null"`（不流血）。
- **物种共享触发器**：`:flag(flag_id)` 让同物种全部怪物自动继承该 `MonsterFlag`；`:anger(trigger)`、`:fear(trigger)`、`:placate(trigger)` 接受 12 种原生情绪触发枚举：`'STALK'`、`'PLAYER_WEAK'`、`'PLAYER_CLOSE'`、`'HOSTILE_SEEN'`、`'HURT'`、`'FIRE'`、`'FRIEND_DIED'`、`'FRIEND_ATTACKED'`、`'SOUND'`、`'PLAYER_NEAR_BABY'`、`'MATING_SEASON'`、`'BRIGHT_LIGHT'`。
- **`MonsterFaction` 关系树**：`base`（可选）指定未单独声明关系时沿用的父阵营，不填默认挂在引擎根哨兵阵营下。`:attitude(kind, target)` 显式覆写对目标阵营的态度，`kind` 可取 `'friendly'`（友好）、`'neutral'`（中立）、`'by_mood'`（随怒气与士气浮动）或 `'hate'`（主动敌对攻击）。

### 基础属性与感知

建好物种与阵营后，用 `content.Monster { ... }` 配置怪物的生命、移速、近战命中、昼夜视野与感知标签：

```lua
-- 构建怪物躯体属性：体积单位为 ml（30 L），重量单位为 g（40 kg）
local mon = content.Monster {
    id = "my_mon_sentry", name = "净水巡逻哨兵", plural_name = "净水巡逻哨兵",
    description = "一台悬浮巡逻的球形自动哨兵，持续扫描周边水源管线。",
    symbol = "d", color = "c_cyan", default_faction = "my_fac_sentry", harvest = "my_harvest_sentry",
    volume_ml = 30000, weight_grams = 40000, phase = "solid",
    -- speed = 100 为标准人类基准；attack_cost = 100 为每次普攻消耗的行动点
    hp = 65, speed = 110, aggression = 0, morale = 100,
    tracking_distance = 8, attack_cost = 100,
    melee_skill = 4, melee_dice = 2, melee_sides = 4, dodge = 3,
    -- 昼夜视野单位为地图格，必须配合下方 SEES 标签才会启用视觉
    vision_day = 35, vision_night = 25, luminance = 2.0,
}
-- 绑定物种并显式开启视觉、听觉与无头部要害标签
mon:species("MY_SYNTH_GUARD"):flag("SEES"):flag("HEARS"):flag("NOHEAD")
```

配置怪物躯体、机动与感知参数时，需注意以下字段含义与校验边界：

- **外观与体积**：`symbol` 必须恰好占 **1 个显示字符宽度**；`volume_ml` 与 `weight_grams` 必须为正整数；`phase` 可选 `'null'`、`'solid'`、`'liquid'`、`'gas'`、`'plasma'`；`looks_like` 可填已有怪物或物品的贴图回退 ID。
- **机动与近战结算**：`hp` 为世界难度缩放前的正整数基础血量；`speed` 为非负基础速度（`100` 与标准角色持平）；`attack_cost` 为每次普攻消耗的行动点（默认常设 `100`）；普攻基础钝击骰由 `melee_dice` 颗 `melee_sides` 面骰组成，命中与闪避分别由非负整数 `melee_skill` 与 `dodge` 控制；`grab_strength` 为抓取强度，**默认 `1`**。
- **仇恨与士气**：`aggression` 范围严格限定在 `-100..100`（负数偏被动，正数主动进攻，也可配合 `aggressive_to_characters = true` 或触发器动态增长）；`morale` 控制逃跑阈值；`regenerates_morale = true` 允许士气随时间恢复。
- **视觉、追踪与感知标签**：`vision_day` 与 `vision_night` 分别为白昼与黑暗下的最远视距（格），但**必须同时挂上 `:flag("SEES")` 怪物才会真正启用视觉**；同理听觉需 `:flag("HEARS")`，嗅觉需 `:flag("SMELLS")`（可用 `:track_scent(scent_id)` 与 `:ignore_scent(scent_id)` 精细过滤气味）。`tracking_distance` 若填写，**至少为 `3` 格**。注意 `:flag("GEN_DORMANT")` 不支持在事务构建器中使用。

### 护甲抗性与解剖

怪物的防御减伤、附加元素近战伤害、气体释放与尸体解剖产物通过链式方法挂载，最后再统一 `content.add`：

```lua
-- 自定义机械拆解表（注意 Monster 的 harvest 默认为 "human"，机械怪务必显式替换）
local harvest = content.Harvest {
    id = "my_harvest_sentry", message = "你拆解了哨兵的外壳与电芯。", leftovers = "ruined_chunks",
}
-- mass_ratio 为占尸体总重比例（0..1，默认 0）；base_minimum 默认 1
harvest:drop { output = "scrap", category = "flesh", base_minimum = 2, base_maximum = 4, mass_ratio = 0.3 }
harvest:drop { output = "battery", category = "flesh", base_minimum = 1, base_maximum = 2, mass_ratio = 0.1 }
content.add(harvest)

-- 配置材质与各伤害类型的固定护甲减伤，再叠加 6 点带 2 点穿甲的电击近战伤害
mon:material("steel", 3):armor("bash", 8):armor("cut", 14):armor("bullet", 12):armor("electric", 25)
mon:melee_damage("electric", 6, 2):weakpoint_set("wps_robot")
content.add(mon)
```

防护、恢复与解剖的字段规则如下：

- **分伤害类型护甲**：`:armor(damage_type, amount)` 为指定 `DamageType`（如 `"bash"`、`"cut"`、`"stab"`、`"bullet"`、`"heat"`、`"acid"`、`"electric"`）设置固定护甲减伤值。`:weakpoint_set(set_id)` 与 `:weakpoint_family(proficiency_id, { bonus = ..., penalty = ... })` 可接入原版弱点护甲穿透体系。
- **附加近战伤害与受击反制**：`:melee_damage(damage_type, amount, armor_penetration?)` 在基础钝击骰之外叠加额外伤害类型与固定穿甲；构造表里的 `defense = { id = "ZAPBACK", chance = 50 }` 可配置怪物被近战击中时以 `0..100` 概率触发原生反伤。
- **再生、流血与场地释放**：`regenerates` 设置每回合回复血量，`regenerates_in_dark = true` 限定仅在黑暗中再生，`:regeneration_modifier(effect_id, amount)` 让特定状态（如火焰或酸液）抵消再生；`bleed_rate` 为非负流血速率百分比（`0` 为免疫流血）；`status_chance_multiplier` 范围 `0..5` 控制异常状态命中倍率；`:emission(emission_id, interval_turns)` 每隔正整数回合释放一次场地（如烟雾或辐射）。
- **解剖与拆解表（`harvest`）**：`Monster` 的 `harvest` 字段**默认值为 `"human"`**！制作机器人、植物或异界生物时，**务必显式修改 `harvest`**（或填 `"exempt"`），否则解剖机器人会掉出人肉。`Harvest` 构建器的 `leftovers` 默认 `"ruined_chunks"`，`butchery_requirements` 默认 `"default"`；`:drop` 中 `base_minimum` 默认 `1`、`skill_minimum` 默认 `0`、`maximum` 默认 `1000`、`mass_ratio`（占尸体总重比例 `0..1`）默认 `0`。此外还可在怪物上分别指定 `dissect`（精细解剖表）和 `decay`（腐烂残留表）。

### 原型继承与改写

想基于原版怪物或抽象模板微调变种时，使用 `copy_from` 继承父原型：

```lua
-- 1) 在 main.lua 中通过 copy_from 复制父原型：未填写的阵营、体积与感知会自动沿用父级数值
local elite = ccb.content.Monster {
    id = "my_mon_sentry_elite", copy_from = "my_mon_sentry",
    name = "重装净水哨兵", color = "c_light_red", hp = 130, speed = 120,
}
-- 单独上调防弹护甲后提交变种
elite:armor("bullet", 20)
ccb.content.add(elite)
```

如果需要在 `*.data.lua` 有序数据阶段使用完整的按比例缩放（`scale`）、数值增减（`offset`）以及标签/攻击增删（`add` / `remove`），请使用 `content.define_monster` 的 `inheritance` 字段：

```lua
-- 2) 在 *.data.lua 中按比例缩放继承属性并增删标签
ccb.content.define_monster {
    id = "my_mon_sentry_mk3",
    copy_from = "my_mon_sentry",
    name = "三型净水哨兵",
    inheritance = {
        -- scale 按倍率放大父级血量、速度与指定护甲
        scale = { hp = 1.5, speed = 1.1, armor = { cut = 1.25, bullet = 1.25 } },
        -- offset 在父级近战技能与夜视距离（格）基础上累加固定偏移
        offset = { melee_skill = 2, vision_night = 10 },
        add = { flags = { "HARDTOSHOOT" } },
        remove = { flags = { "HEARS" } },
    },
}
```

- **省略保留原则**：使用 `copy_from` 时，未填写的 `name`、`default_faction` 等标量字段会自动保留父原型数值；若不设 `copy_from`，省略字段才回退到引擎默认值。
- **抽象模板与演化**：`define_monster` 支持 `abstract = true` 注册仅供继承的模板，并支持 `upgrade = { half_life = 14, monster = "..." }`（或 `upgrade = false` 禁用父级进化）以及 `revive_forms` 尸体复活分支。

---

## 特殊攻击与亡语

除普通近战外，怪物可以挂载带独立冷却的特殊技能（`MonsterAttack`）、可插拔 AI 行为树（`Behavior`）以及死亡瞬间触发的 Lua 回调。

### 自定义特殊攻击

`MonsterAttack` 支持两种模式：**纯 Lua 策略回调**（`:policy`）和**带自定义伤害与命中回调的原生近战技**（`:melee` + `:on_hit`）。

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_sentry_pulse", function(payload)
    -- 校验目标句柄仍然存活有效；返回 false 表示放弃施放且不进入技能冷却
    if not payload.target or not payload.target:is_valid() then return false end
    ccb.services.message("巡逻哨兵释放出一道高压震荡脉冲！")
    -- 返回 true 告知引擎本次特殊攻击已执行，立即开始计算冷却回合
    return true
end, 1)

-- 注册纯策略特殊攻击：cooldown 单位为回合（默认 1 回合）
local pulse = ccb.content.MonsterAttack { id = "my_atk_sentry_pulse", cooldown = 5 }
pulse:policy("my_sentry_pulse")
ccb.content.add(pulse)
```

若想复用引擎原生的身体部位命中、格挡与闪避结算，并在命中后追加脚本效果，可改用 `:melee` 与 `:on_hit`：

```lua
ccb.runtime.handler("my_shock_hit", function(payload)
    -- on_hit 在护甲减免至 0 伤时也会触发，因此先确认造成实际伤害且目标句柄有效
    if payload.total_damage > 0 and payload.target and payload.target:is_valid() then
        local dazed = ccb.services.types.id("effect", "dazed")
        -- 施加持续 3 回合（turn）的眩晕状态
        ccb.services.effects.add(payload.target, dazed, ccb.services.time.duration(3, "turn"))
    end
end, 1)

-- 冷却 4 回合的原生近战特技；move_cost 默认 100，dodgeable/blockable 默认均为 true
local slam = ccb.content.MonsterAttack { id = "my_atk_shock_slam", cooldown = 4 }
slam:melee {
    move_cost = 120, dodgeable = true, blockable = true,
    damage = { { type = "bash", amount = 14 }, { type = "electric", amount = 8, armor_penetration = 4 } },
    avatar_hit = "哨兵的电击撞锤狠狠砸中了你！",
}
slam:on_hit("my_shock_hit")
ccb.content.add(slam)
-- 挂到怪物上（第二个参数可按回合覆写该怪物专属冷却）：mon:attack("my_atk_shock_slam", 6)
```

`MonsterAttack` 关键参数与契约：

- **`cooldown`**：非负有限数，**默认 `1` 回合**；在 `mon:attack(attack_id, cooldown?)` 挂载时可针对单个怪物覆写冷却回合数。此外 `mon:on_attack(handler_id)` 或 `*.data.lua` 中的 `content.define_monster_attack` 也可用于声明原生枪械射击、擒拿与啃咬攻击。
- **`:policy(handler_id)` 返回契约**：回调收到 `MonsterAttackPolicyPayload`（含 `attack_id`、`attacker`、`target`、`attacker_size`、`target_size`）。**返回 `true` 表示技能已成功施放并进入冷却**；返回 `false` 表示当前条件不满足，跳过本次技能且不进入冷却。
- **`:melee(options)` 默认值**：`move_cost` 默认 `100`；`minimum_hit_size` 默认 `-1`（不限部位大小）；`dodgeable` 与 `blockable` 均**默认 `true`**；每条伤害的 `armor_multiplier` 默认 `1`。
- **`:on_hit(handler_id)`**：只要原生近战判定命中（**即使护甲减免后 `total_damage == 0`**）都会触发，收到 `MonsterAttackResultPayload`（含 `monster_type_id`、`attack_id`、`attacker`、`target`、`total_damage`）。

### 行为树与目标选择

`content.Behavior` 用于组建怪物的 AI 决策树，将多个叶子目标（如战斗、巡逻）按策略组合成根节点挂到 `mon:goal(root_id)`：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_should_patrol", function(payload)
    -- 确认行为树主体句柄有效后再允许进入巡逻目标
    return payload.subject ~= nil and payload.subject:is_valid()
end, 1)

-- 叶子节点只设 goal（不可混用 :child）；第三个参数 false 表示不对谓词结果取反
local patrol = ccb.content.Behavior { id = "my_bhv_patrol", goal = "patrol" }
patrol:when("my_should_patrol", "perimeter", false)
ccb.content.add(patrol)

-- 分支根节点设置 strategy 并挂载子节点，最后通过 mon:goal("my_bhv_root") 绑定到怪物
local root = ccb.content.Behavior { id = "my_bhv_root", strategy = "fallback" }
root:child("my_bhv_patrol")
ccb.content.add(root)
```

- **叶子与分支严格互斥**：一个 `Behavior` 节点要么设置 `goal` 作为叶子节点，要么设置 `strategy`（如 `"sequential"`、`"fallback"`、`"utility"`）并调用 `:child(id)` 挂载子节点，**严禁在同一节点上同时混用 `goal` 与 `:child`**。
- **条件与打分**：`:when(handler_id, argument?, inverted?)` 接收返回布尔值的 Lua 判断函数（`inverted = true` 时对结果取反）；`"utility"` 效用树节点还可用 `:score(handler_id, argument?)` 返回有限数值评分，或用 `:when_native` / `:score_native` 复用引擎内置谓词。

### 死亡回调与尸体规则

控制怪物死亡时的爆炸、召唤或状态清理，有两种挂载途径：新建怪物时调用 `mon:on_death(handler_id)`，或在不改动原版怪物属性的前提下调用 `content.bind_monster_death(monster_id, handler_id)`。

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_sentry_self_destruct", function(payload)
    -- 亡语阶段 payload.monster 已处于垂死状态，不能调存活生物服务，改用 get_number 读取生前变量
    local count = payload.get_number("charge_stacks") or 1
    local pos = ccb.services.coords.tripoint_abs_ms(
        payload.position.x, payload.position.y, payload.position.z
    )
    if count >= 2 then
        ccb.services.message("受损哨兵的核心在坐标 " .. tostring(pos.x) .. "," .. tostring(pos.y) .. " 过载解体！")
    end
end, 1)

-- 方式 A：绑定到自己构建的怪物（death_corpse_type 默认 "NORMAL"，可改为 "BROKEN" 或 "NO_CORPSE"）
-- local mon = ccb.content.Monster { id = "...", death_corpse_type = "BROKEN", death_drops = "..." }
-- mon:on_death("my_sentry_self_destruct")

-- 方式 B：无侵入为已有怪物绑定死亡回调，不覆盖其原版属性与掉落
ccb.content.bind_monster_death("mon_secubot", "my_sentry_self_destruct")
```

死亡结算与尸体处理的关键边界：

- **`death_corpse_type`**：控制尸体留存形态，**默认 `"NORMAL"`**（完整尸体）；还可选 `"SPLATTER"`（碎肉血迹）、`"BROKEN"`（损毁残骸）或 `"NO_CORPSE"`（不留尸体，但仍结算 `death_drops`）。`death_message` 支持一个 `%s` 怪物名占位符。
- **亡语载荷限制（`CcbMonsterDefinitionDeathPayload`）**：回调收到 `monster_type_id`、`monster`、`killer`（可能为 `nil`）、`position`、`killer_position` 和 `get_number(key)`。**注意 `payload.monster` 仅携带垂死身份，所有要求存活生物的服务都会拒绝它**；如需读取该怪物生前绑定的原生数值变量，必须通过 `payload.get_number(key)` 读取。

---

## 怪物刷新组

地图与荒野不会直接写死某一只怪物，而是从 `MonsterGroup` 中按权重、消耗倍率、群落规模和灾变演化时间抽样：

```lua
local ccb = require("ccb")
local content = ccb.content

-- load_mode = "append" 向既有刷新组安全追加条目；未命中任何权重条目时回退到 default_monster
local grp = content.MonsterGroup {
    id = "GROUP_CLEANWATER_PATROL", default_monster = "my_mon_sentry", load_mode = "append",
}
-- 参数依次为：怪物 ID、相对权重 70、预算消耗倍率 10、成群数量区间 1..2 只
grp:monster("my_mon_sentry", 70, 10, 1, 2, { conditions = { "DAY", "NIGHT" } })
-- 精英怪调高消耗倍率（25）防止刷屏，并限制在灾变 14 天后才随演化出现
grp:monster("my_mon_sentry_elite", 20, 25, 1, 1, {
    starts = ccb.services.time.duration(14, "day"),
    ammo = { { id = "battery", minimum = 20, maximum = 50 } },
})
content.add(grp)
```

`MonsterGroup` 各参数的真实结算含义：

- **组级选项**：`default_monster` 为所有条目都未命中时的保底怪物 ID；`is_animal = true` 标记纯动物组；`is_safe = true` 标记安全区域组。`load_mode` 取 `'append'` 时在当前 Mod 位置向已有组追加层（组不存在则自动新建），取 `'replace'` 时清空先前条目重新开始。
- **`:monster(id, weight, cost_multiplier, pack_min, pack_max, options?)`** 与 **`:group(group_id, ...)`**：
  - `weight`：非负抽取权重，占同组可用条目总权重的比例决定抽中概率。
  - `cost_multiplier`：非负刷怪预算消耗倍率。引擎生成区块怪物时拥有固定点数池，高威胁精英调高倍率可防止一次刷出满屏精英。
  - `pack_minimum` / `pack_maximum`：单次抽中时成群刷出的数量区间（`0..pack_maximum`）。
  - `options` 演化与季节限制：`starts` 为灾变后多少时间才开始出现（受世界怪物进化速度倍率缩放），`ends` 为停止出现时间（`0` 表示永久有效）；`conditions` 支持昼夜与季节标签（如 `"DAY"`、`"NIGHT"`、`"DUSK"`、`"DAWN"`、`"SPRING"`、`"SUMMER"`、`"AUTUMN"`、`"WINTER"`）；`event` 可限定节日；`ammo` 为怪物配发初始弹药区间。

---

## 物品掉落组

无论是怪物的 `death_drops`、宝箱战利品还是房间物资生成，都由 `ItemGroup` 驱动。写掉落组前必须先分清两种完全不同的概率数学模型。

### 概率模型与数学规则

`content.ItemGroup { id = ..., kind = ... }` 的 `kind` 决定 `probability` 整数的数学含义：

| 模式 `kind` | `probability` 含义 | 数学计算公式 | 典型用途 |
| --- | --- | --- | --- |
| `"collection"` | 独立百分比（`1..100`） | 每个条目**各自独立投骰**，$P(\text{掉落 } i) = \frac{\min(p_i, 100)}{100}$；`100` 必定掉落，一次可同时产出多项或空手而归。 | 怪物固定配件组合（如必然掉外壳 + 40% 掉电池 + 10% 掉芯片）。 |
| `"distribution"` | 相对权重（正整数） | 所有条目组成奖池**只抽 1 项**，$P(\text{抽中 } i) = \frac{w_i}{\sum_k w_k}$；权重总和不必等于 100。 | 战利品箱随机单件抽选（如从 5 种工具里按稀有度抽 1 把）。 |

```lua
local ccb = require("ccb")
local content = ccb.content

-- collection：废铁 80% 掉，电池 45% 掉，两者互不影响，可能同时掉出
local salvage = content.ItemGroup { id = "my_ig_sentry_drops", kind = "collection" }
salvage:item("scrap", 80)
salvage:item("battery", 45)
salvage:group("my_ig_rare_chip_pool", 15) -- 15% 概率进入子奖池抽一块芯片
content.add(salvage)
```

组级容器与弹药选项同样在 `ItemGroup { ... }` 表里声明：`with_ammo` 与 `with_magazine`（`0..100`）控制生成枪械或工具时附带弹药与弹匣的百分比概率；`container` 指定把整组产出装进哪个容器物品，`sealed` 控制该容器是否密封（**默认 `true`**），`overflow` 控制装不下时的处理策略（`'none'`、`'spill'` 洒出或 `'discard'` 丢弃）。

### 嵌套池与耐久弹药

当简写的 `:item(id, prob)` 不够用时，使用 `:entry(options)` 可以在一条记录里内联嵌套 `collection` / `distribution` 子池，并精确控制堆叠数量、充能电量、战损等级、容器覆盖和污垢度：

```lua
-- 外层为 collection（每项按 1..100 独立百分比判定）
local cache = ccb.content.ItemGroup { id = "my_ig_relay_cache", kind = "collection" }
-- 100% 必掉 1~2 瓶密封塑料瓶装净水（每瓶 1~4 份充能，sealed 默认 true）
cache:entry {
    item = "water_clean", probability = 100, count = { 1, 2 },
    charges = { 1, 4 }, container = "bottle_plastic", sealed = true,
}
-- 60% 概率进入内联 distribution 权重池，从两件工具中按 30:70 权重二选一
cache:entry {
    probability = 60,
    distribution = {
        { item = "multitool", probability = 30, damage = { 0, 2 } },
        { item = "flashlight", probability = 70, charges = { 20, 100 } },
    },
}
ccb.content.add(cache)
```

`:entry(options)`（`ItemGroupEntryOptions`）的核心字段与默认边界：

- **四选一数据源**：每条 `entry` 必须且只能提供 `item`（物品 ID）、`group`（引用其他 `ItemGroup`）、`collection`（内联独立子表）或 `distribution`（内联权重子表）之一。
- **`count` 与 `charges`**：均为双元素整数数组 `{ 最小值, 最大值 }`。`count` 控制生成件数；`charges` 控制每件物品的充能或液体份数（端点填 `-1` 表示采用物品默认满容量逻辑）。
- **`damage` 与 `dirt`**：双元素闭区间数组，分别设置生成物品的原生破损等级区间与枪械积碳污垢区间。
- **包装与附魔改造**：`container` 覆盖单件默认外包装（填 `"null"` 剥离原版默认包装，与 `container_group` 互斥）；`wrapper` 用一个外层袋子把 `count` 生成的全部实体打包在一起；`sealed` **默认 `true`**；还支持 `ammo`、`contents`、`flags`、`variables`、`active`、`event`（节日限定）及 `artifact`（程序化遗物生成）。

### 无冲突扩展原版掉落

> [!IMPORTANT]
> 往原版或其他 Mod 已有的掉落组（如 `"electronics"`、`"mil_surplus"`）加自己的新物品时，**严禁使用 `content.add` 或 `content.upsert_item_group`**——前者会因 ID 冲突报错，后者会直接抹掉原版和其他 Mod 的掉落表！**必须使用 `content.extend_item_group`**。

```lua
local ccb = require("ccb")

-- kind 必须与原版目标组 "electronics"（distribution 权重池）保持一致
local patch = ccb.content.ItemGroup { id = "electronics", kind = "distribution" }
patch:entry {
    item = "battery",
    probability = 15,      -- 相对抽取权重 15
    charges = { 50, 100 }, -- 生成时附带 50~100 点电量充能
}
-- 使用 extend_item_group 无损追加条目，保留原版与其他 Mod 的既有掉落
ccb.content.extend_item_group(patch)
```

`content.extend_item_group(definition)` 只向同名且**同 `kind` 类型**的既有物品组追加条目，保留原组全部既有内容，并在校验失败时安全事务回滚。

---

## 静态与脚本化地图

CCB 的大地图格（Overmap Tile，简称 **OMT**）每格固定覆盖 **`24 × 24` 个方格坐标**（局部坐标 `x`、`y` 均为 `0..23`）。你可以用三种互补方式构建或修改地图。

### 调色板与字符网格

在 `*.data.lua` 有序数据加载期，`content.define_mapgen_palette` 与 `content.define_mapgen` 允许你像画平面图一样，用 `24` 行、`24` 列的 ASCII 字符矩阵（`rows`）摆出整座建筑的墙体、家具、物资与守卫：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中定义单字符地图调色板：把 ASCII 符号映射为地形、家具与 80% 概率刷新的物资组
ccb.content.define_mapgen_palette {
    id = "my_pal_relay",
    layout = {
        terrain = { ["."] = "t_metal_floor", ["#"] = "t_wall_metal", ["+"] = "t_door_metal_c" },
        furniture = { ["C"] = "f_console", ["R"] = "f_rack" },
        item_groups = { ["R"] = { group = "my_ig_relay_cache", chance = 80 } },
    },
}
```

定义好可复用的符号调色板后，在 `define_mapgen` 中引用 `palettes`，画好 `rows` 并按坐标补充精确怪物与放置物（下面以 `6 × 6` 的 `nested` 嵌套房间为例；`kind = "overmap"` 则使用 24 行 × 24 列字符）：

```lua
-- 注册 6x6 局部嵌套房间（weight 默认为 1000），套用上方调色板并在 {2..3, 2..3} 区域内刷出敌对哨兵
ccb.content.define_mapgen {
    kind = "nested", id = "my_nest_relay_room", weight = 1000,
    layout = {
        palettes = { "my_pal_relay" }, size = { width = 6, height = 6 },
        rows = { "######", "#C..R#", "#....#", "#....#", "#..R.#", "##+###" },
        monster_placements = {
            { id = "my_mon_sentry", x = { 2, 3 }, y = { 2, 3 }, chance = 100, friendly = false },
        },
    },
}
```

静态地图定义的核心字段：

- **`define_mapgen_palette`**：`extend = true` 可按 Mod 顺序安全扩写已有调色板；`layout` 支持 `terrain`、`furniture`、`traps`、`glyph_mappings`、`item_groups`、`item_spawns`、`monster_glyphs`、`monster_group_glyphs`、`vehicle_glyphs`、`npc_glyphs`、`computer_glyphs`、`zone_glyphs`、`sealed_item_glyphs` 等全部字符映射表。
- **`define_mapgen` 三种注册表（`kind`）**：`'overmap'`（生成整块 24×24 OMT，默认 `weight = 1000`）、`'nested'`（供其他地图引用的局部嵌套块）、`'update'`（供任务或对话调用的地图局部改造蓝图）。
- **按坐标精确放置**：除字符映射外，`layout` 还支持 `fill_terrain`（底色地形）、`item_placements`、`item_group_placements`、`loot_placements`、`monster_placements`、`monster_group_placements`、`vehicle_placements`、`npc_placements`、`zone_placements`、`computer_placements`、`tile_edits` 和 `nested` 嵌套块引用；其中坐标 `x`、`y` 既可写固定整数，也可写闭区间 `{ min, max }` 随机落点。

### 嵌套蓝图与地图更新

如果你更喜欢在 `main.lua` 中用 Lua 循环、条件分支来程序化生成正方形小建筑或单格 OMT 改造补丁，使用 `content.add_nested_mapgen` 与 `content.add_update_mapgen`：

```lua
local ccb = require("ccb")

-- 在 main.lua 中注册 4x4 正方形嵌套块（size 范围 1..24，weight 默认 1000）
ccb.content.add_nested_mapgen {
    id = "my_nest_relay_pad", size = 4, weight = 1000,
    build = function(layout)
        -- 铺设新地板前先清空原格上的旧家具、陷阱与杂物
        layout:erase_before_terrain()
        layout:terrain({ 0, 3 }, { 0, 3 }, "t_metal_floor")
        -- 完好终端默认权重 1，损坏终端显式权重 2（即 2/3 概率为损坏）
        layout:furniture(1, 1, { "f_console", { "f_console_broken", 2 } })
        layout:place_item_group("my_ig_relay_cache", { 2, 3 }, 2, { chance = 80, repetitions = 1 })
        layout:spawn_monster("my_mon_sentry", 2, 1, { chance = 100 })
    end,
}
```

同理，用 `content.add_update_mapgen` 可以预注册一块作用于单个 OMT 的局部地图改造补丁，留待对话或任务中途激活：

```lua
-- 预注册单格 OMT（局部坐标 0..23）地图改造补丁，供任务或对话运行时调用
ccb.content.add_update_mapgen {
    id = "my_upd_unlock_relay",
    build = function(layout)
        -- 修改地形时保留格内原有物品与家具，把 (11, 12) 的金属门改为开启状态
        layout:preserve_tile_contents()
        layout:terrain(11, 12, "t_door_metal_o")
        -- 指定 unique_id 防止同一唯一剧情 NPC 在世界上重复刷出
        layout:spawn_npc("npc_hacker", 12, 12, { unique_id = "MY_RELAY_TECH" })
    end,
}
```

`build(layout)` 回调接收一个 `MapgenPatch` 实例，它在内容加载阶段记录绘图指令：

- **尺寸与多变体权重**：`add_nested_mapgen` 的 `size` 范围为 `1..24`（正方形边长），`weight` 默认 `1000`；**对同一个 `id` 多次调用 `add_nested_mapgen` 会注册为多个带权随机变体**。`add_update_mapgen` 固定作用于单个 OMT（`0..23`），对同一 `id` 多次调用会按注册顺序依次叠加执行。
- **覆盖策略**：`:erase_before_terrain()` 在铺设新地形前自动清除原格上的旧家具、陷阱与杂物（做屋顶或整间替换时必调）；`:preserve_tile_contents()` 改地形时保留原格家具与物品；`:keep_orientation()` 保持 OMT 原始固定朝向不随建筑旋转。
- **`MapgenPatch` 常用指令**：
  - `:terrain(x, y, id)` / `:furniture(x, y, id)`：`x`、`y` 支持整数或 `{ x1, x2 }` 闭区间；`id` 支持单个字符串，或带权候选列表 `{ "f_rack", { "f_null", 3 } }`（纯字符串默认权重 `1`）。
  - `:place_item_group(group, x, y, { chance = 100, repetitions = 1 })` 与 `:clear_items(x1, y1, x2, y2)`、`set_faction_owner(faction, x, y)`。
  - `:spawn_monster(mon_id, x, y, { chance = ..., repetitions = ... })`、`:spawn_group(group_id, x, y, { repetitions = 1, pack_size = 1, mission_target = false })`。
  - `:spawn_npc(template, x, y, { repetitions = 1, unique_id = "...", mission_target = false })` 与 `:remove_npc(template, unique_id)`。
  - `:stamp_named(nested_id, x, y, z?)` 与 `:stamp(other_patch, x, y, { z = 0, chance = 100 })`：把另一块嵌套蓝图盖章叠加到指定偏移层（例如 `z = 1` 自动盖上二楼屋顶）。

### 生成回调与事务上下文

当大地图区块首次实地生成时，你可以通过 `services.mapgen.on_generate`（主生成器）或 `services.mapgen.on_postprocess`（原版地图生成完毕后的后处理钩子）拿到实时的 `ScriptMapgenContext`：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_postprocess_field_relay", function(payload)
    local ctx = payload.context
    -- 每次回调开头必须检查 ctx:valid()，且使用 ctx:random_chance 保证同世界种子生成一致（1/5 概率）
    if not ctx or not ctx:valid() then return end
    if not ctx:random_chance(1, 5) then return end

    -- 在单格 OMT 局部坐标 0..23 范围内铺设 5x5 金属地板与终端
    for x = 10, 14 do
        for y = 10, 14 do
            ctx:set_terrain_id(x, y, "t_metal_floor")
        end
    end
    ctx:set_furniture_id(12, 11, "f_console")
    ctx:place_item_group(11, 12, 13, 12, "my_ig_relay_cache", 85, "your_followers")
    ctx:place_monster(12, 13, "my_mon_sentry", 1, false, "", false)
    -- 区域与静态 NPC 必须走延迟提交队列（每个上下文上限 128 条），在区块落盘后统一发布
    ctx:queue_zone(10, 10, 14, 14, "LOOT_UNSORTED", "your_followers", "中继站物资区", "")
    ctx:queue_npc(11, 11, "survivor_cop", "MY_OUTPOST_WARDEN")
end, 1)

-- 仅对地面层（z = 0）的 "field" 原野大地图格挂载后处理钩子
ccb.services.mapgen.on_postprocess("my_postprocess_field_relay", {
    terrain_ids = { "field" }, z_min = 0, z_max = 0,
})
```

> [!WARNING]
> **地图生成回调期间严禁调用普通 `ccb.services` 的世界写入接口！** 此时区块尚未挂载到主世界地图，一切修改必须通过 `payload.context`（`ScriptMapgenContext`）完成；一旦回调抛错，引擎会自动回滚该区块的全部地形、物品与排队请求。

`ScriptMapgenContext` 完整能力分类速查：

- **上下文校验与配额**：`:valid()` 检查上下文是否仍在有效窗口内（每次回调开头必查）；`:operations_used()` 与 `:operations_remaining()` 查询当前区块事务剩余可写操作配额。
- **邻格查询与确定性随机**：`:id()` 返回当前 OMT 的 `GameId`，`:north()` / `:east()` / `:south()` / `:west()` / `:neast()` / `:seast()` / `:swest()` / `:nwest()` / `:above()` / `:below()` 读取十个相邻方向的 OMT 类型；`:zlevel()` 与 `:get_rotation()` 读取高度层与旋转角；**随机数必须使用 `ctx:random_int(min, max)` 与 `ctx:random_chance(num, den)`**，以保证同世界种子生成结果完全一致。
- **地形、家具、陷阱与场地**：查询用 `:terrain_at(x, y)`、`:furniture_at(x, y)`、`:trap_at(x, y)`；写入用 `:set_terrain_id(x, y, str)` / `:set_terrain(x, y, game_id)`、`:set_furniture_id`、`:set_trap_id`、`:reset(terrain_id)`、`:make_rubble`、`:fill_groundcover()`、`:add_field(x, y, id, intensity, age_turns)` 与 `:remove_field(x, y, id)`。
- **物品、设施与终端机**：`:place_item(x, y, id, qty, charges, faction)`、`:place_item_group(x1, y1, x2, y2, group, chance, faction)`、`:set_item_faction(x1, y1, x2, y2, faction)`、`:place_liquid`、`:place_sealed_item`、`:place_vending_machine`、`:place_gas_pump`、`:place_sign`、`:set_graffiti`；放置可交互电脑用 `:place_computer(x, y, name, security, denied_msg, mission_target)`，再配合 `:add_computer_option`、`:add_computer_failure`、`:set_computer_access_handler` 或 `:add_computer_chat_topic`。
- **怪物、尸体与延迟提交队列**：刷怪与尸体用 `:place_monster`、`:place_monster_group`、`:place_corpse`、`:place_corpse_from_group`。全局区域与静态 NPC 必须调用 `:queue_zone(...)` 与 `:queue_npc(x, y, template_id, unique_id)`——**每个上下文最多各排队 `128` 条**，它们不返回实时句柄，而是在区块事务成功落盘后按“先区域、后 NPC”顺序统一发布（若 `unique_id` 已在世界中存在则自动跳过，避免重复刷出唯一剧情 NPC）。

---

## 运行时改图与刷怪

进入游戏世界（`world_ready`）之后，如果你想在剧情、道具使用或定时任务里实时改造某块地图或刷出巡逻队，应切换到 [世界与地图服务](../reference/services-world.md) 与 [战斗与刷怪服务](../reference/services-combat.md)。

### 运行时地图补丁

将先前用 `add_update_mapgen` 注册的蓝图应用到游戏进行中的某个大地图格，推荐走带碰撞检测与自动回滚的事务接口 `services.mapgen.apply`；若需要临时拼装补丁或绑定当前任务目标，则可用 `services.mapgen.patch()` 配合 `run_update`：

```lua
local ccb = require("ccb")
local services = ccb.services

local function unlock_relay_at(omt_coord)
    -- 先解析目标大地图格令牌与更新蓝图令牌，任一步 ok 为 false 则提前终止
    local omt_tok = services.overmap.tile_token(omt_coord)
    local upd_id = services.types.id("update_mapgen", "my_upd_unlock_relay")
    local upd_tok = services.mapgen.update_token(upd_id)
    if not (omt_tok.ok and upd_tok.ok) then return false end

    -- mapgen.apply 默认开启碰撞预检（cancel_on_collision = true），冲突时自动回滚并置 tx.ok = false
    local tx = services.mapgen.apply(omt_tok.value, upd_tok.value)
    if not tx.ok then
        services.message("中继站通道被障碍物阻挡：" .. tostring(tx.error and tx.error.code))
        return false
    end
    return true
end
```

运行时改图三兄弟的区别一定要分清：

- **`services.mapgen.apply(target_omt_token, update_token, options?)`**：**严格事务路径**。先做碰撞预检（`cancel_on_collision` 默认开启），若目标格与实体冲突则拒绝或完整回滚，仅在 `tx.ok == true`（`tx.value.state == "committed"`）时落盘，失败原因放在 `tx.error.state`（`'rejected'` / `'rolled_back'` / `'rollback_failed'`）。
- **`services.mapgen.run_update(target_omt_token, update_or_patch, options?)`**：**原生即时路径**。既接受 `MapgenUpdateToken`，也接受运行时现拼的 `services.mapgen.patch()`，并可通过 `options.mission` 或 `options.mission_source` 关联任务目标，但**不提供事务回滚**（NPC、载具与区域副作用一旦产生不会自动撤回）。
- **`services.mapgen.schedule_update(target_omt_token, update_token, delay, key?)`**：排入引擎定时地图更新队列，`delay` 必须为正时长，返回计划执行的 `TimePoint`。

### 动态刷怪与召唤控制

在技能、任务或环境事件中动态生成怪物或 NPC，统一使用 `ccb.services.spawns`，生成后可继续用 `ccb.services.monsters` 调整血量、友好度、召唤时限与附近数量统计：

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_deploy_escort", function(payload)
    local actor = payload.character or services.handles.avatar()
    -- 检查 snap.ok 确保施放者仍在加载气泡内，从而读取有效的绝对方格坐标 position
    local snap = services.creatures.snapshot(actor)
    if not snap.ok or not snap.value then return end

    local mon_id = services.types.id("monster", "my_mon_sentry")
    -- 在半径 2..6 格（默认 1..10 格）的室外空地召唤 2 台持续 150 回合的友好哨兵，消失时不留掉落（默认 false）
    local res = services.spawns.population(mon_id, snap.value.position, {
        count = 2, min_radius = 2, max_radius = 6,
        outdoor_only = true, friendly = true, temporary_drop_items = false,
        lifespan = services.time.duration(150, "turn"),
    })
    -- 地形拥挤不会报错，通过 res.ok 与 res.value.spawned 读取实际成功落地的数量
    if res.ok and res.value then
        services.message("已部署护卫哨兵：" .. tostring(res.value.spawned) .. " 台")
    end
end, 1)
```

`services.spawns` 与 `services.monsters` 的核心方法与默认值总结：

- **批量刷怪 `spawns.population(type_or_group, pos, options?)`**：
  - 第一个参数既可传单种 `GameId<monster>`，也可传 `GameId<monster_group>`（每次尝试前按权重重抽成员）。
  - `count` 默认 `1`（支持传同步计数函数 `fun(): integer`）；`hallucinations`（幻觉怪尝试次数）默认 `0` 且先于真怪执行；地面被堵住不会报错，只会使返回的 `res.value.spawned` 小于请求数。
  - `min_radius` / `max_radius` 默认 **`1` / `10`**（范围 `0..60`，`max_radius >= min_radius`）；`outdoor_only` 与 `indoor_only` 互斥。
  - `lifespan` 支持固定 `TimeDuration` 或 `{ minimum = ..., maximum = ... }` 随机寿命区间（上限 `10000` 天）；限时召唤怪的 `temporary_drop_items` **默认 `false`**（时间到或死亡时不刷尸体和掉落物，防止玩家无限刷材料）。
- **单只精细刷怪与刷 NPC**：
  - `spawns.monster(mon_id, pos, radius?, upgrade?)`：`radius` 默认 `0`（优先中心格，再向外搜最近可用圈），`upgrade` **默认 `true`**（落地后立即按当前世界天数执行一次怪物进化），成功后 `res.value.handle` 即为新怪物的 `GameHandle`。
  - `spawns.monster_configured(mon_id, pos, options?)` 与 `spawns.monster_from_group(group_id, pos, options?)`：单只生成同时支持 `pet = true`、`pacified = true`、`summoner = actor`、`name = "..."` 等完整 `CcbMonsterSpawnOptions` 并返回 `handle`。
  - `spawns.npc(template_id, pos, options?)`：从 `GameId<npc_template>` 生成一名 NPC，`min_radius` / `max_radius` 默认均为 `0`；支持传入 `unique_id`（不超过 256 字节）、初始变异数组 `traits`（最多 128 项）以及 `lifespan`。
- **存活怪物操控（`services.monsters`）**：拿到怪物 `GameHandle` 后，可用 `monsters.nearby(origin, radius, ids?)` 或 `monsters.count_nearby(origin, ids?, { radius = 30, attitude = "hostile" })` 检索周围怪物；用 `monsters.set_friendly(mon, true)`、`monsters.set_disposition(mon, { anger = ..., morale = ..., friendly = ... })`、`monsters.set_summon(mon, lifespan, summoner, drop_items)`、`monsters.cast_spell(mon, spell_id, opts)` 或 `monsters.die(mon, { remove_corpse = true, suppress_message = true })` 实时接管怪物行为。

> **继续查阅与下一步**：完整的怪物构建器与地图参数请查 [内容构建器字典](../reference/content.md)、[战斗与刷怪服务](../reference/services-combat.md) 与 [世界与地图服务](../reference/services-world.md)。做好场景与 NPC 后，下一步学习如何给他们配上分支对话、声望与任务：[做 NPC 对话和任务](dialogue-and-missions.md)。
