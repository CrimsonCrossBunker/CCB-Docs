---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.native-hooks-migration
title: Cookbook：第三方 Mod 迁移至原生 Hook、类型化规则与公式处理器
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
- data/lua/ccb_hooks.lua
- data/lua/std/task_migrations.lua
- data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
- data/mods/aftershock_exoplanet/jmath.lua
- data/mods/Isolation-Protocol/Player/sorcery.data.lua
- data/mods/immortal_path/magic/realms.data.lua
- data/mods/TEST_DATA/widgets.data.lua
source_symbols:
- task_migrations
- hooks.define
source_queries:
- migrate_task_handler
- ccb_hooks
source_fingerprint: eb29b9cabc2062eba6486621539ae26627d75bab8931ba584b5451c191133483
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 17be2481000b4897b7192e5201413e33013ad6f06bc1804509629b6183330f02
prerequisites:
- api.lua.v1.reference.native-hooks
- api.lua.v1.reference.declarative-dialogue
- api.lua.platform-v1.cookbook.hooks-state-and-coop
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/native-hooks-migration/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/native-hooks-migration/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/native-hooks-migration/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/native-hooks-migration/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua
- path: data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
- path: data/mods/aftershock_exoplanet/jmath.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/aftershock_exoplanet/jmath.lua
- path: data/mods/Isolation-Protocol/Player/sorcery.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Isolation-Protocol/Player/sorcery.data.lua
- path: data/mods/immortal_path/magic/realms.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/immortal_path/magic/realms.data.lua
- path: data/mods/TEST_DATA/widgets.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/TEST_DATA/widgets.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.native-hooks-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.native-hooks-migration%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 将 Mod 迁移到跨 Mod 钩子与类型化规则（实战手册）

当你把一个大型 Mod 改造成纯 Lua 写法时，最常见的需求不是“从零写一个新物品”，而是：给别的 Mod 留可扩展入口、不互相覆盖地修改原版逻辑、把旧 JSON 条件和数学公式迁到 Lua，以及兼容旧存档里排队中的定时任务。

本手册直接按 **7 个常见任务**组织，每段代码都短小聚焦，按需取用即可。

---

## 1. 定义跨 Mod 扩展点并安全调用

以前 Mod 之间常靠 `"EOC_..."` 字符串互调。现在统一在 `main.lua` 启动期（引擎锁定钩子前）用 `hooks.define` 声明一个带参数类型的钩子，其他 Mod 就能直接调用或可选联动：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:needs.reset_dream_counter",
    kind = "action",
    params = { actor = "creature?" },
    run = function(_)
        ccb.services.variables.set_global("dream_counter", 0)
        return true
    end,
}
```

调用其他可选联动 Mod 的钩子时，加上 `{ optional = true }`，这样玩家没装联动包也不会报错：

```lua
local hooks = require("ccb_hooks")

hooks.schedule(1, "my_mod:needs.reset_dream_counter")

hooks.call("other_mod:compat.on_tick", { actor = actor }, { optional = true })
if hooks.query("other_mod:compat.can_activate", { actor = actor }, { optional = true }) then
    -- 仅当对方 Mod 注册了这个钩子并返回 true 时执行
end
```

- **`id` 命名**：推荐 `<你的前缀>:<分类>.<动作名>`。
- **`kind`**：`'action'`（可执行动作）、`'query'`（纯查询，禁止改状态或发消息）或 `'event'`（广播事件）。
- **`{ optional = true }`**：没有提供方时静默返回 `nil` / `false`。

---

## 2. 给已有钩子包一层，不覆盖别的 Mod（`wrap`）

多个 Mod 都想修改同一条规则时，优先用 **`hooks.wrap`** 而不是 `hooks.override`。这样大家能层层叠加，不会谁后加载就把谁顶掉：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

hooks.wrap("dda:portal_storm.condition_flag_portal_proof", function(next_fn, p)
    if next_fn(p) ~= true then return false end
    local flag = std_var.safe_id("json_flag", "MAGICAL_MIND_PROTECTION")
    if p and p.actor and flag then
        local r = ccb.services.characters.has_flag(p.actor, flag)
        if r.ok and r.value == true then return false end
    end
    return true
end)
```

