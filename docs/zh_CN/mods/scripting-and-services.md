---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.scripting-and-services
title: 角色属性、技能与日常活动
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
- data/mods/Lua_First_Example/runtime/behaviour.lua
source_symbols:
- CcbResult
- GameHandle
- CcbPlatformServices
- CcbPlatformStateScope
- CcbPlatformTasks
- CcbPlatformPresentation
- CcbPlatformInteractionApi
source_queries: []
source_fingerprint: 017138b192ff1d1788061d87fd7da1cd0547da5d9af3a62a7120d8984c175970
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 70e654bd6c8cebbd4f68ba243b458fd6de87d9add3f5ae745bce11f578ee32ff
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
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/scripting-and-services/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/scripting-and-services/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/scripting-and-services/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/scripting-and-services/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
- path: data/mods/Lua_First_Example/runtime/behaviour.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/behaviour.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.scripting-and-services%29%3A+&body=Document+ID%3A+mods.scripting-and-services%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 角色属性、技能与日常活动

有了静态物品、怪物和配方，你的 Mod 已经具备了完整的物资骨架。本章进入运行期脚本的核心领地：注册安全的命名回调，校验实时句柄与返回值，读写角色的四维属性、部位血量与生理状态，练习并解锁技能、专长与随机缺失能力，调度读书、拾取等日常活动，管理实体变量与跨存档状态，以及弹出录像回放和多人联机都安全的选择菜单。

更深入的细分生存与超凡专题可继续阅读：[饮食、药物、维生素与伤口](food-medicine-and-wounds.md) · [状态效果、突变与义体](effects-mutations-and-bionics.md) · [法术体系与武术流派](spells-and-martial-arts.md)。写代码时推荐把以下字典放在手边备查：[服务接口总览](../api/lua/v1/reference/services.md) · [角色与属性字典](../api/lua/v1/reference/services-characters.md) · [状态、任务与弹窗](../api/lua/v1/reference/state-tasks-presentation.md) · [接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md)。

## 运行时回调机制

在 CCB 中，你几乎不会把匿名闭包直接塞给某个物品或定时器，而是统一采用**“先起名字注册，再按名字引用”**的机制：

```lua
local ccb = require("ccb")

-- 注册名为 "my_mod_nano_use" 的回调；载荷版本号填 1 便于后续存档任务校验
ccb.runtime.handler("my_mod_nano_use", function(context)
    -- 每次进入回调都先确认角色句柄存活，避免实体已死亡或卸载
    if not context.character or not context.character:is_valid() then
        return 0
    end
    context:message("纳米注射器开始自检……", "info")
    -- 物品使用回调返回消耗的充能数；0 表示本次自检不扣充能
    return 0
end, 1)
```

为什么要多这一步命名注册？因为它一次性解决了游戏脚本最头疼的四个底层难题：

1. **跨存档任务恢复**：定时任务存盘时不能把内存里的 Lua 函数指针写进 JSON 文件，但可以把 `"my_mod_nano_use"` 这个字符串名字和版本号写进存档，下次读档后自动重新对上号。
2. **录像回放与联机确定性**：所有触发入口都经由确定性的命名处理函数调度。
3. **免重启热重载**：在游戏内改完代码触发热重载时，引擎直接用新函数原地替换 `"my_mod_nano_use"`，已绑定的物品、法术和事件立刻跑上新逻辑。
4. **单次报错隔离**：某个处理函数内部抛错时，引擎会捕获异常、写入 `debug.log` 并只中止当前这次回调，绝不会把整局游戏拖崩溃。

`ccb.runtime` 最核心的注册与跨 Mod 调用接口如下：

- `ccb.runtime.handler(id, callback, payload_version?)`：
    - `id`（`string`，必填）：本 Mod 内唯一的稳定代号，供 `:on_use`、法术回调、`ccb.tasks.after`、`ccb.runtime.on` 与 `ccb.runtime.hook` 引用。
    - `callback`（`function`，必填）：真正执行的处理函数。收到的第一个参数取决于触发源（物品使用收到 `ItemUseContext`，定时任务收到 `PlatformTaskPayload`，事件收到事件表）。
    - `payload_version`（`integer`，可选）：存档任务载荷版本号；只要该回调会被 `ccb.tasks` 调度，都推荐显式填正整数（从 `1` 起步）。
- **何时能调用 `ccb.services.*`**：只有在 `world_ready` 之后的运行期回调里，世界和角色才真正存在。注意少部分纯判定回调（如对话选项条件、附魔数值计算）处于**只读阶段**，不能在只读判定里偷偷刷怪或扣背包物品；修改世界请放在动作回调、物品 `:on_use`、事件或任务回调中。
- **跨 Mod 安全调用**：想调用其他已启用 Mod 暴露的命名 handler 时，可用 `ccb.runtime.call_number(id, ...)`（传纯数字并取回单个有限数字）、`ccb.runtime.call_character(id, character_handle)` 或 `ccb.runtime.call_creature(id, creature_handle)`——引擎会自动在不同 Mod 的隔离虚拟机之间重绑句柄，不会共享任何裸指针。

## 句柄与返回值契约

动手改血量和属性之前，先吃透 CCB 运行时里出场率最高的两个基础类型：`GameHandle` 与 `CcbResult`。

### 临时句柄与有效性

`GameHandle` 是指向此刻存活在世界中的某个**具体实体实例**（主角、NPC、怪物、单件物品、载具、据点或终端机）的带代数安全令牌。

