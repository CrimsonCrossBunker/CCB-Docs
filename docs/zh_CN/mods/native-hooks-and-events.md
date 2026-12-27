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
translation_source_fingerprint: 774c73a5644f55ceeac9ca34555f3da8f3c21295823d1003a859f0f05c1c16ca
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

# 在游戏事件里插代码（Hook 与事件）

写 Mod 时最常问的一句话就是：**“我写的这段代码，什么时候会被游戏调用？”**

这一章给你两种最顺手的接入方法：

1. **听游戏自带的事件和钩子（`ccb.runtime.on` / `ccb.runtime.hook`）**：在开局、制作完成、怪物升级等时机运行自己的代码。
2. **和其他 Mod 和平共处（`require("ccb_hooks")`）**：留一个扩展口让别的 Mod 插件接入，或者安全地包住别人的实现。

查字典：[Hooks 与事件字典](../api/lua/v1/hooks-reference.md) · [运行时与事件](../api/lua/v1/reference/runtime-and-events.md) · [Hook 进阶说明](../api/lua/v1/reference/native-hooks.md)。

## 1. 听游戏自带的事件：`ccb.runtime.on`

当游戏里刚发生一件大事（如开新局、存档、退出）时，用 `ccb.runtime.on` 接上自己的回调：

```lua
local ccb = require("ccb")

ccb.runtime.handler("on_ready", function(event)
    if event and event.new_game then
        ccb.services.message("新世界已就绪，祝你好运！")
    end
end, 1)

ccb.runtime.on("world_ready", "on_ready")
```

- 常见事件名：`world_ready`（世界加载好）、`before_save` / `after_save`（存档前后）、`character_ready`（角色就绪）、`avatar_death`（主角死亡）、`shutdown`（退出）。
- `event.new_game` 为 `true` 时表示刚开新档；读档时为 `false`。

部分事件还能在动作发生前“拦下来”，只要返回 `false` 就会取消原动作：

```lua
ccb.runtime.handler("guard_cbm", function(event)
    -- 可检查 event.data / event.actors / event.participants
    return true -- 改成 return false 就会阻止安装义体
end, 1)

ccb.runtime.on("game:befor_installs_cbm", "guard_cbm")
```

## 2. 在游戏动作前后插代码：`ccb.runtime.hook`

想在制作完成、怪物升级、近战命中等时机插代码，用 `ccb.runtime.hook`。多个 Mod 监听同一个钩子时，`priority` 决定先后顺序：

```lua
local ccb = require("ccb")

ccb.runtime.handler("track_craft", function(payload)
    if not payload then return end
    local n = ccb.state.character.get("crafts_total", 0) + 1
    ccb.state.character.set("crafts_total", n)
end, 1)

-- priority 越大越先执行（默认 0）；相同时按 Mod 加载顺序排队
ccb.runtime.hook("on_craft_result", "track_craft", { priority = 10 })
```

也可以监听怪物进化升级（记得先检查 `is_valid()`）：

```lua
ccb.runtime.handler("watch_upgrade", function(payload)
    if payload and payload.monster and payload.monster:is_valid() then
        ccb.services.message("附近有怪物变得更危险了……")
    end
end, 1)

ccb.runtime.hook("on_monster_upgraded", "watch_upgrade")
```

更多钩子（如 `on_creature_melee_attacked`、`on_mon_death`、`on_game_started`）可在 [Hooks 与事件字典](../api/lua/v1/hooks-reference.md) 按名搜索。

## 3. 和别的 Mod 和平共处：`require("ccb_hooks")`

如果你在做大型内容包，想留扩展口给其他 Mod，或者不想改原 Mod 文件就增强它的功能，就用 `require("ccb_hooks")`（编辑器类型提示在 `data/lua/types/ccb_hooks.d.lua`）。

### 起一个不撞车的名字

钩子名格式固定为 `前缀:类别.动作`（全小写英文、数字和下划线，如 `my_mod:water.purify`）。常见官方/随附 Mod 有固定前缀，其他 Mod 直接用小写 `mod_id`：

| Mod ID | 固定前缀 |
| --- | --- |
| `ccb` | `dda` |
| `mindovermatter` | `mom` |
| `xedra_evolved` | `xedra` |
| `Isolation_Protocol` | `isolation_protocol` |
| `desertpack` | `desert_region` |
| `perk_melee_system` | `perk_melee` |
| `xedra_evolved_innawoods` | `xedrawood` |
| 其他 Mod | 小写后的 `mod_id` |

