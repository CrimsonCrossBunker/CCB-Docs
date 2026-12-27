---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.active-items-buffs-and-tasks
title: Cookbook：主动道具、增益效果、突变、CBM、法术与定时任务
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
translation_source_fingerprint: 18e1621cbb71c536a9a8bec80899e25b529f1594bb712d82d725e42b137875b1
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

# 主动道具、状态效果、突变、CBM、法术与定时任务（实战手册）

当你想让玩家按下某个物品、激活一项突变、打开仿生插件（CBM）、施放法术，或者让某件事“过 10 回合后再发生一次”，都可以用 Lua 直接组合完成——并且定时任务会自动写进存档，读档后照常触发。

下面拆成 **5 个独立小场景**，每个例子都能单独复制使用。

---

## 1. 做一件带冷却的主动道具（`on_use`）

把 `:on_use(...)` 绑到一个命名回调上，玩家使用该物品时就会执行你的 Lua 函数；冷却时间写进 `ccb.state.character`，这样关掉游戏再读档也不会清零。

```lua
local ccb = require("ccb")
local injector = ccb.content.Item { id = "my_stim_injector", name = "强心针", symbol = "!" }
injector:mass_grams(80)
injector:volume_ml(50)
injector:on_use("my_use_stim", "注射强心针")
ccb.content.add(injector)

ccb.runtime.handler("my_use_stim", function(ctx)
    local actor = ctx.character
    if not actor or not actor:is_valid() then return 0 end
    local now = ccb.services.time.now().turn
    if ccb.state.character.get("my_stim_ready", 0) > now then
        ctx:message("强心针还在冷却中。"); return 0
    end
    ccb.state.character.set("my_stim_ready", now + 60)
    ctx:message("强心针已注射。")
    return 0
end, 1)
```

### 逐项看懂它

- **`injector:on_use(handler_id, label?)`**：绑定使用物品时触发的回调 ID；`label` 不填时默认显示 `handler_id`。
- **`ccb.runtime.handler(id, fn, payload_version?)`**：注册可被存档和引擎引用的命名函数。第三个参数 `payload_version` 为版本号整数（默认可省略，建议明确写 `1`，方便日后升级存档格式）。
- **`ctx.character`**：实际使用该物品的角色句柄（可能是玩家，也可能是 NPC）。使用前必须检查 `actor:is_valid()`。
- **`ccb.services.time.now().turn`**：获取当前游戏回合数（`integer`），用来算冷却最稳妥。
- **返回值 `0`**：`on_use` 返回扣减的充能数（一次性或自带冷却的物品通常返回 `0`）。

---

## 2. 定义一种状态效果（Buff）并加到角色身上

状态效果（`EffectType`）会在角色状态栏里显示名称、持续时间和强度层数，既能用来提示玩家“正在生效”，也能供其他脚本检查。

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.EffectType {
    id = "my_stim_surge",
    name = "肾上腺亢奋",
    description = "体力正在分阶段快速恢复。",
    rating = "good",
    maximum_intensity = 3,
})

local function apply_surge(actor)
    local eff_id = ccb.services.types.id("effect", "my_stim_surge")
    local dur = ccb.services.time.duration(31, "turn")
    return ccb.services.effects.add(actor, eff_id, dur, { intensity = 1 })
end
```

### 逐项看懂它

- **`content.EffectType { ... }`**：
  - `id`（`string`，必填）：全游戏唯一的状态效果 ID。
  - `rating`（可选）：状态栏配色倾向（`'neutral'` / `'good'` / `'bad'` / `'mixed'`），**默认 `'neutral'`**。
  - `maximum_intensity`（整数，可选）：最大叠加层数，**默认 `1`**。
  - `duration_add_percent`（整数，可选）：重复施加时叠加时长的百分比，**默认 `100`**。
  - `show_intensity`（布尔，可选）：是否在界面显示层数，**默认 `true`**。
- **`services.effects.add(creature, effect, duration, options?)`**：
  - 第 1 个参数是目标生物句柄，第 2 个要用 `services.types.id("effect", id)` 转成带类型的 `GameId`，第 3 个用 `services.time.duration(数值, "turn")` 生成时长。
  - 返回 `CcbResult`（含 `ok`、`value`、`error`）；不传 `options` 时默认强度为 `1`。

---

## 3. 用持久定时任务做分阶段恢复（`ccb.tasks.after`）

想让“过 10 回合恢复一次体力，一共恢复 3 次”在保存读档后依然生效，就用 `ccb.tasks.after`。不要在 Lua 表里自己攒计数器！

```lua
local ccb = require("ccb")
ccb.runtime.handler("my_stim_pulse", function(task)
    local actor = task.actor
    if not actor or not actor:is_valid() then return end
    local res = ccb.services.needs.modify(actor, { stamina = 1000 })
    if not res.ok then return end
    local left = (task.payload and task.payload.remaining or 1) - 1
    if left > 0 then
        ccb.tasks.after(10, "my_stim_pulse", { remaining = left }, 1, "character", actor)
    else
        ccb.services.effects.remove(actor, ccb.services.types.id("effect", "my_stim_surge"))
    end
end, 1)
-- 在第 1 节 on_use 末尾启动：
-- ccb.tasks.after(10, "my_stim_pulse", { remaining = 3 }, 1, "character", actor)
```

### 逐项看懂它

- **`ccb.tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`**：返回整数 `task_id`。
  - `turns`（必填）：延迟回合数。
  - `payload`（可选）：只放普通数字、布尔、字符串、绝对坐标 `TripointCoord` 或小数组；**不能**塞 `GameHandle` 或函数。
  - `scope`（可选）：`'character'` 或 `'world'`；绑定角色时填 `'character'`。
  - `actor`（可选）：引擎**只存它的永久编号**，读档后会自动重新换发新鲜的 `task.actor` 句柄交给你的回调。
- **`services.needs.modify(actor, { stamina = 1000 })`**：给体力增加 `1000`（如要直接设成固定值，改用 `services.needs.set(actor, { stamina = 10000 })`）。
- **周期任务与取消**：想每隔 N 回合重复触发，用 `ccb.tasks.every(interval_turns, handler_id, payload, version, scope, actor)`；需要中途停止时，把返回的 `task_id` 存下来并调用 `ccb.tasks.cancel(task_id)`。

---

## 4. 写一个可主动开关的突变（`Mutation`）

如果想给玩家做一个能主动开启、开启后触发一段 Lua 提示或效果的突变，只需在 `content.Mutation` 中设置 `active = true` 和 `on_activate`。

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.MutationCategory {
    id = "MY_CYBER_CAT", name = "神经共振",
    mutagen_message = "你的神经开始随着电流轻鸣。",
    memorial_message = "适应了神经共振。", skip_consistency_test = true,
})
ccb.runtime.handler("my_optic_on", function(p)
    if p.character and p.character:is_valid() then
        ccb.services.characters.add_msg_if_player(p.character, "滤镜已开启：%s", p.mutation.value)
    end
end, 1)
ccb.content.add(ccb.content.Mutation {
    id = "MY_OPTIC_FILTER", name = "偏振滤光瞳", description = "可主动开启的光学过滤特征。",
    active = true, activation_stays_on = true,
    on_activate = "my_optic_on", categories = { "MY_CYBER_CAT" },
})
```