为什么不能直接给你底层对象引用？因为在大灾变的世界里，怪物随时会死、脚下的地图块走出视距（现实气泡）会被卸载、一件物品被丢到地上或变形为新物品时底层容器位置也会改变。每当实体死亡、销毁、卸载或转移归属时，它的原生代数（`identity_generation`）就会递增，旧句柄自动失效：

```lua
-- 校验传入句柄是否仍指向当前世界里存活的生物实例
local function ensure_live_creature(handle)
    if not handle or not handle:is_valid() then
        return false
    end
    -- kind 为 "creature" 涵盖主角、NPC 与怪物三类生物
    return handle.kind == "creature"
end
```

使用 `GameHandle` 时请牢记三条铁律：

- **用前先查 `handle:is_valid()`**：返回 `true` 说明该实体此刻依然存活且在有效范围内；若想拿到具体的失效错误码（如已死亡或已卸载），可调 `local st = handle:status()` 查看 `st.error`。
- **只读诊断字段**：`handle.kind` 给出大类（`"creature"`、`"item"`、`"vehicle"`、`"vehicle_part"`、`"camp"`、`"computer"`），`handle.subtype` 给出细分提示（`"avatar"`、`"npc"`、`"monster"` 等）。
- **严禁缓存到回调之外**：**千万不要**把 `GameHandle` 存进模块顶层 `local` 变量、全局表或 `ccb.state` 存档里！下次回调触发时再去拿新句柄（如 `ccb.services.handles.avatar()`），或者把句柄作为 `actor` 参数交给 `ccb.tasks.after` 由引擎代为持久化追踪。另外注意：`activities.drop_item`、`pickup_item`、`ItemUseContext:transform` 这类会转移或变形物品的操作，会**立即作废**传入的旧物品句柄。

### 检查结果与类型化参数

为了避免把怪物 ID 错传成物品 ID、或者把局部坐标错当成世界绝对坐标，CCB 的服务接口广泛使用强类型值构造器，并用统一的 `CcbResult` 信封返回操作结果。

先看日常必备的值构造器：

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- 构造带分类校验的强类型 GameId，传错分类会在入参边界立即报错
local cell_id  = types.id("item", "lua_first_cleanwater_cell")
local torso_id = types.id("body_part", "torso")
local buff_id  = types.id("effect", "happy")
-- 时长支持 turn/seconds/minutes/hours/days 等单位；这里构造 30 回合
local buff_dur = ccb.services.time.duration(30, "turn")
-- 构造已加载现实气泡内的绝对地图格三维坐标（z = 0 为地面层）
local tile_pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0)
```

- `ccb.services.types.id(kind, value)`：构造带分类校验的 `GameId`（常见 `kind` 有 `"item"`、`"item_group"`、`"monster"`、`"effect"`、`"body_part"`、`"damage_type"`、`"skill"`、`"proficiency"`、`"activity"`、`"mutation"`、`"bionic"`、`"spell"`、`"recipe"`、`"mission"`、`"terrain"`、`"furniture"`、`"morale"`、`"vitamin"`、`"json_flag"`）。
- `ccb.services.types.null`：显式空值占位符（用于存档数组或键值表里区分“空槽位”与 Lua `nil`）。
- `ccb.services.time.duration(value, unit)`：构造时长对象 `TimeDuration`，常用单位支持 `"turns"` / `"turn"`、`"seconds"`、`"minutes"`、`"hours"`、`"days"`（另有 `duration_from_turns(n)`、`infinite_duration()` 与读取当前时间点的 `time.now()`）。
- `ccb.services.coords.tripoint_abs_ms(x, y, z)`：构造绝对地图格三维坐标 `TripointCoord`（相对偏移用 `tripoint_rel_ms`，大地图格用 `tripoint_abs_omt`）。

再看 `ccb.services` 的**三种返回值规律**（完整对照表见[接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md)）：

1. **绝大多数修改状态或读取实体的接口返回 `CcbResult`**：成功时为 `{ ok = true, value = ... }`，失败时为 `{ ok = false, error = { code = "...", message = "..." } }`，**不会直接抛异常中断脚本**。对于“背包里没电池”这类正常玩法分支，判断 `if not res.ok then` 给出提示即可；对于“前置条件已核实、失败即代表代码 Bug”的步骤，写一个 7 行的 `unwrap` 助手能第一时间报出精确错误码：

```lua
-- 解包必须成功的 CcbResult；失败时拼出错误码与详情直接中断当前回调
local function unwrap(res, label)
    if not res.ok then
        local code = res.error and res.error.code or "unknown"
        local msg = res.error and res.error.message or ""
        error(string.format("%s 失败 [%s]: %s", label, code, msg))
    end
    return res.value
end
```

2. **周围感知分页查询（如 `creatures.nearby`、`characters.nearby`、`creatures.visible_monsters`）**：句柄有效时**直接返回裸结果表**（`page.items`、`page.total`），只有在传入了失效句柄或地图未加载时才返回 `{ ok = false, error = ... }`。因此写法是 `if page.ok == false then return end`。
3. **纯值构造与全局只读快照（如 `time.snapshot()`、`turn()`、`random.int(a, b)`、`world.points_nearby(...)`）**：永不因句柄失效而失败，直接返回对应的值或普通表，没有 `.ok` 包装。

## 角色属性与状态读写

`ccb.services.characters` 是管理主角与 NPC 核心数据的主接口，配合通用的 `creatures`、`needs` 与 `effects` 可以一站式完成快照读取、四维属性强化、部位回血与状态调整。

### 获取角色与读取快照

使用 `characters.avatar()`（或 `handles.avatar()`）取回当前玩家控制角色的句柄，再按需读取轻量生物快照（`creatures.snapshot`）或完整角色快照（`characters.snapshot`，别名 `ccb.services.character_snapshot`）：

```lua
local ccb = require("ccb")

