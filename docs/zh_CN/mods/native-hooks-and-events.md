---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.native-hooks-and-events
title: 监听游戏事件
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
translation_source_fingerprint: 9cd5089d13843e0cc58abd48b4f6ef4c03bba61a0a5486f4fa92d1243f3c63dd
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

# 监听事件与扩展钩子

`main.lua` 只会在 Mod 加载时从头到尾运行一次。如果你希望代码在“新世界刚创建”“角色合成出一把武器”“玩家差点被打死”或“另一个 Mod 触发净化仪式”时运行，就要把回调函数挂到游戏的事件与钩子系统上。

CCB 提供三套分工明确的挂载机制：

1. **世界与角色事件 `ccb.runtime.on`**：响应开局、读档、存档、主角死亡及全局事件总线通知。
2. **引擎动作钩子 `ccb.runtime.hook`**：接入 62 个原生游戏时机，既能在动作结束后观察记录，也能在动作发生前拦截改写。
3. **跨模组扩展钩子 `require("ccb_hooks")`**：让你的 Mod 公开自己的扩展口，或在不改动他人文件的前提下包裹、覆写其他 Mod 的逻辑。

查阅完整清单：[游戏事件列表](../api/lua/v1/hooks-reference.md) · [事件回调与数据](../api/lua/v1/reference/runtime-and-events.md) · [钩子进阶与工具库](../api/lua/v1/reference/native-hooks.md)。

---

## 三种接入方式

引擎启动一局游戏时，所有已启用 Mod 会按固定顺序走完以下阶段：

1. **加载登记期**：按 Mod 依赖顺序依次执行每个 Mod 的 `main.lua`，收集 `ccb.runtime.handler`、`ccb.runtime.on`、`ccb.runtime.hook` 与 `ccb_hooks` 注册信息。
2. **钩子冻结 `hooks_frozen`**：全部 `main.lua` 执行完毕、正式进入世界前，引擎锁定跨 Mod 钩子表，结算最终归属与包裹链。
3. **进入世界 `character_ready` / `world_ready`**：角色与世界初始化完成，此刻起可以安全读写 `ccb.state`、调度 `ccb.tasks` 并调用各类 `ccb.services`。
4. **回合运行期**：游玩过程中按需触发 `ccb.runtime.hook`、`game:<事件名>` 与 `ccb_hooks.call` / `query` / `emit`。
5. **存档与退出 `before_save` / `after_save` / `shutdown`**：保存进度或离开当前世界（热重载脚本时也会先触发旧状态 `shutdown`，再在新状态触发带 `reloaded = true` 的 `world_ready`）。

三套接口的适用场景与边界对比如下：

| 接口 | 谁负责触发 | 能否改写原动作 | 排序规则 | 最大嵌套深度 |
| --- | --- | --- | --- | --- |
| `ccb.runtime.on` | C++ 引擎生命周期与事件总线 | 仅 `game:befor_installs_cbm` 可返回 `false` 取消 | 按 Mod 加载顺序与订阅顺序依次执行 | `16` |
| `ccb.runtime.hook` | C++ 引擎 62 个同步挂点 | `observe` 只读观察；`intercept` 可返回控制表改写或拦截 | `priority` 从高到低（默认 `0`），相同时按 Mod 加载顺序 | `16` |
| `require("ccb_hooks")` | Mod 脚本主动 `call` / `query` / `emit` | 可 `wrap` 洋葱包裹或 `override` 替换实现 | 依赖下游 Mod 优先，`wrap` 从外向内嵌套 | `64` |

---

## 世界与角色事件

使用 `ccb.runtime.on(event_name, handler_id)` 订阅生命周期事件前，推荐先用 `ccb.runtime.handler(id, callback, payload_version)` 给函数起一个稳定名字。虽然 `ccb.runtime.on` 也支持直接传入匿名函数，但具名处理器能在报错面板中精确显示 `handler` 名称，且方便热重载定位。

