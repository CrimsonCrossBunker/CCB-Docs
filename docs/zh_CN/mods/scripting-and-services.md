---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.scripting-and-services
title: 用 require("ccb") 编写玩法逻辑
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
translation_source_fingerprint: f388a7222a541e5df880779f688589377869e3036d6a7a133e249efdce03a3e5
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

# 写使用效果、回血、存档记数与选项弹窗

静态内容准备好后，真正让 Mod 有趣起来的是这一章的“小积木”：拿到玩家角色、发消息、塞物品、一口回血、加个 buff、跨存档记数字、过几回合自动触发，还有弹出游戏内选项框。

写代码时随时翻字典：[领域服务字典](../api/lua/v1/reference/services.md) · [状态、任务与弹窗](../api/lua/v1/reference/state-tasks-presentation.md) · [各服务详细说明](../api/lua/v1/reference/services-contracts.md)。

> **先用两句话认识两个常客**：
>
> - **`GameHandle`（游戏对象的“临时引用编号”）**：它指向游戏里的某个角色、怪物或物品，用之前记得调用 `is_valid()` 确认对象还没消失，也**不要**把它直接存进存档或全局变量。
> - **`CcbResult`（操作结果）**：大多数可能失败的函数都会返回一个带 `ok` 的表（成功时 `{ ok = true, value = ... }`，失败时 `{ ok = false, error = { code, message } }`），养成习惯先写 `if not res.ok then return end` 就安心多了。

## 1. 拿到玩家角色 & 发一条消息

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end

ccb.services.message("你感受到一股清凉的微风。")
ccb.services.messages.add("警报：发现未登记的信号源！", "warning")
```

- `handles.avatar()` 拿到当前主角的临时引用编号；`is_valid()` 确认主角此刻还在游戏世界里。
- 想知道角色现在站在哪儿，可以调用 `ccb.services.creatures.snapshot(avatar)`，再读 `.value.position`。
- 以后想隔很久重新找到同一只角色或物品，别存临时编号本身，而是存稳定 ID（或直接交给后面的 `ccb.tasks.after`）。

## 2. 看懂并检查操作结果 `res.ok`

遇到“玩家背包里没电池”这类完全正常的失败，用 `if not res.ok` 温和提示；遇到“按理说绝不该失败”的操作，可以写个 `unwrap` 让自己第一时间发现代码 bug：

```lua
local ccb = require("ccb")

local function unwrap(result, label)
    if not result.ok then
        local code = result.error and result.error.code or "unknown"
        local msg = result.error and result.error.message or ""
        error(string.format("%s failed [%s]: %s", label, tostring(code), msg))
    end
    return result.value
end

-- 正常的业务失败：提示玩家就行
local consumed = ccb.services.inventory.consume(
    actor,
    ccb.services.types.id("item", "lua_first_cleanwater_cell"),
    1
)
if not consumed.ok then
    ccb.services.message("包里缺少净化电容电池。")
    return 0
end

-- 条件都满足了还失败？直接报错方便定位
unwrap(
    ccb.services.effects.add(
        actor,
        ccb.services.types.id("effect", "lua_first_nano_recovery"),
        ccb.services.time.duration(31, "turn")
    ),
    "effects.add"
)
```

## 3. 给玩家发物品、回血、加 buff

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end

-- 1. 送玩家 1 个干净水滤芯
local give_res = ccb.services.inventory.give(
    avatar,
    ccb.services.types.id("item", "sample_filter_core"),
    1
)
if not give_res.ok then return end

-- 2. 全身各部位回 10 点血（只想奶胸口的话用 creatures.heal）
local heal_res = ccb.services.characters.heal_all(avatar, 10)
if not heal_res.ok then return end

-- 3. 加一个持续 30 回合的状态效果（buff/debuff）
local eff_res = ccb.services.effects.add(
    avatar,
    ccb.services.types.id("effect", "happy"),
    ccb.services.time.duration(30, "turn")
)
if not eff_res.ok then return end
```

- `ccb.services.types.id("种类", "ID")` 把普通字符串变成带类型的 ID，防止把物品 ID 错传给怪物或状态效果。
- `ccb.services.time.duration(30, "turn")` 表示“30 回合”。
- 只想治疗单个部位（包括怪物）时，用 `ccb.services.creatures.heal(target, ccb.services.types.id("body_part", "torso"), 10)`。
- 顺手调整体力、口渴或饥饿，用 `ccb.services.needs.modify(avatar, { stamina = 100 })`。

## 4. 常用功能小抄（`ccb.services.*`）

完整清单见 [领域服务字典](../api/lua/v1/reference/services.md)，平时最常翻的是这几家：

| 分类 | 常见用途 |
| --- | --- |
| `handles` | 拿到当前主角 `handles.avatar()` |
| `types` | 构造带类型的 ID `types.id(kind, value)` 和显式空值 `types.null` |
| `time` / `coords` | `time.snapshot()`、`time.duration(n, "turn")`、`coords.tripoint_abs_ms(x, y, z)` |
| `creatures` / `characters` | 回血、扣血、`snapshot(handle)` 读坐标与状态 |
| `inventory` / `equipment` / `items` | 给物品、扣物品、穿装备、查背包 |
| `effects` / `needs` / `mutations` / `bionics` | 加减 buff、体力/口渴、突变、义体 |
| `monsters` / `npcs` / `spawns` | 刷怪、指挥 NPC、派系关系 |
| `map` / `overmap` / `world` / `weather` | 改地形、查大地图、改天气 |
| `messages` / `message` | `ccb.services.message(text)` 或 `ccb.services.messages.add(text, severity)` |
| `random` / `trade` / `translate` | 随机数、交易、运行时文字翻译 |