-- 获取当前主角句柄并校验存活状态（在物品回调里推荐优先用 context.character）
local avatar = ccb.services.characters.avatar()
if not avatar or not avatar:is_valid() then
    return
end

-- 同时读取通用生物快照（含绝对坐标）与详细角色快照（含四维、负重克数/毫升数）
local c_snap = ccb.services.creatures.snapshot(avatar)
local full = ccb.services.characters.snapshot(avatar)
if not c_snap.ok or not full.ok then
    return
end

local pos = c_snap.value.position
local str = full.value.stats.strength
local carry_g = full.value.carrying.weight_grams
ccb.services.messages.add(
    string.format("力量 %d，负重 %d g，坐标 (%d, %d, %d)", str, carry_g, pos.x, pos.y, pos.z),
    "info"
)
```

常用查询与快照字段详解：

- `characters.avatar()`（同 `handles.avatar()` / `creatures.avatar()`）：返回当前主角 `GameHandle`（无主角时为 `nil`）。在 NPC 对话或物品使用回调里，优先使用回调自带的 `context.character` 以兼容同伴 NPC！
- `characters.snapshot(character, body_part_limit?)`：返回 `CcbResult`，`value`（`CcbCharacterSnapshot`）包含：`stats`（`strength`、`dexterity`、`intelligence`、`perception` 及其 `*_base` 基础值与 `*_bonus` 修正值）、`stamina` / `stamina_max`、`hunger`、`thirst`、`sleepiness`、`focus`、`morale`、`radiation`、`bionic_power_kj`（义体能量千焦）、`carrying`（负重 `weight_grams` 克、体积 `volume_ml` 毫升）与 `body_parts`。
- `creatures.snapshot(handle)`：返回 `CcbCreatureSnapshot`，包含 `position`（`TripointCoord` 绝对地图格坐标）、`kind`、`name`、`hp`、`hp_max`、`speed`、`moves`、`pain`、`outside`、`underwater`、`dead`。
- `characters.nearby(observer, options?)` 与 `creatures.nearby(observer, options?)`：搜索周围角色或全部生物，`options` 支持 `{ radius = 12, limit = 32, visible_only = true, attitude = "hostile" }`；先判 `if page.ok == false then return end` 再遍历 `page.items`。

### 四维属性与可变状态调整

想通过剧情仪式永久提升角色基础四维、临时加减属性加成，或者一次性调整行动点、专注度、储备千卡与现金余额，`ccb.services.characters` 提供了专门的原子调整接口：

```lua
local ccb = require("ccb")
local chars = ccb.services.characters

-- 为角色基础智力永久 +1，并赋予 +2 临时感知修正（返回修改前后的属性快照）
local attr_res = chars.modify_attributes(avatar, {
    intelligence_base = 1,
    perception_bonus = 2,
})
if not attr_res.ok then return end

-- 批量增减角色可变状态：注意 cash 单位为美分（cents，2500 = 25.00 美元），thirst 负数代表解渴
local adj_res = chars.adjust(avatar, {
    moves = 100,
    focus = 15,
    stamina = 300,
    thirst = -30,
    stored_kcal = 250,
    cash = 2500,
})
if adj_res.ok then
    ccb.services.message("当前余额：" .. tostring(adj_res.value.after.cash) .. " 美分")
end
```

`ccb.services.characters` 属性、血量与特征常用方法速查：

- **四维属性与综合状态**：
    - `characters.modify_attributes(char, deltas)` 与 `characters.set_attributes(char, values)`：增减或直接设定 `strength_base`、`dexterity_base`、`intelligence_base`、`perception_base` 及对应的 `*_bonus` 字段，返回 `value.before` 与 `value.after`。
    - `characters.adjust(char, adjustments)`：在 `[-1000000, 1000000]` 范围内原子增减 `moves`（行动点）、`pain`、`stamina`、`hunger`、`thirst`、`sleepiness`、`focus`、`radiation`、`painkiller`、`stored_kcal`，以及 `cash`（**现金单位为美分 `cents`**，范围 `±1,000,000,000`）。
    - `characters.set_demographics(char, { age?, height_cm?, male? })`、`characters.get_gender(char)` / `characters.set_gender(char, "male" | "female")`：读写年龄、基础身高（厘米 `cm`）与性别。
    - `characters.has_profession(char, profession_id)`、`characters.has_flag(char, types.id("json_flag", "..."))`、`characters.kill_experience(char)` / `modify_kill_xp(char, delta)`：检查职业/爱好、特质旗标与击杀经验。
- **部位血量、护甲与伤害**：
    - `characters.hp(char, body_part_id)`、`characters.hp_max(char, body_part_id)` 与 `characters.hp_group(char, "ALL" | "ALL_MAJOR" | "ALL_MINOR")`：查询单部位或全身/躯干头部/四肢总血量。
    - `characters.heal(char, body_part_id, amount)`（单部位恢复 `1..10000` 点）、`characters.heal_all(char, amount)` 与 `characters.hurt_all(char, amount)`：治疗或全身扣血；`characters.set_hp(char, body_part_id, hp, native_fallback?)` 则无视上限直接覆写原始生命值。
    - `characters.damage(char, damage_type_id, amount, options?)`（及可指定 `source` 攻击者的 `creatures.damage`）：走原生护甲减免造成伤害；`characters.armor(char, damage_type_id, body_part_id)`、`characters.coverage(char, body_part_id)` 与 `characters.limb_score(char, score_id)` 可查询部位护甲值、覆盖率与肢体机能评分。

### 生理需求与状态效果

单独调控饥渴、疲劳、心情与限时 Buff 时，可配合 `ccb.services.needs` 与 `ccb.services.effects`（更完整的卡路里、维生素、成瘾与包扎伤口做法见 **[饮食、药物、维生素与伤口](food-medicine-and-wounds.md)**；自定义 `EffectType`、突变进化树与义体供电见 **[状态效果、突变与义体](effects-mutations-and-bionics.md)**）：

```lua
local ccb = require("ccb")
local types = ccb.services.types
local stim_id = types.id("effect", "adrenaline")

