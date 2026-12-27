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
translation_source_fingerprint: 1020cf8b163a272daf2614f60d270368df41c7aae39f79a0eae386854ddc6705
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

静态内容准备好后，这一章按“一件小事一段短代码”带你把玩法写活：拿到玩家、检查返回值、塞物品、回血、加 buff、跨存档记数、延迟触发，还有弹出游戏内选项框。

查字典：[领域服务字典](../api/lua/v1/reference/services.md) · [状态、任务与弹窗](../api/lua/v1/reference/state-tasks-presentation.md) · [返回值与常见踩坑](../api/lua/v1/reference/services-contracts.md)。

> **先认识两个常客**：
>
> - **`GameHandle`（临时引用编号）**：指向此刻活在世界里的某个角色、怪物或物品。用之前记得调 `is_valid()`，也**不要**把它存进存档或全局变量。
> - **`CcbResult`（操作结果）**：多数可能失败的函数会返回带 `ok` 的表（成功 `{ ok = true, value = ... }`，失败 `{ ok = false, error = { code, message } }`）。先写 `if not res.ok then return end` 就安心多了。

## 1. 拿到玩家角色 & 发一条消息

`handles.avatar()` 取回当前主角的临时编号，确认有效后再发消息：

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end

ccb.services.message("你感受到一股清凉的微风。")
ccb.services.messages.add("警报：发现未登记的信号源！", "warning")
```

- `handles.avatar()`（无需传参）：返回当前主角 `GameHandle` 或 `nil`。
- `is_valid()`：确认角色此刻仍在游戏世界里；想读坐标可调 `ccb.services.creatures.snapshot(avatar)` 再读 `.value.position`。
- `messages.add(text, severity?)`：比 `message` 多一个严重度标签（如 `"warning"`）。

## 2. 检查操作结果 `res.ok`

像“背包里没电池”这类正常失败，检查 `res.ok` 温和提示玩家即可：

```lua
local ccb = require("ccb")

local consumed = ccb.services.inventory.consume(
    actor,
    ccb.services.types.id("item", "lua_first_cleanwater_cell"),
    1
)
if not consumed.ok then
    ccb.services.message("包里缺少净化电容电池。")
    return 0
end
```

- `types.id(kind, value)`：构造带分类的 ID，避免把物品 ID 错传给怪物或状态。
- `inventory.consume(character, item_type, count, charges?)`：失败时返回 `ok = false`，不会抛错崩溃。

如果是“前提已经检查完、按理绝不该失败”的操作，可以包一个短小的 `unwrap` 助手帮你尽早暴露问题：

```lua
local function unwrap(result, label)
    if not result.ok then
        local code = result.error and result.error.code or "unknown"
        local msg = result.error and result.error.message or ""
        error(string.format("%s failed [%s]: %s", label, tostring(code), msg))
    end
    return result.value
end
```

## 3. 给玩家发物品

用 `inventory.give` 直接把指定数量的新物品塞进角色背包：

```lua
local ccb = require("ccb")
local res = ccb.services.inventory.give(
    avatar,
    ccb.services.types.id("item", "sample_filter_core"),
    1
)
if not res.ok then return end
```

- 参数依次是：角色句柄、带类型物品 ID、数量（可选第 4 个 `options` 表控制变体/装填等）。
- 返回 `CcbResult`；背包满或角色无效时 `res.ok` 为 `false`。

## 4. 给玩家回血

`characters.heal_all` 一次给角色所有身体部位回血：

```lua
local ccb = require("ccb")
local res = ccb.services.characters.heal_all(avatar, 10)
if not res.ok then return end
```

- 只想奶单个部位（包括怪物），改用 `ccb.services.creatures.heal(target, ccb.services.types.id("body_part", "torso"), 10)`。
- 调整体力、口渴或饥饿，用 `ccb.services.needs.modify(avatar, { stamina = 100 })`。

## 5. 给角色加一个状态效果（buff / debuff）

用 `effects.add` 搭配 `time.duration`，给角色挂上指定时长的心境或增益效果：

```lua
local ccb = require("ccb")
local res = ccb.services.effects.add(
    avatar,
    ccb.services.types.id("effect", "happy"),
    ccb.services.time.duration(30, "turn")
)
if not res.ok then return end
```

- `time.duration(value, unit)`：这里表示 30 回合（`"turn"`）。
- 可选第 4 个 `options` 参数可指定身体部位、强度（intensity）等细节。

## 6. 常用服务小抄（`ccb.services.*`）

完整清单见 [领域服务字典](../api/lua/v1/reference/services.md)，平时最常翻的是这几家：

| 分类 | 常见用途 |
| --- | --- |
| `handles` | `handles.avatar()` 获取当前主角 |
| `types` | `types.id(kind, value)` 带类型 ID 与显式空值 `types.null` |
| `time` / `coords` | `time.snapshot()`、`time.duration(n, "turn")`、`coords.tripoint_abs_ms(x, y, z)` |
| `creatures` / `characters` | 回血、扣血、`snapshot(handle)` 读坐标与状态 |
| `inventory` / `equipment` / `items` | 给物品、扣物品、穿装备、查背包 |
| `effects` / `needs` / `mutations` / `bionics` | 加减 buff、体力/口渴、突变、义体 |
| `monsters` / `npcs` / `spawns` | 刷怪、指挥 NPC、派系关系 |
| `map` / `overmap` / `world` / `weather` | 改地形、查大地图、改天气 |
| `messages` / `message` | `ccb.services.message(text)` 或 `ccb.services.messages.add(text, severity)` |
| `random` / `trade` / `translate` | 随机数、交易、运行时文字翻译 |

## 7. 跨存档保存数据（`ccb.state`）

普通 Lua 变量关掉游戏就会清空。每个 Mod 有两格独立储物柜：`ccb.state.character`（跟着当前角色）和 `ccb.state.world`（跟着整个世界）：

```lua
local ccb = require("ccb")

