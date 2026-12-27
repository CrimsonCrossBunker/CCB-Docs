---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.active-items-buffs-and-tasks
title: 做道具、法术和效果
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
- data/mods/Lua_First_Example/content/magic_and_spells.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
- data/mods/Lua_First_Example/runtime/tasks_and_state.lua
- data/mods/dda/bionics.lua
- data/mods/dda/mutations.lua
source_symbols:
- on_use
- lua_impact
- EffectType
- define_spell
source_queries:
- ccb.tasks
- CcbPlatformContent.Bionic
- define_mutation
source_fingerprint: a4efcd2914065cfbb2e48a277b683b7e15a69b2613106b6eebb07bd50214772c
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 8648ca2a1e9ea5a75a929ee9641d087b068254481004eedf8c242c578bc4b674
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/active-items-buffs-and-tasks/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/magic_and_spells.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/magic_and_spells.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
- path: data/mods/Lua_First_Example/runtime/tasks_and_state.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/tasks_and_state.lua
- path: data/mods/dda/bionics.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/bionics.lua
- path: data/mods/dda/mutations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/mutations.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.active-items-buffs-and-tasks%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.active-items-buffs-and-tasks%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 做道具、法术和效果

当一件装备需要消耗电量与冷却时间、挂上多层逐渐衰减的状态效果、联动可开关的突变与仿生插件（CBM）、施放随等级成长的区域法术，或者让某段逻辑“每隔 10 回合脉冲一次且关游戏读档后照常继续”时，就需要把 `ccb.content` 的静态定义与 `ccb.runtime`、`ccb.services`、`ccb.state`、`ccb.tasks` 组合起来。

---

## 跨存档机制与回调规则

在编写任何主动技能或定时效果之前，先记住 CCB 运行时的四条铁律（完整背景见 [加载顺序与存档规则](../lifecycle-and-architecture.md)）：

1. **所有跨阶段回调都用字符串名注册**：无论是物品 `:on_use`、突变 `on_activate`、法术 `:lua_impact` 还是定时任务 `ccb.tasks.after`，引擎存进定义表和存档文件的都是 `ccb.runtime.handler(id, fn, payload_version?)` 的字符串 `id`，绝不能传匿名闭包给存档层。建议始终把第 3 个参数 `payload_version` 显式写成整数（如 `1`），方便日后升级存档结构。
2. **实体句柄用前必验、用完即弃**：回调收到的角色、怪物、物品、载具 `GameHandle` 带有世代校验。操作前先判断 `actor and actor:is_valid()`；**严禁把 `GameHandle` 缓存到 Lua 模块表里跨回合复用**。
3. **强类型 ID 与返回信封**：运行时服务不直接收裸字符串 ID，统一用 `ccb.services.types.id(kind, raw_id)` 构造（如 `id("effect", "bleed")`、`id("mutation", "NIGHTVISION")`、`id("bionic", "bio_ads")`、`id("spell", "my_pulse")`），时长统一用 `ccb.services.time.duration(n, "turn")`。绝大多数写操作返回 `CcbResult` 信封，先检查 `res.ok`，成功取 `res.value`，失败读 `res.error.message`。
4. **冷却与倒计时不要放进 Lua 局部变量**：模块局部变量在退出重进存档或脚本热重载时会全部丢失。角色级开关与冷却存进 `ccb.state.character`，世界级状态存进 `ccb.state.world`，单件物品或单个怪物的私有变量存进 `ccb.services.variables`，延迟与周期结算统一交给 `ccb.tasks`。

---

## 主动工具与充能冷却

### 电量消耗与持续激活

主动工具分为两类：**瞬发扣费工具**（按一次扣固定电量）和**持续运转工具**（像手电筒、干扰器一样开启后每回合耗电并执行 `:on_tick`）。先用 `:tool` 与 `:magazine_pocket` 配置电源，再用 `:on_use` 的**整数返回值**决定本次实际扣除多少充能：

```lua
local ccb = require("ccb")
local content = ccb.content

local scanner = content.Item { id = "my_pulse_scanner", name = "生物脉冲扫描仪", symbol = ";" }
scanner:mass_grams(340):volume_ml(260) -- 340 克、260 毫升
scanner:tool {
    ammo_types = { "battery" },
    max_charges = 100,
    initial_charges = 50,
    charges_per_use = 10, -- 激活前的最低电量预检门槛（不足 10 点电量时引擎直接拦截）
}
-- 挂载刚性电池仓以容纳 100 点电池充能
scanner:magazine_pocket { ammo_capacities = { battery = 100 }, rigid = true }
scanner:on_use("my_use_scanner", content.text("发射扫描脉冲"))
content.add(scanner)
```

配套的 `on_use` 回调通过返回整数控制扣电；条件不满足时返回 `0` 就不会白扣玩家电量：

```lua
-- 注册版本为 1 的使用回调；返回非负整数代表本次实际扣除的电量
ccb.runtime.handler("my_use_scanner", function(ctx)
    local actor = ctx.character
    -- 地图机制触发时 character 可能为 nil，调用服务前必须先验句柄有效性
    if not actor or not actor:is_valid() then return 0 end
    local count = ccb.services.monsters.count_nearby(ctx.item_position, nil, { radius = 25 })
    if not count.ok then return 0 end -- 查询失败时返回 0，不白扣玩家电量
    ctx:message(string.format("25 格内探测到 %d 个敌对目标。", count.value), "info")
    return 10 -- 实际扣除 10 点充能
end, 1)
```

如果你要做“开启后变形成点亮状态、每回合自动触发效果、电量耗尽自动变回关闭状态”的持续型工具，可以把 `:transform_into`、`ctx:transform(..., true)` 和 `:on_tick` 串起来：

```lua
local beacon_on = content.Item {
    id = "my_beacon_on", copy_from = "my_pulse_scanner",
    name = content.text("生物脉冲扫描仪 - 开启"), light = 12, -- 开启期间提供 12 强度照明
}
beacon_on:tool { turns_per_charge = 5 } -- 激活状态下每 5 回合自动消耗 1 点电量
beacon_on:transform_into { target = "my_pulse_scanner" } -- 电量耗尽时自动变回关闭态物品
beacon_on:clear_use_actions() -- 清空继承来的“开启”动作，替换为“关闭”动作
beacon_on:on_use("my_turn_off_beacon", content.text("关闭扫描仪"))
-- 每回合触发一次；注意物品丢在地上运转时 ctx.character 为 nil，回调内应读 ctx.item_position
beacon_on:on_tick("my_tick_beacon")
content.add(beacon_on)
```

充能与持续运转的关键规则：

