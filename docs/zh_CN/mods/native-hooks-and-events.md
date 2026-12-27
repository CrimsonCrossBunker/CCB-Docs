---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.native-hooks-and-events
title: 事件钩子、存档迁移与联机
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
- data/lua/types/ccb_hooks.d.lua
- data/lua/ccb_hooks.lua
- data/lua/types/ccb_platform_v1.d.lua
- src/scripting/lua_platform/hook_registry.h
source_symbols:
- ccb_hooks.define
- ccb_hooks.override
- ccb_hooks.wrap
- ccb_hooks.on
- ccb_hooks.provider_info
- hooks_frozen
- sibling_conflicts
- CcbNativeHookOptions
source_queries: []
source_fingerprint: ae000dae3f46521fe4b3687e4bf08db47a96107a73267ef5b7a281a678f48222
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 780fb55d1a42cd05ecc847109ffb8ffe0f42c01453caac59567b7e4fca70d049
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
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/native-hooks-and-events/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/native-hooks-and-events/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/native-hooks-and-events/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/native-hooks-and-events/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/hook_registry.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/hook_registry.h
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.native-hooks-and-events%29%3A+&body=Document+ID%3A+mods.native-hooks-and-events%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 事件钩子、存档迁移与联机

`main.lua` 只会在 Mod 加载时从头到尾运行一次。如果你希望代码在“新世界刚创建”“角色合成出一把武器”“玩家差点被打死”或“另一个 Mod 触发净化仪式”时自动运行，并且跨版本升级存档不丢数据、多人合作联机与录像回放零分叉，就需要掌握本章的完整事件与确定性契约：

1. **世界事件与原生事件总线**：用 `ccb.runtime.on` 监听生命周期与 `game:` 事件，用 `ccb.services.native_events` 主动向引擎总线广播事件。
2. **引擎动作钩子 `ccb.runtime.hook`**：接入 62 个原生同步时机，事后只读观察或事前拦截改写。
3. **跨模组扩展钩子 `require("ccb_hooks")`**：公开自定义扩展口，或安全包裹、覆写其他 Mod 的逻辑。
4. **存档升级与确定性联机**：用 `ccb.state`、`ccb.tasks` 迁移器与 `ccb.services.serde` 保证跨版本存档兼容，用 `ccb.services.random` 保证回放与多人联机 100% 同步。

查阅完整清单：[游戏事件列表](../api/lua/v1/hooks-reference.md) · [事件回调与数据](../api/lua/v1/reference/runtime-and-events.md) · [钩子进阶与工具库](../api/lua/v1/reference/native-hooks.md) · [时间、弹窗与工具字典](../api/lua/v1/reference/services-utility.md)。

---

## 三种接入方式

引擎启动一局游戏时，所有已启用 Mod 会按固定顺序走完以下阶段：

1. **加载登记期**：按 Mod 依赖顺序依次运行每个 Mod 的 `main.lua`，收集 `ccb.runtime.handler`、`ccb.runtime.on`、`ccb.runtime.hook` 与 `ccb_hooks` 注册信息。
2. **钩子冻结 `hooks_frozen`**：全部 `main.lua` 加载完毕、正式进入世界前，引擎锁定跨 Mod 钩子表，结算最终归属与包裹链。
3. **进入世界 `character_ready` / `world_ready`**：角色与世界初始化完成，此刻起可以安全读写 `ccb.state`、调度 `ccb.tasks` 并调用各类 `ccb.services`。
4. **回合运行期**：游玩过程中按需触发 `ccb.runtime.hook`、`game:<事件名>`、`ccb.services.native_events.emit` 与 `ccb_hooks.call` / `query` / `emit`。
5. **存档与退出 `before_save` / `after_save` / `shutdown`**：保存进度或离开当前世界（热重载脚本时也会先触发旧状态 `shutdown`，再在新状态触发带 `reloaded = true` 的 `world_ready`）。

三套钩子与事件接口的适用场景对比如下：

| 接口 | 谁负责触发 | 能否改写原动作 | 排序规则 | 最大嵌套深度 |
| --- | --- | --- | --- | --- |
| `ccb.runtime.on` | C++ 引擎生命周期与事件总线 | 仅 `game:befor_installs_cbm` 可返回 `false` 取消 | 按 Mod 加载顺序与订阅顺序依次运行 | `16` |
| `ccb.runtime.hook` | C++ 引擎 62 个同步挂点 | `observe` 只读观察；`intercept` 可返回控制表改写或拦截 | `priority` 从高到低（默认 `0`），相同时按 Mod 加载顺序 | `16` |
| `require("ccb_hooks")` | Mod 脚本主动 `call` / `query` / `emit` | 可 `wrap` 洋葱包裹或 `override` 替换实现 | 依赖下游 Mod 优先，`wrap` 从外向内嵌套 | `64` |

