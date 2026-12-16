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
verified_commit: 6fcb4dc9389451a22f23a1322134ce9b4a416300
verified_at: '2026-12-16'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d5e58d6ecabd12b4b30ea91ec1440ffd6ee5bf8da4b90726be8fa6796c607abf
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/6fcb4dc9389451a22f23a1322134ce9b4a416300
source_urls:
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/ccb_hooks.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/std/task_migrations.lua
- path: data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
- path: data/mods/aftershock_exoplanet/jmath.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/aftershock_exoplanet/jmath.lua
- path: data/mods/Isolation-Protocol/Player/sorcery.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/Isolation-Protocol/Player/sorcery.data.lua
- path: data/mods/immortal_path/magic/realms.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/immortal_path/magic/realms.data.lua
- path: data/mods/TEST_DATA/widgets.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/mods/TEST_DATA/widgets.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.native-hooks-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.native-hooks-migration%0ALanguage%3A+zh_CN%0AVerified+commit%3A+6fcb4dc9389451a22f23a1322134ce9b4a416300%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook：将 Mod 迁移至原生 Hook、类型化规则与公式处理器

本指南面向第三方 Mod 作者，系统介绍如何将旧版 EOC 逻辑、JSON 对话/Widget 条件、`jmath` 数学表达式以及既有存档定时任务全面迁移到纯 Lua-first Platform v1（`require("ccb")` 与 `require("ccb_hooks")`）。

## 1. 用 `ccb_hooks` 替代 EOC 字符串调用

旧版 Mod 常通过 `"EOC_..."` 或 `"eoc:..."` 字符串分发行为。在 Platform v1 中，跨 Mod 扩展点统一在 `main.lua` 启动阶段、先于 `hooks_frozen` 屏障注册规范 Hook ID：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.define {
    id = "dda:character_needs.reset_dream_counter",
    kind = "action",
    params = { actor = "creature?" },
    run = function(_)
        ccb.services.variables.set_global("dream_counter", 0)
        return true
    end,
}
```

任意已加载 Mod 均可直接触发或调度该 Hook；调用可选联动 Mod 提供的 Hook 时可传入 `{ optional = true }`：

```lua
local hooks = require("ccb_hooks")

hooks.schedule(1, "dda:character_needs.reset_dream_counter")

-- 在 hooks_frozen 之后安全调用可选扩展 Hook（无提供方时返回 nil / false；
-- 下方 `my_mod:` 仅为第三方 Mod 占位前缀示例）：
hooks.call("my_mod:compat.on_tick", { actor = actor }, { optional = true })
if hooks.query("my_mod:compat.can_activate", { actor = actor }, { optional = true }) then
    -- 仅当可选联动包注册了该 Hook 时执行
end
```

对于附着在游戏内容对象上的领域回调（`define_spell` 的 `impact_handler` / `:lua_impact`、`Terrain:on_examine` / `Furniture:on_examine`、`Item:on_use` / `on_tick` / `on_consume`、`AddictionType:tick_policy`、`VehiclePart.on_activate`、`OvermapTerrain.{on_entry, on_exit}` 与 `Snippet` `on_examine`），应在 `main.lua` 或被 `require` 的模块中注册命名 `ccb.runtime.handler`，并在需要开放给下游 Mod 扩展时转调 `hooks.call`。

## 2. `hooks.schedule` Option A 句柄提升与无损坐标传递

直接向 `hooks.schedule` 的 `args` 传入活体 `actor` / `target` 句柄与原生 `TripointCoord` 坐标，切勿序列化坐标或拼接字符串：

```lua
hooks.schedule(travel_turns, "dda:refugee_factions.nunez_travel_to_tacoma", {
    actor = actor_handle,                  -- 自动提升至 opts.actor 并在触发时还原为 p.actor
    target = npc_handle,                   -- 自动提升至 opts.participants.target 并还原为 p.target
    refcenter_nunez_departure = dep_pos,   -- TripointCoord 原样保留于 args 中
    tacoma_nunez_trailer_arrive = arr_pos, -- TripointCoord 原样保留于 args 中
})
```

并在定义端 Schema 中声明：

```lua
hooks.define {
    id = "dda:refugee_factions.nunez_travel_to_tacoma",
    kind = "action",
    params = {
        actor = "character?",
        target = "creature?",
        refcenter_nunez_departure = "tripoint|string?",
        tacoma_nunez_trailer_arrive = "tripoint|string?",
    },
    run = function(p)
        -- p.actor、p.target 及两个 TripointCoord 均保持完整类型
        return true
    end,
}
```

## 3. 使用 `wrap`、局部 `override` 与纯查询 `hooks.query`

多 Mod 叠加调整数值或逻辑时优先使用 `hooks.wrap` 避免互相覆盖：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

-- 包裹 DDA 真实查询 Hook（`data/mods/dda/logic/portal_storm_core.lua`）；
-- MindOverMatter 与 Xedra_Evolved 均通过 wrap 叠加免疫判定而不互相覆盖：
hooks.wrap("dda:portal_storm.condition_flag_portal_proof", function(next_fn, p)
    if next_fn(p) ~= true then
        return false
    end
    local actor = p and p.actor or nil
    local flag = std_var.safe_id("json_flag", "MAGICAL_MIND_PROTECTION")
    if actor and flag then
        local r = ccb.services.characters.has_flag(actor, flag)
        if r.ok and r.value == true then
            return false
        end
    end
    return true
end)
```

