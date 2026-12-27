---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.monsters-loot-and-hordes
title: 怪物、掉落表与大地图尸潮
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
- data/mods/Lua_First_Example/content/monsters_and_ai.lua
source_symbols:
- Monster
- ItemGroup
- CcbMonstersApi
- CcbSpawnsApi
- CcbHordesApi
source_queries: []
source_fingerprint: 482d54c92db8a6c874a76c35a166c0d66944c5722c57e5384200320c03436f9b
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 54e369df4f6491ae3ac140e99bc71522aaf14bb6530f6cea1c9d0233bf2e75a7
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/monsters-loot-and-hordes/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/monsters-loot-and-hordes/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/monsters-loot-and-hordes/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/monsters-loot-and-hordes/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/monsters_and_ai.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/monsters_and_ai.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.monsters-loot-and-hordes%29%3A+&body=Document+ID%3A+mods.monsters-loot-and-hordes%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 怪物、掉落表与大地图尸潮

想在废土里放出懂得成群巡逻、暴露电池弱点、死后按概率掉落改装零件的机械猎犬，甚至在无线电塔启动时把几公里外的大地图尸潮引向诱饵信标？本章会从静态生态定义一路讲到世界运行时的刷怪与尸潮调度，帮你把敌对生态与战利品奖励闭环串起来。

