---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.native-hooks-and-events
title: 原生 Hook 引擎与事件驱动开发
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
translation_source_fingerprint: 69a2cc2599ebda5a3dd8e02825fa273f5de5e855c57b6d8dbd4a469549e3b7d7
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

# 原生 Hook 引擎与事件驱动开发

CCB 同时提供两套互补的事件与扩展机制：

1. **内置运行时事件与 C++ 同步 Hook（`ccb.runtime.on` / `ccb.runtime.hook`）**：订阅引擎生命周期与底层游戏事件（支持整数 `priority`）。
2. **跨 Mod 原生 Hook SDK（`require("ccb_hooks")`）**：定义、覆盖、包装与监听强类型、可诊断的跨 Mod Hook（`action` / `query` / `event`）。

本章配套字典：[Hooks 与事件字典](../api/lua/v1/hooks-reference.md) · [运行时与事件参考](../api/lua/v1/reference/runtime-and-events.md) · [原生 Hook 深潜](../api/lua/v1/reference/native-hooks.md)。

## 1. 引擎生命周期与同步 Hook（`ccb.runtime`）

### 订阅生命周期与原生事件：`ccb.runtime.on`

```lua
local ccb = require("ccb")

ccb.runtime.handler("on_ready", function(event)
    if event and event.new_game then
        ccb.services.message("新世界已就绪。")
    end
end, 1)

-- 常用生命周期事件：
-- world_ready / hooks_frozen / before_save / after_save / shutdown
-- character_ready / character_conditions_changed / avatar_death
ccb.runtime.on("world_ready", "on_ready")

-- 原生游戏事件（可取消事件返回 false 会阻止默认动作）：
ccb.runtime.handler("guard_cbm", function(event)
    -- event.data / event.actors / event.participants
    return true -- 返回 false 取消 CBM 安装
end, 1)
ccb.runtime.on("game:befor_installs_cbm", "guard_cbm")
```

### 订阅同步 C++ Hook 并控制优先级：`ccb.runtime.hook`

```lua
local ccb = require("ccb")

ccb.runtime.handler("track_craft", function(payload)
    if not payload then return end
    local n = ccb.state.character.get("crafts_total", 0) + 1
    ccb.state.character.set("crafts_total", n)
end, 1)

-- priority 越大越先执行（默认 0）；同优先级按 Mod 加载与订阅顺序
ccb.runtime.hook("on_craft_result", "track_craft", { priority = 10 })
ccb.runtime.hook("on_creature_melee_attacked", "track_melee")
```

## 2. 跨 Mod 原生 Hook SDK（`require("ccb_hooks")`）

当你的 Mod 需要暴露扩展点给其他 Mod，或者安全地覆盖/包装其他 Mod 的逻辑时，使用纯 Lua SDK `require("ccb_hooks")`（声明文件：`data/lua/types/ccb_hooks.d.lua`）。

### 规范 Hook ID 与前缀

Hook ID 必须匹配 `^[a-z0-9_]+:[a-z0-9_]+(\.[a-z0-9_]+)+$`，且前缀必须与定义 Mod 的规范化前缀一致：

| Mod ID | 规范前缀 |
| --- | --- |
| `ccb` | `dda` |
| `mindovermatter` | `mom` |
| `xedra_evolved` | `xedra` |
| `Isolation_Protocol` | `isolation_protocol` |
| `desertpack` | `desert_region` |
| `perk_melee_system` | `perk_melee` |
| `xedra_evolved_innawoods` | `xedrawood` |
| 其他 Mod | 小写后的 `mod_id` |

### 三种 Hook 类型

- **`action`**：可执行副作用的动作。`hooks.call` **不会**因为 `when` 返回 `false` 而短路，保留调用方自己的 `if/else` 分支。
- **`query`**：纯查询。通过 `hooks.query` 在原生 `purity_guard` 内运行（禁止 RNG、消息、变量写入、状态修改与任务调度）。
- **`event`**：广播事件。`hooks.emit` 按有序列表同步通知全部监听器，不提供 `run`。

