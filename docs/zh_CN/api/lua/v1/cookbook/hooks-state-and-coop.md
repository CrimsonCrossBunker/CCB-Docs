---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.hooks-state-and-coop
title: 事件、存档与联机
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
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/ccb_runtime_helpers.lua
- src/scripting/lua_platform/lua_platform_hooks.cpp
- src/domains/character/player_session_state.h
- data/mods/Sky_Island/island_heart.lua
- data/mods/Sky_Island/island_defenses.lua
- src/scripting/lua_platform/rt_hooks/hook_specs.cpp
source_symbols:
- on_character_try_move
- on_creature_melee_attacked
- on_avatar_fatal
source_queries:
- CcbPlatformState
- services.types.null
- stale_avatar_identity
source_fingerprint: 21aaeeafeaa5aec78eceb0b1ead08ec392e72d70c432c2090ad205450d2acb6c
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: e62804451f2f6b994fe0cd817b2000167992884766e63646702cc99de66d7887
prerequisites:
- api.lua.platform-v1.lifecycle-and-architecture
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/hooks-state-and-coop/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/hooks-state-and-coop/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/hooks-state-and-coop/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/hooks-state-and-coop/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/ccb_runtime_helpers.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_runtime_helpers.lua
- path: src/scripting/lua_platform/lua_platform_hooks.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_hooks.cpp
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: data/mods/Sky_Island/island_heart.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Sky_Island/island_heart.lua
- path: data/mods/Sky_Island/island_defenses.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Sky_Island/island_defenses.lua
- path: src/scripting/lua_platform/rt_hooks/hook_specs.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/rt_hooks/hook_specs.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.hooks-state-and-coop%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.hooks-state-and-coop%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 事件、存档与联机

在 CCB 中开发复杂功能，最终都要跨过三道工程门槛：**在准确的时机切入或拦截原版逻辑**、**把自定义状态安全地写进存档并支持版本升级**，以及**确保录像回放与多人联机时绝不串号或不同步**。本页深入解析 CCB 的三层事件与钩子体系、`CcbPlatformState` 存档序列化规范以及多人合作下的确定性铁律。

---

## 运行时事件体系

引擎为不同粒度的交互需求提供了三套职责分明的监听与扩展通道，混用前先看清各自边界：

| 机制与入口 | 事件源 | 能否拦截或返回值 | 典型用途 |
| --- | --- | --- | --- |
| `ccb.runtime.on` | 世界、存档、角色就绪及原生 `game:<事件>` 总线 | 除 `game:befor_installs_cbm` 外均为只读通知 | 存档数据初始化、版本迁移、统计广播与死亡收尾。 |
| `ccb.runtime.hook` | 62 个引擎内置同步钩子 | 47 个 `observe` 只读，15 个 `intercept` 可拦截或改写 | 拦截移动、免死救援、改写技能面板或追加检查菜单。 |
| `require("ccb_hooks")` | Mod 自定义跨模组扩展点 | 支持 `"action"`、`"query"`、`"event"` 及洋葱链包裹 | 给其他 Mod 暴露法术、派系或数值插口，按依赖树安全叠加。 |

在 `ccb.runtime.on` 与 `ccb.runtime.hook` 中引用的具名处理器，均须先通过 `ccb.runtime.handler(id, fn, payload_version?)` 注册（`payload_version` 供持久定时任务做版本迁移，普通事件传 `1` 或省略即可）。

---

## 生命周期事件订阅

`ccb.runtime.on(event_name, handler_id)` 用于监听游戏世界从启动、角色加载、保存落盘到退出的关键节点，以及订阅 C++ 原生事件总线广播的 `game:<event>` 消息：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_on_char_ready", function(payload)
    -- 每次角色初始化或读档恢复时先校验存活句柄有效
    local actor = payload.actors and payload.actors.character
    if not actor or not actor:is_valid() then return end
    -- new_character 为 true 代表新建角色（读档为 false），将一次性标记存进该角色专属的 state.character
    if payload.new_character and ccb.state.character.get("starter_kit") == nil then
        ccb.state.character.set("starter_kit", true)
        ccb.services.characters.add_msg_if_player(actor, "%s", "净水协议终端已绑定当前角色。")
    end
