---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.cdda-eoc-migration
title: 从 CDDA 迁移过来
language: zh_CN
status: active
doc_type: how-to
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/main.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
source_symbols:
- ModDefinition
- EffectType
- define_item
source_queries:
- CcbCharactersApi
- CcbPlatformTasks
source_fingerprint: 9bd488b0e30984736f6516d0a1d30e83cda47769ef028a2d9d97ff2fed339a19
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b7fc4b9f16cdb83f2b57f6438a4c4567d6813a7d067f6d2107d61db93371d584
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/cdda-eoc-migration/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.cdda-eoc-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.cdda-eoc-migration%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 从 CDDA 迁移过来

CCB 已经彻底移除了 `effect_on_condition`（EOC）与旧版 `game.*` 全局脚本。以前靠层层嵌套的 JSON 条件树、数学公式字符串和 `run_eocs` 拼出来的玩法，现在全部统一到 `local ccb = require("ccb")` 平台接口上，用普通 Lua 控制流和带类型校验的服务函数即可完成。

本指南系统梳理 CDDA JSON/EOC 到 CCB Lua 的底层机制差异、全量概念映射表，以及事件、变量、定时队列、条件结算和对话扩展的完整写法。

---

## 迁移核心机制

从 CDDA EOC 迁到 CCB Lua 时，先抓住引擎在底层的四项核心变化：

1. **加载期与运行期严格分离**：所有内容定义（`ccb.content.*`）、处理器注册（`ccb.runtime.handler`）和事件订阅（`ccb.runtime.on` / `ccb.runtime.hook`）必须在 Mod 加载期（`main.lua` 或有序 `*.data.lua`）完成。进入世界后不能再临时注册新内容或新处理器 ID。
2. **不再有隐式 `u` 与 `npc` 全局焦点**：EOC 依赖隐式的 `alpha`（`u`）和 `beta`（`npc`）全局对话栈，在联机与异步回调里极易串号。CCB 要求显式传递带代数保护的 `GameHandle`（例如物品回调里的 `ctx.character`、定时任务里的 `task.actor`、对话里的 `ctx:speaker()` 与 `ctx:interlocutor()`）。
3. **显式结果检查代替静默跳过**：EOC 遇到扣物品失败或目标不存在时往往静默不执行；`ccb.services.*` 变更接口返回 `CcbResult`（`{ ok = boolean, value = ..., error = { code, message } }`），由脚本显式决定提示玩家还是回滚分支。
4. **存档持久化与句柄自动重绑**：`ccb.state` 和 `ccb.tasks` 原生接入存档系统。严禁把活体 `GameHandle` 直接塞进 Lua 全局变量或任务 `payload` 表；把角色传给 `ccb.tasks.after` 的 `actor` / `participants` 参数，读档后引擎会自动还原出新鲜有效的句柄。

---

## 概念全面对照

