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
translation_source_fingerprint: b751d1e9f1c4052ab054ae3918d65a92463dd900896d964af72331ccd73c3430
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

这一章给你两种最顺手的“搭便车”方法：

1. **听游戏自带的事件和钩子（`ccb.runtime.on` / `ccb.runtime.hook`）**：比如刚进新世界、刚做完一件物品、怪物刚刚升级的时候，插一段自己的代码进去。
2. **跟别的 Mod 和平共处（`require("ccb_hooks")`）**：当你既想给别的 Mod 留扩展口，又想安全地改写别人的玩法逻辑时，用它最合适。

写代码时随时翻字典：[Hooks 与事件字典](../api/lua/v1/hooks-reference.md) · [运行时与事件](../api/lua/v1/reference/runtime-and-events.md) · [Hook 进阶说明](../api/lua/v1/reference/native-hooks.md)。

## 1. 听游戏自带的事件：`ccb.runtime.on`

最常见的是游戏里“刚刚发生了一件大事”，你只想顺手跟进一下：

```lua
local ccb = require("ccb")

ccb.runtime.handler("on_ready", function(event)
    if event and event.new_game then
        ccb.services.message("新世界已就绪，祝你好运！")
    end
end, 1)

-- 常用时机：
-- world_ready（世界加载好）/ before_save（存档前）/ after_save（存档后）
-- character_ready（角色就绪）/ avatar_death（主角死亡）/ shutdown（退出）
ccb.runtime.on("world_ready", "on_ready")

-- 有些事件还能“拦下来”：返回 false 就会取消游戏原本的动作
ccb.runtime.handler("guard_cbm", function(event)
    -- 可以先看看 event.data / event.actors / event.participants
    return true -- 改成 return false 就能阻止这次安装义体
end, 1)
ccb.runtime.on("game:befor_installs_cbm", "guard_cbm")
```

## 2. 在游戏动作前后插代码：`ccb.runtime.hook`

如果想在制作完成、怪物升级、近战挥刀等时机插代码，用 `ccb.runtime.hook`；多个 Mod 同时听同一个时机时，靠 `priority`（优先级数字）决定谁先跑：

```lua
local ccb = require("ccb")

-- 每次玩家做好一件东西，计数器 +1
ccb.runtime.handler("track_craft", function(payload)
    if not payload then return end
    local n = ccb.state.character.get("crafts_total", 0) + 1
    ccb.state.character.set("crafts_total", n)
end, 1)

-- priority 越大越先执行（默认是 0）；数字一样就按 Mod 加载顺序排队
ccb.runtime.hook("on_craft_result", "track_craft", { priority = 10 })

-- 怪物每次进化升级时也能收到通知
ccb.runtime.handler("watch_upgrade", function(payload)
    if payload and payload.monster and payload.monster:is_valid() then
        ccb.services.message("附近有怪物变得更危险了……")
    end
end, 1)
ccb.runtime.hook("on_monster_upgraded", "watch_upgrade")
```

常见能听的时机还有 `on_creature_melee_attacked`（近战打中时）、`on_mon_death`（怪物倒下时）、`on_game_started`（开新局时）等——完整列表去 [Hooks 与事件字典](../api/lua/v1/hooks-reference.md) 里按名字搜就行。

## 3. 和别的 Mod 和平共处：`require("ccb_hooks")`

如果你在做大型内容包，想留一个“净化水”的按钮让其他 Mod 也能自由加强它，或者想在不改原 Mod 文件的前提下给别人的函数“包一层”，就用纯 Lua 小工具 `require("ccb_hooks")`（编辑器类型提示文件在 `data/lua/types/ccb_hooks.d.lua`）。

### 给自己的钩子起个不撞车的名字

名字格式固定为 `前缀:类别.动作`（全部小写英文、数字和下划线，例如 `my_mod:water.purify`）。几个常见官方/联动 Mod 有固定短前缀，其他 Mod 直接用小写 `mod_id`：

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

### 三种用途一目了然