end, 1)

-- 订阅内置角色就绪事件（末尾参数 1 为处理器载荷版本号）
ccb.runtime.on("character_ready", "my_on_char_ready")
```

全部内置生命周期事件与触发时机如下：

- **`hooks_frozen`**：所有激活 Mod 的 `main.lua` 执行完毕、正式进入世界之前触发一次；此后跨 Mod 钩子注册表永久锁定。
- **`world_ready`**：世界运行时装载就绪。**只有在 `world_ready` 之后才能安全读写 `ccb.state.world`、枚举状态键或调度持久任务**。
- **`character_ready`**：每个原生角色（含主控玩家与同伴）初始化或读档恢复时触发一次；`payload.actors.character` 提供存活角色句柄，`payload.new_character` 区分新建角色（`true`）与读档角色（`false`）。
- **`character_conditions_changed`**：角色变异特征或仿生插件（CBM）发生增删后同步触发，同样在 `payload.actors.character` 中携带该角色句柄。
- **`before_save` / `after_save` / `shutdown`**：存档写盘前后与世界卸载边界，适合刷写聚合缓存或清理纯内存状态。
- **`avatar_death`**：在 `on_avatar_fatal` 等免死救援钩子全部放行之后、死亡镜头弹出之前触发一次，收到 `PlatformAvatarDeathPayload`（含 `character_id`、`position`、`dimension`、`whole_body_effects` 强度快照）。**注意此时主角已彻底死亡，载荷中不再提供存活 `GameHandle`**。
- **原生事件总线 `game:<event>`**：收到 `PlatformNativeEventPayload`（含复制标量表 `data`、类型标签 `data_types`、存活句柄表 `actors` 与显式对话者表 `participants`）。其中有两个特殊强类型事件：
  - `game:befor_installs_cbm`：**唯一可取消的 `game:*` 事件**。在扣除手术耗材与体力前触发，返回 **`false` 会立即阻止安装并短路后续监听者**（返回 `true` 或 `nil` 放行）。
  - `game:character_gender_changed`：角色性别在运行中途发生净变化后同步通知（建卡、读档与联机初始快照不触发），不可取消。

若你想为每个角色注册一条“按各自剩余回合独立计时、自动跨存档保存”的周期逻辑，还可使用 `ccb.runtime.character_recurring(effect_handler, interval_handler)`，其中 `interval_handler` 返回 `1..31536000` 之间的整数回合间隔。完整运行时签名见 [运行时与事件字典](../reference/runtime-and-events.md)。

---

## 内置引擎钩子

`ccb.runtime.hook(hook_name, handler_id, { priority = 整数 })` 直接挂入引擎核心结算链。全部 62 个内置钩子严格分为 **47 个只读通知（`observe`）** 与 **15 个拦截改写（`intercept`）**。

### 只读通知与优先级

`priority` 为有符号整数，**默认 `0`，数值越大越先执行**；相同优先级的处理器按“Mod 依赖加载顺序 → 同一 Mod 内订阅先后顺序”依次运行。每次引擎派发钩子时都会先拍下当前订阅者列表快照，因此回调中途新注册的钩子从下一次触发才开始生效。

`observe` 钩子仅用于同步观察，引擎会完全忽略它的返回值：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_track_melee", function(payload)
    -- 校验攻击者句柄有效，且仅对人类角色（玩家或 NPC）统计个人近战命中次数
    local attacker = payload.attacker
    if not attacker or not attacker:is_valid() then return end
    if attacker.subtype == "avatar" or attacker.subtype == "npc" then
        -- 键不存在时按默认值 0 起算，写回当前角色的持久状态表
        local hits = ccb.state.character.get("my_melee_hits", 0) + 1
        ccb.state.character.set("my_melee_hits", hits)
    end
end, 1)

-- observe 只读钩子忽略返回值；priority 默认为 0（数值越大越先执行）
ccb.runtime.hook("on_creature_melee_attacked", "my_track_melee", { priority = 0 })
```