### 定义、覆盖、包装与监听

所有注册调用都必须在加载期屏障 **`hooks_frozen`** 之前完成（即在 `main.lua` 或其同步加载模块中执行）：

```lua
local hooks = require("ccb_hooks")

-- 1. 定义一个 Mod 自有的 action Hook
hooks.define({
    id = "my_mod:water.purify",
    kind = "action",
    params = {
        actor = "character",
        amount = { type = "integer", required = false },
    },
    when = function(p)
        return p.actor:is_valid()
    end,
    run = function(p)
        return p.amount or 1
    end,
})

-- 2. 定义广播 event Hook（无 run）
hooks.define({
    id = "my_mod:water.purified",
    kind = "event",
    params = { actor = "character", amount = "integer" },
})

-- 3. 包装（wrap）已有 action/query Hook，可决定是否调用 next_fn(p)
hooks.wrap("my_mod:water.purify", function(next_fn, p)
    local result = next_fn(p)
    hooks.emit("my_mod:water.purified", { actor = p.actor, amount = result })
    return result
end)

-- 4. 监听 event Hook
hooks.on("my_mod:water.purified", function(p)
    -- 有序同步回调
end)
```

需要直接替换其他 Mod 的实现时，使用 `hooks.override(id, { when = ..., run = ... })`。

### 调用与可选调用

```lua
local hooks = require("ccb_hooks")

local purified = hooks.call("my_mod:water.purify", { actor = actor, amount = 2 })
local can_purify = hooks.query("my_mod:water.purify", { actor = actor })

-- 目标 Hook 可能未被启用（如可选联动 Mod）时使用 optional = true
local bonus = hooks.query("other_mod:water.bonus", { actor = actor }, { optional = true })
```

性能与安全特性：

- 当某 Hook 的全部 wrapper 与实现都位于调用方同一 Lua state 时，`hooks_frozen` 会编译直连本地闭包（快路径）；跨 state 调用通过整数 `slot_id` 与类型化封送完成。
- 递归深度上限为 **64**。
- 持久化定时/周期调用：使用 `hooks.schedule(turns, hook_id, args, opts)`（底层通过 `__ccb_hook_task` 持久化）和 `hooks.every(spec)`（支持 `world` 与 `character` 作用域）。

## 3. 依赖解析、冲突诊断与调试

`hooks_frozen` 发生在全部 `main.lua` 加载完成之后、`character_ready` 与 `world_ready` 之前：

- **覆盖顺序**：优先按传递 Mod 依赖边解析，无依赖关系时回退到世界加载顺序。
- **兄弟冲突（Sibling Conflicts）**：两个没有依赖关系的 Mod 同时覆盖同一个 Hook 时，引擎会发出警告并按确定性的**后加载优先**保留胜出者。

排查冲突的三种方式：

1. **脚本内自检**：`local info = hooks.provider_info("my_mod:water.purify")`，查看 `owner_mod_id`、`when_owner_mod_id`、`run_owner_mod_id`、`single_state` 与 `kind`。
2. **游戏内调试控制台 `Hooks` 标签页**：按 Hook ID 或 Mod 过滤，直接查看 `Sibling Conflicts`、`Provider Chain`、`Wrappers`、`Listeners`、`Params` 与追踪过滤按钮。
3. **命令行导出**：

```sh
./ccb_headless --list-hooks --json my_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 4. Lua v1 事件编写守则

- 把注册动作集中在 `main.lua`（或同步 `require` 的子模块），确保都在 `hooks_frozen` 前完成。
- `query` 和 `action.when` 保持纯函数——不要在里面改状态、发消息或掷随机数。
- 监听事件时先校验 `payload` 与实体句柄是否有效，不要假设目标永远存活或处于加载气泡内。

下一步：**[第 5 章：声明式 NPC 对话与脚本化地图生成](./dialogue-and-mapgen.md)**。
