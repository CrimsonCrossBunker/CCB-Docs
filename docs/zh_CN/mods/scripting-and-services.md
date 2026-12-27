---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.scripting-and-services
title: 给游戏写逻辑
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
translation_source_fingerprint: 7b98ab45f8a9a2ee621822c4807163d62e8a348df7b8d1bff9cacd717b736214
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

# 给游戏写逻辑

有了前两章的静态物品、怪物和配方，你的 Mod 已经有了完整的物资骨架。这一章我们把这些内容真正写活：按下物品开关时扣电池、恢复血量与体力、挂上限时增益效果、往背包或地面刷出补给、跨存档记住冷却回合、预约几十回合后自动触发的脉冲任务，以及弹出录像回放与多人联机都安全的选择菜单。

写逻辑时推荐把以下字典放在手边备查：[游戏接口总览](../api/lua/v1/reference/services.md) · [状态、任务与弹窗](../api/lua/v1/reference/state-tasks-presentation.md) · [接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md)。

## 运行时回调机制

在 CCB 中，你几乎不会把匿名闭包直接塞给某个物品或定时器，而是统一走**“先起名字注册，再按名字引用”**的两步机制：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_nano_use", function(context)
    if not context.character or not context.character:is_valid() then
        return 0
    end
    context:message("纳米注射器开始自检……", "info")
    return 0
end, 1)
```

为什么要多这一步命名注册？因为它一次性解决了游戏脚本最头疼的四个底层难题：

1. **跨存档任务恢复**：定时任务存盘时不能把内存里的 Lua 函数指针写进 JSON 文件，但可以把 `"my_mod_nano_use"` 这个字符串名字和版本号写进存档，下次读档后自动重新对上号。
2. **录像回放与联机确定性**：所有触发入口都经由确定性的命名处理函数调度。
3. **免重启热重载**：在游戏内改完代码执行热重载时，引擎直接用新函数原地替换 `"my_mod_nano_use"`，已绑定的物品、法术和事件立刻跑上新逻辑。
4. **单次报错隔离**：某个处理函数内部抛错时，引擎会捕获异常、写入 `debug.log` 并只中止当前这次回调，绝不会把整局游戏拖崩溃。

`ccb.runtime` 最核心的注册与跨 Mod 调用接口如下：

- `ccb.runtime.handler(id, callback, payload_version?)`：
    - `id`（`string`，必填）：本 Mod 内唯一的稳定代号，供 `:on_use`、`define_spell` 的 `impact_handler`、`ccb.tasks.after`、`ccb.runtime.on` 与 `ccb.runtime.hook` 引用。
    - `callback`（`function`，必填）：真正执行的处理函数。收到的第一个参数取决于触发源（物品使用收到 `ItemUseContext`，定时任务收到 `PlatformTaskPayload`，事件收到事件表）。
    - `payload_version`（`integer`，可选）：存档任务载荷版本号；只要该回调会被 `ccb.tasks` 调度，都推荐显式填正整数（从 `1` 起步）。
- **何时能调用 `ccb.services.*`**：只有在 `world_ready` 之后的运行期回调里，世界和角色才真正存在。注意少部分纯判定回调（如对话选项条件、附魔数值计算）处于**只读阶段**，不能在只读判定里偷偷刷怪或扣背包物品；修改世界请放在动作回调、物品 `:on_use`、事件或任务回调中。
- **跨 Mod 安全调用**：想调用其他已启用 Mod 暴露的命名 handler 时，可用 `ccb.runtime.call_number(id, ...)`（传纯数字并取回单个有限数字）、`ccb.runtime.call_character(id, character_handle)` 或 `ccb.runtime.call_creature(id, creature_handle)`——引擎会自动在不同 Mod 的隔离虚拟机之间重绑句柄，不会共享任何裸指针。

## 句柄与返回值契约

动手改血量和背包之前，先吃透 CCB 运行时里出场率最高的两个基础类型：`GameHandle` 与 `CcbResult`。

### 临时句柄与有效性

`GameHandle` 是指向此刻存活在世界中的某个**具体实体实例**（主角、NPC、怪物、单件物品、载具、据点或终端机）的带代数安全令牌。

为什么不能直接给你底层对象引用？因为在大灾变的世界里，怪物随时会死、脚下的地图块走出视距（现实气泡）会被卸载、一件物品被丢到地上或变形为新物品时底层容器位置也会改变。每当实体死亡、销毁、卸载或转移归属时，它的原生代数（`identity_generation`）就会递增，旧句柄自动失效：

```lua
local function ensure_live_creature(handle)
    if not handle or not handle:is_valid() then
        return false
    end
    return handle.kind == "creature"