### 拦截契约与返回字段

15 个 `intercept` 钩子允许脚本否决原版动作、接管交互或改写界面输出。最常见的是支持 `allow` 字段的动作前置钩子——例如拦截角色移动（`on_character_try_move`）：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_block_move", function(payload)
    -- 移动主体失效时直接放行（返回 true 表示不干预）
    local mover = payload.character
    if not mover or not mover:is_valid() then return true end
    -- 读取该角色私有锚定状态（默认 false）；若开启则返回 { allow = false } 否决本次移动
    if ccb.state.character.get("my_anchored", false) then
        ccb.services.characters.add_msg_if_player(mover, "%s", "重力锚已锁定，你暂时无法移动。")
        return { allow = false }
    end
    return true
end, 1)

-- 设为 priority = 10，使其先于默认优先级（0）的钩子运行
ccb.runtime.hook("on_character_try_move", "my_block_move", { priority = 10 })
```

再例如在主角受到致命伤害即将死亡的边界（`on_avatar_fatal`），返回 `false` 或 `{ allow = false }` 即可阻止死亡——引擎会自动把所有要害部位恢复到至少 `1` 点生命值，并清除致死凶手记账：

```lua
ccb.runtime.handler("my_second_wind", function(payload)
    -- 若更高优先级的 Mod 已经拦下本次致死（allowed == false），直接退出以免白扣本 Mod 的免死次数
    if payload.results and payload.results.allowed == false then return true end
    local actor = payload.character
    if not actor or not actor:is_valid() then return true end
    if not ccb.state.character.get("my_saved_once", false) then
        ccb.state.character.set("my_saved_once", true)
        ccb.services.characters.add_msg_if_player(actor, "%s", "应急稳定器替你挡下了致命一击！")
        -- 返回 { allow = false } 阻止死亡，引擎会将所有要害部位恢复至至少 1 点生命值
        return { allow = false }
    end
    return true
end, 1)