- `charges_per_use` vs 回调返回值：`:tool` 里的 `charges_per_use` 负责在进入 Lua 回调前做**最低剩余电量门槛检查**（不足时引擎直接提示电量不够）；真正扣除多少充能**完全由 `on_use` 回调返回的整数决定**。
- `ctx:transform(target_id, true)`：第二个参数传 `true` 会启动物品的原生主动处理（active processing），让引擎按 `turns_per_charge` 自动扣减电量，并在电量归零或倒计时结束（`countdown_turns`）时自动变回 `:transform_into` 指定的目标物品。
- `:on_tick(handler_id)`：物品处于激活状态期间，每当引擎主动处理推进该物品时调用一次。回调收到与 `on_use` 相同结构的 `ItemUseContext`；**注意物品丢在地上运转时 `ctx.character` 为 `nil`**，因此 `:on_tick` 内应优先使用 `ctx.item` 与 `ctx.item_position`，不要假定一定有持有人。返回 `0` 或 `nil` 代表正常维持运转。

### 角色冷却与单件冷却

做技能药剂或实验装置时，经常需要“冷却 60 回合”或“消耗背包里一节专用电容”。应当根据设计意图选择冷却存储位置：

- **角色共享冷却（`ccb.state.character`）**：不管背包里带了几个同款注射器，同一名角色在冷却期内都不能再次注射。
- **单件物品独立冷却（`ccb.services.variables`）**：每把装置各自独立计时，换另一把备用装置仍可立即激发。

```lua
ccb.runtime.handler("my_use_nano_tonic", function(ctx)
    local actor = ctx.character
    if not actor or not actor:is_valid() then return 0 end
    -- 读取当前绝对回合数（1 回合 = 1 秒），直接对比解锁回合在睡眠/远行快进后依然精确
    local now = ccb.services.time.now().turn
    local item_cd = ccb.services.variables.get_number(ctx.item, "ready_turn")
    if item_cd.ok and (item_cd.value.value or 0) > now then
        ctx:message("这支注射器还在散热冷却中。", "bad"); return 0
    end
    -- 检查并原子扣除 1 枚专用电容芯（不足时 ok 为 false，不会误扣部分物品）
    local cell = ccb.services.types.id("item", "my_cleanwater_cell")
    if not ccb.services.inventory.consume(actor, cell, 1).ok then
        ctx:message("缺少净水电容芯，无法启动注射。", "bad"); return 0
    end
    -- 将 60 回合冷却截止时间写入当前这支物品实例的私有变量（跨存档持久化）
    ccb.services.variables.set(ctx.item, "ready_turn", now + 60, { include_before = false })
    ctx:message("纳米强心剂开始注入。", "good")
    return 0
end, 1)
```

*(角色共享冷却的完整范例见主仓库 `data/mods/Lua_First_Example/runtime/nano_tonic.lua`。)*

- `ccb.services.time.now().turn`（或 `time.snapshot().turn`）：读取当前游戏绝对回合整数（标准 1 回合 = 1 秒），直接存目标解锁回合 `now + 60` 比每回合递减计数器快得多，且睡眠或远行跳过大量时间后依然零误差。
- `ccb.services.inventory.consume(character, item_id, count)`：直接从指定角色身上扣除指定数量的耗材物品，成功时 `ok == true`，材料不足时 `ok == false` 且不会误删部分物品。

---

## 状态效果与强度衰减

### 层数上限与自然衰减