```lua
local ccb = require("ccb")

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
- `actors`（`table<string, GameHandle>`）：事件涉及的存活实体句柄（例如 `actors.character`、`actors.installer`）；如果对象在事件发生瞬间已死亡，对应句柄不可再执行写操作。
- `participants`（`table<string, PlatformNativeEventParticipant>`）：显式对话/交互参与者的快照（含 `kind`、`dead` 和怪物 `species` 列表）。

大多数 `game:` 事件都是事后通知，返回值会被忽略。唯独 **`game:befor_installs_cbm`**（注意事件名原样拼写为 `befor`，不含 `e`）在扣除手术耗材与执行安装之前触发，允许脚本返回 `false` 拦下安装：

```lua
local ccb = require("ccb")

ccb.runtime.handler("guard_cbm_install", function(event)
    local bionic_id = event and event.data and event.data.bionic
    if bionic_id == "bio_power_storage_mkII" and not event.data.autodoc then
        ccb.services.messages.add("该型号电容必须借助自动医疗仪安装！", "warning")
        return false
    end
    return true
end, 1)

ccb.runtime.on("game:befor_installs_cbm", "guard_cbm_install")
```

- 返回 `false` 会立即中止后续监听器并取消本次义体安装；返回 `true`、`nil` 或不返回值则放行原版检查。
- 回调报错或返回非布尔值时会记录到 `Lua Errors`，不会误拦正常游玩。

---

## 引擎动作钩子

当你想切入具体的战斗、移动、制作、对话或地图生成流程时，使用 `ccb.runtime.hook(hook_name, handler_id, options?)`。全部 62 个内置挂点可在 [游戏事件列表](../api/lua/v1/hooks-reference.md#engine-script-hooks) 按名字查阅。

- `hook_name`（`string`，必填）：引擎已登记的钩子名，拼错名字会在加载期直接报错。
- `handler_id`（`string`，必填）：已通过 `ccb.runtime.handler` 注册的处理器 ID。
- `options`（`CcbNativeHookOptions`，可选）：支持 `{ priority = 整数 }`，默认 `0`。**数字越大越先执行**（可填负数延后执行）；优先级相同时按 Mod 加载顺序和注册先后排队。
- **动态快照规则**：每次触发钩子时，引擎都会先拍下当前的订阅列表；如果在回调中途新注册了同一个钩子，新回调会从**下一次**触发开始生效。

每次触发时，引擎除了传入该钩子专属的参数（如 `character`、`monster`、`recipe`），还会统一附带 4 个元字段：

- `payload.hook`（`string`）：当前触发的钩子名。
- `payload.cancellable`（`boolean`）：该钩子是否支持 `allow = false` 取消原动作。
- `payload.results`（`table`）：前面高优先级回调累计出的共享结果表（含 `allowed`、`handled`、`text`、`result`、`results`）。
- `payload.prev`（`any`）：同一个 Mod 上一个回调返回的值（无则为 `nil`）。

引擎动作钩子严格分为 **`observe`（只读观察）** 与 **`intercept`（拦截改写）** 两种模式。

### 只读观察模式

`observe` 钩子在引擎动作**已经结算完毕**后触发，用来记账、刷提示、补发奖励或触发连锁效果。例如 `on_craft_result`、`on_monster_upgraded`、`on_creature_melee_attacked`、`on_mon_death`、`on_shoot`、`on_weather_changed` 都属于 `observe` 模式。

```lua
local ccb = require("ccb")

ccb.runtime.handler("track_crafts", function(payload)
    if not payload or not payload.character or not payload.character:is_valid() then
        return
    end
    local count = (payload.batch or 1)
    local total = ccb.state.character.get("crafts_total", 0) + count
    ccb.state.character.set("crafts_total", total)
end, 1)

ccb.runtime.hook("on_craft_result", "track_crafts", { priority = 10 })
```

再看一个监听怪物进化（`grow_at_age` 或 `half_life`）的例子。原地进化会保留怪物身上的 `ccb.services.variables`，但操作前一定要先调 `:is_valid()`：

```lua
local ccb = require("ccb")