`"query"` Hook 与 `"action"` 的 `when` 谓词必须保持纯函数（`purity_guard` 会拦截随机数、玩家消息、变量/持久状态写入与 `hooks.schedule`）：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

-- MindOverMatter 真实纯查询 Hook（`data/mods/MindOverMatter/logic/telepathy.lua`）：
hooks.define {
    id = "mom:telepathy.has_mind",
    kind = "query",
    params = { actor = "creature?", target = "creature?" },
    run = function(p)
        local who = p.target or p.actor
        if not who then
            return false
        end
        local immune_flag = std_var.safe_id("json_flag", "TEEP_IMMUNE")
        local immune_eff = std_var.safe_id("effect", "eff_monster_immune_to_telepathy")
        local flag_r = immune_flag and ccb.services.characters.has_flag(who, immune_flag)
        local eff_r = immune_eff and ccb.services.effects.has(who, immune_eff)
        if (flag_r and flag_r.ok and flag_r.value) or (eff_r and eff_r.ok and eff_r.value) then
            return false
        end
        local has_mind = std_var.safe_id("json_flag", "HAS_MIND")
        local mind_r = has_mind and ccb.services.characters.has_flag(who, has_mind)
        return mind_r ~= nil and mind_r.ok and mind_r.value == true
    end,
}
```

## 4. 迁移旧版对话与 Widget 条件/动作规则

在 `*.data.lua` 中使用类型化声明 API（`dialogue_predicates.*`、`dialogue_actions.*`、`widget_conditions.{compare, test}`）或命名 `ccb.runtime.handler` 回调，全面取代 JSON 中的 `"condition"`、`"effect"`、`"math"` 与 `"roll_contested"`：

**对话话题与任务规则（`*.data.lua`）：**

```lua
local ccb = require("ccb")
local p = ccb.content.dialogue_predicates
local a = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_EXAMPLE_GUARD",
    line = ccb.content.text("说明你的来意。"),
    replies = {
        {
            text = ccb.content.text("我带了补给物资过来。"),
            when = p.all {
                p.has_mission("EXAMPLE_SUPPLY_MISSION"),
                p.has_item("speaker", "example_crate"),
            },
            actions = {
                a.remove_items("speaker", "example_crate"),
                a.finish_mission("EXAMPLE_SUPPLY_MISSION", { success = true }),
                a.notify_player(ccb.content.text("补给已签收。"), "good"),
            },
            next_topic = "TALK_DONE",
        },
    },
}
```

**Widget 条件与自定义读数（`*.data.lua` + `ccb.runtime.handler`）：**

```lua
local ccb = require("ccb")
local p = ccb.content.dialogue_predicates
local wc = ccb.content.widget_conditions