`ccb.content.EffectType` 用于注册角色与怪物共用的状态效果（Buff / Debuff）。当一个效果支持叠层（`maximum_intensity > 1`）时，可以为每一层单独追加名称、说明与衰减提示，并让引擎按固定间隔自动降层：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 构造表中的 name 与 description 对应第 1 层强度
local surge = content.EffectType {
    id = "my_stim_surge",
    name = content.text("肾上腺微热"),
    description = content.text("心率略微加快，动作更轻快。"),
    apply_message = content.text("一股暖流涌向四肢！"),
    remove_message = content.text("亢奋感彻底消退了。"),
    rating = "good", -- 状态提示颜色倾向（默认 'neutral'）
    maximum_intensity = 3, -- 最高叠加 3 层（默认 1）
    intensity_add_value = 1, -- 重复施加时自动 +1 层（默认 0）
    duration_add_percent = 50, -- 重复施加时按新时长的 50% 累加剩余时间（默认 100）
    intensity_decay_tick = 20, -- 每隔 20 回合自动降 1 层（intensity_decay_step = -1）
    intensity_decay_step = -1,
}
-- 依次追加第 2 层、第 3 层的名称与说明文字
surge:name(content.text("肾上腺亢奋")):name(content.text("肾上腺过载"))
surge:description(content.text("反应大幅提升。")):description(content.text("肌肉紧绷到极限。"))
surge:decay_message(content.text("药效回落到了微热阶段。"), "neutral")
content.add(surge)
```

`EffectType` 叠层与衰减字段的精确默认值（若多个 Mod 共用同一效果 ID，可改用 `content.upsert_effect_type(surge)`）：

| 字段名 | 默认值 | 机制说明 |
| --- | --- | --- |
| `rating` | `'neutral'` | 消息配色倾向：`'neutral'`、`'good'`、`'bad'` 或 `'mixed'` |
| `maximum_intensity` | `1` | 最大可叠加层数（正整数） |
| `maximum_effective_intensity` | `0` | 参与属性修正计算的有效层数封顶；`0` 表示不额外封顶 |
| `maximum_duration_turns` | `31536000` | 持续时间上限（回合，默认约 1 标准年） |
| `duration_add_percent` | `100` | 重复施加同效果时，新时长折算叠加进剩余时长的百分比 |
| `intensity_add_value` | `0` | 重复施加时自动增加的层数（填 `1` 即每次重挂自动 `+1` 层） |
| `intensity_duration_turns` | `0` | 大于 `0` 时，由剩余总时长除以该值自动换算当前层数 |
| `intensity_decay_tick` | `0` | 每隔多少回合执行一次层数衰减；`0` 表示不按固定节拍衰减 |
| `intensity_decay_step` | `-1` | 每次衰减周期变化的层数（默认 `-1` 即每跳降 1 层；填正数则随时间加深） |
| `intensity_decay_removes` | `false` | 层数衰减跌破 1 层时是否直接移除该状态效果 |
| `show_intensity` / `show_in_info` | `true` / `false` | 是否在状态栏显示层数、是否在角色/物品面板展示详情 |
| `main_parts_only` / `part_descriptions` | `false` / `false` | 仅限主肢体挂载、按具体身体部位切换状态描述 |

- **多强度文本序列**：构造表里的 `name` 与 `description` 对应**第 1 层**；后续每次链式调用 `:name(text)`、`:description(text)`、`:apply_message(text, rating)`、`:decay_message(text, rating)` 依次对应第 2 层、第 3 层……若层数超出已填条数，高阶层数自动沿用最后一条文本。

### 属性修正与抗性免疫

状态效果本身无需每回合跑 Lua 脚本就能直接修改四维属性、速度、耐力、疼痛、肢体评分，并声明哪些突变或状态可以抵抗、免疫或驱散它：

```lua
-- 克隆本 Mod 已暂存的状态效果，为其补充线性属性修正与免疫抗性规则
local toxin = content.edit_effect_type("my_stim_surge")
-- 未抵抗时速度加成 = 10 + (层数 - 1) * 5；被抵抗时降为 4 + (层数 - 1) * 2
toxin:modifier("speed", "amount", {
    base = 10, per_intensity = 5,
    resisted_base = 4, resisted_per_intensity = 2,
})
toxin:modifier("strength", "amount", { base = 1, per_intensity = 1 })
toxin:modifier("stamina", "amount", { base = 15, per_intensity = 10 })
toxin:limb_score("reaction", { multiplier = 1.1, per_intensity = 0.05 }) -- 缩放反应肢体评分
toxin:resist_trait("CHEMIMBALANCE") -- 拥有该突变时自动切换至 resisted_* 数值
-- *_optional_effect 允许引用可选 Mod 的效果 ID，对方未启用时不会报错
toxin:removes_optional_effect("winded")
toxin:blocks_optional_effect("sleep")
toxin:immune_character_flag("PARAIMMUNE")
content.edit(toxin)
```

修正器与抗性链式方法详解：

- `:modifier(kind, action, options)`：
    - `kind` 支持四维与战斗属性（`'strength'`、`'dexterity'`、`'intelligence'`、`'perception'`、`'speed'`、`'dodge'`、`'hit'`、`'bash'`、`'cut'`），以及生理结算项（`'stamina'`、`'pain'`、`'hurt'`、`'healing'`、`'healing_head'`、`'healing_torso'`、`'cough'`、`'vomiting'`、`'sleepiness'`、`'thirst'`、`'hunger'`、`'focus'`、`'radiation'`、`'health'`、`'stimulant'` 等）。
    - `action`：常驻属性与治疗只接受 `'amount'`；周期性发作项（如咳嗽、呕吐、周期扣血/扣耐力）还支持 `'minimum'`、`'maximum'`、`'tick'`（发作间隔）、`'chance_numerator'` 与 `'chance_denominator'`。
    - **强度线性公式**：未受抵抗时生效值为 `base + (intensity - 1) * per_intensity`；目标处于抵抗状态时改用 `resisted_base + (intensity - 1) * resisted_per_intensity`（四个系数均**默认 `0`**）。
- `:limb_score(score_id, options)`：按 `multiplier + (intensity - 1) * per_intensity` 缩放肢体机能评分（`multiplier` **默认 `1.0`**，`per_intensity` **默认 `0.0`**）。
- `:enchantment(ench_id)` 与 `:vitamin(vit_id, options)`：直接挂载原生附魔修饰器，或按层数调整维生素增减速率与吸收倍率。
- **抗性、免疫与互斥方法**：
    - `:resist_trait(trait_id)` / `:resist_effect(effect_id)` / `:resist_optional_effect(id)`：当目标拥有对应突变或状态时切换至 `resisted_*` 减半数值（`*_optional_effect` 允许引用其他可选 Mod 定义的效果 ID，缺失时不报错）。
    - `:immune_character_flag(flag_id)` / `:immune_bodypart_flag(flag_id)`：拥有指定角色标签或肢体标签（如机械义肢）时彻底免疫该效果。
    - `:removes_effect(id)` / `:blocks_effect(id)`（及对应的 `*_optional_effect`）：生效时自动驱散指定旧效果，并在持续期间阻止指定效果挂上。
    - `:flag(flag_id)`：为状态效果本身打上原生行为标签。

### 运行时增删与查询

在回调函数中，通过 `ccb.services.effects`（完整签名见 [角色与属性服务](../reference/services-characters.md)）对任意玩家、NPC 或怪物增删查改状态效果：

```lua
-- 查询目标是否已达 2 层亢奋：已达则再升 1 层，否则新挂 45 回合 1 层效果
local function boost_or_refresh_surge(creature)
    local types = ccb.services.types
    local eff = types.id("effect", "my_stim_surge") -- 注意类型标签为 "effect"
    -- 第 3 个参数传 nil 表示匹配任意部位/全身，第 4 个参数 2 限定最低层数 >= 2
    local has_res = ccb.services.effects.has(creature, eff, nil, 2)
    if has_res.ok and has_res.value then
        return ccb.services.effects.adjust_intensity(creature, eff, 1)
    end
    local dur = ccb.services.time.duration(45, "turn")
    return ccb.services.effects.add(creature, eff, dur, { intensity = 1 })
end
```

`ccb.services.effects` 常用方法速查：

- `effects.add(creature, effect_id, duration, options?)`：施加状态效果。即使 `duration` 为 `0` 或负数也会先挂上一次再于下次结算过期；`options` 支持 `{ intensity = 1, body_part = GameId, permanent = false, force = false }`（`force = true` 无视普通免疫规则）。
- `effects.has(creature, effect_id, body_part?, min_intensity?)`：检查是否存在该效果（`body_part` 省略时匹配全身或任意部位；`min_intensity` 可限定最低层数），`res.value` 为布尔值。
- `effects.exact_intensity(creature, effect_id, body_part?)`：精确查询全身（省略 `body_part`）或特定部位的当前层数，未挂上时 `res.value` 为 `nil`。
- `effects.get(creature, effect_id, body_part?)` / `effects.list(creature, limit?)`：读取含剩余时长、有效强度、抗性列表的只读快照 `CcbEffectSnapshot`（未找到时 `get` 返回 `not_found` 错误码）。
- `effects.update(creature, effect_id, options)` / `effects.adjust_intensity(creature, effect_id, delta, body_part?)`：直接改写现有效果的目标时长/层数，或在当前层数基础上加减 `delta`。
- `effects.remove(creature, effect_id, body_part?)`：移除指定部位的效果；省略 `body_part` 时一次性清除角色身上所有部位的该效果实例。

---

## 突变体系与主动特征

### 突变分类与进化关系

一套完整的突变进化树由 `MutationCategory`（诱变剂路线与破限阈值）和一组通过前置、互斥、进化升级相连的 `Mutation` 构成：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 注册自定义突变进化分类与破限阈值规则
content.add(content.MutationCategory {
    id = "MY_CYBER_CAT",
    name = content.text("神经共振"),
    threshold_mutation = "MY_THRESH_CYBER", -- 破限时授予的阈值突变 ID
    mutagen_message = content.text("电流顺着脊柱蔓延，视界变得无比清晰。"),
    memorial_message = "跨越了神经共振阈值。",
    vitamin = "mutagen_alpha",
    threshold_minimum = 2200, -- 尝试破限所需的最低诱变维生素积累量（默认 2200）
    skip_consistency_test = true, -- 独立小型分类设为 true 可跳过原版全树配平自检（默认 false）
})
```