ccb.runtime.hook("on_avatar_fatal", "my_second_wind", { priority = 100 })
```

> [!TIP]
> 在多个 Mod 共存时，高优先级处理器可能已经否决了本次动作。通过检查 `payload.results.allowed == false`，低优先级处理器可以发现“前面已经有人救过命或拦下移动了”，从而避免白扣一次免死冷却！

15 个 `intercept` 钩子按返回字段契约分为以下 6 组（未返回、`nil` 或空表均代表“不干预、保持前序结果”）：

| 返回表字段 | 适用的内置 `intercept` 钩子 | 返回值语义说明 |
| --- | --- | --- |
| `allow`（兼容别名 `allowed` 或直接返回布尔 `false`） | `on_avatar_fatal`、`on_npc_fatal`、`on_character_try_move`、`on_player_try_move`、`on_npc_try_move`、`on_monster_try_move`、`on_elevator_try_use`、`on_try_monster_interaction`、`on_try_npc_interaction` | 任一处理器返回 `false` 或 `{ allow = false }` 即否决原版动作（免死钩子会保住要害部位 1 HP）。 |
| `handled` | `on_character_display_skill_action` | 返回 `{ handled = true }` 声明脚本已消费该技能面板动作，阻止原版默认处理。 |
| `text` | `on_character_display_skill_info` | 返回 `{ text = "..." }` 覆写或补充技能详情面板显示的描述文本。 |
| `result` | `on_dialogue_start`、`on_dialogue_option` | 改写对话开场初始话题或玩家点击选项后的跳转结果。 |
| `entries` | `on_monster_get_examine_menu_entries` | 返回自定义检查菜单条目数组，配合只读钩子 `on_monster_examine_menu_entry` 响应点击。 |
| `results` | `on_make_mapgen_factory_list` | 返回过滤或重排后的地图生成候选工厂列表。 |

全部 62 个钩子的载荷字段速查表见 [内置钩子与事件字典](../hooks-reference.md)。

---

## 跨模组钩子协作

如果两个 Mod 各自散落全局函数，加载顺序一变就会互相覆盖崩溃。CCB 内置纯 Lua 跨模组钩子 SDK `require("ccb_hooks")`，专门解决基础 Mod 与附属扩展 Mod 之间的无冲突扩展。

### 定义与注册规则

所有 `ccb_hooks` 的结构注册（`define`、`override`、`wrap`、`on`、`every`）**必须在 `main.lua` 加载期内（即 `hooks_frozen` 触发之前）完成**：

- **规范 ID 格式**：必须匹配 `` `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$` ``，且冒号前的前缀必须归属当前定义它的 Mod（如主游戏 `ccb` 用 `dda:`，普通 Mod `my_mod` 用小写 `my_mod:`）。
- **三种钩子类型（`kind`）与参数校验表（`params`）**：
  - `"action"`：可执行写操作的行为钩子，必填 `params` 与 `run(p)`，可选 `when(p)` 预览条件。用 `hooks.call(id, p, opts?)` 调用。**切记：对 `"action"` 调用 `hooks.call` 绝不会因 `when` 为假而自动跳过 `run`**（以便保留 `run` 内部的失败提示分支）；若需提前判断 `when`，请显式调用 `hooks.query(id, p)`。
  - `"query"`：纯只读查询钩子，开发模式下引擎会自动开启纯度保护（禁止在 `query` 或 `when` 内写世界状态或调 `hooks.schedule`）。若配置了 `when` 且返回假，会直接短路跳过 `run`。用 `hooks.query(id, p, opts?)` 调用。
  - `"event"`：一对多同步广播事件，**严禁配置 `run` 或 `when`**；监听方用 `hooks.on(id, fn)` 订阅，触发方用 `hooks.emit(id, p)` 广播。

下面演示基础 Mod 定义一个治疗动作插口，并在运行时安全调用：

```lua
-- 基础 Mod (my_core/main.lua)：在 hooks_frozen 之前定义可扩展的动作钩子
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_core:relay.purify_dose",
    kind = "action",
    -- actor 必填，bonus 末尾带 ? 表示可选整数（未传时在 run 内回退为 0）
    params = { actor = "character", bonus = "integer?" },
    when = function(p) return p.actor:is_valid() end,
    run = function(p)
        local amount = 10 + (p.bonus or 0)
        return amount
    end,
}
```

附属扩展 Mod 无需复制基础 Mod 代码，只需声明依赖并用 `hooks.wrap` 在外层包裹增强（或用 `hooks.override` 替换 `when` / `run`）：

```lua
-- 扩展 Mod (my_addon/main.lua)：用洋葱模型 wrap 无冲突叠加效果
local hooks = require("ccb_hooks")