| 旧版 CDDA JSON / EOC 概念 | CCB Lua 平台对应接口 | 关键迁移规则 |
| --- | --- | --- |
| `modinfo.json` | 根目录 `main.lua` + 可选 `mod.lua` | 目录放入 `data/mods/` 自动发现；需混排加载 `*.data.lua` 时在 `mod.lua` 开启 `ordered_data_files = true` |
| `type: "TOOL"` / `"ARMOR"` 等静态对象 | `ccb.content.Item` 或 `define_item` | `main.lua` 用链式构建器加 `ccb.content.add(...)`；`*.data.lua` 按文件顺序调 `define_*` |
| `eoc_type: "ACTIVATION"` + `run_eocs` | 普通 Lua 模块函数或 `require("ccb_hooks").call` | Mod 内部直接 `require` 调函数；需要给其他 Mod 覆写或包裹时定义为 `ccb_hooks` |
| `eoc_type: "EVENT"` + `required_event` | `ccb.runtime.on("world_ready" \| "game:<事件>", id)` | 生命周期事件与全部 C++ `event_bus` 游戏事件共用同一订阅入口 |
| `eoc_type: "PREVENT_DEATH"` 等同步拦截 | `ccb.runtime.hook("on_avatar_fatal", id, opts)` | 通过 `priority` 控制跨 Mod 顺序，返回 `{ allow = false }` 或 `false` 否决默认结算 |
| `run_eocs` + `time_in_future` / `queue_eocs` | `ccb.tasks.after` / `after_character_turn` / `hooks.schedule` | 任务自动写入存档；通过 `actor` 和 `participants` 绑定实体身份 |
| `eoc_type: "RECURRING"` / `"GLOBAL"` | `ccb.tasks.every` / `ccb.runtime.character_recurring` / `hooks.every` | 固定间隔用 `tasks.every`，按角色动态算间隔用 `character_recurring`，跨 Mod 周期钩子用 `hooks.every` |
| `u_val` / `npc_val` / `global_val` / `math` | `ccb.state.{character,world}` 或 `ccb.services.variables` | Mod 私有存档状态优先用 `ccb.state`；需与静态对话或侧边栏共享的变量用 `services.variables` |
| `condition`（`and` / `or` / `not` / `u_has_*`） | Lua `if` / `and` / `or` + `ccb.services.*` 查询 | 用真实代码控制流替代嵌套 JSON；静态 `*.data.lua` 对话可用 `ccb.content.dialogue_predicates` |
| `effect`（`u_add_effect` / `u_consume_item` 等） | `ccb.services.{effects,inventory,needs,world,relocation}` | 所有数值与单位均通过类型化参数或 `services.time.duration` / `services.types.id` 传入 |
| 物品 `use_action` 触发 EOC | `ItemDefinition:on_use(handler_id)` | 回调接收 `ctx`（含 `character`、`item`、`position`），返回消耗的行动点或充能策略 |
| `talk_topic` 内嵌 EOC 条件与效果 | `ccb.content.define_dialogue_topic` 或 `ccb.dialogue.*` | 静态扩写原版话题用 `define_dialogue_topic`；纯动态回调话题用 `ccb.dialogue.register_topic` |

---

## 事件与钩子触发

在 CDDA 中，`eoc_type: "EVENT"` 同时承担了“开局初始化”、“监听通知事件”和“拦截致命伤害”三类职责。CCB 将只读通知事件分流到 `ccb.runtime.on`，将可修改/可否决的同步切面分流到 `ccb.runtime.hook`。

### 生命周期与游戏事件

以前的 `game_begin` 或 `character_gains_effect` 事件型 EOC（CCB 中已不解析）：

```json
{
  "type": "effect_on_condition",
  "id": "EOC_TONIC_GAINED",
  "eoc_type": "EVENT",
  "required_event": "character_gains_effect",
  "condition": { "compare_string": [ "nano_recovery", { "context_val": "effect" } ] },
  "effect": [ { "u_message": "纳米修复脉冲已激活！" } ]
}
```

现在的 CCB Lua 写法（在 `main.lua` 注册处理器并订阅事件）：

```lua
local ccb = require("ccb")

-- 加载期注册具名处理器；第 3 个参数为存档任务载荷版本号（省略时默认为 1）
ccb.runtime.handler("my_welcome", function()
    ccb.services.message("欢迎来到净水协议！")
end, 1)

ccb.runtime.handler("my_on_gain_effect", function(event)
    -- event.data 存放纯数据事件字段拷贝，先按状态 ID 过滤无关触发
    if event.data.effect ~= "nano_recovery" then return end
    local actor = event.actors.character
    -- 事件触发时目标可能已阵亡或失效，调用活体服务前必须用 :is_valid() 校验句柄代数
    if actor and actor:is_valid() then
        -- 仅当目标为玩家角色时输出消息，NPC 获得该效果时自动静默忽略
        ccb.services.characters.add_msg_if_player(actor, "%s", "纳米修复脉冲已激活！")
    end
end, 1)

-- 必须在 main.lua 加载期完成生命周期与游戏总线事件订阅
ccb.runtime.on("world_ready", "my_welcome")
ccb.runtime.on("game:character_gains_effect", "my_on_gain_effect")
```