---

## 世界与角色事件

使用 `ccb.runtime.on(event_name, handler_id)` 订阅生命周期事件前，推荐先用 `ccb.runtime.handler(id, callback, payload_version)` 给函数起一个稳定名字。虽然 `ccb.runtime.on` 也支持直接传入匿名函数，但具名处理器能在报错面板中精确显示 `handler` 名称，且方便热重载定位。

```lua
local ccb = require("ccb")

-- 注册世界就绪回调：热重载脚本时 event.reloaded 为 true，跳过一次性欢迎语防止刷屏
ccb.runtime.handler("sample_on_world_ready", function(event)
    if not event or event.reloaded then
        return
    end
    if event.new_game then
        ccb.services.message("新世界已就绪，祝你好运！")
    else
        ccb.services.message("欢迎回到废土。")
    end
end, 1)

ccb.runtime.on("world_ready", "sample_on_world_ready")
```

- **`ccb.runtime.handler(id, callback, payload_version?)`**：在当前 Mod 命名空间内登记回调函数。`id` 为非空字符串；`payload_version` 为可选正整数（默认 `1`），供持久任务校验存档数据版本。
- **`ccb.runtime.on(event_name, handler_id)`**：把指定事件绑定到具名处理器（或直接传入回调函数）。

内置生命周期事件及其传入参数如下：

| 事件名称 | 触发时机 | 回调收到的参数字段 |
| --- | --- | --- |
| `hooks_frozen` | 所有 Mod `main.lua` 加载完成、进入世界前 | 内部冻结快照（一般供 `ccb_hooks` 使用） |
| `character_ready` | 角色初始化或读档恢复完成（早于或同步于世界就绪） | `actors.character`（角色句柄）、`new_character`（布尔值） |
| `world_ready` | 世界加载完毕（或脚本热重载完成） | `new_game`（新档为 `true`，读档为 `false`）、`reloaded`（热重载时为 `true`） |
| `character_conditions_changed` | 原生变异/特性或仿生插件发生变化后 | `actors.character`（角色句柄） |
| `before_save` | 引擎写出 Mod 持久存档前 | 无（适合把内存临时计数同步进 `ccb.state`） |
| `after_save` | 存档完成之后 | 保存结果信息 |
| `avatar_death` | 免死钩子结算结束、死亡镜头弹出前 | `character_id`、`position`（`TripointCoord`）、`dimension`、`whole_body_effects`（此时已无存活主角句柄） |
| `shutdown` | 退出当前世界或热重载卸载旧运行时前 | 无 |

### 订阅内置游戏事件

除了上面 8 个生命周期节点，`ccb.runtime.on` 还能监听所有以 `game:` 开头的引擎全局事件（对应 C++ `event_type` 枚举，例如 `game:character_gains_effect`、`game:character_kills_monster`、`game:character_gender_changed`、`game:befor_installs_cbm`）。

普通 `game:<事件名>` 回调会收到一张 `PlatformNativeEventPayload` 表：

- `data`（`table<string, any>`）：拷贝出的原生事件字段（如技能 ID、伤害值、仿生插件 ID、坐标等）。
- `data_types`（`table<string, string>`）：`data` 中各字段对应的原生类型标签（如 `"character_id"`、`"bionic_id"`、`"bool"`）。
- `actors`（`table<string, GameHandle>`）：事件涉及的存活实体句柄（例如 `actors.character`、`actors.installer`）；如果对象在事件发生瞬间已死亡，对应句柄不可再做写操作。
- `participants`（`table<string, PlatformNativeEventParticipant>`）：显式对话/交互参与者的快照（含 `kind`、`dead` 和怪物 `species` 列表）。

大多数 `game:` 事件都是事后通知，返回值会被忽略。唯独 **`game:befor_installs_cbm`**（注意事件名原样拼写为 `befor`，不含 `e`）在扣除手术耗材与安装之前触发，允许脚本返回 `false` 拦下手术：