完整函数签名可随时对照：[内容构建字典](../api/lua/v1/reference/content.md#monsterdefinition) · [战斗、怪物与尸潮接口](../api/lua/v1/reference/services-combat.md#ccbmonstersapi) · [回调与事件参考](../api/lua/v1/reference/runtime-and-events.md)。

---

## 生态与掉落系统的运作规律

在动手写第一个怪物之前，先理清 CCB 引擎是如何管理一张地图内外成千上万只怪物的：

1. **启动期注册原型，进入世界后操控活体**：物种、怪物派系、弱点集、特殊攻击、解剖收获表、物品组（`ItemGroup`）和怪物生成组（`MonsterGroup`）都属于静态原型，必须在 Mod 加载阶段通过 `ccb.content.*` 提交；一旦某条定义引用了不存在的派系或回调 ID，当前注册事务会整批拒绝并回滚，不会留下半成品数据。进入存档（`world_ready` 之后）则改用 `ccb.services.creatures`、`monsters`、`spawns` 和 `hordes` 读写活体状态。
2. **现实泡活体与大地图尸潮分层模拟**：玩家周围已加载的局部地图（现实泡）里，每只怪物都是拥有独立血量、士气与视线计算的活体实体，用代数安全的 `GameHandle` 引用；而在几公里外尚未加载局部地形的大地图上，游荡尸群以轻量化的尸潮实体（`HordeEntityToken`）或旧式子地图群组（`LegacyHordeToken`）存在，只有靠近玩家或局部地图加载时才会具象化。
3. **统一物理单位与时间尺度**：怪物定义中的 `volume_ml` 单位为毫升（`ml`），`weight_grams` 单位为克（`g`）；基础 `speed = 100` 代表每回合获得 100 点行动点数，而 `attack_cost = 100` 代表每次普攻消耗 100 点行动点（即标准速度下 1 回合 1 击）；冷却与持续时间以游戏回合（`turns`，1 回合 = 1 秒）或 `TimeDuration` 计量。
4. **句柄与令牌默认防悬空**：怪物死亡、卸载出界或尸潮实体被驱散后，旧的 `GameHandle` 或 `HordeEntityToken` 会立即失效。任何跨回调或刚拿到的引用都应先检查 `:is_valid()`，所有返回 `CcbResult` 的接口都应先判断 `res.ok` 再读取 `res.value`。

---

## 派系、物种与弱点集

一只行为自然的怪物从来不是孤立存在的：它需要**派系**决定见到人类、丧尸或机器人时是友是敌，需要**物种**统一赋予流血材质与情绪触发器，还可以通过**弱点集**让瞄准缝隙的玩家打出高额暴击。

### 怪物派系与物种

使用 `ccb.content.MonsterFaction` 建立派系关系网，再用 `ccb.content.Species` 把同类生物共有的标记和激怒、恐惧条件提取出来：

```lua
local ccb = require("ccb")
-- 基于原版被动机械派系派生巡逻无人机派系
local fac = ccb.content.MonsterFaction { id = "fac_cleanwater_drone", base = "passive_machine" }
fac:attitude("friendly", "fac_cleanwater_drone") -- 同派系之间永不互殴
fac:attitude("friendly", "bot")                  -- 对原版机器人保持友好
fac:attitude("by_mood", "human")                 -- 对人类按好斗度与怒气决定是否攻击
ccb.content.add(fac)

-- 定义合成机械物种：不流鲜血（默认即为 fd_null），挨打会激怒，见火会退缩
local spec = ccb.content.Species {
    id = "SPECIES_CLEANWATER_SYNTH",
    description = ccb.content.text("合成巡逻机械"),
    footsteps = ccb.content.text("轻微的伺服电机嗡鸣。"),
    bleeds = "fd_null",
}
spec:flag("ELECTRONIC"):anger("HURT"):fear("FIRE")
ccb.content.add(spec)
```

派系与物种的关键配置规则：

- **`MonsterFaction` 选项与 `:attitude(kind, target)`**：`base`（可选）指定未显式声明关系时继承的父派系 ID；`kind` 支持四种关系：`'friendly'`（友好）、`'neutral'`（中立无视）、`'by_mood'`（按怪物自身 `aggression` 与怒气动态转敌对）和 `'hate'`（见之即打）。
- **`Species` 选项与情绪方法**：`footsteps` 默认值为 `"footsteps."`，`bleeds` 默认值为 `"fd_null"`（不产生血迹场）。链式方法 `:flag(flag_id)` 会把怪物标记自动继承给该物种下的所有怪物；`:anger(trigger)`、`:fear(trigger)` 和 `:placate(trigger)` 分别添加激怒、恐惧（降低士气）与安抚触发器。
- **12 种法定情绪触发器枚举**：`'STALK'`、`'PLAYER_WEAK'`、`'PLAYER_CLOSE'`、`'HOSTILE_SEEN'`、`'HURT'`、`'FIRE'`、`'FRIEND_DIED'`、`'FRIEND_ATTACKED'`、`'SOUND'`、`'PLAYER_NEAR_BABY'`、`'MATING_SEASON'`、`'BRIGHT_LIGHT'`。

### 部位弱点集

想让重甲怪物的装甲并非铁板一块，可以用 `ccb.content.WeakpointSet` 定义若干带命中覆盖权重的弱点，并按伤害类型分别调整护甲倍率与附加状态效果：

```lua
local ccb = require("ccb")
local wps = ccb.content.WeakpointSet { id = "wps_cleanwater_drone" }

-- 声明仅占 15 权重（默认 100）的光学镜头弱点，视作头部要害
wps:weakpoint {
    id = "wp_optic_lens",
    name = ccb.content.text("裸露的光学镜头"),
    coverage = 15, good = true, head = true,
}
-- 刺击命中该弱点时，目标护甲仅按 0.25 倍结算，且总伤害翻 1.8 倍
wps:armor_multiplier("wp_optic_lens", "stab", 0.25)
wps:damage_multiplier("wp_optic_lens", "stab", 1.8)
-- 单击打掉至少 10% 血量时，有 60% 概率使目标失明 3 到 6 回合
wps:effect("wp_optic_lens", {
    effect = "blind", chance = 60,
    duration_min_turns = 3, duration_max_turns = 6,
    damage_required_min = 10,
    message = ccb.content.text("镜头碎裂，%s失去了视觉锁定！"),
})
ccb.content.add(wps)
```

`WeakpointSet` 的核心方法与默认值：

- `:weakpoint(options)`：`id` 必填（同一集合内唯一），`coverage` 为非负命中抽取权重（默认 `100`），`good = true` 标明命中对攻击者有利，`head = true` 标记为头部弱点。
- 数值修正方法（参数均为 `weakpoint_id, damage_type, value`）：`:armor_multiplier`（护甲乘数）、`:armor_penalty`（固定减甲值）、`:damage_multiplier`（常规伤害乘数）与 `:critical_multiplier`（暴击伤害乘数）。
- `:effect(weakpoint_id, options)`：支持 `effect`（状态效果 ID）、`chance`（`0..100` 百分比）、`permanent`（布尔）、`duration_min_turns` / `duration_max_turns`（持续回合区间）、`intensity_min` / `intensity_max`、`damage_required_min` / `damage_required_max`（占最大生命值 `0..100` 的百分比门槛）及提示文本 `message`。

---

## 定义怪物与进化分支

### 基础属性、护甲与解剖收获

定义非人类怪物时有一个极易踩中的默认值陷阱：**`Monster` 的 `harvest`（屠宰/拆解收获表）在未填写且未从父模板继承时默认是 `"human"`**！如果你做的是机械体或异界生物，一定要用 `ccb.content.Harvest` 显式配一张专属拆解表：

```lua
local ccb = require("ccb")
-- 先定义拆解无人机尸体时的零件产出（leftovers 默认为 ruined_chunks）
local harvest = ccb.content.Harvest {
    id = "harvest_cleanwater_drone",
    message = "你小心拆下了无人机的完好电子元件。",
    leftovers = "ruined_chunks",
    butchery_requirements = "default",
}
-- 基础保底掉 1..3 块废金属，不超过尸体总质量的 35%
harvest:drop { output = "scrap", category = "flesh", base_minimum = 1, base_maximum = 3, mass_ratio = 0.35 }
ccb.content.add(harvest)
```

有了拆解表、物种和弱点集，就可以用 `ccb.content.Monster` 拼出完整的怪物原型：

```lua
local ccb = require("ccb")
-- 定义完整的巡逻无人机原型（体积 18000 ml = 18 升，质量 12000 g = 12 千克）
local drone = ccb.content.Monster {
    id = "mon_cleanwater_drone",
    name = ccb.content.text("净水巡逻无人机"),
    description = ccb.content.text("悬停巡弋的球形侦察机，外壳接缝处露着光学镜头。"),
    symbol = "d", color = "c_cyan",
    default_faction = "fac_cleanwater_drone", harvest = "harvest_cleanwater_drone",
    death_drops = "ig_cleanwater_drone_drops", death_corpse_type = "BROKEN", -- 死后留下破损残骸（默认 NORMAL）
    volume_ml = 18000, weight_grams = 12000,
    hp = 55, speed = 110, attack_cost = 100,
    melee_skill = 4, melee_dice = 2, melee_sides = 4, dodge = 3,
    vision_day = 35, vision_night = 20,
    aggression = 10, morale = 80, tracking_distance = 8,
}
drone:species("SPECIES_CLEANWATER_SYNTH"):material("steel", 2)
drone:armor("bash", 6):armor("cut", 10):armor("bullet", 8)
drone:weakpoint_set("wps_cleanwater_drone")
drone:weakpoint_family("prof_elec_robotics", { bonus = 2.0, penalty = -1.0 })
drone:anger_trigger("FRIEND_ATTACKED"):flag("SEES"):flag("HEARS"):flag("FLY")
ccb.content.add(drone)
```

`ccb.content.Monster` 常用字段与链式方法速查：

| 分类 | 字段或链式方法 | 单位、取值范围与关键说明 |
| --- | --- | --- |
| **身份与继承** | `id`、`copy_from`、`name`、`plural_name`、`description`、`symbol`、`color`、`looks_like`、`default_faction` | `symbol` 必须为单显示格字符；`copy_from` 可继承已有怪物或原生抽象模板。 |
| **体型与机动** | `volume_ml`、`weight_grams`、`phase`、`hp`、`speed`、`dodge`、`vision_day`、`vision_night`、`luminance` | 体积单位 `ml`，质量单位 `g`；`phase` 取 `'solid' \| 'liquid' \| 'gas' \| 'plasma'`；`vision_*` 单位为地图格。 |
| **近战与抗性** | `attack_cost`、`melee_skill`、`melee_dice`、`melee_sides`、`melee_armor_penetration`、`grab_strength`、`:armor(type, val)`、`:melee_damage(type, val, ap?)` | 普攻基础钝击骰为 `melee_dice`d`melee_sides`，额外附带伤害类型用 `:melee_damage` 叠加；`grab_strength` 默认 `1`。 |
| **心智与感知** | `aggression`、`morale`、`tracking_distance`、`aggressive_to_characters`、`regenerates_morale`、`:anger_trigger`、`:fear_trigger`、`:placate_trigger`、`:track_scent` | `aggression` 范围 `-100..100`；`tracking_distance` 至少为 `3` 格；也可用 `:goal(behavior_id)` 绑定行为树节点。 |
| **尸体与掉落** | `harvest`、`dissect`、`decay`、`death_drops`、`death_corpse_type`、`death_message`、`:on_death(handler_id)` | `harvest` 默认 `"human"`；`death_corpse_type` 取 `'NORMAL' \| 'SPLATTER' \| 'BROKEN' \| 'NO_CORPSE'`（默认 `'NORMAL'`）。 |
| **标签与环境** | `:species(id)`、`:material(id, portions?)`、`:flag(id)`、`:weakpoint_set(id)`、`:weakpoint_family(prof, opts?)`、`:emission(id, interval_turns)`、`:starting_ammo(id, count)` | `:flag` 可叠加 `"SEES"`、`"HEARS"`、`"NOHEAD"`、`"ELECTRONIC"` 等（注意 `"GEN_DORMANT"` 不支持事务构建器）。 |

- **给原版怪物补挂死亡回调**：如果不想重定义整只原版怪物，只需在加载期调用 `ccb.content.bind_monster_death("mon_zombie_hulking", "my_hulk_death_handler")` 即可无损挂载 `CcbMonsterDefinitionDeathPayload` 回调（内含 `monster_type_id`、`position`、`killer` 与 `get_number(key)` 读取临终原生变量）。

### 进化升级与演化监听

CCB 的怪物随世界流逝天数自动进化（如普通丧尸按半衰期蜕变为强壮丧尸）。静态进化参数写在有序数据文件（`*.data.lua`）的 `ccb.content.define_monster` `upgrade` 字段中；而在运行时，你可以用原生同步钩子 `on_monster_upgraded` 捕获每一次蜕变并保留实例身上的自定义变量：

```lua
-- 1. 在 *.data.lua 中用 define_monster 声明半衰期进化（14 天半衰期进化为重装机型）
local ccb = require("ccb")
ccb.content.define_monster {
    id = "mon_cleanwater_drone_scout",
    copy_from = "mon_cleanwater_drone",
    name = ccb.content.text("轻型侦察无人机"),
    upgrade = {
        half_life = 14,                     -- 半衰期天数；固定年龄成长可改用 grow_at_age
        monster = "mon_cleanwater_drone",   -- 也可改填 monster_group 按怪物组随机抽进化目标
    },
}
```

在 `main.lua` 中订阅 `on_monster_upgraded`，当活体怪物原地完成进化时第一时间刷新外观或状态（原地进化会自动保留 `ccb.services.variables` 里的实例变量）：

```lua
local ccb = require("ccb")

-- 2. 在 main.lua 中监听活体怪物的实时进化完成钩子
ccb.runtime.handler("on_drone_evolved", function(payload)
    -- payload.monster 是进化后的活体句柄，保险起见先验有效性
    if not payload or not payload.monster:is_valid() then
        return
    end
    if payload.to_type.value == "mon_cleanwater_drone" then
        -- 刚完成进化的无人机获得永久满士气加成（reason 为 'age_grow' 或 'half_life'）
        ccb.services.monsters.modify_disposition(payload.monster, { morale = 40 })
    end
end, 1)

ccb.runtime.hook("on_monster_upgraded", "on_drone_evolved")
```

---

## 特殊攻击与怪物生成组

### 特殊攻击与命中回调

除了普通近战外，怪物可以挂载拥有独立冷却回合的特殊技能（`ccb.content.MonsterAttack`）。你可以组合条件门控回调（`:policy`）、引擎原生近战结算（`:melee`）以及命中后回调（`:on_hit`）：

```lua
local ccb = require("ccb")
-- 先在 main.lua 注册技能释放判定（返回 true 才出招）与命中后置回调
ccb.runtime.handler("drone_shock_policy", function(payload)
    return payload.target ~= nil and payload.target:is_valid()
end, 1)
ccb.runtime.handler("drone_shock_on_hit", function(payload)
    -- 即使被护甲挡下（total_damage == 0）也会触发；破防造成伤害时追加电击提示
    if payload.total_damage > 0 and payload.target and payload.target:is_valid() then
        ccb.services.message("高压电弧顺着外壳窜入体内！")
    end
end, 1)

-- 定义冷却 5 回合（5 秒）的电击特技，再通过 drone:attack("atk_drone_shock", 5) 挂到怪物上
local shock = ccb.content.MonsterAttack { id = "atk_drone_shock", cooldown = 5 }
shock:policy("drone_shock_policy")
shock:melee {
    move_cost = 110, dodgeable = true, blockable = true, -- 消耗 110 行动点（默认 100）
    damage = { { type = "electric", amount = 12, armor_penetration = 4 } },
    avatar_hit = ccb.content.text("%s的电击探针刺中了你！"),
}
shock:on_hit("drone_shock_on_hit")
ccb.content.add(shock)
```

特殊攻击与回调要点：

- **`MonsterAttack` 选项与绑定**：`cooldown` 默认 `1` 回合；在 `Monster` 上调用 `drone:attack(attack_id, cooldown?)` 可按机型覆盖该特技的冷却回合数。对于不走 `:melee` 的纯脚本特技，还可在怪物构建器上用 `drone:on_attack(attack_id, handler_id)` 绑定机型专属的执行回调。
- **`:policy(handler_id)` 载荷（`MonsterAttackPolicyPayload`）**：含 `attack_id`、`attacker`（`GameHandle`）、`target`（`GameHandle?`）、`attacker_size` 和 `target_size?`；返回 `true` 才允许发动。
- **`:melee(options)` 与 `:on_hit(handler_id)`**：`:melee` 支持 `move_cost`（默认 `100`）、`minimum_hit_size`（默认 `-1` 不限部位大小）、`dodgeable` / `blockable`（默认均为 `true`）、`damage` 数组及 `avatar_hit` / `avatar_miss` / `avatar_no_damage` / `npc_hit` 文案。`:on_hit` 接收 `MonsterAttackResultPayload`（含折算护甲格挡后的 `total_damage`）。

### 怪物生成组与群落权重

世界地形、地图生成与大地图尸潮通常按**怪物生成组**（`ccb.content.MonsterGroup`）抽怪，而不是写死单一怪物 ID。通过 `load_mode = "append"`，你可以无损地把自定义怪物塞进原版生态群落：

```lua
local ccb = require("ccb")

-- 向原版机械巡逻组追加自定义无人机（若组不存在则自动新建）
local grp = ccb.content.MonsterGroup {
    id = "GROUP_ROBOT_PATROL",
    default_monster = "mon_cleanwater_drone_scout",
    load_mode = "append",
}
-- 参数依次为：怪物 ID、权重 120、生成预算倍率 2、最小群规模 1、最大群规模 3
grp:monster("mon_cleanwater_drone", 120, 2, 1, 3, {
    starts = ccb.services.time.duration(3, "days"), -- 灾变 3 天后才开始在自然界刷出
    conditions = { "DAY", "DUSK" },                 -- 仅限白天与黄昏时段生成
})
ccb.content.add(grp)
```

- **`:monster` 与 `:group` 参数含义**：`weight` 为非负抽取权重；`cost_multiplier` 为扣减区域刷怪预算的成本倍率（精英怪建议设高，防止一次刷满屏）；`pack_minimum` 与 `pack_maximum` 控制单次中签刷出的小队只数。
- **`MonsterGroupSpawnOptions` 进阶条件**：支持 `starts` / `ends`（`TimeDuration` 演化时间窗，`ends` 为 0 表示永不下线）、`conditions`（如 `"DAY"`、`"NIGHT"`、`"SUMMER"`、`"WINTER"`）、`event`（节日限定）和 `ammo`（初始弹药区间 `{ { id = "...", minimum = 10, maximum = 30 } }`）。

---

## 战利品掉落表

无论是怪物的 `death_drops`、宝箱柜子里的搜刮物，还是运行时空投物资，统一由 `ccb.content.ItemGroup` 驱动。写掉落表前一定要先分清两种截然不同的抽取模式（`kind`）：

| 模式 `kind` | 抽取概率算法 | `probability` 参数含义 | 典型适用场景 |
| --- | --- | --- | --- |
| **`"collection"`** | **独立逐项判定**：列表里的每一项都会各自掷一次百分骰，可能全出，也可能全空。 | `0..100` 的独立掉落百分比（`100` 代表必掉）。 | 怪物死亡掉落（必掉残骸 + 30% 掉电池）、固定医疗包套组。 |
| **`"distribution"`** | **加权多选一**：把所有子项权重相加，每次只从中按权重随机抽出 **1 项**。 | 正整数相对权重（不要求总和等于 100）。 | 随机武器箱、杂物抽屉、内嵌在套组里的“三选一稀有配件”池。 |

借助 `:entry(options)`，你可以在一张 `"collection"` 表里直接内嵌 `"distribution"` 子池，并精细控制生成数量、剩余电量、预装弹药与密封外包装：

```lua
local ccb = require("ccb")
-- 新建无人机死亡战利品表：collection 模式下每一项按百分率独立掷骰
local drops = ccb.content.ItemGroup { id = "ig_cleanwater_drone_drops", kind = "collection" }
drops:entry { item = "scrap", probability = 85, count = { 2, 4 } }
drops:entry { item = "light_battery_cell", probability = 40, charges = { 20, 80 } }
-- 25% 概率从内嵌加权池（distribution）里三选一抽出一件密封战利品
drops:entry {
    probability = 25,
    distribution = {
        { item = "water_purifier", probability = 50, charges = { 5, 10 }, container = "bag_plastic", sealed = true },
        { item = "9mm", probability = 35, charges = { 15, 30 } },
        { group = "tools_electronics", probability = 15 },
    },
}
ccb.content.add(drops)

-- 想往原版杂物组里无损塞新物品？用 extend_item_group（kind 必须与目标原组一致）
local patch = ccb.content.ItemGroup { id = "electronics", kind = "distribution" }
patch:item("light_battery_cell", 15)
ccb.content.extend_item_group(patch)
```

`ItemGroup` 构建器与 `:entry` 的关键字段与默认值：

- **顶层选项**：`with_ammo` 与 `with_magazine`（`0..100` 百分比，决定该组产出的枪械或工具自带弹药与弹匣的概率）；`container`、`sealed`（默认 `true`）与 `overflow`（`'none' | 'spill' | 'discard'`）可将整组产出打包进同一个容器。
- **快捷方法 vs `:entry(options)`**：简单单品或引用子组可直接调 `:item(item_id, probability?, variant?)` 和 `:group(group_id, probability?)`；需要定制 `count = { 最少, 最多 }`、`charges = { 最少, 最多 }`（端点填 `-1` 使用原生默认满载逻辑）、`ammo = { item = "..." }`、`container`（填 `"null"` 可剥除物品自带默认包装）、`damage = { 最小破损, 最大破损 }`、`dirt`、`flags` 或 `collection` / `distribution` 内嵌池时用 `:entry`。
- **三种提交方式**：`ccb.content.add` 用于注册全新 ID；`ccb.content.extend_item_group` 在保留原版旧条目的前提下追加新条目（事务失败自动回滚）；`ccb.content.upsert_item_group` 则在当前 Mod 加载顺位新增或整张替换同名物品组。

---

## 运行时生物、刷怪与尸潮控制

进入世界后，Lua 脚本通过四个职责分明的运行时服务管理附近生物与远方尸潮。

### 通用生物查询与视线检定

`ccb.services.creatures` 同时兼容玩家化身（Avatar）、NPC 与怪物，适合编写不分物种的索敌扫描、视线（LoS）检测、快照读取以及通用扣血与治疗：

```lua
local ccb = require("ccb")
local function scan_visible_threats()
    local avatar = ccb.services.creatures.avatar()
    -- 搜索半径 25 格内当前视线可见的敌对怪物（单页最多取 16 只；观察者失效时返回 ok = false）
    local page = ccb.services.creatures.nearby(avatar, {
        radius = 25, kind = "monster", attitude = "hostile", visible_only = true, limit = 16,
    })
    if page.ok == false then return 0 end
    for _, entry in ipairs(page.items) do
        local h = entry.handle
        -- 读取脱离底层内存的快照，安全检查血量与地图几何视线
        local snap_res = h:is_valid() and ccb.services.creatures.snapshot(h) or nil
        local los_res = h:is_valid() and ccb.services.creatures.has_line_of_sight(avatar, h) or nil
        if snap_res and snap_res.ok and los_res and los_res.ok and los_res.value then
            ccb.services.diagnostic(string.format("锁定威胁 %s：生命 %d/%d，速度 %d",
                snap_res.value.display_name, snap_res.value.hp, snap_res.value.hp_max, snap_res.value.speed))
        end
    end
    return page.total
end
```

`ccb.services.creatures` 常用接口速览：

- **身份与空间检索**：`avatar()` 获取当前玩家句柄；`at(abs_ms_pos, allow_hallucination?)` 查询指定绝对地图格上的活体句柄（`allow_hallucination` 默认 `true`）；`nearby(observer, options?)` 支持按 `radius`、`kind`（`'any' | 'character' | 'avatar' | 'npc' | 'monster'`）、`attitude`（`'any' | 'hostile'`）、`visible_only`、`include_avatar` 与 `limit`（`1..256`）分页扫描。
- **只读快照与特征判断**：`snapshot(handle)` 返回 `CcbCreatureSnapshot`（含 `kind`、`hp`、`hp_max`、`hp_percent`、`speed`、`moves`、`position`、`type_id`，怪物还会额外附带 `friendly`、`friendly_value`、`anger`、`morale`、`vision_range`）；`has_species(h, species_id)`、`has_flag(h, flag_id)`、`has_flag_text(h, raw_flag)` 与 `volume_ml(h)`（返回毫升 `ml`）。
- **三类视觉判断的差别**：`can_see(observer, target)` 走生物自身的感官与光照视野；`player_can_see(target)` 判断当前玩家屏幕视角是否可见；`has_line_of_sight(observer, target)` 仅做地图几何遮挡检测，不受黑暗影响；`visible_monsters(avatar, dir)` 按 `"N"`、`"SE"` 等方位汇总安全模式告警。
- **通用伤害与治疗**：`damage(target, damage_type_id, amount, opts?)` 与 `heal(target, body_part_id, amount)`（对怪物直接增减总聚合生命值）。

### 怪物驯服、士气与个体控制

当目标明确是怪物时，`ccb.services.monsters` 提供宠物驯化、怒气与士气微调、召唤物限时、强制施法以及按物种或怪物组统计数量的能力：

```lua
local ccb = require("ccb")
local function tame_and_empower_drone(drone_handle, avatar_handle)
    if not drone_handle:is_valid() then return false end
    -- 设为永久友好（内部 friendly 置为 -1；传 false 则归零恢复野生）
    local friend_res = ccb.services.monsters.set_friendly(drone_handle, true)
    if not friend_res.ok then return false end
    -- 平息怒气并提振士气（friendly 填正整数则代表按回合递减的临时友好度）
    ccb.services.monsters.set_disposition(drone_handle, { anger = 0, morale = 100, friendly = -1 })
    -- 绑定为持续 30 分钟的临时召唤随从，到期消失且不留尸体掉落（false）
    local span = ccb.services.time.duration(30, "minutes")
    ccb.services.monsters.set_summon(drone_handle, span, avatar_handle, false)
    -- 立即令该无人机在自身格子释放一次法术技能，不受常规特技冷却回合限制
    local pulse_spell = ccb.services.types.id("spell", "cleanwater_emp_burst")
    if pulse_spell:is_valid() then
        ccb.services.monsters.cast_spell(drone_handle, pulse_spell, { min_level = 2 })
    end
    return true
end
```

`ccb.services.monsters` 核心方法与运行期细节：

- **驯服与情绪调整**：`set_friendly(mon, true)` 将原生友好度设为 `-1`（永久友好驯服）；`set_disposition(mon, { anger?, morale?, friendly? })` 直接覆写数值（其中 `friendly > 0` 为随回合衰减的临时安抚回合数，`0` 为非友好，`< 0` 为永久友好），`modify_disposition(mon, deltas)` 则按有符号增量加减。
- **技能触发、血量与死亡**：怪物普通特技冷却由 `MonsterAttack` 的 `cooldown` 与 `:policy` 回调自动流转；若需在脚本事件里无视当前冷却立即放技能，调用 `cast_spell(mon, spell_id, { hit_self?, min_level?, max_level? })`。`set_hp(mon, hp)` 直接写入底层生命值；`die(mon, { remove_corpse?, suppress_message? })` 触发完整的原生死亡结算与死亡回调（`remove_corpse = true` 会跳过 `death_drops`）。
- **免分页高速计数与检索**：`nearby(origin, radius, ids?)` 返回同 Z 层 `0..1000` 格内的怪物句柄数组；`seeing_position(pos, radius)` 返回当前能看见指定格子的所有怪物；`count_nearby`、`count_species_nearby` 和 `count_groups_nearby` 支持 `{ radius? = 1000, attitude? = "hostile" | "friendly" | "both" }`（`attitude` 默认只算 `"hostile"`）。

### 在坐标周围安全刷怪与生成队伍

想在玩家附近刷伏兵或护卫 NPC，**千万不要自己硬算一个坐标强塞进去**——万一那格正好是墙壁或深水就会卡死。`ccb.services.spawns` 会自动在圆环半径（`0..60` 格）内搜索合法落点：

```lua
local ccb = require("ccb")

local function deploy_ambush_and_scout(center_abs_ms)
    local group_id = ccb.services.types.id("monster_group", "GROUP_ROBOT_PATROL")
    -- 在中心点外围 5..12 格的室外合法空地上随机刷出一支 4 只规模的无人机小队
    local pack_res = ccb.services.spawns.population(group_id, center_abs_ms, {
        count = 4,
        min_radius = 5,
        max_radius = 12,
        outdoor_only = true,
    })
    -- 在中心点 1..3 格内安全生成一名带唯一身份标识的侦察员 NPC，防止重复刷出克隆人
    local npc_tpl = ccb.services.types.id("npc_template", "cleanwater_field_scout")
    local npc_res = npc_tpl:is_valid() and ccb.services.spawns.npc(npc_tpl, center_abs_ms, {
        min_radius = 1,
        max_radius = 3,
        unique_id = "cleanwater_scout_alpha",
    }) or nil
    return (pack_res.ok and pack_res.value.spawned or 0), (npc_res and npc_res.ok)
end
```

`ccb.services.spawns` 的生成函数与默认行为：

- **单只刷怪**：`monster(mon_id, pos, radius?, upgrade?)` 从中心向外按最近可用圆环落点，`radius` 默认 `0`（`0..60`），**`upgrade` 默认为 `true`**（放置后立即按当前世界天数结算一次自然进化！）。若需精细定制，改用 `monster_configured(mon_id, pos, opts)` 或按权重抽组的 `monster_from_group(group_id, pos, opts)`。
- **`CcbMonsterSpawnOptions` 完整开关**：支持 `min_radius` / `max_radius`（`0..60`）、`outdoor_only` / `indoor_only`（二者互斥）、`open_air_allowed`、`upgrade`、`friendly`、`pet`（直接标记为玩家宠物）、`pacified`、`hallucination`、`temporary_drop_items`、`name`、`summoner` 与 `lifespan`。无合法空位时返回 `ok = false`（错误码为 `"blocked"`），绝不会穿墙。
- **批量刷怪群与 NPC**：`population(mon_or_group_id, pos, opts)` 一次性投放多只（`min_radius` 默认 `1`，`max_radius` 默认 `10`，可混刷 `hallucinations` 数量；传入 `monster_group` 时每次尝试都会重新按权重抽样）；`npc(template_id, pos, opts)` 按模板生成活体 NPC，支持 `unique_id`、`traits`（变异特征数组）与 `lifespan`。此外还提供 `hallucination`、`hostile_hallucination`、`group_members` 与 `choose_monster_from_group`。

### 大地图尸潮侦测、引诱与驱散

当剧情需要“拉响警报引来周边城镇尸潮”或“启动声波塔驱散方圆十格内的游荡尸群”时，就轮到 `ccb.services.hordes` 登场了。注意它的坐标分工：**区域查询中心统一传绝对大地图格坐标（`abs_omt`），而具体尸潮实体的出生点、行进目的地与声源广播点传绝对地图小格坐标（`abs_ms`）**：

```lua
local ccb = require("ccb")
local function pulse_lure_or_disperse(avatar_abs_ms, lure_abs_ms)
    -- 将玩家所在的精细地图小格投影成绝对大地图格（abs_omt），并向周边广播声光信号
    local center_omt = ccb.services.coords.project_to(avatar_abs_ms, "omt")
    local sum, limits = ccb.services.hordes.summary(center_omt), ccb.services.hordes.limits()
    ccb.services.hordes.broadcast_signal(lure_abs_ms, math.min(60, limits.maximum_signal_power))
    -- 分页检索周围 4 个大地图格半径内的活跃与游荡尸潮实体
    local page = ccb.services.hordes.entities(center_omt, {
        radius = math.min(4, limits.maximum_radius), flavors = { "active", "idle" }, limit = 32,
    })
    for _, ent in ipairs(page.items) do
        if ent.token:is_valid() then
            -- 距诱饵 <= 12 格直接驱散移除（移除后 token 立即作废），更外围实体则以强度 40 导向诱饵
            if ent.position:game_distance(lure_abs_ms) <= 12 then
                ccb.services.hordes.remove_entity(ent.token)
            else
                ccb.services.hordes.alert_entity(ent.token, lure_abs_ms, 40)
            end
        end
    end
    return sum.estimated_size
end
```

`ccb.services.hordes` 完整能力速查表：

| 分类 | 核心函数 | 坐标/令牌要求与关键行为 |
| --- | --- | --- |
| **配额与图鉴** | `limits()`、`definitions(opts?)`、`definition(group_id)`、`monsters(group_id, recursive?, opts?)`、`contains(group_id, mon_id)` | 查询引擎允许的最大半径、信号强度上限（`CcbHordeLimits`）以及注册为尸潮组的怪物名录。 |
| **态势感知** | `summary(abs_omt)`、`entities(abs_omt, opts?)`、`entity(token)` | 只扫描已存在的大地图（`existing_only = true`，不会强行生成未探索区块）；`flavors` 可筛 `"active"`、`"idle"`、`"dormant"`、`"immobile"`。 |
| **实体生成与引诱** | `spawn_entity(abs_ms, mon_id)`、`alert_entity(token, dest_abs_ms, intensity)`、`broadcast_signal(center_abs_ms, power)` | `spawn_entity` 在大地图层插入单只追踪实体并返回有效 `HordeEntityToken`；`alert_entity` 精确引导单只实体（提交后令牌继续有效）；`broadcast_signal` 按子地图归一化广播范围吸引信号。 |
| **实体驱散** | `remove_entity(token)` | 从大地图彻底移除该尸潮实体，提交后原 `HordeEntityToken` 立即变为失效状态。 |
| **旧式子地图群组** | `legacy_groups(abs_omt, opts?)`、`legacy_group(tok)`、`spawn_legacy_group(opts)`、`update_legacy_group(tok, opts)`、`remove_legacy_group(tok)` | 兼容基于绝对子地图坐标（`abs_sm`）和 `LegacyHordeToken` 的传统人口池尸群，支持调整 `population`、`interest`（`15..100`）与 `behavior`（`'none' \| 'city' \| 'roam' \| 'nemesis'`）。 |

---

## 相关教程与 API 字典

- **进阶教程推荐**：
  - [内容注册与数据加载](content-data-lua.md)：掌握 `ccb.content` 构建器事务校验、加载顺序与 `*.data.lua` 规则。
  - [运行时脚本与服务调用](scripting-and-services.md)：深入理解 `GameHandle`、`CcbResult` 错误信封与世界回调读写边界。
  - [局部地图、坐标与建筑生成](local-map-and-mapgen.md)：学习坐标空间换算、在自定义建筑里预埋战利品组与刷怪点。
  - [大地图、区域与天气环境](overmap-zones-and-weather.md)：结合大地图搜索与天气变化联动尸潮迁徙。
  - [NPC、派系与营地建设](npcs-factions-and-camps.md)：配置人类幸存者派系、同伴 NPC 模板与基地防御。
  - [原生钩子与自定义事件](native-hooks-and-events.md)：查阅包括 `on_monster_upgraded` 在内的同步钩子与跨 Mod 事件总线。
- **API 参考字典分册**：
  - [内容构建字典](../api/lua/v1/reference/content.md#monsterdefinition)：查阅 `MonsterDefinition`、`MonsterAttackDefinition`、`MonsterGroupDefinition`、`WeakpointSetDefinition`、`HarvestDefinition` 与 `ItemGroupDefinition` 全部字段。
  - [战斗、怪物与尸潮服务](../api/lua/v1/reference/services-combat.md#ccbcreaturesapi)：查阅 `ccb.services.creatures`、`monsters`、`spawns` 与 `hordes` 逐函数卡片。
  - [运行期与事件字典](../api/lua/v1/reference/runtime-and-events.md) · [常用接口速查表](../api/lua/v1/cheatsheet.md)。