end
```

使用 `GameHandle` 时请牢记三条铁律：

- **用前先查 `handle:is_valid()`**：返回 `true` 说明该实体此刻依然存活且在有效范围内；若想拿到具体的失效错误码（如已死亡或已卸载），可调 `local st = handle:status()` 查看 `st.error`。
- **只读诊断字段**：`handle.kind` 给出大类（`"creature"`、`"item"`、`"vehicle"`、`"vehicle_part"`、`"camp"`、`"computer"`），`handle.subtype` 给出细分提示（`"avatar"`、`"npc"`、`"monster"` 等）。
- **严禁缓存到回调之外**：**千万不要**把 `GameHandle` 存进模块顶层 `local` 变量、全局表或 `ccb.state` 存档里！下次回调触发时再去拿新句柄（如 `ccb.services.handles.avatar()`），或者把句柄作为 `actor` 参数交给 `ccb.tasks.after` 由引擎代为持久化追踪。另外注意：`activities.drop_item`、`pickup_item`、`ItemUseContext:transform` 这类会转移或变形物品的操作，会**立即作废**传入的旧物品句柄。

### 检查结果与类型化参数

为了避免把怪物 ID 错传成物品 ID、或者把局部坐标错当成世界绝对坐标，CCB 的服务接口广泛使用强类型值构造器，并用统一的 `CcbResult` 信封返回操作结果。

先看日常必备的四个值构造器：

```lua
local ccb = require("ccb")
local types = ccb.services.types

local cell_id  = types.id("item", "lua_first_cleanwater_cell")
local torso_id = types.id("body_part", "torso")
local buff_id  = types.id("effect", "happy")
local buff_dur = ccb.services.time.duration(30, "turn")
local tile_pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0)
```

- `ccb.services.types.id(kind, value)`：构造带分类校验的 `GameId`（常见 `kind` 有 `"item"`、`"item_group"`、`"monster"`、`"effect"`、`"body_part"`、`"damage_type"`、`"mutation"`、`"bionic"`、`"spell"`、`"terrain"`、`"furniture"`、`"morale"`、`"vitamin"`、`"json_flag"`）。传错分类会在入参处直接报错提示，省去苦苦排查的麻烦。
- `ccb.services.types.null`：显式空值占位符（用于存档数组或键值表里区分“空槽位”与 Lua `nil`）。
- `ccb.services.time.duration(value, unit)`：构造时长对象 `TimeDuration`，常用单位支持 `"turns"` / `"turn"`、`"seconds"`、`"minutes"`、`"hours"`、`"days"`（另有 `duration_from_turns(n)`、`infinite_duration()` 与读取当前时间点的 `time.now()`）。
- `ccb.services.coords.tripoint_abs_ms(x, y, z)`：构造绝对地图格三维坐标 `TripointCoord`（相对偏移用 `tripoint_rel_ms`，大地图格用 `tripoint_abs_omt`）。

再看 `ccb.services` 的**三种返回值规律**（完整对照表见[接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md)）：

1. **绝大多数修改状态或读取实体的接口返回 `CcbResult`**：成功时为 `{ ok = true, value = ... }`，失败时为 `{ ok = false, error = { code = "...", message = "..." } }`，**不会直接抛异常中断脚本**。对于“背包里没电池”这类正常玩法分支，判断 `if not res.ok then` 给出提示即可；对于“前置条件已核实、失败即代表代码 Bug”的步骤，写一个 7 行的 `unwrap` 助手能第一时间报出精确错误码：

```lua
local function unwrap(res, label)
    if not res.ok then
        local code = res.error and res.error.code or "unknown"
        local msg = res.error and res.error.message or ""
        error(string.format("%s 失败 [%s]: %s", label, code, msg))
    end
    return res.value