-- 降低 40 点口渴度与 10 点困倦（0 为不渴不困，因此缓解需求传负数）
local needs_res = ccb.services.needs.modify(avatar, {
    stamina = 250,
    thirst = -40,
    sleepiness = -10,
})

-- 先用 effects.has 检查是否已有肾上腺素状态；res.ok 确认句柄有效，not res.value 确认尚未挂载
local has_res = ccb.services.effects.has(avatar, stim_id)
if needs_res.ok and has_res.ok and not has_res.value then
    ccb.services.effects.add(
        avatar,
        stim_id,
        ccb.services.time.duration(5, "minutes")
    )
end
```

- **生理方向约定**：`needs.modify` / `needs.set` 中，`stamina`、`focus`、`oxygen` 越大越充沛；而 `thirst`、`hunger`、`sleepiness`、`radiation` 数值越高代表越渴、越饿、越困、辐射越深，恢复时请传**负数**。
- **查状态用 `has` 而非 `get`**：目标没有某状态时，`effects.get` 会返回 `ok = false` 且 `error.code == "not_found"`；常规判存请用返回布尔 `res.value` 的 `effects.has(creature, effect_id, body_part?, min_intensity?)`。

## 技能、专长与随机成长

除了基础四维，角色在大灾变中的长期成长主要由**技能等级**（`ccb.services.skills`）、**制造/行动专长**（`ccb.services.proficiencies`）以及**未解锁能力随机补全**（`ccb.services.progression`）三套服务驱动。

### 读写与练习技能

每个技能在底层同时维护**实践等级**（`practical`，受生疏衰减与状态影响）和**理论等级**（`knowledge`）。使用 `ccb.services.skills` 可以直接读取有效等级、发放训练经验或精确设定理论与实践进度：

```lua
local ccb = require("ccb")
local skills = ccb.services.skills
local mech_id = ccb.services.types.id("skill", "mechanics")

-- skills.level 接受原始字符串技能 ID，返回算入状态修正后的当前有效等级
local lv_res = skills.level(avatar, "mechanics")
if lv_res.ok and lv_res.value < 3 then
    -- 直接把机械学实践与理论等级同步提升到 3 级
    skills.set_level(avatar, mech_id, 3)
else
    -- 已满 3 级时改为发放练习进度，cap = 6 限制本次练习最多升到 6 级
    skills.practice(avatar, mech_id, 35, {
        cap = 6,
        practical = true,
        allow_multilevel = false,
    })
end
```

`ccb.services.skills` 常用方法与参数：

- `skills.level(char, raw_id_string)`：直接传字符串 ID（如 `"mechanics"`、`"firstaid"`），读取角色当前有效技能等级（未注册 ID 安全按 0 基础等级计算）。
- `skills.get(char, skill_game_id)`：传 `types.id("skill", "...")`，返回 `CcbSkillState` 快照，包含 `practical`、`practical_effective`、`practical_exercise_percent`（`0..99`）、`practical_exercise_raw` 与 `knowledge`。
- `skills.set_level(char, skill_game_id, level)`：按原生升级规则同时写入等级；需要分别精调实践、理论和百分比进度时，用 `skills.set(char, skill_game_id, { practical = 3, knowledge = 4, exercise_percent = 50 })`（`knowledge` 不可低于 `practical`）。
- `skills.practice(char, skill_game_id, amount, options?)`：发放技能练习经验，`options` 支持 `cap`（练习等级上限）、`practical`、`allow_multilevel`、`exercise_percent` 与 `exercise_raw`。
- `skills.set_training(char, skill_game_id, enabled)`：开关该技能的日常经验获取开关；`skills.offered(teacher, student)` 可查询导师能教给学员的技能列表；`skills.list(char, options?)` 与 `skills.definitions(options?)` 用于分页遍历。

### 授予与推进专长

开锁、焊接、皮革加工等专长（Proficiency）按**累计练习时长**解锁。`ccb.services.proficiencies` 既支持直接跳过前置条件一键授予，也支持按 `TimeDuration` 推进学习进度：

```lua
local ccb = require("ccb")
local profs = ccb.services.proficiencies
local lock_prof = ccb.services.types.id("proficiency", "prof_lockpicking")