local count = ccb.state.character.get("tonic_uses", 0) + 1
ccb.state.character.set("tonic_uses", count)

-- 传 nil 删除键；想保留“键存在但值为空”就传 ccb.services.types.null
ccb.state.world.set("temp_flag", nil)

local page = ccb.state.world.keys(nil, 20)
for _, key in ipairs(page.items) do
    -- 如果还有下一页，page.next_after 会给出游标
end
```

- `keys(after_key?, limit?)`：`limit` 范围 `1..200`，默认 `20`；只读查询。
- **能存什么**：布尔值、整数、普通小数、字符串、`types.null`、`tripoint_abs_ms` 坐标，以及连续 `1, 2, 3...` 的列表或纯数据表。
- **不能存什么**：函数、`GameHandle`、自引用表、有空洞或混合字符串键的列表。
- **真实上限（核自源码 `script_persistent_state.h` 与 `lua_platform_state.cpp`）**：每个作用域最多 **1,024** 个键，键名 **256 字节**，单个字符串 **64 KiB**，容器最多 **512** 个节点 / **8 层**嵌套；总内存状态上限 **512 KiB**，JSON 编码后的单文件上限 **1 MiB**。

## 8. 过几回合再触发（`ccb.tasks`）

想让药水每隔 10 回合恢复一次体力、关游戏再读档也不丢？先注册一个带版本号的处理函数：

```lua
local ccb = require("ccb")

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
```

再调用 `ccb.tasks.after` 把任务排进队列（活角色放 `actor` 参数里，别塞进 `payload`）：

```lua
local task_id = ccb.tasks.after(
    10,
    "my_pulse_tick",
    { remaining = 3 },
    1,
    "character",
    actor
)
```

- `tasks.after(turns, handler_id, payload?, payload_version?, scope?, actor?, participants?)`：延迟一次触发（`participants` 最多 4 位，角色名需匹配 `[A-Za-z_][A-Za-z0-9_]{0,31}`）。
- 重复执行用 `tasks.every`；取消或查看用 `tasks.cancel(id)` / `get(id)` / `list(...)` / `next(...)`。
- 升级 Mod 改了 `payload` 结构时，用 `ccb.runtime.migrate_task_payload(handler_id, from_ver, to_ver, fn)` 平滑迁移旧存档。

## 9. 弹出游戏内选项框与输入框（`ccb.presentation`）

让玩家做选择时，直接用 `ccb.presentation`，这样录像回放、多人联机和无界面自动测试都不会卡住：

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
```

需要玩家打字输入时，用 `input_text`：

```lua
local note = ccb.presentation.input_text("输入标记名称：", {
    initial = "Camp A",
    max_length = 64,
})
```

- `choose(prompt, entries)`：返回玩家选中项的 `id`（取消返回 `nil`）；列表必须是连续 1..N 数组。
- 更多交互细节（如热键、整数输入）见 `ccb.services.interaction.*`；让玩家点地图格子用 `ccb.services.targeting.*`。
- 自绘 2D 小窗口用 `ccb.presentation.canvas`（默认逻辑尺寸 `960×720`，允许 `1..2048`，每帧最多 `4096` 个图元；无窗口环境返回 `false`）。

下一章解答最常见的问题——“我的代码什么时候会被游戏触发？”：**[第 4 章：在游戏事件里插代码](./native-hooks-and-events.md)**。