## 5. 跨存档保存数据（`ccb.state`）

关掉游戏再读档，变量全都清空了怎么办？存进 `ccb.state`！每个 Mod 都有两格专属储物柜，彼此互不打扰：

- `ccb.state.character`：跟着**当前角色**走。
- `ccb.state.world`：跟着**整个世界**走。

```lua
local ccb = require("ccb")

-- 读取并累加一个计数器（没存过就用默认值 0）
local count = ccb.state.character.get("tonic_uses", 0) + 1
ccb.state.character.set("tonic_uses", count)

-- 传 nil 删掉这个键；想保留“键存在但值为空”就传 ccb.services.types.null
ccb.state.world.set("temp_flag", nil)

-- 按顺序分页看看世界储物柜里存了哪些键（每页 1..200 个，默认 20）
local page = ccb.state.world.keys(nil, 20)
for _, key in ipairs(page.items) do
    -- 如果还有下一页，page.next_after 会给出游标
end
```

能放进储物柜的东西：

- 布尔值、整数、普通小数、字符串、`ccb.services.types.null`、`tripoint_abs_ms` 坐标，以及按 `1, 2, 3...` 连续编号的普通列表（最多 **512 个节点**、**8 层嵌套**）。
- **不能**存函数、临时引用编号（`GameHandle`）、自己指自己的表，或者中间挖了空洞/混了字符串键的列表。
- 单个值编码上限 **1 MiB**，单个储物柜文件上限 **16 MiB**，足够存海量玩法数据。

## 6. 过几回合再触发（`ccb.tasks`）

想做“喝完药水，每隔 10 回合恢复一点体力，一共 3 次”，而且读档后不能丢？用 `ccb.tasks`：

```lua
local ccb = require("ccb")

-- 先注册带版本号的处理函数
ccb.runtime.handler("my_pulse_tick", function(task)
    if not task.actor or not task.actor:is_valid() then
        return
    end
    local res = ccb.services.needs.modify(task.actor, { stamina = 100 })
    if not res.ok then return end
    if task.payload.remaining > 1 then
        ccb.tasks.after(10, "my_pulse_tick",
            { remaining = task.payload.remaining - 1 }, 1, "character", task.actor)
    end
end, 1)

-- 10 回合后首次执行；附带数据只放普通值，活角色交给 actor 参数
local task_id = ccb.tasks.after(
    10,
    "my_pulse_tick",
    { remaining = 3 },
    1,
    "character",
    actor
)
```

顺手记住这几个函数：

- `ccb.tasks.after(turns, handler_id, payload?, version?, scope?, actor?, participants?)` — 延迟一次（最多带 4 位参与者）。
- `ccb.tasks.every(interval_turns, handler_id, ...)` — 每隔几回合重复执行。
- `ccb.tasks.cancel(task_id)` / `get(id)` / `list(handler_id, scope, limit)` / `next(handler_id, scope)` — 取消或查询当前排队的任务。
- 角色/主角回合队列：`after_character_turn`、`has_character_turn`、`after_avatar_turn`、`ensure_avatar_turn`、`has_avatar_turn`。
- 以后升级 Mod 改了 `payload` 格式，可以用 `ccb.runtime.migrate_task_payload(handler_id, from_ver, to_ver, fn)` 把老存档里的旧任务平滑升级。

## 7. 弹出游戏内选项框和输入框（`ccb.presentation`）

想让玩家做选择，直接用 `ccb.presentation` 就行！这样在图形界面里会弹出漂亮的选项框，而在录像回放、多人联机和命令行自动测试里也不会卡死：

```lua
local ccb = require("ccb")

ccb.presentation.notice("传感器自检完成。")

if ccb.presentation.confirm("是否启动下一轮扫描？") then
    local selected = ccb.presentation.choose("选择扫描模式：", {
        { id = "fast", label = "快速扫描", description = "消耗更少回合" },
        { id = "deep", label = "深度扫描", description = "检查相邻区域", enabled = true },
    })
    if selected == "fast" then
        ccb.services.message("已开始快速扫描。")
    end
end

local note = ccb.presentation.input_text("输入标记名称：", {
    initial = "Camp A",
    max_length = 64,
})
```

- `choose` 返回玩家点选的那一项的 `id`（取消时返回 `nil`）。
- 想要热键、是否允许取消、整数输入等更多花样，可以看看 `ccb.services.interaction.choose` / `confirm` / `input_text` / `input_number`。
- 想让玩家在地图上点一个格子，用 `ccb.services.targeting.*`；想自己画一块 2D 小窗口，用 `ccb.presentation.canvas`（逻辑尺寸 `1..2048`，每帧最多 `4096` 个图元，没有图形界面时会直接返回 `false`）。
- 在无界面的自动测试里，必选菜单会自动选第一项可用条目，可选菜单会自动取消。

下一章我们来搞定最常问的问题——“我的代码什么时候会被游戏自动触发？”：**[第 4 章：在游戏事件里插代码](./native-hooks-and-events.md)**。