hooks.wrap("my_core:relay.purify_dose", function(next_fn, p)
    -- 先改写传入参数，调用 next_fn(p) 执行内层基础逻辑，再将返回剂量翻倍
    p.bonus = (p.bonus or 0) + 5
    local result = next_fn(p)
    return result * 2
end)
```

### 调用顺序与递归上限

`ccb_hooks` 在 `hooks_frozen` 冻结瞬间会编译并锁定整条调用链，执行规则非常严谨：

- **按依赖拓扑决定优先级**：下游依赖方覆盖上游被依赖方。对 `hooks.wrap`，包裹链从外到内组成洋葱模型（`最下游扩展 Mod → 中间扩展 Mod → 基础定义 Mod`），每层通过调用 `next_fn(p)` 进入下一层；对 `hooks.override`，若两个**互无依赖关系的兄弟 Mod** 同时 `override` 同一个钩子，引擎会直接报冲突错误并提示改用 `hooks.wrap`。`hooks.on` 事件监听者则按 Mod 加载顺序与注册顺序依次执行。
- **可选跨模组调用与持久调度**：想软兼容某个未开启的可选 Mod，传 `{ optional = true }`——当目标未注册时，`hooks.call(id, p, { optional = true })` 安全返回 `nil`，`hooks.query(id, p, { optional = true })` 安全返回 `false`。此外还可用 `hooks.schedule(turns, hook_id, args, opts)` 和 `hooks.every(spec)` 发起可跨存档保存的跨 Mod 定时钩子，或用 `hooks.provider_info(id)` 查询当前胜出的提供方 Mod ID。
- **最大递归深度保护（`MAX_DEPTH = 64`）**：无论是 Lua 钩子互调还是跨越 C++ 与 Lua 边界重入，引擎统一追踪总调用深度 `entry_depth + local_depth`。一旦达到 **`64` 层上限**，立即抛出栈溢出诊断错误并打印完整调用链，彻底杜绝死循环把游戏卡死。详见 [钩子进阶与工具库](../reference/native-hooks.md)。

---

## 持久状态与存档规则

普通 Lua 局部变量或模块表在退出重进、热重载脚本后就会清空。要让数据随存档持久化，必须使用 `CcbPlatformState`（即 `ccb.state.world` 与 `ccb.state.character`）。

两个作用域的隔离机制截然不同：

- **`ccb.state.world`**：按当前 Mod 的 `mod_id` 独立命名空间隔离，全存档所有玩家共享同一份世界键值表。
- **`ccb.state.character`**：按 **“具体角色身份 × 当前 Mod `mod_id`”** 双重隔离，直接随该角色（玩家或 NPC）存档。在带有角色上下文的回调里，引擎会自动把 `state.character` 绑定到当前回调角色；如果你需要在无角色回调里显式读写另一名存活角色的私有状态，可用 `ccb.runtime.call_character(handler_id, target_char)` 切换回调绑定目标。若某个回调原本绑定的角色已经死亡失效，调用 `state.character` 会直接报错拒绝，**绝不会静默回退写到其他玩家身上**。

### 可序列化类型与配额

`CcbPlatformState` 的 `.set(key, value)` 与 `.get(key, fallback?)` 在 C++ 边界执行严格的深拷贝校验，不允许任何悬空引用混入存档：

| 数据类型 | 是否允许存档 | 精确限制与序列化规则 |
| --- | --- | --- |
| `boolean` / `integer` / `number` | 允许 | 整数按 64 位保存；浮点数**必须为有限值**（传入 `NaN`、`math.huge` 或 `-math.huge` 直接报错）。 |
| `string` | 允许 | 单条字符串最长 **64 KiB**（`65536` 字节）；顶层键名 `key` 必须非空且不超过 **256 字节**。 |
| `TripointCoord` | 仅限 `abs_ms` | **必须是绝对方格坐标**（`tripoint_abs_ms`，即 `origin == "abs"` 且 `scale == "ms"`）；大地图 `omt` 或相对坐标须先 `:project_to("ms")` 转换。 |
| `NullValue`（`services.types.null`） | 允许 | 显式空值占位符，写盘为 JSON `null`，保留键名或数组槽位不丢失。 |
| 稠密一维或多维数组 `table` | 允许 | **仅接受 `1..N` 连续正整数下标的稠密数组**；总节点数 ≤ **512**，最大嵌套深度 ≤ **8 层**，禁止环状自引用。 |
| 字符串键字典表 `table` | **禁止** | `state.*.set` 传入 `{ a = 1 }` 或数组与字典混排表会报 `requires dense array keys` 错误；请拆成带前缀的独立键（如 `"quest:stage"`）。 |
| `GameHandle` / 令牌 / 函数 / 协程 | **严禁** | 存活实体句柄、地图/任务令牌、闭包与任意 userdata 一律拒绝。 |

**每个作用域的总配额上限**：单个 Mod 的 `state.world`（或单个角色在该 Mod 下的 `state.character`）最多存储 **`1024` 个键**，总序列化体积上限为 **`512 KiB`**。另外请注意：`state.get(key, fallback)` 即使在键不存在返回 `fallback` 时，也会对 `fallback` 执行同样的类型合法性校验。

### 禁存句柄与显式空值

为什么 `GameHandle` 和闭包绝对不能存进存档？因为每个 `GameHandle` 内部都绑定了运行时代数与身份代数（`identity_generation`）。一旦玩家读档、离开气泡卸载实体，或者切换控制身体，旧代数立刻作废，继续使用旧句柄会直接触发 `stale_avatar_identity` 或失效句柄错误。需要跨存档记住目标时：

- 记住地点：存 `TripointCoord`（`abs_ms`）。
- 记住原型：存 `GameId.value` 字符串（读出后再用 `services.types.id(kind, str)` 还原）。
- 延迟对某实体执行逻辑：把实体句柄传给 `ccb.tasks.after(turns, handler, payload, ver, scope, actor, participants)` 的 `actor` 或 `participants` 参数——引擎底层会自动提取稳定的角色 ID 或物品/怪物/载具 UID 落盘，到期唤醒时为你重新绑定最新存活句柄（若目标暂时不在加载气泡内，任务会自动延后 `3600` 回合重试）。

同时请分清 `nil` 与 `ccb.services.types.null` 的天壤之别：

```lua
local ccb = require("ccb")
local null = ccb.services.types.null