end
```

2. **周围感知分页查询（如 `creatures.nearby`、`creatures.visible_monsters`）**：句柄有效时**直接返回裸结果表**（`page.items`、`page.total`），只有在传入了失效句柄或地图未加载时才返回 `{ ok = false, error = ... }`。因此写法是 `if page.ok == false then return end`。
3. **纯值构造与全局只读快照（如 `time.snapshot()`、`turn()`、`random.int(a, b)`、`world.points_nearby(...)`）**：永不因句柄失效而失败，直接返回对应的值或普通表，没有 `.ok` 包装。

## 角色快照与状态修改

下面我们串起最常用的角色读写流程：找到主角、查看他的坐标与属性快照、发送带颜色的日志消息、治疗或扣血、调整体力与口渴，以及挂载限时 Buff。

### 获取主角与读取快照

使用 `handles.avatar()` 取回当前玩家控制角色的句柄，再按需读取轻量生物快照（`creatures.snapshot`，玩家、NPC 与怪物通用）或完整角色快照（`character_snapshot`，包含四维属性、负重与生理指标）：

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end

local c_snap = ccb.services.creatures.snapshot(avatar)
local full = ccb.services.character_snapshot(avatar)
if not c_snap.ok or not full.ok then
    return
end

local pos = c_snap.value.position
local str = full.value.stats.strength
ccb.services.messages.add(
    string.format("当前力量 %d，坐标 (%d, %d, %d)", str, pos.x, pos.y, pos.z),
    "info"
)
```

常用查询与消息函数详解：

- `ccb.services.handles.avatar()`（同 `characters.avatar()` / `creatures.avatar()`）：无需传参，返回当前主角 `GameHandle`（无主角时为 `nil`）。在 NPC 对话或物品使用回调里，优先使用回调自带的 `context.character` 以兼容同伴 NPC 使用物品的场景！
- `ccb.services.creatures.snapshot(handle)`：返回 `CcbResult`，`value`（`CcbCreatureSnapshot`）包含：`position`（`TripointCoord` 绝对地图格坐标，可直接传给地图与刷物接口）、`kind`（`"avatar"` / `"npc"` / `"monster"`）、`name`、`hp`、`hp_max`、`hp_percent`、`speed`、`moves`、`pain`、`perceived_pain`、`outside`（是否在室外）、`underwater`、`dead`。
- `ccb.services.character_snapshot(character)`：返回 `CcbResult`，`value`（`CcbCharacterSnapshot`）包含：`stats`（`strength`、`dexterity`、`intelligence`、`perception` 及其 `*_base` 与 `*_bonus`）、`stamina` / `stamina_max`、`hunger`、`thirst`、`sleepiness`、`focus`、`morale`、`radiation`、`bionic_power_kj`、`carrying`（`weight_grams`、`volume_ml`）与 `body_parts`。
- `ccb.services.creatures.nearby(observer, options?)`：搜索观察者周围的生物。`options` 支持 `{ radius = 12, limit = 32, visible_only = true, kind = "monster", attitude = "hostile" }`（`limit` 范围 `1..256`，`kind` 可选 `"any"` / `"character"` / `"avatar"` / `"npc"` / `"monster"`）。记得先判 `if page.ok == false then return end`，再遍历 `for _, entry in ipairs(page.items) do`。
- `ccb.services.message(text)` 与 `ccb.services.messages.add(text, severity?)`：向消息栏打印日志；`severity` 可选 `"neutral"`（默认）、`"good"`（绿）、`"warning"`（黄）、`"bad"`（红）、`"info"`（青）等原生消息等级。

### 血量体力与生理需求

想在玩家喝下药剂时恢复全身伤势、补充体力并缓解口渴，分别调用 `characters`（或通用的 `creatures`）与 `needs` 子模块：

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- 全身各部位同时恢复 12 点生命值
local healed = ccb.services.characters.heal_all(avatar, 12)
if not healed.ok then return end

-- 单独治疗躯干 15 点（对主角、NPC 与怪物均有效）
ccb.services.creatures.heal(avatar, types.id("body_part", "torso"), 15)