在 `main.lua` 中使用 `content.Mutation` 构建进化节点时，**前置、互斥与后继进化统一通过 `:relationship(kind, target_id)` 链式声明**：

```lua
local optic = content.Mutation {
    id = "MY_OPTIC_FILTER",
    name = content.text("偏振滤光瞳"),
    description = content.text("可过滤强光炫目，并能继续进化为热成像视觉。"),
    points = 2, -- 建卡特性消耗 2 点（默认 0）
    vitamin_cost = 100, -- 诱变进化消耗 100 单位维生素（默认 100）
    visibility = 1,
    ugliness = 0,
    starting_trait = true, -- 允许在新建角色时直接选取（默认 false）
    purifiable = true, -- 允许被净化剂洗掉（默认 true）
    categories = { "MY_CYBER_CAT" },
    types = { "VISION" }, -- 同一 types 分组内默认互斥
}
-- 链式声明进化图谱：前置、冲突移除、覆盖升级（changes_to）与派生解锁（leads_to）
optic:relationship("prereq", "NIGHTVISION")
optic:relationship("cancel", "MYOPIC")
optic:relationship("replace_with", "MY_OPTIC_THERMAL")
optic:relationship("lead_to", "MY_NEURAL_REFLEX")
content.add(optic)
```

突变树关键参数、默认值与静态文件写法对比：

- `MutationCategory` 默认值：`name` **默认等于 `id`**，`memorial_message` **默认 `"Crossed a threshold"`**，`vitamin`（诱变维生素 ID）**默认 `"null"`**，`threshold_minimum` **默认 `2200`**，`base_removal_chance` **默认 `100`**，`base_removal_cost_multiplier` **默认 `3.0`**，`skip_consistency_test` **默认 `false`**（编写独立小规模测试分类时设为 `true` 可跳过原版全树配平自检）。
- `Mutation` 核心标量默认值：`points`（建卡点数）**默认 `0`**，`vitamin_cost`（诱变消耗维生素量）**默认 `100`**，`visibility` 与 `ugliness` **默认 `0`**；`starting_trait`（建卡可选）**默认 `false`**，`chargen_allow_npc` 与 `random_start_allowed` **默认 `true`**，`valid`（允许随机变异抽中）**默认 `true`**，`purifiable`（可被净化剂洗掉）**默认 `true`**，`threshold`（是否为破限阈值专长）**默认 `false`**，`player_display` **默认 `true`**。
- **进化图谱关系（`:relationship` vs `define_mutation`）**：
    - `main.lua` 的 `MutationDefinition:relationship(kind, id)`：
        - `"prereq"` / `"prereq2"`：第一组与第二组前置突变（同一组内满足任一即可；两组都填时需同时满足第一组和第二组各一项）。
        - `"threshold_requirement"`：破限前置突变。
        - `"cancel"`：获取本突变时自动冲突并移除的对立特征（如近视 `"MYOPIC"`）。
        - `"replace_with"`：**覆盖式进化**——升级为目标高阶突变时，本初级突变会被替换移除（对应原版 `changes_to`）。
        - `"lead_to"`：**派生式解锁**——在保留本突变不消失的前提下，额外解锁目标延伸突变（对应原版 `leads_to`）。
        - 还支持 `"enchantment"`（挂载被动附魔）、`"restricts_gear"`（限制某部位穿硬甲）、`"integrated_armor"`（内置生物护甲物品）与 `"martial_art"`。
    - `*.data.lua` 的 `ccb.content.define_mutation { ... }`：静态表则直接写数组字段 `prerequisites`、`secondary_prerequisites`、`threshold_requirements`、`cancels`、`replacements`（对应 `changes_to`）与 `additions`（对应 `leads_to`），并额外支持周期回调字段 `on_process`。

### 主动突变与运行时操作

把 `active = true` 与 `on_activate` / `on_deactivate` 配合起来，就能做出一键开关或触发技能的主动突变：

```lua
-- 注册主动突变开启回调（版本 1）：先校验角色句柄，再在玩家触发时输出提示
ccb.runtime.handler("my_optic_activate", function(payload)
    local actor = payload.character
    if not actor or not actor:is_valid() then return end
    -- payload.mutation 为强类型 GameId<mutation>，读取 .value 取出原始字符串 ID
    ccb.services.characters.add_msg_if_player(
        actor, "偏振滤镜已激活（%s）。", payload.mutation.value
    )
end, 1)
```

再将激活与关闭回调连同能耗、冷却挂到 `content.Mutation` 上：

```lua
local active_optic = content.Mutation {
    id = "MY_OPTIC_THERMAL",
    name = content.text("热成像滤光瞳"),
    description = content.text("主动开启红外热感视觉，持续消耗少量热量。"),
    points = 4,
    -- on_activate / on_deactivate 必须搭配 active = true；activation_stays_on = true 保持持续开启
    active = true, activation_stays_on = true,
    -- 每次消耗 15 点生理热量（consumes_kcal = true），关闭后冷却 10 回合
    activation_cost = 15, cooldown_turns = 10, consumes_kcal = true,
    on_activate = "my_optic_activate",
    on_deactivate = "my_optic_deactivate",
    categories = { "MY_CYBER_CAT" },
}
active_optic:armor("eyes", "bash", 2.0) -- 为眼部额外提供 2.0 点钝击减伤
content.add(active_optic)
```

- **主动开关必填组合**：`on_activate` 和 `on_deactivate` **必须同时搭配 `active = true`**，否则校验直接报错。
- `activation_stays_on`（布尔，**默认 `false`**）：默认 `false` 代表“按一下触发一次就结束”的瞬发技能；只有显式设为 **`true`** 时，突变才会保持持续开启状态，直到玩家再次关闭或资源耗尽时触发 `on_deactivate`。（在 `define_mutation` 静态表中，对应的持续开启开关名为 `activation_setup_only = true`。）
- **消耗资源种类**：`activation_cost`（默认 `0`）与 `cooldown_turns`（默认 `0`）配合五个布尔开关决定扣哪种生理资源：`consumes_kcal`（热量）、`consumes_thirst`（水分）、`consumes_sleepiness`（疲劳度）、`consumes_mana`（法力）、`consumes_stamina`（耐力），全部**默认 `false`**。回调载荷 `MutationActivationPayload` 固定包含 `payload.character`（`GameHandle`）和 `payload.mutation`（`GameId<mutation>`）。
- **运行时增删查（`ccb.services.mutations`）**：
    - `mutations.has(character, mut_id)` / `mutations.get(character, mut_id)` / `mutations.list(character, opts?)`：查询角色是否持有突变或读取当前激活状态快照。
    - `mutations.grant(character, mut_id, variant?)`：直接授予永久突变并发送获得事件，不会自动顶掉同 `types` 的既有特征。
    - `mutations.replace(character, mut_id, variant?)`：先按原生互斥类型（`types`）清理旧特征再写入新突变。
    - `mutations.category_count(character, cat_id, count_type?, owned_only?)`：统计某突变路线下的特征数（传 `owned_only = true` 统计该角色当前已拥有的数量）。