### 逐项看懂它

- **`on_activate` / `on_deactivate`**：回调 ID，**要求同时设置 `active = true`**；触发时传入的 `payload` 包含 `payload.character`（角色句柄）和 `payload.mutation`（突变 `GameId`）。
- **`activation_stays_on`（布尔，可选）**：开启后是否保持激活状态，**默认 `false`**（设为 `true` 才会在状态栏里持续挂着）。
- **运行时增删**：平时可用 `ccb.services.mutations` 检查、授予或移除角色身上的突变。

---

## 5. 仿生插件（CBM）与法术（Spell）

### 5.1 定义一个 CBM 并读取当前电量

用 `ccb.content.Bionic` 声明占用部位与能耗（单位为**毫焦** `millijoules`），运行时用 `ccb.services.bionics.summary(actor)` 查询电力：

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.Bionic {
    id = "my_bio_capacitor", name = "微型电容",
    description = "在躯干内存储应急生物电。",
    activation_energy_millijoules = 50000,
    flags = { "BIONIC_TOGGLED", "BIONIC_NPC_USABLE" },
    occupied_bodyparts = { { bodypart = "torso", slots = 4 } },
})

ccb.runtime.handler("my_check_bionic", function(payload)
    local actor = payload.character
    if not actor or not actor:is_valid() then return end
    local sum = ccb.services.bionics.summary(actor)
    if sum.ok and sum.value then
        ccb.services.messages.add("当前电量(mJ)：" .. tostring(sum.value.power.value), "info")
    end
end, 1)
```

- **`services.bionics.summary(actor)`**：返回 `CcbResult`，成功后从 `sum.value.power.value` 读取当前电量（毫焦）。
- **`services.messages.add(text, type?)`**：往消息日志推送带配色类型的提示（如 `"info"`、`"good"`、`"bad"`）。

### 5.2 定义一套魔法体系和带 Lua 命中回调的法术

先用 `MagicType` 规定消耗哪种资源（法力、体力、电量或无），再把 `:lua_impact(...)` 挂到法术上：

```lua
local ccb = require("ccb")
ccb.content.add(ccb.content.MagicType {
    id = "my_magic_pulse", energy = "mana", energy_color = "c_light_blue",
    failure_cost_fraction = 0.5, failure_experience_fraction = 0.25,
})
ccb.runtime.handler("my_spell_pacify_hit", function(impact)
    local target = impact.target_creature
    if target and target:is_valid() and target.subtype == "monster" then
        ccb.services.monsters.set_friendly(target, true)
    end
end, 1)
local spell = ccb.content.Spell {
    id = "my_spell_pacify", name = "安抚脉冲", description = "让命中的敌对生物转为友好。",
    valid_targets = { "hostile" }, magic_type = "my_magic_pulse",
    min_range = 6, max_range = 6, base_casting_time = 100, shape = "blast",
}
spell:lua_impact("my_spell_pacify_hit")
ccb.content.add(spell)
```

### 逐项看懂它

- **`MagicType` 默认值**：`energy`（`'hp'` / `'mana'` / `'stamina'` / `'bionic'` / `'vitamin'` / `'none'`）**默认 `'none'`**；`energy_color` **默认 `'cyan'`**。当 `energy = 'vitamin'` 时还必须填 `vitamin`。
- **`Spell` 默认值**：施法技能 `skill` **不填时默认 `'spellcraft'`**；`message` 传空字符串 `""` 会隐藏施法提示。
- **命中回调 `impact`**：从 `impact.target_creature` 获取被命中的生物句柄；确认是怪物（`target.subtype == "monster"`）后再调用 `services.monsters.set_friendly`。想从脚本里主动放法术，调用 `services.characters.cast_spell`。

> **继续查参数与下一步**：所有任务与状态服务见 [状态、任务与界面提示 API 字典](../reference/state-tasks-presentation.md)；下一步学习怪物与地图生成：[怪物、特殊攻击、掉落组与地图生成](monsters-and-mapgen.md)。