ccb.runtime.handler("warn_monster_upgrade", function(payload)
    local mon = payload and payload.monster
    if not mon or not mon:is_valid() then
        return
    end
    local to_name = tostring(payload.to_type)
    ccb.services.messages.add("警报：附近生物进化成了 " .. to_name .. "！", "warning")
end, 1)

ccb.runtime.hook("on_monster_upgraded", "warn_monster_upgrade")
```

- **切勿在 `observe` 钩子里返回布尔值**：`observe` 钩子不支持取消原动作。如果你写了 `return false`，引擎会在 `Lua Errors` 里记录 `signal hook ignored a boolean result` 提醒你该返回值无效；正常结束时返回 `nil` 或不写 `return` 即可。

### 拦截与改写模式

`intercept` 钩子在引擎动作**真正落地之前**或**界面组装数据时**触发，允许你返回一张控制表来阻止死亡、拦下移动、替换对话跳转，或者往查看菜单里塞新按钮。

62 个引擎钩子中共有 14 个 `intercept` 钩子，按返回字段分为 6 类改写方式：

| 返回表字段 | 支持该字段的典型 `intercept` 钩子 | 覆盖与合并规则 |
| --- | --- | --- |
| `allow = false`（或直接 `return false`） | `on_avatar_fatal`、`on_npc_fatal`、`on_character_try_move`、`on_player_try_move`、`on_npc_try_move`、`on_monster_try_move`、`on_elevator_try_use`、`on_try_npc_interaction`、`on_try_monster_interaction` | 逻辑与（AND）：一旦任意回调返回 `false`，立即停止后续回调并取消该动作。在 `on_avatar_fatal` / `on_npc_fatal` 中会把关键身体部位血量拉回至少 `1` 点。 |
| `result = "话题ID"`（或直接返回字符串） | `on_dialogue_start`、`on_dialogue_option` | 长度上限 `512` 字节；覆盖本次对话的开场话题或选中选项后的下一跳话题。 |
| `handled = true` | `on_character_display_skill_action` | 逻辑或（OR）：标记该技能界面交互已由脚本接管，跳过原版默认处理。 |
| `text = "说明文字"` | `on_character_display_skill_info` | 总长度上限 `32768` 字节；多个回调都返回非空 `text` 时会用换行符 `\n` 依次拼接。 |
| `entries = { ... }` | `on_monster_get_examine_menu_entries` | 单次最多返回 `64` 项、总计最多 `128` 项（按 `id` 自动去重）。每项格式为 `{ id = "...", label = "...", enabled = true }`（`id` ≤ 96 字节，`label` ≤ 512 字节）；玩家点中后会触发 `on_monster_examine_menu_entry`。 |
| `results = { ... }` | `on_make_mapgen_factory_list` | 单次最多 `64` 个非空字符串（每个 ≤ 512 字节）、总计最多 `256` 个并自动去重，用来筛选或追加候选地图模板。 |

此外，在任意控制表中附带 `stop = true` 可以提前终止后续更低优先级的钩子回调。

示例一：用 `on_avatar_fatal` 做每天限触发一次的免死护盾：

```lua
local ccb = require("ccb")

ccb.runtime.handler("daily_lifesaver", function(payload)
    local today = ccb.services.time.day()
    if ccb.state.character.get("lifesaver_day", -1) == today then
        return nil
    end
    ccb.state.character.set("lifesaver_day", today)
    ccb.services.messages.add("应急护盾替你挡下了致命一击！", "good")
    return { allow = false }
end, 1)

ccb.runtime.hook("on_avatar_fatal", "daily_lifesaver", { priority = 100 })
```

示例二：用 `on_monster_get_examine_menu_entries` 给友好怪物加上自定义“采集样本”菜单项，并在 `on_monster_examine_menu_entry` 中响应点击：

```lua
local ccb = require("ccb")