-- 增加 250 点体力，同时降低 40 点口渴度与 10 点疲劳
local needs_res = ccb.services.needs.modify(avatar, {
    stamina = 250,
    thirst = -40,
    sleepiness = -10,
})
```

生命值、伤害与生理需求核心接口速查（完整列表见 **[角色与属性](../api/lua/v1/reference/services-characters.md)** 与 **[战斗、怪物与法术](../api/lua/v1/reference/services-combat.md)**）：

- **查血与回血**：
    - `characters.hp(char, body_part_id)` / `characters.hp_max(char, body_part_id)`：读取单个部位（如 `"head"`、`"torso"`、`"arm_l"`）当前或最大血量。
    - `characters.hp_group(char, group)`：一次汇总 `"ALL"`、`"ALL_MAJOR"`（躯干与头部）或 `"ALL_MINOR"`（四肢）的当前总血量。
    - `characters.heal_all(char, amount)` / `characters.hurt_all(char, amount)`：对角色全身所有部位同时治疗或无来源扣血。
    - `creatures.heal(target, body_part_id, amount)`：单部位回血（`1..10000`），怪物同样适用（自动计入怪物总血池），返回实际恢复量 `res.value.healed`。
- **结算护甲伤害**：
    - `creatures.damage(target, damage_type_id, amount, options?)`：走原生护甲减免与受击逻辑造成伤害（如 `types.id("damage_type", "bash")` 或 `"electric"`）；`options` 可传 `{ body_part = ..., armor_penetration = 4, source = attacker_handle }`。若要无视护甲与上限直接覆写原始血量数值，才用 `characters.set_hp`。
- **生理需求与士气（`ccb.services.needs.*`）**：
    - `needs.get(char)`：读取当前口渴、体力、氧气与储备千卡快照。
    - `needs.modify(char, deltas)`（加减变化量）与 `needs.set(char, values)`（直接设目标值，仍受引擎上下限钳制）：支持字段 `stamina`（正数回体力）、`thirst`（**注意方向：0 为不渴，正数越渴，因此解渴传负数！** `hunger` 与 `sleepiness` 同理，数值越高代表越饿、越困）、`sleep_deprivation`、`focus`（专注度）、`radiation`、`painkiller`、`oxygen`、`stimulant`。
    - `needs.add_morale(char, morale_type_id, bonus, options?)`：添加带持续衰减的心情加成（`options` 支持 `maximum_bonus`、`duration`、`decay_start`）。

### 添加与查询状态效果

在 CCB 里，中毒、流血、兴奋、隐身乃至你在 `main.lua` 用 `ccb.content.EffectType` 自定义的专属状态，都通过 `ccb.services.effects` 管理：

```lua
local ccb = require("ccb")
local types = ccb.services.types
local stim_id = types.id("effect", "adrenaline")

local has_res = ccb.services.effects.has(avatar, stim_id)
if has_res.ok and not has_res.value then
    ccb.services.effects.add(
        avatar,
        stim_id,
        ccb.services.time.duration(5, "minutes")
    )
end
```

`ccb.services.effects` 全部常用方法与细节：

- `effects.add(creature, effect_id, duration, options?)`：给角色或怪物挂上状态。可选 `options` 表支持指定 `body_part`（`GameId<body_part>`，省略时作用于全身）、`intensity`（初始层数/强度）、`permanent`（是否永久）与 `force`（是否无视常规免疫）。即使传入 `0` 或负数时长，状态也会立即生效一次并在下次原生结算时自然过期。
- `effects.has(creature, effect_id, body_part?, min_intensity?)`：返回 `CcbResult`，`res.value` 为布尔值。省略 `body_part` 时只要任意部位带有该状态即返回 `true`；填 `min_intensity` 可同时要求层数达标。
- `effects.get(creature, effect_id, body_part?)`：读取状态的剩余时长与当前强度快照。**特别留心**：当目标身上没有该状态时，返回的是 `ok = false` 且 `error.code == "not_found"`——只查“有没有”优先用 `effects.has`，更直观。
- `effects.adjust_intensity(creature, effect_id, delta, body_part?)`：在现有状态上增减层数。
- `effects.remove(creature, effect_id, body_part?)`：移除状态；省略 `body_part` 会一次性清除全身及各部位上的所有同名实例，`res.value` 表示是否确实移除了至少一处。
- `effects.list(creature, limit?)`：分页列出目标身上当前激活的全部状态快照。

## 背包操作与世界刷物

发奖励、扣耗材和在脚下刷物资是脚本最常见的需求。掌握背包容量回退规则能让你的 Mod 永远不会因为“玩家背包满了”而吞掉任务奖励。

### 查询发放与扣除物品

先检查材料或消耗品够不够，扣除成功后再发放奖励物品：

```lua
local ccb = require("ccb")
local types = ccb.services.types
local cell_id = types.id("item", "lua_first_cleanwater_cell")
local core_id = types.id("item", "sample_filter_core")