---

## 仿生插件与能量管理

### 能耗模式与储电燃料

仿生插件（CBM）通过 `ccb.content.Bionic { ... }` 定义，**所有能量字段统一以毫焦（`millijoules`，`1 kJ = 1,000,000 mJ`）为单位**：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 所有仿生能量字段均以毫焦（millijoules，1 kJ = 1,000,000 mJ）为整数单位
content.add(content.Bionic {
    id = "my_bio_micro_reactor",
    name = content.text("微型电解质反应堆"),
    description = content.text("消耗电池电芯持续发电，并扩展躯干储电上限。"),
    capacity_energy_millijoules = 250000000, -- 增加 250 kJ 生物电储量上限
    activation_energy_millijoules = 0,
    charge_time_turns = 1, -- 开启期间每 1 回合结算一次发电周期
    fuel_options = { "battery" },
    fuel_efficiency = 0.85, -- 85% 燃料转电效率
    flags = { "BIONIC_POWER_SOURCE", "BIONIC_TOGGLED", "BIONIC_NPC_USABLE" },
    occupied_bodyparts = { { bodypart = "torso", slots = 8 } }, -- 占用躯干 8 个仿生槽
    encumbrance = { { bodypart = "torso", amount = 2 } },
    protection = { { bodypart = "torso", damage_type = "electric", amount = 5 } },
})
```

如果要做一个每次开启或触发时自动执行自定义 Lua 逻辑的主动 CBM，只需给 `Bionic` 挂上 `activation_spell`，指向一个带 `:lua_impact` 或 `:lua_effect` 的法术即可：

```lua
content.add(content.Bionic {
    id = "my_bio_emp_burst",
    name = content.text("皮下电磁脉冲器"),
    description = content.text("消耗生物电向四周释放一次短距脉冲。"),
    activation_energy_millijoules = 50000000, -- 每次激发扣除 50 kJ（50,000,000 mJ）生物电
    -- 激发时自动以自身为中心施放 2 级安抚法术，从而进入该法术的 Lua 回调
    activation_spell = { id = "my_spell_pacify", level = 2, self = true },
    flags = { "BIONIC_NPC_USABLE" },
    occupied_bodyparts = { { bodypart = "arm_r", slots = 4 } },
})
```

`Bionic` 五类能耗、工作模式与燃料字段全览（五个能量值与 `charge_time_turns` **全部默认 `0`**）：

- **五种毫焦能量槽位**：
    - `activation_energy_millijoules`：按下开启或瞬发激活时一次性扣除的电量。
    - `over_time_energy_millijoules` + `charge_time_turns`：持续开启期间，每隔 `charge_time_turns` 回合扣除一次维持电量。
    - `trigger_energy_millijoules`：被动拦截或按次触发时（例如主动防御力场每次偏转弹丸）额外扣除的电量。
    - `deactivation_energy_millijoules`：关闭插件时扣除的电量。
    - `capacity_energy_millijoules`：安装后为角色额外增加的生物电储量上限（如 `250000000` mJ = 250 kJ）。
- **开关与类型标签（`flags` / `active_flags` / `inactive_flags`）**：
    - `"BIONIC_TOGGLED"`：切换为持续开关型插件（不加此标签则为按一次执行一次的瞬发型，或纯被动型）。
    - `"BIONIC_POWER_SOURCE"`：标记为发电机型插件，配合 `fuel_options`（燃料/材料 ID 数组）、`fuel_efficiency`（主动发电效率，默认 `0.0`）、`passive_fuel_efficiency`（被动发电效率，默认 `0.0`）、`is_remote_fueled`（远程供能，默认 `false`）与 `exothermic_power_gen`（发电放热，默认 `false`）工作。
    - `"BIONIC_WEAPON"`：配合 `fake_weapon = "武器物品ID"` 在激活时伸出内置仿生武器。
    - 常用辅助标签：`"BIONIC_NPC_USABLE"`（允许同伴 NPC 自主使用）、`"BIONIC_SLEEP_FRIENDLY"`（睡眠中不自动关停）、`"BIONIC_SHOCKPROOF"`（防电击短路）、`"BIONIC_FAULTY"`（故障负面植入物）。
- **槽位、防护与互斥**：`occupied_bodyparts = { { bodypart = "torso", slots = 4 } }` 占用肢体仿生槽；`protection` 与 `environment_protection` 提供分部位护甲和环境防护；`canceled_mutations` 在安装时顶掉冲突突变，`mutation_conflicts` 阻止与指定突变共存；`upgraded_bionic` 与 `available_upgrades` 构建插件升级链；`enchantments`、`passive_pseudo_items`、`toggled_pseudo_items` 可绑定常驻或随开关出现的虚拟工具（如内置焊枪）。若希望玩家能在世界里捡到并手术安装该 CBM，别忘了在 `*.data.lua` 中用 `define_item` 配一件带 `bionic` 子类型的实体 CBM 盒。

### 运行时电力与插件查询

脚本中通过 `ccb.services.bionics` 检查角色电量与已安装 CBM，并可订阅 `game:befor_installs_cbm` 事件拦截手术安装：

```lua
-- 检查角色当前剩余生物电（power.value 单位为毫焦 mJ）是否达到所需门槛
local function has_enough_bionic_power(actor, needed_mj)
    local sum = ccb.services.bionics.summary(actor)
    if not sum.ok or not sum.value then return false end
    return sum.value.has_capacity and sum.value.power.value >= needed_mj
end