ccb.runtime.handler("my_null_demo", function()
    -- 1) 顶层赋 nil 表示“彻底删除该键”；赋 null 表示“保留该键，值为显式空”
    ccb.state.world.set("boss_slain_at", null)
    ccb.state.world.set("obsolete_flag", nil)

    -- 2) 稠密数组中间若有空槽位，必须填 null；填 nil 会造成数组空洞直接报错！
    ccb.state.character.set("slot_loadout", { "water_clean", null, "bandage" })
end, 1)
```

### 游标分页与版本迁移

当你的 Mod 用前缀键（如 `"outpost:1"`、`"outpost:2"`）存储多条记录时，在 `world_ready` 之后使用 `.keys(after_key?, limit?)` 按字典序游标安全遍历（`limit` 范围 `1..200`，**默认 `20`**）：

```lua
local ccb = require("ccb")

local function scan_all_world_keys()
    -- 仅在 world_ready 之后调用；cursor = nil 表示从字典序第一个键开始分页（单页上限 1..200，默认 20）
    local cursor = nil
    while true do
        local page = ccb.state.world.keys(cursor, 100)
        for _, key in ipairs(page.items) do
            local val = ccb.state.world.get(key)
            if val == ccb.services.types.null then
                ccb.services.message("显式空值键：" .. key)
            end
        end
        -- 未被截断（truncated == false）或无下一页游标时结束遍历
        if not page.truncated or not page.next_after then break end
        cursor = page.next_after
    end
end
```

> [!NOTE]
> `.keys(after_key, limit)` 每次调用都读取实时状态表。如果你在遍历循环中增删了键，请在修改完成后从 `nil` 重新开始分页，以免漏读或重复。

随着 Mod 更新迭代，旧存档里的数据结构或定时任务载荷可能需要平滑升级。推荐同时做好**状态版本号迁移**与**持久任务载荷迁移**：

```lua
local ccb = require("ccb")