local check = ccb.services.inventory.has_items(avatar, cell_id, 1, 0)
if not check.ok or not check.value then
    ccb.services.message("背包里没有净化电容电池。", "warning")
    return
end

local used = ccb.services.inventory.consume(avatar, cell_id, 1)
if used.ok then
    ccb.services.inventory.receive_item(avatar, core_id, 2)
end
```

`ccb.services.inventory` 核心方法对比（更多单件物品属性读写见 **[物品、背包与交易](../api/lua/v1/reference/services-items.md)**）：

- **查有没有**：
    - `inventory.has_type(char, item_id)`：只要身上携带有至少 1 件（或至少 1 点充能）该类型物品即返回 `value = true`。
    - `inventory.has_items(char, item_id, count, charges)`：严格按个数 `count` 或充能数 `charges` 检查（不关心的那一项填 `0`）。
    - `inventory.is_wearing(char, item_id)` 与 `inventory.wielded(char)`：检查是否正穿着某件衣服，或直接取回当前握在手里的武器 `GameHandle`（空手时 `value` 为 `nil`）。
    - `inventory.items_of_type(char, item_id)`：取回背包、穿戴与嵌套口袋里所有匹配物品的 `GameHandle[]` 数组。
- **扣物品与耗材**：
    - `inventory.consume(char, item_id, count?, charges?)`：静默扣除指定件数或充能；库存不足时干净地返回 `ok = false`，**不会弹出原生报错框**，最适合脚本自己控制提示语。
    - `inventory.remove_type(char, item_id)`：一次性清空身上所有该类型物品并返回清理数量。
- **发物品：`receive_item` vs `give` 的关键区别**：
    - `inventory.receive_item(char, item_id, quantity, options?)`（及按掉落组发放的 `receive_group`）：走原生“塞进背包，装不下就自动掉在角色脚下”的安全派发通道（`i_add_or_drop`），还会自动补齐默认弹匣/弹药，并支持 `options = { container = types.id("item", "bottle_plastic"), force_equip = false }`。**发任务奖励或合成副产物时强烈首选 `receive_item`！**
    - `inventory.give(char, item_id, quantity, options?)`（及 `give_group`）：直接向角色背包注入物品，支持 `{ charges = 20, birthday = ... }`；当角色无法接收时 `ok` 为 `false`。

### 在地图格子生成物品

如果想在祭坛、机器出口或角色脚下的地面格子直接刷出战利品，先从快照拿到 `abs_ms` 绝对坐标，再调用 `ccb.services.world.spawn_item` 或 `spawn_item_group`：

```lua
local ccb = require("ccb")
local types = ccb.services.types

local snap = ccb.services.creatures.snapshot(avatar)
if not snap.ok then return end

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

地图刷物三兄弟的参数与边界：

- `world.spawn_item(position, item_id, quantity, allow_overflow?, flags?)`：
    - `position`（`TripointCoord`）：必须是当前已加载地图内的 `abs_ms` 绝对地图格坐标（来自 `creatures.snapshot(h).value.position` 或 `coords.tripoint_abs_ms(x, y, z)`）。
    - `quantity`（`integer`）：正整数数量。按充能计数的物品最多单次 `1,000,000` 充能；**非充能独立物品单次调用上限为 `100` 件**（防止一行循环误刷一万把步枪卡死地图）。
    - `allow_overflow`（`boolean`，可选，默认 `false`）：目标格塞满或地形不可放物时，设为 `true` 允许自动溢出摆放到紧邻格子。
    - 返回 `CcbResult`，`value` 包含实际放入数量 `added`、被拒数量 `rejected` 以及新生成地面物品的句柄列表 `items`（每项含 `handle`、`uid`、`name`、`charges`）。
- `world.spawn_item_group(position, group_id, flags?)`：按 `ItemGroup` 掉落表权重随机抽取整包战利品刷在指定格上。
- `world.spawn_item_in_container(position, contents_id, quantity, container_id, flags?)`：直接刷出一个装好指定份数液体或物品的密封容器（例如装满净水的水桶）。

### 六大服务分卷速查

`ccb.services` 一共提供 68 个专业子模块。我们已经将完整的函数卡片拆分为 6 卷主题字典，写到哪块玩法就直接点开对应分卷：

