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
translation_source_fingerprint: 01e0c5b1a4cde7302dbf9edeade005012abed8893746785009caa04f0427da6d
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

# 用 `require("ccb")` 编写玩法逻辑

静态内容定义好后，真正的玩法循环发生在运行时回调中。本章带你掌握 CCB Lua Platform v1 的五大核心运行时构件：强句柄、`CcbResult`、领域服务、持久化状态/任务与非阻塞玩家交互。

本章配套字典：[领域服务字典](../api/lua/v1/reference/services.md) · [状态、任务与表现字典](../api/lua/v1/reference/state-tasks-presentation.md) · [服务契约说明](../api/lua/v1/reference/services-contracts.md)。

## 1. 强句柄（`GameHandle`）与生命周期安全

游戏里的角色、物品、怪物、载具与营地都通过代际安全的 `GameHandle` 表示。它绑有当前 Mod 的 owner 身份、runtime 代次与 world 代次：

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
if avatar and avatar:is_valid() then
    local status = avatar:status()
    if status.ok then
        -- 句柄当前有效，可以安全调用领域服务
    end
end
```

关键规则：

- **不要跨存档或全局缓存活句柄**：实体死亡、卸出地图、世界重载或热重载后，旧句柄会自动失效（`is_valid()` 返回 `false`）。
- **通过稳定身份重查**：需要长期引用时，保存 `character_id` / `item_uid` / `tripoint_abs_ms` 或交给 `ccb.tasks.after(..., actor, participants)` 让引擎在回调时重新解析。
- **读取坐标请走 `snapshot`**：例如 `ccb.services.creatures.snapshot(avatar)` 返回的 `.value.position` 是 `TripointCoord`。

## 2. `CcbResult` 错误处理

绝大多数可能因句柄失效、参数越界或资源不足而失败的服务，都返回 `CcbResult` 信封：

```lua
-- { ok = true, value = ... } 或 { ok = false, error = { code = "...", message = "..." } }
```

推荐在模块内准备一个极简辅助函数，区分“必须成功”和“允许业务失败”两种调用：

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

-- 可预期的业务失败：检查 .ok 并友好提示
local consumed = ccb.services.inventory.consume(
    actor,
    ccb.services.types.id("item", "lua_first_cleanwater_cell"),
    1
)
if not consumed.ok then
    ccb.services.message("缺少净化电容电池。")
    return 0
end

-- 前置已满足后的原生操作：使用 unwrap 快速失败暴露 bug
unwrap(
    ccb.services.effects.add(
        actor,
        ccb.services.types.id("effect", "lua_first_nano_recovery"),
        ccb.services.time.duration(31, "turn")
    ),
    "effects.add"
)
```

## 3. 核心 `ccb.services.*` 速览

`ccb.services` 按原生游戏领域组织（完整清单见[服务字典](../api/lua/v1/reference/services.md)）：

| 命名空间 | 常见用途 |
| --- | --- |
| `handles` | 获取当前主角 `handles.avatar()` |
| `types` | 构造强类型 ID `types.id(kind, value)` 与显式空值 `types.null` |
| `time` / `coords` | `time.snapshot()`、`time.duration(n, "turn")`、`coords.tripoint_abs_ms(x, y, z)` |
| `creatures` / `characters` | 生命、治疗、伤害、`snapshot(handle)` 获取坐标与状态 |
| `inventory` / `equipment` / `items` | 物品消耗、给予、穿戴与查询 |
| `effects` / `needs` / `mutations` / `bionics` | 状态效果、耐力/饥渴/口渴、突变、仿生 |
| `monsters` / `npcs` / `spawns` | 刷怪、NPC 行为与派系交互 |
| `map` / `overmap` / `world` / `weather` | 地形编辑、大地图查询、区域定位与天气 |
| `messages` / `message` | `ccb.services.message(text)` 或 `ccb.services.messages.add(text, severity)` |
| `random` / `trade` / `translate` | 确定性随机、交易与运行时国际化 |

## 4. 持久化状态（`ccb.state`）

每个 Mod 拥有两个独立的存档侧车作用域：`ccb.state.character`（随角色保存）与 `ccb.state.world`（随世界保存）。

```lua
local ccb = require("ccb")

-- 读取与写入
local count = ccb.state.character.get("tonic_uses", 0) + 1
ccb.state.character.set("tonic_uses", count)

-- 显式删除键传 nil；保留“键存在但为空”传 ccb.services.types.null
ccb.state.world.set("temp_flag", nil)

-- 按字节字典序分页枚举本 Mod 当前作用域的键（limit: 1..200，默认 20）
local page = ccb.state.world.keys(nil, 20)
for _, key in ipairs(page.items) do
    -- page.next_after 仅在还有下一页时存在
end
```

存储契约与限制：

- 允许的值类型：布尔、整数、有限浮点数、字符串、`ccb.services.types.null`、`tripoint_abs_ms` 坐标以及稠密数组（最多 **512 个节点**、**8 层嵌套**）。
- 禁止写入活句柄、函数、循环引用表或带命名键的数组。
- 单值状态 codec 编码上限为 **1 MiB**，运行时作用域文件上限为 **16 MiB**。

## 5. 延迟与周期任务（`ccb.tasks`）

用 `ccb.tasks` 调度可跨越读档生存的命名任务：

```lua
local ccb = require("ccb")

-- 在 main.lua 注册带版本号的 handler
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

-- 触发首次任务：只传可序列化的 payload，活实体通过 actor/participants 参数传递
local task_id = ccb.tasks.after(
    10,
    "my_pulse_tick",
    { remaining = 3 },
    1,
    "character",
    actor
)
```

常用接口：

- `ccb.tasks.after(turns, handler_id, payload?, version?, scope?, actor?, participants?)` — 一次性延迟任务（`participants` 最多 4 个角色键）。
- `ccb.tasks.every(interval_turns, handler_id, ...)` — 周期任务。
- `ccb.tasks.cancel(task_id)` / `get(id)` / `list(handler_id, scope, limit)` / `next(handler_id, scope)` — 查询均返回独立快照。
- 角色/主角回合队列：`after_character_turn`、`has_character_turn`、`after_avatar_turn`、`ensure_avatar_turn`、`has_avatar_turn`。
- 载荷版本升级：用 `ccb.runtime.migrate_task_payload(handler_id, from_ver, to_ver, fn)` 迁移旧存档中的任务数据。

## 6. 非阻塞玩家交互（`ccb.presentation` 与 `ccb.services.interaction`）

为了兼容无界面自动化测试、输入回放与多人架构，CCB 严禁仿真路径直接调用阻塞式 C++ 弹窗。Lua Mod 应使用原生非阻塞表现接口：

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

更丰富的菜单选项（热键、取消控制、描述栏显隐、整数输入）可使用 `ccb.services.interaction.choose`、`confirm`、`input_text` 与 `input_number`；坐标选点使用 `ccb.services.targeting.*`；自定义 2D 窗口绘制使用 `ccb.presentation.canvas`（逻辑尺寸 `1..2048`，每帧上限 `4096` 图元，无渲染器时返回 `false` 而不执行回调）。在无界面引擎测试中，必选菜单自动选择首项可用条目，可选菜单自动取消。

下一步：**[第 4 章：原生 Hook 引擎与事件驱动开发](./native-hooks-and-events.md)**。