-- 手术安装前同步拦截钩子：禁止在无自动医疗仪（autodoc）的情况下徒手安装该 CBM
ccb.runtime.on("game:befor_installs_cbm", function(ev)
    if ev.data.bionic == "my_bio_emp_burst" and not ev.data.autodoc then
        return false -- 返回 false 直接取消本次手术且不扣耗材
    end
end)
```

- `bionics.summary(character)`：返回 `CcbResult`，`value` 内含 `installed_count`（已装总数）、`power`（当前电量 `UnitValue`，`power.value` 为毫焦整数）、`maximum_power`（最大电量上限）以及 `has_capacity`（布尔）。
- `bionics.has(character, bionic_id)` / `bionics.grant(character, bionic_id)` / `bionics.remove_type(character, bionic_id)`：检查、直接植入（遵循储电上限与 `dupes_allowed` 规则）或移除第一枚匹配的 CBM（`bionic_id` 用 `services.types.id("bionic", "...")` 构造）。
- `ccb.runtime.on("game:befor_installs_cbm", fn)`：在扣除手术消耗前同步触发，返回 `false` 即可取消本次安装尝试。

---

## 魔法体系与法术成长

### 能量来源与施法经验

定义具体法术前，可以先用 `ccb.content.MagicType` 定制一套魔法流派规则，统一规定消耗哪种资源、哪些状态下禁止施法，以及施法失败时的惩罚比例与升级经验曲线：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 定义共用魔法体系规则：指定默认能量池、禁魔条件与施法失败惩罚比例
local pulse_magic = content.MagicType {
    id = "my_magic_pulse",
    energy = "bionic", -- 默认消耗生物电（省略时默认 'none'）
    energy_color = "c_light_cyan",
    cannot_cast_message = "电磁干扰阻断了你的脉冲回路！",
    max_book_level = 8, -- 仅靠读法术书最高只能练到 8 级
    failure_cost_fraction = 0.5, -- 施法失败仍扣除 50% 能量（默认 0.0）
    failure_experience_fraction = 0.25, -- 施法失败仍获得 25% 熟练经验（默认 0.2）
}
pulse_magic:cannot_cast_when("EMP_DISABLED") -- 带有该角色标签时禁止施法
pulse_magic:on_failure("my_pulse_backfire") -- 绑定施法反噬回调名
content.add(pulse_magic)
```

- `MagicType` 构造字段与精确默认值：
    - `energy`（`'hp'` | `'mana'` | `'stamina'` | `'bionic'` | `'vitamin'` | `'none'`）：施法消耗资源，**默认 `'none'`**。当填 `'vitamin'` 时，**必须同时提供 `vitamin`**（维生素 ID）。
    - `energy_color`：界面能量数值颜色，**默认 `'cyan'`**。
    - `failure_cost_fraction`：施法失败时仍需支付的能量比例，**默认 `0.0`**。
    - `failure_experience_fraction`：施法失败时仍能获得的施法经验比例，**默认 `0.2`**。
    - `max_book_level`（可选整数）：限制通过阅读法术书最多能升到的等级。
- 自定义公式链式方法：`:cannot_cast_when(flag_id)` 添加禁魔角色标签；`:progression(level_for_exp_handler, exp_for_level_handler)` 自定义经验与等级双向换算函数；`:casting_experience(handler)`、`:failure_chance(handler)`（返回 `0..1` 失败率）、`:failure_cost(handler)`、`:failure_experience(handler)` 与 `:on_failure(handler)` 均可接入命名 Lua 回调。

### 范围目标与成长公式

法术既可在 `main.lua` 中用 `ccb.content.Spell { ... }` + `ccb.content.add`（或跨 Mod 覆盖用的 `ccb.content.upsert_spell`）构建，也可在 `*.data.lua` 中用 `ccb.content.define_spell { ... }` 静态声明：

```lua
local spell = content.Spell {
    id = "my_spell_pacify",
    name = content.text("安抚震波"),
    description = content.text("向目标区域发射神经安抚波，随等级扩大半径与持续时间。"),
    magic_type = "my_magic_pulse",
    energy_source = "mana", -- 单法术覆盖为消耗法力值
    skill = "spellcraft",
    shape = "blast", -- 圆形范围爆发（注意 shape 默认值是 'line'！）
    valid_targets = { "hostile", "ground" }, -- 必须包含 "ground" 才能对着空地格点选施放
    flags = { "SILENT", "NO_HANDS" },
    max_level = 10,
    difficulty = 3,
    min_range = 4, range_increment = 0.5, max_range = 9, -- 射程从 4 格随等级涨到 9 格
    min_aoe = 1, aoe_increment = 0.4, max_aoe = 5, -- 爆炸半径从 1 格涨到 5 格
    min_duration = 1000, duration_increment = 500, max_duration = 6000, -- 持续时间（行动点，100 = 1 回合）
    -- 注意：必须显式填写 final_energy_cost 与 final_casting_time，否则默认等于 base_* 导致负数成长失效！
    base_energy_cost = 120, energy_increment = -5, final_energy_cost = 70,
    base_casting_time = 150, casting_time_increment = -10, final_casting_time = 50,
}
content.add(spell)
```

`Spell` 区域形状、目标筛选与等级成长公式的完整规则：

- **基础默认值**：
    - `skill` **默认 `'spellcraft'`**（即使世界未启用魔法技能也不会报错）；`spell_class`（所属突变学派）**默认 `'NONE'`**；`teachable` **默认 `true`**。
    - `message` **默认 `"You cast %s!"`**（显式传空字符串 `""` 可彻底隐藏施法提示）；`sound_type` **默认 `'combat'`**，`sound_description` **默认 `"an explosion."`**。
    - `energy_source`：单法术可直接指定 `'hp'` / `'mana'` / `'stamina'` / `'bionic'` / `'vitamin'` / `'none'`（或传 `energy = { source = "vitamin", vitamin = "...", color = "..." }`），覆盖或独立于 `magic_type` 的能量源。
- **三大区域形状（`shape`）**：**注意 `Spell` 的 `shape` 默认值是 `'line'`**！
    - `'blast'`：以目标点为中心、`aoe` 为半径的圆形爆发（单体点选法术同样设为 `'blast'` 并保持 `min_aoe = 0, max_aoe = 0`）。
    - `'cone'`：从施法者朝目标方向展开、`aoe` 为张角度数的扇形锥区。
    - `'line'`：从施法者连向目标点、`aoe` 控制线宽的直线束。
- **合法目标过滤（`valid_targets`）**：必填字符串数组，常用取值包括 `'self'`（自身）、`'ally'`（友方）、`'hostile'`（敌对生物）、`'ground'`（空地格，做范围爆炸/召唤/铺场地时必加！）、`'item'`、`'field'`、`'none'`。还可叠加 `targeted_monsters`、`targeted_species`、`ignored_species`、`affected_bodyparts`，或调用 `:caster_when(handler, fail_msg)` 与 `:target_when(handler, fail_msg)` 编写自定义施法前置条件。
- **等级成长公式与封顶陷阱**：
    - 伤害、射程、范围、持续时间、持续伤害、穿甲、场地强度（`damage`、`range`、`aoe`、`duration`、`dot`、`pierce`、`bash_scaling`、`field_intensity`、`accuracy`）均采用三段线性夹逼公式（所有数值除 `field_chance = 1.0`、`min_accuracy = max_accuracy = 20.0` 外**全部默认 `0.0`**）：
      `当前值 = clamp(min_<属性> + level * <属性>_increment, 起点与终点区间)`。increment 为负数时同样支持随等级递减至 `max_<属性>` 下限。
    - **高频踩坑：`final_energy_cost` 与 `final_casting_time` 漏填会锁死不成长！** 能量消耗与施法耗时使用的字段名是 `base_energy_cost` / `energy_increment` / `final_energy_cost` 以及 `base_casting_time` / `casting_time_increment` / `final_casting_time`。如果省略 `final_*`，引擎会自动把 **`final_*` 设为等于 `base_*`**，导致无论 `*_increment` 填多少都会被夹死在初始值！想让法力消耗或吟唱时间随等级下降，**必须同时填写 `base_*`、`*_increment` 和 `final_*`**。
    - 动态属性：调用 `spell:dynamic_stat("min_damage", "my_damage_fn")`（或在 `define_spell` 中传 `{ handler = "my_damage_fn", fallback = 10 }`）即可在运行时按角色属性实时计算基础面板。