ccb.runtime.handler("add_monster_menu", function()
    return {
        entries = {
            { id = "sample_scan", label = "采集生物样本", enabled = true },
        },
    }
end, 1)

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

`ccb.runtime.hook` 只能监听 C++ 引擎内置的 62 个时机。如果你在做一套净水、法术或营地系统，希望**别的 Mod 作者也能给你的系统加插件、改公式或听广播**，就引入纯 Lua 扩展钩子库 `require("ccb_hooks")`（类型声明位于 `data/lua/types/ccb_hooks.d.lua`）。

### 命名与冻结时机

每个跨 Mod 钩子的 `id` 都必须遵循 `前缀:分组.动作` 格式（正则 `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`，只允许小写字母、数字、下划线和点号），且冒号前面的前缀必须归属定义它的 Mod：

| 定义方 `mod_id` | 规范钩子前缀 | 示例 ID |
| --- | --- | --- |
| `ccb` | `dda` | `dda:portal_storm.start` |
| `mindovermatter` | `mom` | `mom:telepathy.scan` |
| `xedra_evolved` | `xedra` | `xedra:dream.harvest` |
| `Isolation_Protocol` | `isolation_protocol` | `isolation_protocol:stage.advance` |
| `desertpack` | `desert_region` | `desert_region:heat.tick` |
| `perk_melee_system` | `perk_melee` | `perk_melee:stamina.refund` |
| `xedra_evolved_innawoods` | `xedrawood` | `xedrawood:forage.roll` |
| 其他自定义 Mod | 全小写 `mod_id` | `water_core:purifier.cleanse` |

**冻结铁律（`hooks_frozen`）**：

- 所有注册类操作（`define`、`override`、`wrap`、`on`、`every`）**必须**在 `main.lua`（或它顶层 `require` 的模块）执行期间完成。`hooks_frozen` 之后再注册会直接抛错。
- 所有运行类操作（`call`、`query`、`emit`、`schedule`）**必须**在 `hooks_frozen` 之后的运行时回调里执行；在 `main.lua` 顶层提前调用会报错 `cannot dispatch hook '...' before hooks_frozen`。

### 定义与注册钩子

`hooks.define(spec)` 支持三种钩子类型（`kind`），核心区别在于能否修改状态以及 `when` 的作用：

| `kind` 取值 | 调用入口 | 能否写存档/掷骰子 | `when` 条件的作用 | 扩展方式 |
| --- | --- | --- | --- | --- |
| `"action"` | `hooks.call` | **允许** | 仅供外部 `hooks.query(id, p)` 预览判断，**不会**自动跳过 `hooks.call` 的 `run` | `wrap`、`override` |
| `"query"` | `hooks.query` | **严禁**（开启纯度守卫） | 先算 `when(p)`，返回假值时直接短路返回，不再执行 `run` | `wrap`、`override` |
| `"event"` | `hooks.emit` | **允许** | 不支持 `when` 与 `run` | `hooks.on` 订阅 |

> **纯度守卫提醒**：执行 `hooks.query`（包括查询 `action` 的 `when` 条件）期间，引擎严禁调用 `services.random.*`、`services.message*`、`ccb.state.*.set`、`services.variables.set*`、`ccb.tasks.*` 和 `hooks.schedule`，违者当场报错。需要掷随机数的公式钩子请声明为 `kind = "action"`。

`hooks.define(spec)` 的完整字段如下：