- **`next_fn(p)`**：调用上一层（或原版）的钩子逻辑；你想在原逻辑前面拦截，就先判断再决定要不要调 `next_fn(p)`。
- **`std_var.safe_id(kind, id)`**：安全构造 `GameId`，遇到不存在的可选 ID 时返回 `nil` 而不是抛错。

---

## 3. 编写纯查询钩子（`kind = "query"`）

`"query"` 钩子和 `"action"` 的 `when` 条件都必须是**无副作用的纯查询**——如果里面误写了随机数、发消息、改变量或排程任务，引擎会直接拦截报错：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

hooks.define {
    id = "my_mod:mind.has_mind",
    kind = "query",
    params = { actor = "creature?", target = "creature?" },
    run = function(p)
        local who = p.target or p.actor
        if not who then return false end
        local flag = std_var.safe_id("json_flag", "HAS_MIND")
        local r = flag and ccb.services.characters.has_flag(who, flag)
        return r ~= nil and r.ok and r.value == true
    end,
}
```

- **什么时候用 `query`**：判断“能不能施放”、“有没有心灵”、“是不是免疫”等只读场景；检查时用 `hooks.query(id, p)`。

---

## 4. 把活体角色和坐标直接交给定时钩子

用 `hooks.schedule` 调度延迟钩子时，**直接把 `actor` / `target` 句柄和 `TripointCoord` 放进参数表即可**——引擎会自动在存档时只存稳定编号，读档触发时还原成完整类型：

```lua
local hooks = require("ccb_hooks")

hooks.schedule(travel_turns, "my_mod:travel.arrive", {
    actor = actor_handle,       -- 自动绑定为角色作用域，触发时还原为 p.actor
    target = npc_handle,        -- 自动记录参与者，触发时还原为 p.target
    destination = dest_tripoint -- TripointCoord 原样无损保留
})
```

定义端在 `params` 里写明类型即可：

```lua
hooks.define {
    id = "my_mod:travel.arrive",
    kind = "action",
    params = { actor = "character?", target = "creature?", destination = "tripoint?" },
    run = function(p)
        -- p.actor、p.target 和 p.destination 可直接使用
        return true
    end,
}
```

- **避坑**：不要自己把坐标拼成 `"x,y,z"` 字符串，也不要手动把角色 ID 塞进全局表。

---

## 5. 把旧 JSON 对话与界面条件改成声明式规则

在 `*.data.lua` 文件中，可以用 `dialogue_predicates`、`dialogue_actions` 和 `widget_conditions` 直接写出类型安全的对话条件与状态栏控件：

### 5.1 静态对话条件与动作（`*.data.lua`）

```lua
local ccb = require("ccb")
local p, a = ccb.content.dialogue_predicates, ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_GUARD", line = ccb.content.text("说明你的来意。"),
    replies = {
        {
            text = ccb.content.text("我带了补给过来。"),
            when = p.all { p.has_mission("MY_SUPPLY"), p.has_item("speaker", "my_crate") },
            actions = {
                a.remove_items("speaker", "my_crate"),
                a.finish_mission("MY_SUPPLY", { success = true }),
                a.notify_player(ccb.content.text("补给已签收。"), "good"),
            },
            next_topic = "TALK_DONE",
        },
    },
}
```

### 5.2 状态栏控件条件（`*.data.lua`）

```lua
local ccb = require("ccb")
local p, wc = ccb.content.dialogue_predicates, ccb.content.widget_conditions

ccb.content.define_widget {
    id = "my_thirst_widget", style = "text", separator = ": ", label = ccb.content.text("口渴"),
    clauses = {
        {
            id = "dehydrated", text = ccb.content.text("缺水"), color = "light_red",
            when = p.all { wc.compare("thirst", ">", 240), wc.compare("thirst", "<=", 520) },
        },
        {
            id = "day_sight", text = ccb.content.text("清晰"), color = "yellow",
            when = p.all { p.actor_state("speaker", "can_see"), p.conversation_state("daylight") },
        },
    },
}
```

- 更复杂的自定义读数（`variable = "custom", custom_handler = "..."`），在 `main.lua` 注册一个 `ccb.runtime.handler` 即可。

---

## 6. 把旧数学公式改成普通 Lua 函数

旧版里写在 JSON 中的公式对象不再需要：内部复用直接写成普通 Lua 模块函数；法术或魔法体系需要调用的公式，注册成 `ccb.runtime.handler` 再填 ID 即可：

```lua
local ccb = require("ccb")
local MAX_INT32 = 2147483647