-- has_id_text 直接按原生字符串检查是否已掌握，未知 ID 安全返回 false
local known = profs.has_id_text(avatar, "prof_lockpicking")
if known.ok and not known.value then
    -- 读取当前已练习时长（TimeDuration），在此基础上推进 30 分钟
    local st = profs.get(avatar, lock_prof)
    local add_time = ccb.services.time.duration(30, "minutes")
    if st.ok and st.value.practiced then
        profs.set_practiced_time(avatar, lock_prof, st.value.practiced + add_time)
    else
        -- 若作为剧情奖励直接解锁，传 ignore_requirements = true 跳过前置专长检查
        profs.grant(avatar, lock_prof, { ignore_requirements = true })
    end
end
```

`ccb.services.proficiencies` 核心方法：

- `proficiencies.has_id_text(char, id_text)`：传字符串 ID 快速判断角色是否已学会该专长。
- `proficiencies.get(char, prof_id)`：返回当前状态快照，含已练习时长 `practiced` 与剩余所需时长 `remaining`（均为 `TimeDuration`）；`proficiencies.definition(prof_id)` 可查看总学习门槛 `time_to_learn`。
- `proficiencies.grant(char, prof_id, { ignore_requirements? = boolean })` 与 `proficiencies.remove(char, prof_id)`：直接授予或移除专长。
- `proficiencies.set_progress(char, prof_id, duration)` 与 `proficiencies.set_practiced_time(char, prof_id, duration)`：设定已练习时长（`set_practiced_time` 传负数会移除专长，达到学习阈值且满足前置时自动转正学会）。
- `proficiencies.list(char, { include_known?, include_learning?, include_unstarted?, offset?, limit? })`：分页列出角色身上不同阶段的专长。

### 随机解锁缺失能力

想做一本“阅读后从 4 个候选配方（或法术、突变、义体）里随机挑一个**玩家还没学会的**发给他，全学会了就给保底提示”的秘籍？自己手写过滤和抽签很容易踩坑，`ccb.services.progression.grant_random_missing` 一行就能搞定：

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- 候选列表最多 64 项；重复写入同一个 GameId 会使它的抽中权重翻倍
local pool = {
    types.id("recipe", "water_clean"),
    types.id("recipe", "water_clean"),
    types.id("recipe", "clean_water_tablet"),
}

-- 从候选池里过滤出角色尚未掌握的配方，消耗一次原生随机数并自动学会
local res = ccb.services.progression.grant_random_missing(avatar, "recipe", pool)
if res.ok and res.value.granted then
    ccb.services.messages.add("你领悟了新配方：" .. res.value.name, "good")
elseif res.ok then
    ccb.services.message("这本手册上的配方你早已全部掌握。")
end
```

`progression.grant_random_missing(character, kind, ids)` 关键规则：

- `kind` 支持四种成长类别：`'"mutation"'`、`'"spell"'`、`'"recipe"'`（仅统计已永久学会的配方，不含仅靠手头书本临时可做的配方）与 `'"bionic"'`。（关于法术学习与武术流派的更多专属接口，请看 **[法术体系与武术流派](spells-and-martial-arts.md)**。）
- `ids` 必须是 `1..64` 个与 `kind` 同类型的 `GameId` 连续数组；同一个 ID 重复出现几次就占几份权重。
- 若角色已经拥有列表里的全部能力，返回 `{ granted = false }` 且**不消耗**任何随机数；只要至少有 1 项未拥有，就会通过全局原生随机数抽取并调用原生解锁器，返回 `{ granted = true, id = GameId, name = 显示名称 }`。

## 日常活动与持续动作

在 CCB 中，需要花费几十回合乃至数小时慢慢推进的动作（如读书、训练、社交、冥想、弯腰捡起一摞物资）都由原生**角色活动队列**管理。通过 `ccb.services.activities` 可以读取角色当前正在干什么、安排耗时活动，或暂停/取消活动：

```lua
local ccb = require("ccb")
local acts = ccb.services.activities

-- 先读取角色当前活动快照（含进度 0..1 与挂起队列 backlog）
local snap = acts.snapshot(avatar)
if not snap.ok then return end

if not snap.value.active then
    -- 安排一段持续 15 分钟的原地等待/休整活动；allow_auto_needs 允许期间触发自动吃喝
    local wait_act = ccb.services.types.id("activity", "ACT_WAIT")
    local dur = ccb.services.time.duration(15, "minutes")
    local started = acts.assign_timed(avatar, wait_act, dur, { allow_auto_needs = true })
    if started.ok and started.value.changed then
        ccb.services.message("开始原地休整 15 分钟……")
    end
end
```

`ccb.services.activities` 全家桶方法与句柄失效提醒：

- **查进度与安排纯计时活动**：
    - `activities.snapshot(char)`：返回 `CcbPlatformCharacterActivitySnapshot`，包含 `active`、`id`（`GameId<activity>?`）、`verb`（界面进行时动词）、`moves_total`、`moves_left`、`progress`（`0..1` 浮点进度）、`interruptible` 以及挂起队列 `backlog_size` / `backlog`。
    - `activities.assign_timed(char, activity_id, duration, { allow_auto_needs? })`：给角色挂载基于时长的活动（如果你在 `main.lua` 用 `ccb.content.ActivityType { id = "...", verb = ... }:on_turn(...):on_finish(...)` 注册了自定义活动，也可以在这里直接排期触发！）。
    - `activities.suspend(char)`、`activities.resume(char)`、`activities.cancel(char)` 与 `activities.clear_backlog(char)`：暂停、恢复、按原生清理规则取消当前活动，或清空挂起活动栈。
    - `activities.offer_interruption(reason)` 与 `activities.offer_portal_storm_interruption(message)`：在自定义危机出现时礼貌弹出原生“是否中断当前活动”提示。