```lua
local ccb = require("ccb")

-- 在义体手术扣费前拦截检查：特定高阶电容必须躺在自动医疗仪（autodoc）上才准安装
ccb.runtime.handler("guard_cbm_install", function(event)
    local bionic_id = event and event.data and event.data.bionic
    if bionic_id == "bio_power_storage_mkII" and not event.data.autodoc then
        ccb.services.messages.add("该型号电容必须借助自动医疗仪安装！", "warning")
        -- 返回 false 立即中止后续监听器并取消本次安装
        return false
    end
    return true
end, 1)

ccb.runtime.on("game:befor_installs_cbm", "guard_cbm_install")
```

### 主动广播原生总线事件

除了被动收听 `game:` 事件，你的脚本也可以在可写运行期回调里通过 **`ccb.services.native_events.emit(type_name, requested_args?)`** 主动往 C++ 全局事件总线上广播一条标准原生事件！广播出去的事件会同步喂给原生统计面板（`ccb.services.statistics`）、成就解锁器、生平纪念碑，以及所有订阅了对应 `game:<type_name>` 的 Mod：

```lua
local ccb = require("ccb")

local function broadcast_relay_takeover()
    -- 无字段事件（如引发共振级联）无需传第二个参数，派发成功返回 true
    ccb.services.native_events.emit("causes_resonance_cascade")

    -- 带字段事件必须按原生字段顺序传入 1..N 稠密数组（camp_taken_over 固定 4 个字段）
    local sent = ccb.services.native_events.emit("camp_taken_over", {
        "wasteland_scavengers",
        "your_followers",
        "东区净水中继站",
        false,
    })
    if sent then
        ccb.services.message("营地接管事件已写入全局统计与成就总线。")
    end
end
```

`ccb.services.native_events.emit` 参数与校验规则：

- `type_name`（`string`，`1..128` 字节）：必须是已注册的原生 `event_type` 名称（不带 `game:` 前缀，可通过 `ccb.services.statistics.event_types()` 分页查看全部事件名及其字段定义；传未知名称会直接抛参数异常）。
- `requested_args`（`any[]`，可选）：`1..N` 连续数组（上限 `64` 项，不可含 `nil` 空洞，显式空值请传 `ccb.services.types.null`）。支持字符串、有限数值、布尔值、`tripoint_abs_ms` 绝对坐标与有界数组。
- **字段数量核对**：传入的元素个数必须与该原生事件的字段数完全一致；若个数不匹配，`emit` 会安全返回 `false` 而不会往总线上投递残缺事件。

---

## 引擎动作钩子