### 命中回调与脚本施法

当原生法术效果（`effect = "attack"`、`"recover_energy"` 等）不够用时，可以挂载 Lua 回调接管法术结算：

```lua
-- :lua_impact 会对法术覆盖范围内的每一个有效格调用一次
ccb.runtime.handler("my_pacify_impact", function(impact)
    local victim = impact.target_creature
    -- 空地格上 target_creature 为 nil，有生物时也需先调 :is_valid()
    if not victim or not victim:is_valid() then return end
    if victim.subtype == "monster" then
        ccb.services.monsters.set_friendly(victim, true) -- 将命中的怪物转为友善
    elseif victim.subtype == "avatar" or victim.subtype == "npc" then
        -- 按当前施法生效等级（impact.level）动态计算持续回合数
        local dur = ccb.services.time.duration(10 + impact.level * 5, "turn")
        ccb.services.effects.add(victim, ccb.services.types.id("effect", "my_stim_surge"), dur)
    end
end, 1)

-- 克隆同事务内的法术草稿并挂载命中回调
local edit_pacify = content.edit_spell("my_spell_pacify")
edit_pacify:lua_impact("my_pacify_impact")
content.edit(edit_pacify)
```

命中回调契约与主动施法服务：

- **`:lua_impact` vs `:lua_effect` vs `impact_handler`**：
    - `spell:lua_impact(handler_id)`（在 `*.data.lua` 的 `define_spell` 中对应字段 **`impact_handler = "handler_id"`**）：引擎先按 `shape`、`aoe` 和 `valid_targets` 算出法术覆盖的**每一个有效地图格**，对每一格分别调用一次回调，并自动填入该格上的生物 `impact.target_creature`。做范围伤害、群体控制、铺设地形时优先用它。
    - `spell:lua_effect(handler_id)`：每次施法**总共只调用一次**，仅传入玩家点选的中心坐标，`impact.target_creature` 固定为 `nil`。
- **回调载荷 `impact` 精确字段**：
    - `impact.caster`（`GameHandle`）：施法者句柄（玩家、NPC 或施法怪物）。
    - `impact.target_creature`（`GameHandle | nil`）：当前受击格上的生物句柄；对空地格或 `:lua_effect` 为 `nil`。可用 `victim.subtype` 区分 `"monster"`、`"avatar"`、`"npc"`。
    - `impact.target`（`TripointCoord`）：当前受击格的现实气泡坐标（`bubble` 坐标系）。
    - `impact.spell`（`GameId<spell>`）：法术类型 ID。
    - `impact.level`（`integer`）：本次施法的实际生效等级。
- **从脚本主动施法与临时修正**：运行时可调用 `ccb.services.characters.cast_spell(character, spell_id, { targeted = true, message = "..." })` 或 `ccb.services.monsters.cast_spell(monster, spell_id, opts)` 直接触发施法；也可调用 `ccb.services.spells.adjust_casting(character, "cost" | "damage" | "casting_time" | "aoe", delta, filter_opts)` 为角色已知法术施加临时数值修正（详见 [战斗、怪物与法术服务](../reference/services-combat.md)）。

---

## 持久定时任务与迁移

### 延迟触发与周期循环

`ccb.tasks` 提供直接写入世界或角色存档的回合定时器。`after` 用于单次延迟或有限次自链脉冲，`every` 用于固定周期循环，`cancel` 用于随时中止尚未执行的任务：

```lua
local ccb = require("ccb")

-- 注册周期恢复处理器（载荷版本 1）
ccb.runtime.handler("my_regen_pulse", function(task)
    local actor = task.actor
    -- 目标角色失效或死亡时立即取消后续周期任务
    if not actor or not actor:is_valid() then
        ccb.tasks.cancel(task.id); return
    end
    ccb.services.needs.modify(actor, { stamina = task.payload.bonus or 600 })
    -- every 每次重用存档里的初始 payload 快照，可变步数计数应存入 ccb.state
    local step = ccb.state.character.get("my_regen_steps", 0) + 1
    if step >= 3 then
        ccb.tasks.cancel(task.id) -- 满 3 次脉冲后停止下一轮循环并清理存档记录
        ccb.state.character.set("my_regen_task_id", nil)
    else
        ccb.state.character.set("my_regen_steps", step)
    end
end, 1)
```

启动新一轮周期脉冲前，先取消可能残存的上一轮任务并写入新的 `task_id`：

```lua
local function start_regen_loop(actor)
    -- 若上一轮定时循环尚未结束，先取消旧任务避免重复叠加
    local old_id = ccb.state.character.get("my_regen_task_id")
    if old_id then ccb.tasks.cancel(old_id) end
    ccb.state.character.set("my_regen_steps", 0)
    -- 每 10 回合触发一次（版本 1，"character" 作用域将 actor 按永久 UID 写入角色存档）
    local tid = ccb.tasks.every(10, "my_regen_pulse", { bonus = 600 }, 1, "character", actor)
    ccb.state.character.set("my_regen_task_id", tid)
end
```

`ccb.tasks` 核心函数、参数约束与回调结构（`PlatformTaskPayload`）：