- **内置专项日常活动**：
    - 学习与互动：`activities.read(char, book_handle, duration, ereader_handle?, continuous?, learner_handle?)`（读书）、`activities.start_training(teacher, trainees_table, subject_id, duration)`（授课）、`activities.socialize(char, partner, duration)`（社交聊天）、`activities.target_practice(char)`（打靶练习）、`activities.wait_for_npc(char, npc, duration)`。
    - 拾取与丢弃：`activities.pickup_item(char, item_handle, qty, autopickup?)`、`activities.pickup_at(char, abs_ms_pos, options?)`（打开目标格原生拾取选择器）、`activities.drop_item(char, item_handle, qty, rel_ms_offset, force_ground?)`。**重要安全提醒**：`pickup_item` 与 `drop_item` 会在排入活动前**立即作废传入的 `item_handle`**，调用后切勿继续读写旧物品句柄！
    - 同伴职责：`activities.assign_npc_job(npc, job)` 与 `activities.revert_npc_job(npc)`（指派或撤销同伴 NPC 原生作业并恢复其跟随姿态）。

## 实体变量与跨存档状态

脚本保存数据有两套互补的持久化仓库，选对工具能让数据结构既干净又能与原生系统无缝互通：

1. **Mod 私有存档柜 `ccb.state.character` / `ccb.state.world`**：每个 Mod 拥有完全隔离的命名空间，支持嵌套纯数据表与稠密数组，适合存放本 Mod 自己的剧情阶段、冷却回合、配置表与复杂结构。
2. **原生实体与全局变量 `ccb.services.variables`**：直接读写挂在**单件物品、单个怪物、单个 NPC、载具、终端机**或原生全局表上的键值槽位。怪物原地进化会保留它身上的 `variables`，静态对话条件与物品附魔也能直接读取这些原生变量！

### 读写单实体与原生变量

使用 `ccb.services.variables` 给某件具体武器、怪物或角色打上随实体一起存盘的自定义标记、计数或坐标：

```lua
local ccb = require("ccb")
local vars = ccb.services.variables

-- 在可写回调里往角色（也可换作单件物品、怪物或载具句柄）身上写入计数与撤离坐标
local home_pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0)
vars.set(avatar, "purifier_charges_logged", 3)
vars.set(avatar, "purifier_home_pos", home_pos, { include_before = false })

-- strict = true 会在存储类型不是数值时返回明确错误，而不是静默当成 0
local num_res = vars.get_number(avatar, "purifier_charges_logged", { strict = true })
local pos_res = vars.get_tripoint(avatar, "purifier_home_pos")
if num_res.ok and num_res.value.exists and pos_res.ok and pos_res.value.exists then
    local p = pos_res.value.value
    ccb.services.message(string.format("已记录 %d 次充能，锚点 (%d,%d,%d)", num_res.value.value, p.x, p.y, p.z))
end
```

`ccb.services.variables` 核心方法与边界：

- **单实体读写（`owner` 支持存活生物、单件物品、载具或对话参与者）**：
    - `variables.set(owner, key, value, { include_before? = true })`：写入布尔值、IEEE 浮点数、字符串、`tripoint_abs_ms` 绝对坐标、`types.null` 或数组。**注意**：给 `variables.set` 传 `nil` 会存入一个 `exists = true` 的原生空值；想彻底删除该键请调用 **`variables.remove(owner, key)`**！若需要修改角色字符串变量并同步触发原生变量变更事件，调用 `variables.set_string_notifying(character, key, str)`。
    - `variables.get(owner, key)`：返回 `CcbResult`，`res.value` 含 `exists`（布尔值）与 `value`；只读特定类型而不想转换整棵大数组时，优先用零拷贝直读 `variables.get_string(owner, key)`、`variables.get_number(owner, key, { strict? })` 与 `variables.get_tripoint(owner, key)`。
- **原生全局表与免转换拷贝**：
    - `variables.set_global(key, value, options?)`、`variables.get_global(key)`（及 `get_global_string` / `get_global_number` / `get_global_tripoint`）与 `variables.remove_global(key)`：操作跨系统共享的原生全局变量表。
    - `variables.copy(src_owner, src_key, dst_owner, dst_key)`：不经过 Lua 层转换，直接在两个实体或全局表（传 `nil` 代表全局表）之间原样克隆变量值。
    - `variables.resolve(context, actor, scope, key, participants?)` 与 `variables.set_resolved(...)`：按 `'u' | 'npc' | 'global' | 'context' | 'var'` 作用域动态解析或写入变量。

### 模组隔离存档柜

当数据属于整个 Mod（如多阶段任务表、全局信标登记簿）且不希望与其他 Mod 撞名时，使用 `ccb.state.character` 与 `ccb.state.world`：