- **`ccb.runtime.handler(id, callback, payload_version?)`**：注册具名运行时处理器。`id` 在当前 Mod 内唯一；`payload_version` 为可选正整数（默认 `1`），供持久化任务在存档结构升级时配合 `migrate_task_payload` 迁移。
- **`ccb.runtime.on(event_name, handler_id)`**：订阅引擎生命周期或游戏总线事件。`handler_id` 可传已注册的字符串 ID，也可直接传函数。
    - **全局生命周期事件**：`"world_ready"`（世界与存档就绪）、`"hooks_frozen"`（跨 Mod 钩子表锁定）、`"before_save"`、`"after_save"`、`"shutdown"`。
    - **角色生命周期事件**：`"character_ready"`（`payload.actors.character` 为主角或角色句柄，`payload.new_character` 为布尔值）、`"character_conditions_changed"`（变异或义体变更后）、`"avatar_death"`（主角彻底死亡后、死亡镜头前触发，接收脱离活体句柄的 `PlatformAvatarDeathPayload` 快照）。
    - **原生游戏总线事件（`"game:<事件名>"`）**：回调接收 `PlatformNativeEventPayload`，其中 `event.data` 存放拷贝后的事件字段（如 `effect`、`itype`），`event.actors` 存放活体 `GameHandle`（如 `event.actors.character`；已死亡实体的句柄不可再传给活体服务），`event.participants` 存放对话参与方快照。特例 `"game:befor_installs_cbm"` 在扣费手术前同步触发，返回 `false` 可直接中止义体安装。

### 同步拦截与免死钩子

以前的 `PREVENT_DEATH` EOC：

```json
{
  "type": "effect_on_condition",
  "id": "EOC_PREVENT_DEATH",
  "eoc_type": "PREVENT_DEATH",
  "effect": [ { "u_message": "护符碎裂，免死触发！" } ]
}
```

现在的同步引擎钩子写法：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_prevent_death", function(payload)
    -- 读取当前角色名下的 Mod 隔离状态（未写入时默认返回 fallback 值 false）
    if ccb.state.character.get("totem_used", false) then
        return true -- 返回 true 放行后续钩子与默认死亡流程
    end
    ccb.state.character.set("totem_used", true)
    -- 校验致命边界处的角色句柄仍然有效，再向玩家发送提示
    if payload.character and payload.character:is_valid() then
        ccb.services.characters.add_msg_if_player(
            payload.character, "%s", "护符碎裂，免死触发！"
        )
    end
    -- 返回 { allow = false } 否决本次死亡，引擎会将所有致命部位血量保底恢复至 1 点
    return { allow = false }
end, 1)

-- priority 默认为 0；设为 100 可让免死判定优先于普通低优先级结算钩子执行
ccb.runtime.hook("on_avatar_fatal", "my_prevent_death", { priority = 100 })
```

- **`ccb.runtime.hook(hook_name, handler_id, options?)`**：挂载到 [游戏事件列表](../hooks-reference.md) 中的 62 个原生同步钩子。
- **`options.priority`**：有符号整数，默认 `0`。跨 Mod 触发时数值越大越先执行；相同优先级保持 Mod 加载顺序与订阅顺序。
- **否决返回值**：当载荷 `payload.cancellable == true` 时（如 `on_avatar_fatal`），返回 `false` 或 `{ allow = false }` 会阻止死亡并将所有致命部位血量恢复至至少 `1` 点；后续处理器可通过 `payload.results.allowed` 查看前序处理器是否已否决。

---

## 变量与存档状态

CDDA EOC 把所有运行时数据都压成字符串或浮点数塞进 `u_val` / `global_val`（靠 `"math": ["u_x += 1"]` 解析）。CCB 提供两套互补的存档变量机制：**Mod 隔离的结构化状态 `ccb.state`** 与 **跨系统共享的原生变量 `ccb.services.variables`**。

### 私有存档状态

以前的 EOC 数学变量写法：

```json
[
  { "math": [ "u_tonic_charges = u_tonic_charges + 1" ] },
  { "math": [ "global_purifier_stage = 2" ] }
]
```

现在的 `ccb.state` 写法（自动按当前 Mod 命名空间隔离，绝不与其他 Mod 撞键）：

```lua
local ccb = require("ccb")
local cstate = ccb.state.character
local wstate = ccb.state.world

-- 读取当前角色专属充能计数（键不存在时返回默认值 0；联机下各玩家独立存档）
local charges = cstate.get("tonic_charges", 0)
-- 直接写入真实整数，无需像旧版 EOC 那样拼接字符串算式；传 nil 可删除该键
cstate.set("tonic_charges", charges + 1)