| 主题分卷 | 涵盖的核心子模块 | 典型玩法场景 |
| --- | --- | --- |
| [角色与属性](../api/lua/v1/reference/services-characters.md) | `characters`、`needs`、`wounds`、`vitamins`、`addictions`、`morale`、`skills`、`proficiencies`、`mutations`、`bionics`、`activities`、`statistics` | 读写四维属性、部位血量、伤口包扎、技能经验、突变进化、CBM 义体电量与角色当前活动 |
| [战斗、怪物与法术](../api/lua/v1/reference/services-combat.md) | `creatures`、`monsters`、`effects`、`spells`、`martial_arts`、`targeting`、`spawns`、`hordes` | 结算伤害、加减 Buff、习得与施放法术、切换武术流派、地图选格瞄准、刷怪与尸潮调度 |
| [物品、背包与交易](../api/lua/v1/reference/services-items.md) | `items`、`inventory`、`equipment`、`crafting`、`recipes`、`requirements`、`trade` | 增删背包物资、读写单件物品变量与故障、穿脱装备、解锁配方、发起双边原子交易 |
| [世界、地图与载具](../api/lua/v1/reference/services-world.md) | `world`、`map`、`mapgen`、`overmap`、`relocation`、`vehicles`、`weather`、`zones`、`coords` | 读写地图格地形家具与烟雾场、大地图搜点、瞬移传送、生成与控制载具、切换天气 |
| [NPC、派系与任务](../api/lua/v1/reference/services-npcs.md) | `npcs`、`factions`、`followers`、`camps`、`missions`、`interaction`、`snippets` | 生成与指挥同伴 NPC、修改阵营好感与声望、派发与完结任务、带快捷键的高级交互菜单 |
| [时间、弹窗与工具](../api/lua/v1/reference/services-utility.md) | `time`、`units`、`random`、`variables`、`types`、`registry`、`mods`、`messages`、`sound` | 时间与季节换算、确定性随机数、只读查询原生定义表、播放音效与格式化多语言文本 |

## 跨存档持久化状态

普通 Lua `local` 变量在玩家退出游戏或触发脚本热重载时就会归零。想让任务进度、机器充能时间戳、多阶段剧情开关跟着存档一起走，请使用 `ccb.state` 提供的两个 Mod 专属隔离存档柜：

- **`ccb.state.character`**：绑定在**当前玩家角色**身上（适合个人技能冷却、祈愿计数、专属成长层数）。
- **`ccb.state.world`**：绑定在**当前游戏世界**上（适合世界级剧情阶段、全局设施开关、已探索地标坐标）。

每个 Mod 的 `ccb.state` 命名空间完全独立，哪怕两个 Mod 都写了 `"quest_stage"` 键也绝不会互相覆盖：

```lua
local ccb = require("ccb")

-- 读取与更新（键不存在时返回第二个参数作为默认值）
local stage = ccb.state.world.get("purifier_quest_stage", 0)
ccb.state.world.set("purifier_quest_stage", stage + 1)

-- 也能直接保存绝对坐标与纯数据表
ccb.state.world.set("beacon_anchor", {
    pos = ccb.services.coords.tripoint_abs_ms(120, 145, 0),
    tags = { "calibrated", "active" },
})

-- 传 nil 彻底删除该键；若想在表或数组里保留“空槽位”，传 types.null
ccb.state.world.set("obsolete_flag", nil)
```

当你需要按前缀巡检本 Mod 已存下的所有键名时，使用只读游标分页 `keys(after_key?, limit?)`（`limit` 范围 `1..200`，默认 `20`）：

```lua
local cursor = nil
repeat
    local page = ccb.state.world.keys(cursor, 50)
    for _, key in ipairs(page.items) do
        -- 注意：遍历期间如果增删了键，请重新从 nil 开始分页
    end
    cursor = page.next_after
until not cursor
```

`ccb.state` 的序列化类型白名单与源码硬配额（核自 `script_persistent_state.h` 与 `lua_platform_state.cpp`）：