```lua
local ccb = require("ccb")

-- 读取世界级进度（键不存在时返回第二个参数 0 作为默认值），随后写回新阶段
local stage = ccb.state.world.get("purifier_quest_stage", 0)
ccb.state.world.set("purifier_quest_stage", stage + 1)

-- 绝对地图格坐标与嵌套纯数据表均可直接序列化进存档
ccb.state.world.set("beacon_anchor", {
    pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0),
    tags = { "calibrated", "active" },
})

-- 在 ccb.state 中传 nil 会彻底删除该键；若想在数组里保留空槽位则传 types.null
ccb.state.world.set("obsolete_flag", nil)
```

需要按游标巡检本 Mod 已存下的所有键名时，调用 `keys(after_key?, limit?)`（`limit` 范围 `1..200`，默认 `20`）：

```lua
local cursor = nil
repeat
    -- 每次按字典序取出一页键名；若遍历期间增删了键，需把 cursor 重置回 nil
    local page = ccb.state.world.keys(cursor, 50)
    for _, key in ipairs(page.items) do
        local val = ccb.state.world.get(key)
        -- 在此检查或迁移旧版本字段
        local _ = val
    end
    cursor = page.next_after
until not cursor
```

`ccb.state` 类型白名单与硬配额：

- **允许存入**：布尔值、64 位整数、有限浮点数（不含 `NaN` / `Inf`）、UTF-8 字符串、`ccb.services.types.null`、`tripoint_abs_ms` 绝对坐标、`1..N` 连续稠密数组、字符串键纯数据表。
- **严禁存入（报错回滚）**：Lua 函数、**`GameHandle` 临时句柄**、带 `nil` 空洞的稀疏数组、整数与字符串混键表、带元表或循环引用的表。
- **配额上限**：每作用域最多 **1,024** 个顶层键；单键名最长 **256 字节**；单字符串 **64 KiB**；单值最多 **512** 个容器节点、**8 层**嵌套；单作用域内存上限 **512 KiB**。

## 背包操作与世界刷物

发奖励、扣耗材和在脚下刷物资是脚本最常见的需求。掌握背包容量回退规则能让你的 Mod 永远不会因为“玩家背包满了”而吞掉任务奖励。

### 查询发放与扣除物品

先检查材料或消耗品够不够，扣除成功后再通过安全派发通道发放奖励物品：

```lua
local ccb = require("ccb")
local types = ccb.services.types
local cell_id = types.id("item", "lua_first_cleanwater_cell")
local core_id = types.id("item", "sample_filter_core")

-- 按件数检查是否携带至少 1 枚净化电容电池（不按充能检查时第四个参数填 0）
local check = ccb.services.inventory.has_items(avatar, cell_id, 1, 0)
if not check.ok or not check.value then
    ccb.services.message("背包里没有净化电容电池。", "warning")
    return
end

-- 静默扣除 1 枚电池；成功后用 receive_item 发放奖励（背包塞不下会自动掉在脚下）
local used = ccb.services.inventory.consume(avatar, cell_id, 1)
if used.ok then
    ccb.services.inventory.receive_item(avatar, core_id, 2)
end
```

`ccb.services.inventory` 与 `world.spawn_item` 核心要点（更多单件物品改名、耐久与故障接口见 **[物品、背包与交易](../api/lua/v1/reference/services-items.md)**）：

- **查与扣**：`inventory.has_type(char, item_id)`、`inventory.has_items(char, item_id, count, charges)`、`inventory.is_wearing(char, item_id)`、`inventory.wielded(char)`、`inventory.items_of_type(char, item_id)`；静默扣除首选不会弹原生缺失报错框的 `inventory.consume(char, item_id, count?, charges?)`。
- **`receive_item` 优于 `give`**：`inventory.receive_item(char, item_id, qty, options?)`（及 `receive_group`）走原生“装不进背包就掉在脚下”的安全通道（`i_add_or_drop`），发奖励首选它；`inventory.give` 在装不下时直接返回 `ok = false`。
- **在地图格子刷物**：

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- 从生物快照获取当前所在的 abs_ms 绝对地图格坐标
local snap = ccb.services.creatures.snapshot(avatar)
if not snap.ok then return end

-- 非充能独立物品单次上限 100 件；第四个参数 true 允许目标格满时溢出到相邻格
local spawned = ccb.services.world.spawn_item(
    snap.value.position,
    types.id("item", "sample_nut_biscuit"),
    3,
    true
)
if spawned.ok then
    ccb.services.message("地面上刷出了 " .. spawned.value.added .. " 份坚果饼干。")
end
```

## 延迟任务与非阻塞交互

### 持久化回合定时任务

想实现“喝下药剂后每 10 回合自动回一次体力，哪怕中途存盘退出再读档也照样接着跳完剩下几跳”，使用 `ccb.tasks` 即可。切记把存活实体通过第 6 个 `actor` 参数（或第 7 个 `participants` 表）交给引擎做跨存档重绑，**绝不要塞进 `payload` 表**：

```lua
local ccb = require("ccb")

-- 注册载荷版本为 1 的定时回调；到期时引擎已把 task.actor 重新还原为新鲜句柄
ccb.runtime.handler("my_mod_tonic_pulse", function(task)
    if not task.actor or not task.actor:is_valid() then
        return
    end
    ccb.services.needs.modify(task.actor, { stamina = 120 })

    local left = (task.payload.remaining or 1) - 1
    if left > 0 then
        -- 预约 10 回合（turns）后的下一跳脉冲，绑定在角色存档作用域上
        ccb.tasks.after(10, "my_mod_tonic_pulse",
            { remaining = left }, 1, "character", task.actor)
    else
        ccb.services.message("纳米恢复脉冲已全部结束。", "info")
    end
end, 1)