所有注册动作都要写在 `main.lua`（或它 `require` 的文件）里，确保在游戏锁定钩子列表（`hooks_frozen`）之前完成。

### 3.1 定义一个动作：`hooks.define`

`action` 类型用来“做事”，允许修改游戏状态；`query` 类型用来“问问题”，引擎会禁止它在里面掷骰子、发消息或写存档：

```lua
local hooks = require("ccb_hooks")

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
```

- `id`（必填）：钩子唯一名。
- `kind`（必填）：`"action"`（做事）、`"query"`（只读问答）或 `"event"`（广播通知）。
- `params`：声明参数类型；写成 `{ type = "integer", required = false }` 表示可选参数。
- `when`（可选）：判断当前能不能执行。注意调用 `hooks.call` 时**不会**因为 `when` 返回 `false` 就自动跳过 `run`，方便调用方自己决定分支。

### 3.2 定义广播并监听：`event` + `hooks.on`

`event` 用来向所有关心的 Mod 喊一嗓子，它不需要写 `run` 函数：

```lua
local hooks = require("ccb_hooks")

hooks.define({
    id = "my_mod:water.purified",
    kind = "event",
    params = { actor = "character", amount = "integer" },
})

hooks.on("my_mod:water.purified", function(p)
    -- 按顺序收到广播通知
end)
```

- 调用 `hooks.emit("my_mod:water.purified", { actor = actor, amount = 2 })` 即可同步通知所有监听器。

### 3.3 给现有逻辑包一层：`hooks.wrap`

想在原有功能执行前后顺手加点效果，用 `hooks.wrap`；一定要记得调 `next_fn(p)` 把原逻辑跑完：

```lua
local hooks = require("ccb_hooks")

hooks.wrap("my_mod:water.purify", function(next_fn, p)
    local result = next_fn(p)
    hooks.emit("my_mod:water.purified", { actor = p.actor, amount = result })
    return result
end)
```

- 如果想彻底替换掉原实现（而非包一层），改用 `hooks.override(id, { when = ..., run = ... })`。

### 3.4 调用钩子（支持可选联动）

```lua
local hooks = require("ccb_hooks")

local purified = hooks.call("my_mod:water.purify", { actor = actor, amount = 2 })
local can_purify = hooks.query("my_mod:water.purify", { actor = actor })

-- 目标 Mod 没启用时，加上 optional = true 就不会报错
local bonus = hooks.query("other_mod:water.bonus", { actor = actor }, { optional = true })
```

- 同 Mod 内部调用会自动走本地直连，几乎没有额外开销；最多允许嵌套递归 **64** 层防止死循环。
- 跨 Mod 定时触发用 `hooks.schedule(turns, hook_id, args, opts)` 和 `hooks.every(spec)`（支持 `world` 与 `character` 范围，读档不丢）。
- 在 `hooks_frozen` 之前不能调用 `hooks.call` / `query` / `emit`。

## 4. 两个 Mod 改了同一个钩子怎么办？

所有 `main.lua` 加载完毕、进入世界前（`hooks_frozen`），游戏会统一决定最终生效者：

- 如果 Mod B 依赖 Mod A，自然由 Mod B 接管。
- 如果两个互不依赖的 Mod 同时 `override` 了同一个钩子，游戏会打日志警告，并固定让**后加载的那个**生效，保证每次结果一致。

排查撞车的三种办法：

1. **在代码里查询**：`local info = hooks.provider_info("my_mod:water.purify")`，查看 `owner_mod_id`、`when_owner_mod_id` 和 `run_owner_mod_id`。
2. **进游戏看调试控制台 `Hooks` 标签页**：检查 `Sibling Conflicts`、`Provider Chain`、`Wrappers` 和 `Listeners`。
3. **命令行导出清单**：

```sh
./ccb_headless --list-hooks --json my_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 5. 三个少踩坑的好习惯

- **注册全放 `main.lua` 里**，确保赶在 `hooks_frozen` 之前完成。
- **`query` 和 `action.when` 里只读不写**，不要改存档、发消息或掷骰子。
- **动手前先看 `payload` 和 `is_valid()`**，别默认事件里的对象永远有效。

下一章我们来做 NPC 对话和自定义房间：**[第 5 章：写 NPC 对话与自定义房间](./dialogue-and-mapgen.md)**。