-- 写入随当前世界存档持久化的全局阶段标记（自动按当前 Mod ID 隔离命名空间）
wstate.set("purifier_stage", 2)
```

- **作用域隔离**：`ccb.state.world` 随世界存档持久化；`ccb.state.character` 自动绑定当前操作角色（联机合作模式下每位玩家各自独立，不会串号）。
- **`get(key, fallback?)`**：键不存在时返回 `fallback`（未传则返回 `nil`）。
- **`set(key, value)`**：写入布尔值、整数、浮点数、字符串、`TripointCoord` 绝对坐标或纯数据密集数组；传 `nil` 即删除该键。**不可存入 `GameHandle` 或函数。**
- **`keys(after_key?, requested_limit?)`**：在 `world_ready` 之后按字节字典序分页枚举当前作用域下的键名，`requested_limit` 范围 `1..200`（默认 `20`），返回页表中的 `next_after` 可作为下一页游标。

### 跨系统实体变量

如果某个变量需要被 `*.data.lua` 里的静态对话条件（`StaticDialogueVariable`）、侧边栏 Widget（`"character_variable"` / `"global_variable"`）或其他 Mod 读取，请使用原生实体变量服务 `ccb.services.variables`：

```lua
local ccb = require("ccb")
local vars = ccb.services.variables

local function bump_npc_trust_flag(npc_handle)
    -- 操作活体实体变量前先验证句柄未因区块卸载或死亡而失效
    if not npc_handle or not npc_handle:is_valid() then return end
    local cur = 0
    local r = vars.get_number(npc_handle, "quest_stage")
    -- r.ok 表示句柄合法且读取成功；r.value.exists 为 true 才说明该键已存入过数值
    if r.ok and r.value.exists then
        cur = r.value.value
    end
    -- 更新 NPC 身上的原生变量，并同步写入可供静态对话与侧边栏读取的全局字符串变量
    vars.set(npc_handle, "quest_stage", cur + 1)
    vars.set_global("cleanwater_beacon_online", "1")
end
```

- **适用目标**：`vars.get*` / `vars.set` / `vars.remove` 支持任意活体 `GameHandle`（玩家、NPC、怪物、物品、载具）或计算机终端参与方表；全局世界变量使用 `get_global`、`get_global_number`、`get_global_string`、`get_global_tripoint`、`set_global`、`remove_global`。
- **读取结果结构**：读取函数返回 `CcbResult`，成功时 `r.value` 为 `{ exists = boolean, value = ... }`——务必同时检查 `r.ok` 和 `r.value.exists`（或直接使用 `require("std.variables")` 里的 `get_num` / `global_num` 快捷封装）。

---

## 延时队列与周期循环

CDDA 中的 `queue_eocs`、`time_in_future` 和 `eoc_type: "RECURRING"` 在 CCB 中由持久化调度器 `ccb.tasks` 与角色周期策略 `ccb.runtime.character_recurring` 接替。

### 单次延时任务

以前的延时排程 EOC：

```json
{
  "type": "effect_on_condition",
  "id": "EOC_DELAY_PULSE",
  "effect": [
    { "run_eocs": [ "EOC_FOLLOWUP" ], "time_in_future": "10 s" }
  ]
}
```

现在的 `ccb.tasks.after` 写法（源自 `Lua_First_Example/runtime/nano_tonic.lua` 的多段脉冲模式）：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_tonic_tick", function(task)
    -- 延时任务跨存档还原后，必须校验 task.actor 是否仍为存活有效的角色句柄
    if not task.actor or not task.actor:is_valid() then return end
    -- 恢复 100 点耐力，并检查 CcbResult.ok 确认属性变更未被拒绝
    local mod = ccb.services.needs.modify(task.actor, { stamina = 100 })
    if not mod.ok then return end
    if task.payload.remaining > 1 then
        -- 延迟 10 回合（turns，1 标准回合 = 1 秒）触发下一跳；
        -- 活体句柄必须传给第 6 参数 actor（严禁塞进 payload 表），载荷版本号保持为 1
        ccb.tasks.after(
            10, "my_tonic_tick",
            { remaining = task.payload.remaining - 1 },
            1, "character", task.actor
        )
    end
end, 1)

-- 在物品使用或事件回调中启动首次 10 回合（10 秒）倒计时：
-- local id = ccb.tasks.after(10, "my_tonic_tick", { remaining = 3 }, 1, "character", actor)
```