ccb.content.define_widget {
    id = "example_thirst_widget",
    style = "text",
    separator = ": ",
    label = ccb.content.text("THIRST"),
    clauses = {
        {
            id = "dehydrated",
            text = ccb.content.text("Dehydrated"),
            color = "light_red",
            when = p.all { wc.compare("thirst", ">", 240), wc.compare("thirst", "<=", 520) },
        },
        {
            id = "day_sight",
            text = ccb.content.text("Clear"),
            color = "yellow",
            when = p.all { p.actor_state("speaker", "can_see"), p.conversation_state("daylight") },
        },
    },
}
```

对于 `technique.when`、`monster_attack.when`、`faction` / `shopkeeper_*` 的 `condition_handler`、`mutation:reflex` 以及自定义 Widget（`variable = "custom", custom_handler = "..."`），请在 `main.lua` 或由其加载的模块中注册 `ccb.runtime.handler` 并在数据定义中填写处理器 ID。

## 5. 将 `jmath` / `MathFunction` 迁移为纯 Lua 函数与公式处理器

移除所有 `MathFunction` 定义：内部复用的数学式改写为普通 Lua 模块函数；被法术或魔法体系调用的公式则通过 `ccb.runtime.handler` 注册并绑定：

```lua
local ccb = require("ccb")
local M = {}

local MAX_INT32 = 2147483647

function M.realm_exp_for_level(level)
    local l = math.max(0, tonumber(level) or 0)
    return 86 * l * (l + 1)
end

function M.realm_get_level(experience)
    local exp = math.max(0, tonumber(experience) or 0)
    return math.max(0, math.floor((-86 + math.sqrt(7396 + 344 * exp)) / 172))
end

ccb.runtime.handler("immortal_path_realm_exp_for_level", function(ctx)
    local level = (type(ctx) == "table" and (ctx.level or ctx.input)) or 0
    return math.min(MAX_INT32, math.max(0, M.realm_exp_for_level(level)))
end)

ccb.runtime.handler("immortal_path_realm_get_level", function(ctx)
    local exp = (type(ctx) == "table" and (ctx.experience or ctx.input)) or 0
    return math.min(MAX_INT32, math.max(0, M.realm_get_level(exp)))
end)

return M
```

> **值域约束**：`failure_chance_formula` 必须返回位于 `[0.0, 1.0]` 的有限数字；`get_level_formula`、`exp_for_level_formula` 与 `casting_xp_formula` 必须返回位于 `[0, INT_MAX]` 的有限数字。

在 `define_magic_type` 或 `define_spell` 中直接引用处理器 ID：

```lua
ccb.content.define_spell {
    id = "realm_qi_refining",
    -- ...
    get_level_formula = "immortal_path_realm_get_level",
    exp_for_level_formula = "immortal_path_realm_exp_for_level",
}
```

## 6. 周期任务（`hooks.every`）与旧存档任务迁移

使用 `hooks.every` 替代旧版 `eoc_glob:*` / `eoc_rec:*` 周期循环，并保留 `start_key`、`deact_key` 与 `legacy_due_key`，以确保旧存档读档后维持原有冷却进度与一次性激活状态：

```lua
-- 第三方 Mod 占位前缀（`my_mod:`）周期任务示例：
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

在 `data/mods/<mod>/migrations/task_handlers.lua`（由 `main.lua` 加载）中使用 `std.task_migrations`（或直接调用 `ccb.runtime.migrate_task_handler`）注册旧档定时任务重写与静默退役规则：

```lua
local ccb = require("ccb")
local task_migrations = require("std.task_migrations")

-- 将旧存档 EOC 延时任务重写为指向 Hook ID 的 __ccb_hook_task
task_migrations.migrate_task("my_mod", "eoc:EOC_OLD_TASK", "my_mod:domain.new_hook", {
    owner = "my_mod",
    map_args = function(args)
        return {
            pos = task_migrations.parse_tripoint_if_string(args.pos),
            power = tonumber(args.power) or 1,
        }
    end,
})

-- 将旧世界级周期任务重写为带有 __ccb_every_tick = true 的 Hook 周期任务
task_migrations.migrate_world_every(
    "my_mod",
    "eoc_glob:EOC_MY_OMEN",
    "my_mod:ambient.omen_tick",
    nil,
    "my_mod"
)

-- 静默退役已废弃的旧任务处理器，避免读档时弹出警告提示
task_migrations.retire_tasks({
    { "my_mod", "eoc:EOC_REMOVED_FEATURE" },
})

-- 也可直接调用底层运行时接口实现静默退役：
ccb.runtime.migrate_task_handler("my_mod", "eoc:EOC_ANOTHER_REMOVED_TASK", nil)
```