当你想切入具体的战斗、移动、制作、对话或地图生成流程时，使用 `ccb.runtime.hook(hook_name, handler_id, options?)`。全部 62 个内置挂点可在 [游戏事件列表](../api/lua/v1/hooks-reference.md#engine-script-hooks) 按名字查阅。

- `hook_name`（`string`，必填）：引擎已登记的钩子名，拼错名字会在加载期直接报错。
- `handler_id`（`string`，必填）：已通过 `ccb.runtime.handler` 注册的处理器 ID。
- `options`（`CcbNativeHookOptions`，可选）：支持 `{ priority = 整数 }`，默认 `0`。**数字越大越先运行**（可填负数延后）；优先级相同时按 Mod 加载顺序和注册先后排队。

每次触发时，引擎除了传入该钩子专属的参数（如 `character`、`monster`、`recipe`），还会统一附带 `payload.hook`、`payload.cancellable`、`payload.results` 与 `payload.prev`。引擎动作钩子严格分为 **`observe`（只读观察）** 与 **`intercept`（拦截改写）** 两种模式。

### 只读观察模式

`observe` 钩子在引擎动作**已经结算完毕**后触发，用来记账、刷提示、补发奖励或触发连锁效果（如 `on_craft_result`、`on_monster_upgraded`、`on_creature_melee_attacked`、`on_mon_death`、`on_shoot`、`on_weather_changed`）：

```lua
local ccb = require("ccb")

-- 监听制作完成钩子：observe 模式不能取消原动作，因此结束时不返回布尔值
ccb.runtime.handler("track_crafts", function(payload)
    if not payload or not payload.character or not payload.character:is_valid() then
        return
    end
    -- batch 为本次批量制作产出的份数（缺省按 1 计），累加进角色持久化存档
    local count = (payload.batch or 1)
    local total = ccb.state.character.get("crafts_total", 0) + count
    ccb.state.character.set("crafts_total", total)
end, 1)

ccb.runtime.hook("on_craft_result", "track_crafts", { priority = 10 })
```

再看监听怪物原地进化（`grow_at_age` 或 `half_life`）的例子——原地进化会保留怪物身上的 `ccb.services.variables`，操作前先调 `:is_valid()` 即可：

```lua
local ccb = require("ccb")

ccb.runtime.handler("warn_monster_upgrade", function(payload)
    local mon = payload and payload.monster
    -- 确认进化后的怪物句柄在当前现实气泡中依然存活有效
    if not mon or not mon:is_valid() then
        return
    end
    local to_name = tostring(payload.to_type)
    ccb.services.messages.add("警报：附近生物进化成了 " .. to_name .. "！", "warning")
end, 1)

ccb.runtime.hook("on_monster_upgraded", "warn_monster_upgrade")
```

### 拦截与改写模式

`intercept` 钩子在引擎动作**真正落地之前**或**界面组装数据时**触发，允许你返回一张控制表来阻止死亡、拦下移动、替换对话跳转，或者往查看菜单里塞新按钮。

62 个引擎钩子中共有 14 个 `intercept` 钩子，按返回字段分为 6 类改写方式：

| 返回表字段 | 支持该字段的典型 `intercept` 钩子 | 覆盖与合并规则 |
| --- | --- | --- |
| `allow = false`（或直接 `return false`） | `on_avatar_fatal`、`on_npc_fatal`、`on_character_try_move`、`on_player_try_move`、`on_npc_try_move`、`on_monster_try_move`、`on_elevator_try_use`、`on_try_npc_interaction`、`on_try_monster_interaction` | 逻辑与（AND）：一旦任意回调返回 `false`，立即停止后续回调并取消该动作。在 `on_avatar_fatal` / `on_npc_fatal` 中会把关键身体部位血量拉回至少 `1` 点。 |
| `result = "话题ID"`（或直接返回字符串） | `on_dialogue_start`、`on_dialogue_option` | 长度上限 `512` 字节；覆盖本次对话的开场话题或选中选项后的下一跳话题。 |
| `handled = true` | `on_character_display_skill_action` | 逻辑或（OR）：标记该技能界面交互已由脚本接管，跳过原版默认处理。 |
| `text = "说明文字"` | `on_character_display_skill_info` | 总长度上限 `32768` 字节；多个回调都返回非空 `text` 时会用换行符 `\n` 依次拼接。 |
| `entries = { ... }` | `on_monster_get_examine_menu_entries` | 单次最多返回 `64` 项、总计最多 `128` 项（按 `id` 自动去重）。每项格式为 `{ id = "...", label = "...", enabled = true }`；玩家点中后会触发 `on_monster_examine_menu_entry`。 |
| `results = { ... }` | `on_make_mapgen_factory_list` | 单次最多 `64` 个非空字符串、总计最多 `256` 个并自动去重，用来筛选或追加候选地图模板。 |

此外，在任意控制表中附带 `stop = true` 可以提前终止后续更低优先级的钩子回调。

示例一：用 `on_avatar_fatal` 做每天限触发一次的免死护盾：

```lua
local ccb = require("ccb")

-- priority = 100 确保该免死护盾优先于普通低优先级致死回调运行
ccb.runtime.handler("daily_lifesaver", function(payload)
    local today = ccb.services.time.day()
    if ccb.state.character.get("lifesaver_day", -1) == today then
        return nil
    end
    ccb.state.character.set("lifesaver_day", today)
    ccb.services.messages.add("应急护盾替你挡下了致命一击！", "good")
    -- allow = false 阻止死亡结算并将致命部位血量保底拉回 1 点
    return { allow = false }
end, 1)

ccb.runtime.hook("on_avatar_fatal", "daily_lifesaver", { priority = 100 })
```

示例二：用 `on_monster_get_examine_menu_entries` 给友好怪物加上自定义“采集样本”菜单项，并在 `on_monster_examine_menu_entry` 中响应点击：

```lua
local ccb = require("ccb")

-- 组装查看怪物时附加的自定义菜单项（id 最多 96 字节，按 id 自动去重）
ccb.runtime.handler("add_monster_menu", function()
    return {
        entries = {
            { id = "sample_scan", label = "采集生物样本", enabled = true },
        },
    }
end, 1)

-- 当玩家在查看菜单里点选对应 id 时运行采集逻辑
ccb.runtime.handler("run_monster_menu", function(payload)
    if payload and payload.entry == "sample_scan" then
        ccb.services.message("已完成样本采集。")
    end
end, 1)

ccb.runtime.hook("on_monster_get_examine_menu_entries", "add_monster_menu")
ccb.runtime.hook("on_monster_examine_menu_entry", "run_monster_menu")
```

---

## 跨模组扩展钩子

`ccb.runtime.hook` 监听的是 C++ 引擎内置的 62 个时机。如果你在做一套净水、法术或营地系统，希望**别的 Mod 作者也能给你的系统加插件、改公式或听广播**，就引入纯 Lua 扩展钩子库 `require("ccb_hooks")`（类型声明位于 `data/lua/types/ccb_hooks.d.lua`）。

### 命名与冻结时机

每个跨 Mod 钩子的 `id` 都必须遵循 `前缀:分组.动作` 格式（正则 `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`），且冒号前面的前缀必须归属定义它的 Mod（核心 `ccb` 用 `dda`，其他自定义 Mod 默认用全小写 `mod_id`，如 `water_core:purifier.cleanse`）。

**冻结铁律（`hooks_frozen`）**：

- 所有注册类操作（`define`、`override`、`wrap`、`on`、`every`）**必须**在 `main.lua`（或它顶层 `require` 的模块）运行期间完成；`hooks_frozen` 之后再注册会直接抛错。
- 所有运行类操作（`call`、`query`、`emit`、`schedule`）**必须**在 `hooks_frozen` 之后的运行时回调里运行。

### 定义包裹与跨模组调用

`hooks.define(spec)` 支持三种钩子种类：可产生副作用与掷骰子的 `"action"`（由 `hooks.call` 触发）、开启严格只读纯度守卫的 `"query"`（由 `hooks.query` 触发，严禁在里面调 `random`、`message`、写 `state` 或排 `tasks`），以及广播通知 `"event"`（由 `hooks.emit` 触发、`hooks.on` 监听）。

基础 Mod `water_core` 在 `main.lua` 中公开净水动作与完成广播：

```lua
local hooks = require("ccb_hooks")

-- 定义可被下游 Mod 包裹或覆写的净水动作；liters 末尾带 ? 表示可选整数参数
hooks.define({
    id = "water_core:purifier.cleanse",
    kind = "action",
    params = { actor = "character", liters = "integer?" },
    -- when 仅供外部 hooks.query 预检可用性，不会自动拦截 hooks.call
    when = function(p) return p.actor:is_valid() end,
    run = function(p)
        local out = p.liters or 1
        hooks.emit("water_core:purifier.cleansed", { actor = p.actor, liters = out })
        return out
    end,
})

-- 定义广播事件钩子（event 类型不带 when 与 run，供其他 Mod 用 hooks.on 订阅）
hooks.define({
    id = "water_core:purifier.cleansed",
    kind = "event",
    params = { actor = "character", liters = "integer" },
})
```

扩展 Mod `water_plus` 无需改动 `water_core` 的任何文件，在自己的 `main.lua` 里用 `wrap` 把净水产量翻倍，并用 `on` 监听完成事件：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

-- wrap 洋葱包裹：先改写传入参数 p.liters，再转交内层 next_fn(p) 继续运行
hooks.wrap("water_core:purifier.cleanse", function(next_fn, p)
    p.liters = (p.liters or 1) * 2
    return next_fn(p)
end)

-- 订阅净化完成广播，打印实际产出的升数
hooks.on("water_core:purifier.cleansed", function(p)
    ccb.services.message(string.format("高效滤芯运转完成，共净化 %d 升水。", p.liters))
end)
```

运行时触发前先用 `hooks.query` 检查 `when` 条件，再调 `hooks.call`；联动非必装的可选附属 Mod 时传 `{ optional = true }`：

```lua
local hooks = require("ccb_hooks")

local function use_purifier(actor)
    -- 显式调 hooks.query 校验前置条件（只读纯度守卫下运行）
    if not hooks.query("water_core:purifier.cleanse", { actor = actor }) then
        return
    end
    local liters = hooks.call("water_core:purifier.cleanse", { actor = actor, liters = 2 })
    -- optional = true 时，若玩家未启用 other_addon 会安全返回 false 而不报错
    local bonus = hooks.query("other_addon:purifier.bonus", { actor = actor }, { optional = true })
    return liters, bonus
end
```

- 需要跨存档延迟或周期触发 `ccb_hooks` 时，可用 `hooks.schedule(turns, hook_id, args?, opts?)`（`args.actor` 与 `args.target` 会自动转为跨存档安全参与者绑定）和加载期的 `hooks.every(spec)`；排查归属可调 `hooks.provider_info(id)` 或运行 `./ccb_headless --list-hooks --json`。

---

## 存档升级与数据序列化

当你的 Mod 发布新版本、调整了存档字段名或任务参数结构时，千万不要让老玩家陷入“更新 Mod 就坏档”的窘境。CCB 提供了完整的**状态迁移**、**定时任务载荷迁移**与**确定性值序列化服务（`ccb.services.serde`）**。

### 状态与定时任务平滑迁移

对于 `ccb.state.world` 与 `ccb.state.character`，推荐在存档里维护一个整数 `"schema_version"`，在 `world_ready` 中按版本递增升级；对于旧档里**尚未到期**的 `ccb.tasks` 定时任务，则在 `main.lua` 加载期登记 `ccb.runtime.migrate_task_payload`（或用 `migrate_task_handler` 重命名/静默废弃旧处理器）：

```lua
local ccb = require("ccb")

-- 将旧存档中版本 1 的未到期定时任务载荷平滑升级到版本 2（liters 字段改名为 volume_ml，换算为毫升）
ccb.runtime.migrate_task_payload("my_mod_purify_batch", 1, 2, function(old_payload)
    local liters = (old_payload and old_payload.liters) or 1
    return {
        volume_ml = liters * 1000,
        filter_tier = "standard",
    }
end)

-- 若彻底删除了某个旧版定时处理器，传 nil 可在读旧档时静默清理残留任务而不弹警告
ccb.runtime.migrate_task_handler("my_mod", "legacy_unused_timer", nil)

-- 在 world_ready 中将 ccb.state.world 的旧数据结构就地迁移到 schema v2
ccb.runtime.handler("my_mod_migrate_state", function()
    local ver = ccb.state.world.get("schema_version", 1)
    if ver < 2 then
        local old_liters = ccb.state.world.get("stored_water_liters", 0)
        ccb.state.world.set("stored_water_ml", old_liters * 1000)
        ccb.state.world.set("stored_water_liters", nil)
        ccb.state.world.set("schema_version", 2)
    end
end, 1)

ccb.runtime.on("world_ready", "my_mod_migrate_state")
```

### 确定性序列化编码与校验

如果你想把一张复杂的快照表（包含嵌套表、稠密数组、`tripoint_abs_ms` 绝对坐标与 `types.null` 空槽位）打包成字节级完全确定的字符串——例如用来比对两次状态快照是否变化、做深拷贝快照或存入原生字符串变量——请使用 **`ccb.services.serde`**：

```lua
local ccb = require("ccb")
local serde = ccb.services.serde

local function snapshot_relay_config()
    local config = {
        anchor = ccb.services.coords.tripoint_abs_ms(120, 145, 0),
        slots = { "core_a", ccb.services.types.null, "core_c" },
        pressure_kpa = 180,
    }
    -- encode 按规范化键序生成确定性字符串：内容相同的两张表编码结果 100% 逐字节一致
    local blob = serde.encode(config)
    assert(#blob <= serde.max_bytes, "serialized config exceeded platform quota")

    -- decode 可随时将序列化字符串无损还原为独立的新数据表（深拷贝，保留坐标与 null 类型）
    local restored = serde.decode(blob)
    return blob, restored
end
```

`ccb.services.serde` 字段与边界说明：

- **只读配额常量**：`serde.format`（固定为 `'ccb_lua_value'`）、`serde.version`（格式版本号）、`serde.max_bytes`（单文档字节上限）、`serde.max_depth`（最大嵌套层数）、`serde.max_nodes`（总节点数上限）与 `serde.max_table_entries`（单表键值上限）。
- **方法**：`serde.encode(value)`、`serde.decode(input)` 与列出全部可序列化平台类型名的 `serde.types()`。与 `ccb.state` 一样，传入 `GameHandle`、函数、带元表对象或循环引用表会直接报错拒绝。

---

## 录像回放与多人联机确定性

CCB 原生支持**确定性录像回放（`--replay-play`）**与**多人合作联机**。要让所有客户端和回放器在推进几千回合后依然分毫不差，你的运行时脚本必须遵守两条联机安全铁律：

1. **所有交互走可回放协议**：弹菜单、确认框、文本输入或地图选格统一使用 `ccb.presentation.*`、`ccb.services.interaction.*` 与 `ccb.services.targeting.*`（底层全部自动记录为可回放的 `ChoiceSpec`）；绝不用系统墙钟时间、帧率计数或画布鼠标悬停坐标去改写模拟世界状态。
2. **所有随机掷骰走 `ccb.services.random`**：永远使用引擎托管并随存档持久化的确定性随机服务，保证相同种子在每台机器上掷出完全一致的序列。

### 确定性随机数流

`ccb.services.random` 贴心地准备了**两套职责分离的确定性随机流**（均只能在活跃运行期回调内调用，且在 `hooks.query` 只读纯度守卫下禁止调用）：

- **本 Mod 独立确定性随机流（日常首选）**：每个 Mod 拥有自己独立且自动随存档、热重载持久化的随机数引擎！无论玩家额外多装了十个别的 Mod，还是你在脚本里多抽了三次随机台词，都**绝不会**改变本 Mod 后续的检定序列，也不会扰动原版战斗命中或地图掉落：
  - `random.int(min, max)`：闭区间 `[min, max]` 均匀随机整数。
  - `random.real(min, max)`：闭区间 `[min, max]` 随机浮点数。
  - `random.chance(num, den)`（整数分子与 `<= 10^9` 正分母，如 `chance(3, 10)` 代表 30%）、`random.one_in(den)`（`1/den` 概率，`<= 1` 必中）与 `random.probability(num, den)`（浮点比例）。
  - `random.sample_integers(min, max, count, with_replacement?)`：一次抽取 `0..1024` 个整数（默认 `with_replacement = false` 不放回无重复抽样，非常适合随机抽 3 个不重复的战利品槽位）。
  - `random.contested(check, difficulty, die_size?)`：对抗检定（`die_size` 默认为 `10`，当 `random(1, die_size) + check > difficulty` 时返回 `true`）。
- **共享全局原生随机流**：当你在写需要与原生世界共享同一根全局 RNG 序列的机制或存档重建附魔回调时，使用 `random.native_int(min, max)`、`random.native_float(min, max)`、`random.native_probability(num, den)` 以及按权重数组抽行号的 `random.weighted_index(weights)`（忽略 `<= 0` 的行，返回 `1..N` 原始下标）。

```lua
local ccb = require("ccb")
local rng = ccb.services.random

local function roll_salvage_cache(mechanic_level)
    -- 使用本 Mod 独立随机流做对抗检定：1d10 + 机械等级 > 难度 8 即算拆解成功
    if not rng.contested(mechanic_level, 8, 10) then
        ccb.services.message("外壳卡死了，这次没能撬开暗格。")
        return
    end

    -- 从 1..6 号储物槽中不放回地随机抽出 2 个不重复的中奖槽位
    local picked_slots = rng.sample_integers(1, 6, 2, false)

    -- 按原生加权表 [普通零件=60, 滤芯=30, 纳米电池=10] 抽取 1..3 行号
    local tier = rng.weighted_index({ 60, 30, 10 }) or 1
    ccb.services.messages.add(
        string.format("成功撬开 %d 号与 %d 号槽位（战利品档位 %d）！", picked_slots[1], picked_slots[2], tier),
        "good"
    )
end
```

---

## 常见防坑清单

- **先判空并检查 `:is_valid()`**：爆炸、连环伤害或前面高优先级回调都可能让怪物与角色中途死亡或失效，动手改属性前务必确认句柄仍然有效。
- **别指望 `action.when` 自动拦截 `hooks.call`**：`hooks.call` 永远直接运行 `run` 链；需要前置校验时请先显式调用 `if hooks.query(id, p) then hooks.call(id, p) end`。
- **别在 `query` 和 `when` 里调 `random` 或写状态**：只读纯度守卫会当场拦截随机掷骰、发消息、写 `ccb.state` / `variables` 和排定时任务。
- **别把钩子注册或任务迁移拖到 `world_ready` 里**：所有 `ccb_hooks` 注册与 `migrate_task_payload` 都必须在 `main.lua` 加载期完成。

下一章我们来写分支丰富的 NPC 对话树、传闻档案与多阶段任务链：**[对话树、动态台词与任务链](dialogue-and-mapgen.md)**。