- **`ccb.tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`**：
    - `turns`（`integer`）：非负延迟回合数（CCB 中 `1` 标准回合对应 `1` 秒）。
    - `handler_id`（`string`）：当前 Mod 通过 `ccb.runtime.handler` 注册的处理器 ID。
    - `payload`（`table`，可选）：纯数据表（标量、`TripointCoord`、数组），严禁直接放入 `GameHandle`。
    - `payload_version`（`integer`，可选）：载荷版本号，默认 `1`。
    - `scope`（`'character'|'world'`，可选）：任务归属作用域。
    - `actor`（`GameHandle`，可选）：绑定的角色、物品、怪物或载具句柄。存档时仅持久化稳定 ID，到期触发时还原为 `task.actor`。
    - `participants`（`table<string, GameHandle>`，可选）：最多绑定 `4` 个必需参与方句柄（键名须匹配 `^[A-Za-z_][A-Za-z0-9_]{0,31}$`），触发时还原到 `task.participants.<键名>`。若目标物品/怪物/载具暂未加载进现实气泡，任务不会报错丢失，而是自动推迟 `3600` 回合后重试。
- **角色专属回合队列**：若希望回调严格在某个角色的行动回合结算，可使用 `ccb.tasks.after_character_turn(character, turns, handler_id, data?)`（配合 `has_character_turn` 判重），或在主角回合队列使用 `ccb.tasks.ensure_avatar_turn(turns, handler_id)` 保证同一处理器只保留一条待执行项。
- **取消与查询**：`ccb.tasks.cancel(task_id)` 可取消尚未开始执行的到期任务；`ccb.tasks.get(id)`、`ccb.tasks.list(handler_id?, scope?, limit?)` 和 `ccb.tasks.next(handler_id, scope?)` 可读取脱离状态的任务快照。

### 周期轮询机制

遇到 CDDA 的 `eoc_type: "RECURRING"` 或全局后台轮询时，按场景三选一：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_aura_effect", function(p)
    -- 到期触发时校验角色句柄有效性，再将困倦值下调 2 点
    if p.character and p.character:is_valid() then
        ccb.services.characters.adjust(p.character, { sleepiness = -2 })
    end
end, 1)

ccb.runtime.handler("my_aura_interval", function(p)
    -- 初次挂载（first_schedule 为 true）等待 60 回合（1 分钟），之后每 120 回合（2 分钟）触发；
    -- 返回值必须是 1..31536000 之间的整数回合数（turns）
    return p.first_schedule and 60 or 120
end, 1)