-- 1) 升级 ccb.state.world 数据结构：在 world_ready 检查自定义 schema_version（旧档不存在时回退为 0）
ccb.runtime.handler("my_migrate_world_state", function()
    local ver = ccb.state.world.get("schema_version", 0)
    if ver < 2 then
        local old_count = ccb.state.world.get("relay_count", 0)
        -- 迁移为稠密数组结构，赋 nil 删除废弃旧键，并写入新版本号 2
        ccb.state.world.set("relay_stats", { old_count, 0 })
        ccb.state.world.set("relay_count", nil)
        ccb.state.world.set("schema_version", 2)
    end
end, 1)
ccb.runtime.on("world_ready", "my_migrate_world_state")

-- 2) 升级持久定时任务载荷：处理器声明版本 2，读入旧档 v1 任务时先自动转换字段结构
ccb.runtime.handler("my_decay_tick", function(task) end, 2)
ccb.runtime.migrate_task_payload("my_decay_tick", 1, 2, function(payload)
    return { stacks = payload.count or 1, tier = 1 }
end)
```

如果旧版 Mod 彻底废弃了某个定时任务处理器，还可在 `main.lua` 调用 `ccb.runtime.migrate_task_handler(old_owner, old_handler, nil)` 将旧存档中残留的任务静默退役，避免给玩家弹出失效任务警告。详见 [状态、任务与界面字典](../reference/state-tasks-presentation.md)。

---

## 联机归属与确定性

CCB 底层将“游戏世界里的角色躯体（`Character`）”与“玩家控制会话（`PlayerSessionState`）”彻底解耦。同一局游戏里既可能有多个联机玩家同时在线，也可能在单人模式下通过 `take_control` 切换控制同伴。

### 角色归属与句柄习惯

对比下面两段代码，一眼就能看出为什么单人测试看似正常的代码一进联机或角色切换就会崩坏：

```lua
-- 错误示范：模块顶层缓存主角句柄 + 把个人状态塞进全局 world 表！
local ccb = require("ccb")
local cached_avatar = ccb.services.handles.avatar() -- 错：读档或换身体后触发 stale_avatar_identity！

ccb.runtime.handler("my_bad_shield", function()
    ccb.state.world.set("shield_on", true) -- 错：甲玩家开盾，乙玩家状态跟着变！
    if cached_avatar and cached_avatar:is_valid() then
        ccb.services.message("护盾已开启") -- 错：向全局广播而非目标角色！
    end
end, 1)
```

改成每次从当前回调载荷提取新鲜角色句柄，并写入 `ccb.state.character` 与角色定向消息接口：

```lua
-- 正确示范：从回调实时取角色句柄 + 存入 state.character + 定向提示该玩家！
local ccb = require("ccb")