- `id`（`string`，必填）：符合当前 Mod 前缀的唯一钩子 ID。
- `kind`（`'action'|'query'|'event'`，必填）：钩子种类。
- `params`（`table`，必填）：参数校验表（无参数传 `{}`）。支持 `"any"`、`"boolean"`、`"number"`、`"integer"`、`"string"`、`"table"`、`"character"`、`"avatar"`、`"npc"`、`"monster"`、`"creature"`、`"item"`、`"vehicle"`、`"vehicle_part"`、`"camp"`、`"point"`、`"tripoint"`、`"coord"`、`"duration"`、`"time_point"`、`"game_id"`、`"unit"`、`"zone"`。末尾加 `?` 表示可选（如 `"integer?"`），用 `|` 表示联合类型（如 `"character|monster"`），或写成 `{ type = "integer", required = false }`。
- `when`（`fun(p): boolean`，可选）：前置检查函数（`event` 不可填）。
- `run`（`fun(p): ...`，`action` 与 `query` 必填，`event` 不可填）：主逻辑函数。

下游或同 Mod 扩展已有钩子时，有三种注册函数：

- **`hooks.wrap(id, function(next_fn, p) ... end)`**：包裹 `action` 或 `query` 的执行体。你可以在调 `next_fn(p)` 前改写参数表 `p`，也可以在拿到返回值后加工再返回。**推荐优先使用 `wrap`**，因为多个无依赖关系的 Mod 同时 `wrap` 同一个钩子时能和平叠加。
- **`hooks.override(id, { when = ..., run = ... })`**：彻底替换已有 `action` 或 `query` 的 `when` 和/或 `run`。支持**局部覆写**：只传 `{ run = new_fn }` 时，会自动保留原提供方的 `when` 判断。
- **`hooks.on(id, function(p) ... end)`**：给 `event` 类型的广播钩子挂载监听函数。

### 调用查询与定时

进入世界后，在任意回调中使用下面 5 个函数触发或调度跨 Mod 钩子：

- **`hooks.call(id, p?, opts?)`**：执行 `action` 钩子并返回 `run` 的结果（对 `query` 钩子调用会自动转交 `hooks.query`；对 `event` 调用会报错）。
- **`hooks.query(id, p?, opts?)`**：在只读纯度守卫下计算 `query` 钩子，或评估 `action` 钩子的 `when` 条件。
- **`opts = { optional = true }`**：当目标钩子来自某个**可选联动 Mod** 时传入。如果玩家没启用那个 Mod，`hooks.call` 安全返回 `nil`，`hooks.query` 安全返回 `false`，不会抛错崩溃。
- **`hooks.emit(id, p?)`**：按顺序同步通知 `event` 钩子的所有 `hooks.on` 监听器。
- **`hooks.schedule(turns, hook_id, args?, opts?)`**：通过持久任务在至少 `1` 回合后调用目标钩子（返回整数 `task_id`）。若 `args` 里带有 `actor` 或 `target` 的存活 `GameHandle`，`ccb_hooks` 会自动把它们提取为跨存档安全绑定，到期时再还原回 `p.actor` / `p.target`（其他字段名里的 `GameHandle` 仍不能直接存档）。
- **`hooks.every(spec)`**：在 `main.lua` 加载期登记跨存档周期钩子。`spec` 包含 `id`、`scope`（`"world"` 或 `"character"`）、`interval`（回合整数或计算函数），以及可选 `start_key`（防读档重复启动）、`deact_key`（停用标记键）、`stop_when`（仅 `world` 作用域终止判断）、`avatar_only`（`character` 作用域默认 `true`）和 `args`。

### 优先级与冲突排查

当多个 Mod 同时操作同一个钩子 ID 时，引擎在 `hooks_frozen` 按以下确定性规则排定执行顺序：

1. **`override` 归属按依赖图决出**：若扩展 Mod `water_plus` 在 `mod.lua` 里声明依赖基础 Mod `water_core`，则 `water_plus` 的 `override` 自然胜出。如果两个**互不依赖**的兄弟 Mod 同时 `override` 同一个钩子，引擎会记录一条 `Sibling Conflicts` 警告，并固定让**后加载的 Mod** 胜出，保证每次运行结果一致。
2. **`wrap` 洋葱链从外向内包裹**：所有 `wrap` 按注册与 Mod 加载顺序套在最终胜出的 `run` 外面——**最后注册的 `wrap` 在最外层最先拿到参数**，调用 `next_fn(p)` 时依次向内传递，直到跑完底层 `run` 再逐层返回。
3. **`hooks.on` 广播顺序**：所有事件监听器按 Mod 加载顺序和注册先后同步依次执行。
4. **单状态零开销快路径**：如果某个钩子的定义、覆写与包裹全部来自同一个 Mod（`single_state == true`），`ccb_hooks` 会在冻结时直接合成纯 Lua 闭包，不经过 C++ 跨虚拟机转发。