-- 将效果处理器与动态间隔处理器绑定为跨存档保留的角色级周期策略
ccb.runtime.character_recurring("my_aura_effect", "my_aura_interval")
```

- **`ccb.runtime.character_recurring(effect_handler, interval_handler)`**：最适合替代带随机间隔（如 `"recur": ["30 m", "2 h"]`）的角色级 `RECURRING` EOC。到期回合直接存在每个角色身上，跨存档保留；`interval_handler` 返回 `1..31536000` 范围内的整数回合。
- **`ccb.tasks.every(interval_turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`**：适合由特定事件启动、需要拿到 `task_id` 并在将来调用 `ccb.tasks.cancel(task_id)` 停止的固定间隔任务。
- **`require("ccb_hooks").every(spec)`**：适合需要允许下游 Mod 用 `hooks.wrap` / `hooks.override` 扩展的全局或角色周期任务，详见 [旧版 Mod 迁移指南](native-hooks-migration.md)。

---

## 条件判断与物品激活

### 组合条件查询

以前拼在 EOC `condition` 里的多层 `and` / `or` / `not` JSON 树，现在直接调用 `ccb.services` 子模块查询：

```lua
local ccb = require("ccb")
local services = ccb.services

local function can_receive_blessing(actor)
    -- 先校验角色句柄有效，避免对已失效句柄发起查询
    if not actor or not actor:is_valid() then return false end
    local snap = services.characters.snapshot(actor)
    -- snapshot 返回 CcbResult：先检查 snap.ok，再判定当前专注值是否至少为 40
    if not snap.ok or snap.value.focus < 40 then return false end

    -- 服务接口要求强类型 GameId，不可直接传裸字符串
    local mut = services.mutations.has(actor, services.types.id("mutation", "SPIRITUAL"))
    local poisoned = services.effects.has(actor, services.types.id("effect", "poison"))
    -- 同时校验 .ok 与布尔结果 .value，确认拥有 SPIRITUAL 特质且当前未中毒
    return (mut.ok and mut.value == true) and not (poisoned.ok and poisoned.value == true)
end
```

- **强类型 ID 构造**：凡是参数类型为 `GameId` 的服务接口（如 `effects`、`mutations`、`inventory`、`spells`），都用 `ccb.services.types.id(kind, raw_id)` 构造强类型 ID。若不确定目标 Mod 是否安装了某个 ID，可用 `require("std.variables").safe_id(kind, raw_id)` 安全探测（不存在时返回 `nil`）。
- **短路求值**：Lua 原生 `and` / `or` / `not` 天然短路，比 JSON `and` 数组性能更高，还能在任意一步穿插 `ccb.log.info(...)` 打印中间值。

### 物品使用与状态结算

以前在物品 JSON `use_action` 里挂 `effect_on_condition` 的写法，现在直接在 `Item` 构建器上绑定 `:on_use(handler_id)`：

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_use_purifier_badge", function(ctx)
    local actor = ctx.character
    -- 无有效使用者（如地图无主触发）时返回 0，表示本次未消耗物品自身充能
    if not actor or not actor:is_valid() then return 0 end
    local cell = services.types.id("item", "battery")
    local used = services.inventory.consume(actor, cell, 1)
    -- 检查 used.ok 判断是否成功扣除 1 单位电池；不足时提示玩家并提前退出
    if not used.ok then
        ctx:message("电量不足：需要 1 节电池。")
        return 0
    end
    local eff = services.types.id("effect", "purified_aura")
    -- 用 time.duration 构造 60 回合（turns，即 60 秒）的强类型持续时长并检查返回结果
    local added = services.effects.add(actor, eff, services.time.duration(60, "turn"))
    if not added.ok then return 0 end
    ctx:message("净化护盾已开启，持续 60 回合。")
    return 1 -- 返回正整数表示本次成功激活并消耗 1 点充能
end, 1)
```

在加载期把该处理器绑到物品定义上：

```lua
-- 在 main.lua 加载期构造物品；显示名与描述放入构造表，物理计量调用带明确单位的方法
local item = ccb.content.Item {
    id = "my_purifier_badge",
    name = "净水护盾徽章",
    description = "消耗电池释放短效净化力场。",
    symbol = "!", -- 省略 symbol 时默认为 "?"
}
item:mass_grams(120)     -- 重量单位为克（g）；极轻物品可改用 :mass_milligrams(mg)
item:volume_ml(100)      -- 体积单位为毫升（ml）
item:price_cents(1500)   -- 灾前价格单位为美分（cents），1500 即 15.00 美元
item:material("steel", 1)
-- 绑定使用回调；第 2 参数为动作菜单文本（省略时默认显示 handler_id）
item:on_use("my_use_purifier_badge", "开启净化护盾")

ccb.content.add(item)
```

- **使用上下文 `ctx`**：包含 `ctx.character`（使用者 `GameHandle`）、`ctx.item`（被激活的物品 `GameHandle`）、`ctx.position`（触发位置）以及便捷提示方法 `ctx:message(text)`。
- **返回值语义**：返回非负整数给原生激活流程（如 `0` 表示未消耗物品自身充能或激活失败提前退出，正整数表示消耗的充能数）。
- **时间单位换算**：`services.time.duration(value, unit)` 支持原生时间单位（如 `"turn"`、`"second"`、`"minute"`、`"hour"`、`"day"`），无需手写字符串 `"60 s"`。

---

## 对话条件与选项迁移

CDDA 模组经常在 `talk_topic` 的 `responses` 里夹杂内联 EOC 条件与 `effect` 数组。CCB 提供两种清晰路径，按是否需要动态生成选项来选：

### 静态声明式话题

如果只是在 `*.data.lua` 中按 Mod 加载顺序给已有 NPC 话题追加带条件的选项和固定后果，使用 `ccb.content.define_dialogue_topic`：

```lua
local ccb = require("ccb")
-- dialogue_predicates 与 dialogue_actions 仅在有序 *.data.lua 加载阶段可用
local p = ccb.content.dialogue_predicates
local a = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_STRANGER_FRIENDLY",
    -- 设为 true（默认为 false）可将新增回应排在“再见”等标准退出项之前
    insert_before_standard_exits = true,
    replies = {
        {
            text = ccb.content.text("收下这片净水药剂吧。"),
            -- "speaker" 固定指代发起对话的玩家（对应旧版 u）
            when = p.has_item("speaker", "water_purifier"),
            actions = {
                -- 将 1 个净水药片从玩家移交给对话目标（数量省略时默认为 1），并提升 2 点派系信任度
                a.transfer_items("water_purifier", 1),
                a.adjust_faction_trust(2),
            },
            next_topic = "TALK_DONE",
        },
    },
}
```

### 动态运行时话题

如果台词或选项需要动态读取复杂存档状态、遍历周围怪物或计算自定义价格，在 `main.lua` 中使用 `ccb.dialogue.register_topic`（新建话题）或 `ccb.dialogue.extend_topic`（扩展已有话题）：

```lua
local ccb = require("ccb")

-- 在 main.lua 中向已有原版话题动态追加回应，不覆盖原话题自带选项
ccb.dialogue.extend_topic {
    id = "TALK_REFUGEE_GUARD_1",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "我已完成外围巡逻。",
            condition = function(ctx)
                -- 读取世界存档状态（默认 false），并确认当前存在有效对话目标（旧版 npc）
                return ccb.state.world.get("patrol_cleared", false) == true
                    and ctx:has_interlocutor()
            end,
            on_action = function(ctx)
                -- 仅在可写的 on_action 阶段向对话目标写入原生字符串变量
                ctx:set_interlocutor_variable_string("patrol_ack", "yes")
            end,
            topic = "TALK_DONE", -- 省略 topic 时默认跳转到 "TALK_NONE"
        },
    },
}
```

- **角色称谓对齐**：无论在静态声明式对话还是动态 `PlatformDialogueContext` 中，`"speaker"` 永远代表**发起对话的玩家**（对应旧版 `u`），`"interlocutor"` 永远代表**对话目标 NPC、可对话怪物或计算机终端**（对应旧版 `npc`）。
- **互斥铁律**：同一个话题 ID 严禁同时传给 `ccb.dialogue.register_topic` 和 `ccb.runtime.dialogue_topic`，也不要与 `define_dialogue_topic` 重复定义同名主话题；扩写原版已有话题请统一用 `extend_topic` 或在 `*.data.lua` 里追加 `replies`。全量静态谓词与动作表见 [对话条件与动作列表](../reference/declarative-dialogue.md)。

---

## 常见迁移误区

1. **不要寻找 JSON EOC 兼容开关**：CCB 已彻底移除 JSON `effect_on_condition` 解析器，遗留在 JSON 里的 `effect_on_condition` 对象无法运行。
2. **不要忽略 `CcbResult.ok`**：几乎所有修改角色、背包、效果和地图的服务都返回 `CcbResult`。同时注意 `creatures.nearby`、`characters.nearby` 与 `creatures.visible_monsters` 这三个高频查询成功时直接返回裸页表（仅失败时 `ok == false`），详见 [接口返回值与常见坑](../reference/services-contracts.md)。
3. **不要把 `GameHandle` 缓存在模块局部变量里跨回合使用**：角色上下车、物品进出容器或区块卸载都会推进句柄的 `identity_generation`。每次回调触发时都应从事件参数、`ctx`、`task.actor` 或 `ccb.services.handles.avatar()` 取最新句柄，并用 `handle:is_valid()` 校验。
4. **不要把原始字符串传给要求 `GameId` 的服务**：看到参数类型为 `GameId` 时，先用 `ccb.services.types.id("item", "water_clean")` 包装；传裸字符串会直接触发参数类型错误。
5. **升级存档任务字段时记得递增 `payload_version`**：修改已发布 Mod 的 `ccb.tasks.after` / `every` 载荷结构时，把 `payload_version` 加 `1` 并在 `main.lua` 注册 `ccb.runtime.migrate_task_payload(handler_id, from_v, to_v, fn)`，防止老存档任务因字段不匹配被丢弃。
6. **大型跨 Mod 迁移优先接入 `ccb_hooks`**：如果旧 Mod 曾把某些 EOC ID 公开给附属包覆写，请阅读下一篇 [旧版 Mod 迁移指南](native-hooks-migration.md)，用 `require("ccb_hooks")` 和 `std.task_migrations` 平滑承接。

> **下一步查阅**：按玩法分类检索全部 68 个服务子模块请看 [游戏接口总览](../reference/services.md)；查阅 62 个原生同步钩子与游戏事件字段请看 [游戏事件列表](../hooks-reference.md)。