-- 在物品使用或事件回调里排入首跳任务；返回整数 task_id 可供 tasks.cancel 取消
local function start_tonic_pulses(character)
    return ccb.tasks.after(
        10,
        "my_mod_tonic_pulse",
        { remaining = 3 },
        1,
        "character",
        character
    )
end
```

- 固定周期重复可用 `ccb.tasks.every(interval_turns, handler_id, payload?, version?, scope?, actor?, participants?)`；查询与取消可用 `ccb.tasks.get(id)`、`ccb.tasks.list(...)` 与 `ccb.tasks.cancel(id)`。

### 非阻塞菜单与输入弹窗

CCB 的 `ccb.presentation` 与 `ccb.services.interaction` 基于可回放的 `ChoiceSpec` 协议实现，在单人界面、多人合作联机、确定性录像回放（`--replay-play`）与无界面测试（`ccb_headless`）中都安全无死锁：

```lua
local ccb = require("ccb")

-- 弹出提示与确认框；玩家确认后再打开带禁用项说明的单选菜单
ccb.presentation.notice("净水终端自检完毕。")

if ccb.presentation.confirm("是否消耗 1 枚电池启动深度扫描？") then
    -- entries 必须是 1..N 连续数组；玩家按 Esc 取消时 choose 返回 nil
    local mode = ccb.presentation.choose("请选择扫描工作模式：", {
        { id = "fast", label = "快速巡检", description = "仅检测当前房间，耗时更短" },
        { id = "deep", label = "深度共振", description = "标记相邻区域水源", enabled = true },
        { id = "overclock", label = "超频脉冲", description = "缺少高压模块", enabled = false },
    })
    if mode == "fast" then
        ccb.services.message("已启动快速巡检。", "good")
    elseif mode == "deep" then
        ccb.services.message("已启动深度共振扫描。", "good")
    end
end
```

需要读取玩家输入的自定义名称或编号时，使用 `ccb.presentation.input_text`（输入整数可用 `ccb.services.interaction.input_number`，自定义单键快捷键菜单用 `ccb.services.interaction.choose`，地图选格用 `ccb.services.targeting.*`，自绘 2D 面板详见 **[界面弹窗、自绘画布与音效](ui-canvas-and-media.md)**）：

```lua
-- max_length 按 Unicode 字符数限制上限；玩家按 Esc 取消时返回 nil
local label = ccb.presentation.input_text("给这座净水信标起个名字：", {
    initial = "东区一号信标",
    description = "留空或按 Esc 取消重命名。",
    max_length = 64,
})
if label and label ~= "" then
    ccb.state.world.set("beacon_name", label)
end
```

### 六大服务分卷速查

`ccb.services` 一共提供 68 个专业子模块。完整的函数签名与返回值已拆分为 6 卷主题字典：

| 主题分卷 | 涵盖的核心子模块 | 典型玩法场景 |
| --- | --- | --- |
| [角色与属性](../api/lua/v1/reference/services-characters.md) | `characters`、`needs`、`wounds`、`vitamins`、`addictions`、`morale`、`skills`、`proficiencies`、`progression`、`mutations`、`bionics`、`activities`、`statistics` | 读写四维属性、部位血量、伤口包扎、技能专长、随机解锁缺失能力、突变义体与日常活动 |
| [战斗、怪物与法术](../api/lua/v1/reference/services-combat.md) | `creatures`、`monsters`、`effects`、`spells`、`martial_arts`、`targeting`、`spawns`、`hordes` | 结算伤害、加减 Buff、习得与施放法术、切换武术流派、地图选格瞄准、刷怪与尸潮调度 |
| [物品、背包与交易](../api/lua/v1/reference/services-items.md) | `items`、`inventory`、`equipment`、`crafting`、`recipes`、`requirements`、`trade` | 增删背包物资、读写单件物品变量与故障、穿脱装备、解锁配方、发起双边原子交易 |
| [世界、地图与载具](../api/lua/v1/reference/services-world.md) | `world`、`map`、`mapgen`、`overmap`、`relocation`、`vehicles`、`weather`、`zones`、`coords` | 读写地图格地形家具与烟雾场、大地图搜点、瞬移传送、生成与控制载具、切换天气 |
| [NPC、派系与任务](../api/lua/v1/reference/services-npcs.md) | `npcs`、`factions`、`followers`、`camps`、`missions`、`lore`、`snippets`、`interaction` | 生成与指挥同伴 NPC、修改阵营声望、派发任务、记录已知传闻词条与动态文本展开 |
| [时间、弹窗与工具](../api/lua/v1/reference/services-utility.md) | `time`、`units`、`random`、`variables`、`serde`、`native_events`、`types`、`registry`、`messages`、`sound` | 时间换算、确定性随机数、实体变量、纯数据序列化、原生事件派发与多语言音效 |

掌握了角色属性、技能专长与日常活动后，你可以继续深入角色生存细节 **[饮食、药物、维生素与伤口](food-medicine-and-wounds.md)**、**[状态效果、突变与义体](effects-mutations-and-bionics.md)** 与 **[法术体系与武术流派](spells-and-martial-arts.md)**，或者前往 **[事件钩子、存档迁移与联机](native-hooks-and-events.md)** 把所有自动触发时机彻底打通。