下面通过两个联动 Mod 演示完整的“定义 + 包裹 + 广播 + 可选查询”写法。基础 Mod `water_core` 在 `main.lua` 中公开净水动作与完成广播：

```lua
local hooks = require("ccb_hooks")

hooks.define({
    id = "water_core:purifier.cleanse",
    kind = "action",
    params = { actor = "character", liters = "integer?" },
    when = function(p) return p.actor:is_valid() end,
    run = function(p)
        local out = p.liters or 1
        hooks.emit("water_core:purifier.cleansed", { actor = p.actor, liters = out })
        return out
    end,
})

hooks.define({
    id = "water_core:purifier.cleansed",
    kind = "event",
    params = { actor = "character", liters = "integer" },
})
```

扩展 Mod `water_plus` 无需修改 `water_core` 的任何文件，在自己的 `main.lua` 里用 `wrap` 把净水产量翻倍，并用 `on` 监听完成事件：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.wrap("water_core:purifier.cleanse", function(next_fn, p)
    p.liters = (p.liters or 1) * 2
    return next_fn(p)
end)

hooks.on("water_core:purifier.cleansed", function(p)
    ccb.services.message(string.format("高效滤芯运转完成，共净化 %d 升水。", p.liters))
end)
```

运行时触发前先用 `hooks.query` 检查 `when` 条件，再调 `hooks.call` 执行：

```lua
local hooks = require("ccb_hooks")

local function use_purifier(actor)
    if not hooks.query("water_core:purifier.cleanse", { actor = actor }) then
        return
    end
    local liters = hooks.call("water_core:purifier.cleanse", { actor = actor, liters = 2 })
    local bonus = hooks.query("other_addon:purifier.bonus", { actor = actor }, { optional = true })
    return liters, bonus
end
```

如果想确认某个钩子最终归谁管，有三种随时可用的核查手段：

- **在脚本里查**：`local info = hooks.provider_info("water_core:purifier.cleanse")`，返回表含 `owner_mod_id`（定义方）、`when_owner_mod_id`、`run_owner_mod_id`、`single_state` 和 `kind`。
- **进游戏看控制台**：打开调试控制台切换到 `Hooks` 标签页，直接查看 `Sibling Conflicts`、`Provider Chain`、`Wrappers` 和 `Listeners`。
- **命令行一键导出**：运行 `./ccb_headless --list-hooks --json` 导出完整钩子归属 JSON。

---

## 常见防坑清单

- **先判空并检查 `:is_valid()`**：爆炸、连环伤害或前面高优先级回调都可能让怪物与角色中途死亡或失效，动手改属性前务必确认句柄仍然有效。
- **别指望 `action.when` 自动拦截 `hooks.call`**：`hooks.call` 永远直接执行 `run` 链；需要前置校验时请先显式调用 `if hooks.query(id, p) then hooks.call(id, p) end`。
- **别在 `query` 和 `when` 里产生副作用**：不要发消息、改 `ccb.state`、掷随机数或排定时任务，否则会被纯度守卫直接拦下。
- **别把钩子注册拖到 `world_ready` 里**：所有 `ccb_hooks` 定义、包裹和监听都必须在 `main.lua` 加载期赶在 `hooks_frozen` 前登记完毕。

下一章我们来写分支丰富的 NPC 对话树，并在大地图上生成自定义房间：**[NPC 对话与地图生成](./dialogue-and-mapgen.md)**。