- **`action`（做事）**：可以改游戏状态。调用 `hooks.call` 时**不会**因为 `when` 返回 `false` 就偷偷跳过，方便调用方自己写 `if/else`。
- **`query`（问问题）**：只看不改！引擎会检查里面有没有偷掷随机数、发消息、写存档或安排任务——保证它纯粹用来“问答案”。
- **`event`（广播通知）**：喊一嗓子，把消息依次告诉所有在听的 Mod；它不需要 `run` 函数。

### 动手写一个：定义、包一层、听广播

所有注册动作都要在游戏把钩子“锁定”（`hooks_frozen` 时刻）之前做完——简单说，**直接写在 `main.lua`（或它 `require` 的文件）里**就肯定来得及：

```lua
local hooks = require("ccb_hooks")

-- 1. 定义一个“净化水”的 action 钩子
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

-- 2. 定义一个“水已经净化好了”的广播 event（不用写 run）
hooks.define({
    id = "my_mod:water.purified",
    kind = "event",
    params = { actor = "character", amount = "integer" },
})

-- 3. 给它包一层：先照常净化，再发一条广播
hooks.wrap("my_mod:water.purify", function(next_fn, p)
    local result = next_fn(p)
    hooks.emit("my_mod:water.purified", { actor = p.actor, amount = result })
    return result
end)

-- 4. 谁想在净化完成后做点事，只要 listen 一下
hooks.on("my_mod:water.purified", function(p)
    -- 按顺序收到通知
end)
```

如果想直接替换掉别的 Mod 的实现，用 `hooks.override(id, { when = ..., run = ... })`。

### 调用它（以及联动 Mod 没开时怎么不报错）

```lua
local hooks = require("ccb_hooks")

local purified = hooks.call("my_mod:water.purify", { actor = actor, amount = 2 })
local can_purify = hooks.query("my_mod:water.purify", { actor = actor })

-- 目标 Mod 是可选联动？加上 optional = true，没启用也不会崩
local bonus = hooks.query("other_mod:water.bonus", { actor = actor }, { optional = true })
```

顺便了解一下两个贴心保护：

- 同一 Mod 内部调用时会自动走直连快通道，几乎没有额外开销；最多允许嵌套递归 **64** 层防止死循环。
- 想延迟或定期调用某个跨 Mod 钩子，直接用 `hooks.schedule(turns, hook_id, args, opts)` 和 `hooks.every(spec)`（支持 `world` 和 `character` 两种范围，读档也不会丢）。

## 4. 两个 Mod 改了同一个钩子怎么办？

游戏会在所有 `main.lua` 加载完、玩家正式进世界之前（`hooks_frozen`）统一排好顺序：

- 如果 Mod B 写了依赖 Mod A，自然由 Mod B 接管；
- 如果两个互不依赖的 Mod 同时用 `override` 改了同一个钩子，游戏会打一条提醒日志，并固定让**排在后面加载的那个**生效，保证每次开游戏结果都一致。

怀疑自己跟别的 Mod 撞车了？三种排查办法任选：

1. **在代码里问一句**：`local info = hooks.provider_info("my_mod:water.purify")`，能直接看到是谁负责 `owner_mod_id`、`when_owner_mod_id`、`run_owner_mod_id`。
2. **进游戏看调试控制台 `Hooks` 标签页**：搜一下名字，一眼看到 `Sibling Conflicts`（撞车警告）、`Provider Chain`（谁覆盖了谁）、`Wrappers` 和 `Listeners`。
3. **在命令行导出一份清单**：

```sh
./ccb_headless --list-hooks --json my_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 5. 三个让自己少踩坑的好习惯

- **注册全放 `main.lua` 里**，别等进了世界才临时注册钩子。
- **`query` 和 `action.when` 里只读不写**——不要改存档、发消息或掷骰子。
- **动手前先看 `payload` 和 `is_valid()`**，别默认事件里的怪物或角色永远还活着。

下一章我们来做最带感的叙事和探索内容：**[第 5 章：写 NPC 对话与自定义房间](./dialogue-and-mapgen.md)**。