- **允许存入的类型**：布尔值、64 位整数、有限浮点数（不含 `NaN` / `Inf`）、UTF-8 字符串、`ccb.services.types.null`、`tripoint_abs_ms` 绝对地图格坐标、下标从 `1` 连续递增的稠密数组（`1..N`），以及键全为字符串的纯数据表。
- **严禁存入的类型（会直接报错回滚）**：Lua 函数、**`GameHandle` 临时句柄**、带空洞的稀疏数组（如果在数组中间需要留空，必须放 `ccb.services.types.null` 而不能放 `nil`）、整数键与字符串键混用的混合表、带元表或循环自引用的表。
- **精确配额上限**：每个作用域（`character` / `world`）最多 **1,024** 个顶层键；单个键名最长 **256 字节**；单个字符串最长 **64 KiB**；单个复合表最多 **512** 个容器节点、最多 **8 层**嵌套；单作用域内存总占用上限 **512 KiB**，序列化后的单个 JSON 状态文件上限 **1 MiB**。

## 延迟与周期定时任务

想实现“打一针纳米药剂，接下来每 10 回合自动回一次体力，哪怕中途存盘退出再读档也照样接着跳完剩下两跳”？这正是 `ccb.tasks` 持久化回合调度器的拿手好戏。

第一步，先用 `ccb.runtime.handler` 注册任务到期时的处理函数（第三个参数填载荷版本号 `1`）：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_tonic_pulse", function(task)
    if not task.actor or not task.actor:is_valid() then
        return
    end
    ccb.services.needs.modify(task.actor, { stamina = 120 })

    local left = (task.payload.remaining or 1) - 1
    if left > 0 then
        ccb.tasks.after(10, "my_mod_tonic_pulse",
            { remaining = left }, 1, "character", task.actor)
    else
        ccb.services.message("纳米恢复脉冲已全部结束。", "info")
    end