ccb.runtime.handler("my_good_shield", function(payload)
    -- 每次执行现取当前动作角色并校验 :is_valid()，彻底杜绝跨读档或换身体后的 stale_avatar_identity
    local actor = payload.character
    if not actor or not actor:is_valid() then return end
    ccb.state.character.set("shield_on", true)
    ccb.services.characters.add_msg_if_player(actor, "%s", "你的个人护盾已开启。")
end, 1)
```

养成这四条联机安全习惯，你的 Mod 就能天然兼容单人、角色切换与多人合作：

1. **永远从当前回调提取操作者句柄**：物品 `on_use` 读 `ctx.character`；角色/致命伤/制作钩子读 `payload.character`（`on_player_try_move` 读 `payload.player`）；对话读 `ctx:speaker()` 与 `ctx:interlocutor()`；持久任务读 `task.actor`。
2. **绝不跨回合缓存 `GameHandle`**：句柄代数一旦推进就会失效报错（`stale_avatar_identity`），随用随取零开销。
3. **跨实体服务显式传参**：`services.missions`、`services.camps`、`services.factions.for_character` 与 `services.trade` 均无隐式“当前主角”回退。
4. **始终检查 `CcbResult.ok`**：极少数仅限单人世界调用的特殊接口在联机会话下会返回 `res.ok == false` 且 `res.error.code == "multiplayer"`，先判 `res.ok` 再读 `res.value` 即可优雅降级。

### 同步随机与非阻塞弹窗

在录像回放（`--replay-play`）与多人同步模拟中，两类常见错误会直接破坏状态一致性：**私自调用 Lua 标准库随机数**与**假设界面弹窗一定阻塞返回非空值**。

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_use_supply_crate", function(ctx)
    -- 物品 on_use 返回消耗的充能数：操作者无效时返回 0（不扣充能）
    local actor = ctx.character
    if not actor or not actor:is_valid() then return 0 end

    local choice = ccb.presentation.choose("选择要拆封的应急补给：", {
        { id = "water", label = "净水补给包", description = "随机获得 1~3 瓶净水" },
        { id = "med", label = "医疗急救包", description = "获得绷带与消毒棉" },
    })
    if choice == nil then return 0 end -- 玩家按 Esc 取消、无头测试或不可交互时安全退出，消耗 0 点充能

    if choice == "water" then
        -- 必须走 services.random.int 保证录像回放与多人联机随机结果严格一致（严禁用 math.random）
        local count = ccb.services.random.int(1, 3)
        ccb.services.inventory.give(actor, ccb.services.types.id("item", "water_clean"), count)
    else
        ccb.services.inventory.give(actor, ccb.services.types.id("item", "bandage"), 2)
    end
    -- 成功拆封，扣除 1 点道具充能
    return 1
end, 1)
```

确定性随机与界面交互的核心契约：

- **统一使用 `ccb.services.random`**：游戏逻辑抽签必须使用 `ccb.services.random.int(min, max)`（闭区间有符号 32 位整数）、`ccb.services.random.real(min, max)`（闭区间浮点数）或 `ccb.services.random.native_int(min, max)`（推进原生全局游戏 RNG，亦可用于附魔存档重建回调）；地图生成回调内则使用 `ScriptMapgenContext:random_int`。**严禁用 Lua 自带的 `math.random` 或 `math.randomseed` 决定任何游戏状态**，否则回放与联机节点会立刻分叉。详见 [时间、弹窗与工具服务](../reference/services-utility.md)。
- **正确处理 `ccb.presentation` 与 `services.interaction` 的取消及无头回退**：
  - `ccb.presentation`（`choose`、`confirm`、`input_text`、`notice`、`play_sound`、`canvas`）**只能在已激活的可写运行时回调中调用**，严禁在模块加载期或纯只读 `query`/`when` 钩子内调用。
  - 菜单与输入框底层通过可回放的 `ChoiceSpec` / 提示端口派发。在无图形渲染器、自动化无头校验（`ccb_headless`）、无交互端口或玩家按 Esc 取消时：`presentation.choose` 与 `presentation.input_text` 会立即返回 **`nil`**，`presentation.confirm` 返回 **`false`**，`presentation.canvas` 返回 **`false` 且不执行绘制回调**。
  - 因此，**必须始终为 `nil` / `false` 编写干净的无副作用取消分支**（例如返还道具充能或中止后续扣费），并且只在**由玩家主动发起的交互回调**（如物品 `on_use`、对话 `on_action`、技能动作面板）中弹出选择框，切勿在怪物每回合 `on_monster_do_turn` 等后台循环里强弹交互窗口打断全局模拟。

> **继续深入查阅**：想了解双阶段加载事务、热重载与沙箱配额的完整底层设计，请参阅 [加载顺序与存档机制](../lifecycle-and-architecture.md)；查看全部 62 个内置钩子的参数与返回表细节，请翻阅 [内置钩子与事件字典](../hooks-reference.md)；需要从旧版 CDDA JSON / EOC 迁移现有 Mod 时，可继续阅读 [从 EOC 迁移到 Lua](cdda-eoc-migration.md)。