local function exp_for_level(level)
    local l = math.max(0, tonumber(level) or 0)
    return 86 * l * (l + 1)
end

ccb.runtime.handler("my_realm_exp_for_level", function(ctx)
    local level = (type(ctx) == "table" and (ctx.level or ctx.input)) or 0
    return math.min(MAX_INT32, math.max(0, exp_for_level(level)))
end)

ccb.content.define_spell {
    id = "my_qi_refining",
    exp_for_level_formula = "my_realm_exp_for_level",
}
```

- **返回值范围限制**：`failure_chance_formula` 必须返回 `[0.0, 1.0]` 内的有限数字；`get_level_formula`、`exp_for_level_formula` 与 `casting_xp_formula` 必须返回 `[0, 2147483647]` 内的有限整数值。

---

## 7. 周期任务（`hooks.every`）与旧存档任务迁移

### 7.1 用 `hooks.every` 替代老旧周期循环

保留 `start_key`、`deact_key` 和 `legacy_due_key`，旧存档读档时就会接上原来的冷却进度，不会重复启动：

```lua
local hooks = require("ccb_hooks")

hooks.every {
    id = "my_mod:ambient.omen_tick",
    scope = "world",
    interval = 1800,
    start_key = "eoc_glob_started:EOC_MY_OMEN",
    deact_key = "eoc_deact:EOC_MY_OMEN",
}

hooks.every {
    id = "my_mod:aura.character_pulse",
    scope = "character",
    interval = 60,
    deact_key = "eoc_deact:EOC_MY_PULSE",
    legacy_due_key = "__ccb_recurring_1234567890",
}
```

- **`avatar_only`（可选）**：角色作用域默认仅对主角生效（**默认 `true`**）；想对全部角色运行请显式写 `avatar_only = false`。

### 7.2 读档时自动改写或静默清理旧任务

在 `migrations/task_handlers.lua`（记得在 `main.lua` 里 `require` 它）使用 `std.task_migrations`，把老存档里还没到期的旧任务重写成新钩子，或静默删掉已废弃的任务：

```lua
local tm = require("std.task_migrations")

tm.migrate_task("my_mod", "eoc:EOC_OLD_TASK", "my_mod:domain.new_hook", {
    owner = "my_mod",
    map_args = function(args)
        return { pos = tm.parse_tripoint_if_string(args.pos), power = tonumber(args.power) or 1 }
    end,
})

tm.migrate_world_every("my_mod", "eoc_glob:EOC_MY_OMEN", "my_mod:ambient.omen_tick", nil, "my_mod")

tm.retire_tasks({ { "my_mod", "eoc:EOC_REMOVED_FEATURE" } })
```

### 7.3 排程前避免重复添加同一个角色任务

在 `character_ready` 等可能多次触发的事件里，先查一下 `ccb.tasks.list("__ccb_hook_task", "character", 1024).items` 有没有同 `hook_id` 的任务，确认没有再调用 `hooks.schedule`：

```lua
local function has_hook_task(character, hook_id)
    local page = ccb.tasks.list("__ccb_hook_task", "character", 1024)
    local items = type(page) == "table" and page.items or {}
    local loc = type(character.locator) == "function" and character:locator() or character.locator
    local want_id = type(loc) == "table" and loc.stable_id or nil
    for i = 1, #items do
        local e = items[i]
        if type(e.payload) == "table" and e.payload.hook_id == hook_id
            and (want_id == nil or e.actor_character_id == want_id) then
            return true
        end
    end
    return false
end
```

- **底层清理单条**：如果不想用封装函数，也可以直接调用 `ccb.runtime.migrate_task_handler(old_owner, old_handler, nil)` 静默移除旧任务。

> **继续查参数**：`ccb_hooks` 和 `std.*` 工具全表见 [跨 Mod 钩子与工具参考](../reference/native-hooks.md)；声明式对话谓词和动作全表见 [声明式对话与界面条件参考](../reference/declarative-dialogue.md)。