end, 1)
```

第二步，在物品使用或事件回调里把任务排进队列——**切记把活角色作为第 6 个 `actor` 参数传入，千万不要塞进 `payload` 表里**：

```lua
-- 10 回合后单次触发；返回正整数 task_id 可用于后续查询或取消
local task_id = ccb.tasks.after(
    10,
    "my_mod_tonic_pulse",
    { remaining = 3 },
    1,
    "character",
    context.character
)
```

`ccb.tasks` 全家桶方法、回调字段与版本迁移规则：

- **排期与管理函数**：
    - `ccb.tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`：延迟 `turns`（非负整数回合）后执行一次，返回整数 `task_id`。
    - `ccb.tasks.every(interval_turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`：每隔 `interval_turns`（正整数回合）周期重复执行，直到调用 `ccb.tasks.cancel(task_id)` 取消。
    - `scope`：可选 `"character"` 或 `"world"`，决定这份任务跟随角色存档还是世界存档。
    - `actor` 与 `participants`：引擎在存盘时会自动提取角色稳定 ID 或物品/怪物/载具的唯一 UID，并在任务到期的那一刻为你重新还原成新鲜的 `task.actor` 与 `task.participants`（`participants` 最多支持 4 个命名角色，键名须匹配 `[A-Za-z_][A-Za-z0-9_]{0,31}`）。如果到期时某个必需怪物或载具恰好在现实气泡之外未加载，引擎会自动把任务推迟 `3600` 回合后重试，不会误跑或崩溃！
    - `ccb.tasks.cancel(task_id)`：取消尚未执行的任务（返回布尔值）；查询队列可用 `ccb.tasks.get(task_id)`、`ccb.tasks.next(handler_id, scope?)` 与 `ccb.tasks.list(handler_id?, scope?, limit?)`。
    - 轻量角色自身回合队列：如果只需要在某个角色自己的下一次行动回合跑一段逻辑，也可用 `ccb.tasks.after_character_turn(character, turns, handler_id, data?)` 或防重复排队的 `ccb.tasks.ensure_avatar_turn(turns, handler_id)`。
- **回调收到的 `task`（`PlatformTaskPayload`）字段**：`task.id`（任务编号）、`task.due_turn`（应触发回合）、`task.overdue_turns`（延误回合数）、`task.recurring`、`task.interval_turns`、`task.owner`（`"character"` / `"world"`）、`task.actor`（临时 `GameHandle?`）、`task.participants`（`table<string, GameHandle>`）、`task.payload`（纯数据表）与 `task.payload_version`。
- **升级旧存档任务结构**：当你的 Mod 升级到 v0.2、把 `payload` 字段改名并把 `handler` 的版本号升为 `2` 时，在 `main.lua` 补一行 `ccb.runtime.migrate_task_payload("my_mod_tonic_pulse", 1, 2, function(old_payload) ... return new_payload end)`，老玩家读旧档时未到期的任务就会平滑升级，不会丢失；若彻底废弃了某个旧任务，调用 `ccb.runtime.migrate_task_handler(mod_id, "old_handler", nil)` 即可静默清理旧档残留。

## 非阻塞菜单与交互弹窗

在许多传统单机脚本里，弹窗会直接卡死底层 C++ 主线程——一旦遇到多人合作联机、确定性录像回放（`--replay-play`）或无窗口自动化测试（`ccb_headless`），整局游戏就会直接死锁。

CCB 的 `ccb.presentation` 与 `ccb.services.interaction` 在底层全部基于可回放的决策协议（`ChoiceSpec`）实现：玩家在图形界面里看到的是原生流畅的弹窗菜单，而在录像回放与无界面测试中，引擎会自动喂入记录好的选项而绝不卡死。

最常用的通知、确认框与单选列表只需十几行代码：

```lua
local ccb = require("ccb")

ccb.presentation.notice("净水终端自检完毕。")

if ccb.presentation.confirm("是否消耗 1 枚电池启动深度扫描？") then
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

需要让玩家输入自定义备注名称或一串编号时，调用 `ccb.presentation.input_text`：

```lua
local label = ccb.presentation.input_text("给这座净水信标起个名字：", {
    initial = "东区一号信标",
    description = "留空或按 Esc 取消重命名。",
    max_length = 64,
})
if label and label ~= "" then
    ccb.state.world.set("beacon_name", label)
end
```

交互与界面家族的完整分工如下（完整参数见 **[状态、任务与弹窗](../api/lua/v1/reference/state-tasks-presentation.md)**）：

- **`ccb.presentation` 标准弹窗**：
    - `notice(message)`（另有 `notice_any_key`、`notice_large`、`notice_top`）：展示提示文本。
    - `confirm(question)`：返回 `true`（确认）或 `false`（取消）。
    - `choose(prompt, entries)`：`entries` 必须是 `1..N` 连续数组，每项包含必填的 `id`（选中后返回给 Lua 的稳定字符串）和 `label`（显示文字），以及可选的 `description`、`enabled`（默认 `true`，设 `false` 呈灰色不可选）和 `position`（地图预览高亮坐标，要么全填要么全不填）。玩家按 Esc 取消时返回 `nil`。
    - `input_text(prompt, options?)`：`options` 支持 `initial`（初始文字）、`description`（辅助说明）、`width`（`0..240`）、`max_length`（`1..32768` Unicode 字符）与 `only_digits`（`true` 时仅允许输入数字）；取消时返回 `nil`。
    - `play_sound(file, volume?)`：播放当前 Mod 目录内的相对路径音频文件（音量 `0..128`，默认 `100`；路径禁止越出本 Mod 根目录）。
- **需要自定义快捷键、数字输入框或地图选格时**：
    - `ccb.services.interaction.choose(entries, options?)`：支持为每个选项指定单字符 `hotkey`、`allow_cancel`、`highlight_disabled` 与 `show_descriptions`，返回 `{ accepted, cancelled, index, id }`；输入整数可用 `interaction.input_number(description, default_value)`。
    - `ccb.services.targeting.*`：让玩家在地图上移动光标点选目标格！常用有 `choose_adjacent(msg)`（选紧邻一格）、`choose_visible_map_square(msg, range)`（选视野内 `0..1000` 格目标）、`choose_area(msg)`（框选矩形区域）与 `choose_overmap_point(msg)`（在大地图选坐标），取消均返回 `nil`。
- **自绘 2D 交互小面板（`ccb.presentation.canvas`）**：想做仪表盘、密码锁或迷你小游戏时，调用 `ccb.presentation.canvas(options, function(ctx) ... end)`。默认逻辑分辨率 `960×720`（范围 `1..2048`，帧率 `15..120` 默认 `60`），每帧最多绘制 `4096` 个图元（`ctx:rect`、`ctx:text`、`ctx:sprite`、`ctx:button` 以及键盘鼠标输入查询 `ctx:key_pressed` / `ctx:mouse`），不会偷跑游戏回合；在无图形窗口环境下会安全返回 `false` 而不执行绘制回调。

到这里，你已经掌握了在回调内部操控游戏世界的全部核心武器！下一章我们把所有触发时机彻底打通——除了点物品和开局之外，怎样在角色近战受击、合成出炉、怪物进化甚至安装义体前精准插入你的代码：**[在游戏事件里插代码](./native-hooks-and-events.md)**。