- `ccb.tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?) -> integer`：在 `turns`（非负整数）回合后触发一次，返回唯一整数 `task_id`。需要每次动态改变下一次状态（如 `{ remaining = left - 1 }`）时，推荐在 `after` 回调末尾再次调用 `after`。
- `ccb.tasks.every(interval_turns, handler_id, payload?, payload_version?, scope?, actor?, participants?) -> integer`：每隔 `interval_turns`（正整数）回合重复触发。注意 `every` 每次复发都会重用创建时持久化的那份 `payload` 快照（回调内直接改 `task.payload` 临时表不会回写存档），若需跨周期累计次数，请把计数存在 `ccb.state` 或 `ccb.services.variables` 中，或改用 `after` 链式传递新 `payload`。
- `ccb.tasks.cancel(task_id) -> boolean`：取消待执行任务（包括当前回合已到期但尚未进入回调的任务）；在 `every` 回调内部调用 `ccb.tasks.cancel(task.id)` 也能立即取消刚刚排好的下一轮周期。
- `ccb.tasks.get(task_id)` / `ccb.tasks.list(handler_id?, scope?, limit?)` / `ccb.tasks.next(handler_id, scope?)`：只读查询单个任务快照 `CcbPlatformTaskSnapshot`、分页任务列表或指定处理器最近一个即将到期的任务。
- **载荷与参与者持久化红线**：
    - `payload` **只接受纯数据**：布尔、数字、字符串、`ccb.services.types.null`、绝对地图坐标 `TripointCoord` 及有界稠密数组；**传入任何 `GameHandle` 或函数都会立即报错拒绝**。
    - `scope`：`'character'`（绑定角色存档生命周期，回调内自动绑定该角色上下文）或 `'world'`（世界全局任务）。
    - `actor` 与 `participants`：`actor` 支持传入角色、物品、怪物或载具的 `GameHandle`；`participants` 支持最多 **4 个**命名必需参与者（如 `{ patient = npc_handle, device = item_handle }`，键名匹配 `[A-Za-z_][A-Za-z0-9_]{0,31}`）。引擎只把它们的**永久稳定 ID / UID** 写入存档，触发前再重新解析为新鲜句柄塞进 `task.actor` 与 `task.participants.patient`。
- **角色自身行动回合队列**：如果某段逻辑必须严格卡在角色自己的行动回合执行，还可使用 `ccb.tasks.after_character_turn(character, turns, handler_id, data?)`、`ensure_avatar_turn(turns, handler_id)`，或在模块初始化期用 `ccb.runtime.character_recurring(effect_handler, interval_handler)` 为所有角色注册统一的动态间隔周期策略。

### 离线追赶与卸载重试

玩家在游戏里经常一口气睡 8 小时（28800 回合）、跨区域远行离开现实气泡，或在多人联机中离线。CCB 调度器针对这两种情况内置了确定性的防卡死机制：

```lua
ccb.runtime.handler("my_solar_trickle", function(task)
    local item = task.actor
    if not item or not item:is_valid() then return end -- 校验由永久 UID 重新解析出的物品句柄
    -- 睡眠或快进跨过多个周期时引擎只合并触发一次，用 overdue_turns / interval_turns 一次性补算总周期数
    local cycles = 1 + math.floor((task.overdue_turns or 0) / math.max(1, task.interval_turns))
    ccb.services.variables.set(item, "trickle_total", cycles, { include_before = false })
end, 1)
```

1. **离线/快进过期合并（`overdue_turns`）**：
   当长耗时活动、睡眠或离线快进一次性跨过任务的 `due_turn` 时，回调收到的 `task.overdue_turns` 记录了实际晚点了多少回合（`now - task.due_turn >= 0`）。对于 `ccb.tasks.every` 周期任务，引擎会把下一轮到期时间排在 **`now + interval_turns`**（而不是 `due_turn + interval_turns`），**绝不会在同一帧里连环狂刷几千次历史回调**。如果你的机制需要按经过的总时长补发收益（例如太阳能充电、发酵或离线恢复），直接用 `1 + math.floor(task.overdue_turns / task.interval_turns)` 一次性算出补发份数即可。
2. **卸载实体 3600 回合自动挂起重试**：
   当任务的 `actor`（例如留在远处基地未加载地图块里的 `Item`、`Monster`、`Vehicle`，或联机中当前未在线的玩家 `Character`）或 `participants` 中的任一必需实体当前不在已加载范围内时，引擎**不会**以 `nil` 强行调用你的回调，也**不会**推进 `every` 的下一轮计数，而是自动把任务标记为 `pending = true`，并将 `due_turn` 顺延 **`3600` 回合（游戏内 1 小时）** 后再次尝试解析，等玩家回到该区域加载出实体后再安全执行。

### 任务版本与旧档迁移

当你的 Mod 发布新版本、修改了定时任务的 `payload` 字段结构，或者重命名/删除了旧版本的任务处理器 ID 时，如果直接改代码而不写迁移规则，旧存档里遗留的未到期任务会因版本不匹配或找不到处理器而被丢弃。使用 `migrate_task_payload` 与 `migrate_task_handler` 即可平滑升级旧存档：

```lua
-- 1. 载荷结构从 v1 ({ remaining = 3 }) 升级到 v2 ({ pulses_left = 3, power = 600 })
ccb.runtime.migrate_task_payload("my_stim_pulse", 1, 2, function(old_payload, meta)
    return {
        pulses_left = old_payload.remaining or 1,
        power = 600, -- 为旧存档任务补齐 v2 新增的默认恢复量字段
    }
end)

-- 第 3 个参数显式声明当前处理器期望版本为 2，与上方迁移目标版本衔接
ccb.runtime.handler("my_stim_pulse", function(task)
    if task.actor and task.actor:is_valid() then
        ccb.services.needs.modify(task.actor, { stamina = task.payload.power })
    end
end, 2)
```

如果旧版某个定时处理器已经彻底废弃或改名，可在加载期注册 `migrate_task_handler` 重定向或静默退役：

```lua
-- 2. 将旧处理器改名转发到新处理器，或传 nil / 返回 { retire = true } 静默清理旧任务
ccb.runtime.migrate_task_handler("my_mod_id", "my_legacy_pulse", function(saved)
    return {
        handler_id = "my_stim_pulse", -- 重定向到新版处理器 ID
        args = { pulses_left = 1, power = 400 }, -- 同时替换旧存档任务的载荷参数表
    }
end)
```

- `ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, fn)`：在执行或热重载任务前自动把旧版 `from_version` 载荷转换为新版 `to_version` 表；只要转换链能衔接上当前 `ccb.runtime.handler(..., to_version)` 的版本号，旧存档任务就能无缝继续运行。若转换报错或缺失，受影响的任务会被安全丢弃并写入 `debug.log`。
- `ccb.runtime.migrate_task_handler(old_owner, old_handler, fn?)`：在加载存档校验前运行。回调返回 `{ owner?, handler_id?, hook_id?, args? }` 可把旧任务无缝改写到新处理器；直接把第 3 个参数传 `nil`（或在回调里返回 `nil`、`false`、`{ retire = true }`）则会**静默清理**已废弃的旧版任务，不会向玩家弹出失效任务警告。

> **下一步参考**：完整任务、状态与提示框接口见 [状态、任务与界面提示 API 字典](../reference/state-tasks-presentation.md)，事件与钩子注册见 [运行时与事件 API](../reference/runtime-and-events.md)。接下来可以继续学习怪物 AI、特殊攻击与地图生成：[做怪物、掉落与地图](monsters-and-mapgen.md)。