## 7. 独立过程式事件与定时任务的 Hook 化（L5）

将 Mod 中独立的事件监听（`ccb.runtime.on` / `ccb.runtime.hook`）与延时任务（`ccb.tasks.after*`）迁移到 `ccb_hooks` 时，遵循以下三步：

1. **定义带 Schema 的 Hook 并保留薄运行时适配层**：
   将核心过程封装进 `hooks.define`（提供显式 `params` Schema），引擎事件回调仅作为薄适配层转调 `hooks.call`：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

-- innawood 真实 Hook，包裹 DDA 传送门风暴强化步骤（data/mods/innawood/portal_storm_strength.lua）：
hooks.define {
    id = "innawood:portal_storm.worsen",
    kind = "action",
    params = { actor = "character?" },
    run = function()
        -- 自定义风暴强化逻辑
        return true
    end,
}

-- 对共享 dda:portal_storm.* Hook 使用 hooks.wrap（而非 hooks.override），
-- 确保兄弟 Mod 组合加载时零冲突警告：
hooks.wrap("dda:portal_storm.worsen", function(_, p)
    return hooks.call("innawood:portal_storm.worsen", { actor = p and p.actor or nil })
end)
```

2. **将延时任务改用 `hooks.schedule`，并通过 `ccb.tasks.list` 去重**：
   直接向 `hooks.schedule` 传入 `{ actor = character, ... }`（Option A 会自动将 `actor` 提升至 `opts.actor` 并选中 `scope = "character"`）。在 `character_ready` 中检查某角色定时任务是否已排程时，遍历 `ccb.tasks.list("__ccb_hook_task", "character", 1024).items`：

```lua
local function has_scheduled_hook(character, hook_id)
    local page = ccb.tasks.list("__ccb_hook_task", "character", 1024)
    local items = type(page) == "table" and page.items or nil
    if type(items) ~= "table" then
        return false
    end
    local loc = character and character.locator
    if type(loc) == "function" then
        loc = character:locator()
    end
    local want_id = type(loc) == "table" and loc.stable_id or nil
    for i = 1, #items do
        local entry = items[i]
        local payload = entry and entry.payload
        if type(payload) == "table" and payload.hook_id == hook_id
            and (want_id == nil or entry.actor_character_id == want_id) then
            return true
        end
    end
    return false
end

if not has_scheduled_hook(character, "innawood:portal_storm.milder_storms_due") then
    hooks.schedule(1, "innawood:portal_storm.milder_storms_due", { actor = character })
end
```

3. **在 `migrations/task_handlers.lua` 中注册存档任务迁移**：
   将每一个被替换的 `ccb.tasks.after*` 处理器名按 Mod 精确运行时 `mod_id`（`dda` 为 `"ccb"`、`innawood` 为 `"innawood"` 等）映射到新的 Hook ID，并确保 `main.lua` 执行了 `require("migrations.task_handlers")`：

```lua
local task_migrations = require("std.task_migrations")

-- 真实 L5 迁移（data/mods/dda/migrations/task_handlers.lua，属主 "ccb"）：
task_migrations.migrate_task("ccb", "portal_storm_end_due", "dda:portal_storm.end_due")
task_migrations.migrate_task("ccb", "lixa_unfold_hallway", "dda:lixa_hallway.unfold_hallway")
task_migrations.migrate_task("ccb", "finish_isherwood_wall", "dda:mission_construction.finish_isherwood_wall")

-- 真实非 dda L5 迁移（data/mods/innawood/migrations/task_handlers.lua，属主 "innawood"）：
task_migrations.migrate_task("innawood", "innawood_milder_portal_storms_due", "innawood:portal_storm.milder_storms_due")
```
