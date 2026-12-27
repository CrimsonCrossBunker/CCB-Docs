---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.cheatsheet
title: Mod API 快速速查表（Cheatsheet）
language: zh_CN
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- PlatformCanvasContext
- CcbSpaceApi
source_queries:
- require("ccb_hooks")
source_fingerprint: 3a3e74c01b5a23fefc835f487f9928b20b93bca76f3cc6cc16a07ed3f3a356b4
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b5844e703f5c3ad360c5eeacc8f9694be4d84cdbdc86215492679a464fb729c8
prerequisites:
- api.lua.v1.index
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.cheatsheet%29%3A+&body=Document+ID%3A+api.lua.v1.cheatsheet%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod API 快速速查表（Cheatsheet）

一页掌握 **Lua Platform v1**（`require("ccb")`）与 **Native Hook SDK**（`require("ccb_hooks")`）最常用的签名与惯用法。所有签名均核验自 CCB 提交 `190733344837853438b0954ab27d54926f060802`。

> 返回 [Mod API 字典首页](index.md) · [完整类与 A–Z 索引](reference/class-index.md) · [Hooks 与事件字典](hooks-reference.md) · [渐进式教程](../../../mods/index.md)

<a id="entrypoint-and-mod-lua"></a>

## 1. 入口与 `mod.lua`

```lua
-- mod.lua（可选）
local ccb = require("ccb")
return ccb.ModDefinition {
    id = "my_mod",
    name = ccb.content.text("My Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
}
```

```lua
-- main.lua（必需）
local ccb = require("ccb")
assert(ccb.platform_version == 1)
```

- **唯一全局契约：** `require("ccb")`（无全局 `game.*` 表，无 `modinfo.json`）。
- **核心命名空间：** `ccb.content` · `ccb.runtime` · `ccb.services` · `ccb.dialogue` · `ccb.state` · `ccb.tasks` · `ccb.presentation`。
- 详情：[入口与核心类型](reference/entrypoint-and-core.md)。

<a id="content-builders-and-data-lua"></a>

## 2. 内容定义：`.data.lua` vs `main.lua` 构建器

| 阶段 | 推荐接口 | 常见数量 |
| --- | --- | --- |
| `*.data.lua`（共享有序静态 VM） | `ccb.content.define_*` | **70** 个（`define_item`、`define_monster`、`define_magic_type`、`define_dialogue_topic`…） |
| `main.lua`（事务化 Builder） | `ccb.content.Item { ... }`、`Spell`、`Recipe`、`Monster`… | **159** 个构造器 |
| 修补已有内容 | `ccb.content.edit_*`（如 `edit_item`、`edit_martial_art`） | **121** 个 |
| 更新或插入 | `ccb.content.upsert_*`（如 `upsert_item`、`upsert_spell`） | **10** 个 |
| 本地化辅助 | `ccb.content.text(text, context?)` · `plural_text(singular, plural, context?)` · `text_without_extraction(singular, plural?, context?)` · `gendered_line(text, participants)` | — |

详情：[内容定义与构建器](reference/content.md) · [声明式内容教程](../../../mods/content-data-lua.md)。

<a id="ccbresult-and-gamehandle"></a>

## 3. `GameHandle`、混合返回值与 `CcbResult`

```lua
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

-- 1) 标准 CcbResult 信封（绝大多数实体变更/查询）
local snap = ccb.services.characters.snapshot(avatar)
if not snap.ok then return end

-- 2) 混合失败封闭查询（nearby / visible_monsters）：成功返回裸表，仅错误时返回 ok == false！
local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
if page.ok == false then return end
for _, entry in ipairs(page.items) do
    -- entry.handle, entry.snapshot
end
```

详情：[领域服务校准与返回值契约](reference/services-contracts.md)。

<a id="services-quick-reference"></a>

## 4. 高频 `ccb.services.*` 速查

| 领域 | 常用调用签名 | 字典直达 |
| --- | --- | --- |
| 句柄与消息 | `services.handles.avatar()` · `services.message(msg)` · `services.turn()` | [services.md](reference/services.md) |
| 角色/生物 | `services.characters.snapshot(ch)` · `services.creatures.nearby(obs, opts?)` | [services.md](reference/services.md) |
| 效果与痛感 | `services.effects.{add,has,get,remove,remove_with_pain_delta}` · `services.needs.{get,modify,modify_pain,get_base_pain,set_base_pain,modify_base_pain,relieve_pain}` | [services.md#ccbeffectsapi](reference/services.md#ccbeffectsapi) |
| 伤口与热快照 | `services.wounds.{snapshot,add,remove,count,remove_all_parts,save_thermal_snapshot,restore_thermal_snapshot,record_last_damage,revert_last_damage}` | [services.md#ccbplatformwoundsapi](reference/services.md#ccbplatformwoundsapi) |
| 世界/大地图/刷怪 | `services.world.{bounds,has_line_of_sight,items_nearby,vehicles}` · `services.overmap.{closest,search}` · `services.spawns.{monster_configured,monster_from_group}` | [services.md](reference/services.md) |
| 轨道与大气模型 | `services.space.{propagate,moon_ephemeris,recenter,plan_lunar_transfer,observe,next_pass,line_of_sight,sunlit,radiation}` · `services.environment_models.{ionosphere,troposphere,near_earth_orbit}` | [services.md#ccbspaceapi](reference/services.md#ccbspaceapi) |
| 坐标/时间/单位 | `services.coords.{point,tripoint,line,rectangle,box}` · `services.time.{snapshot,calendar,advance}` · `services.units.new(...)` | [services.md](reference/services.md) |
| 文本扩展 | `services.text.expand_for(text, speaker, interlocutor, item_id, context, fallback_to_avatar)` | [services.md](reference/services.md) |

> `ccb.services` 共暴露 **68** 个子服务与 **22** 个顶层快捷方法；全表见 [领域服务接口](reference/services.md)。

<a id="state-and-tasks"></a>

## 5. 持久化状态 `ccb.state` 与定时任务 `ccb.tasks`

```lua
-- 作用域键值存储（支持标量、TripointCoord、services.types.null 与稠密数组；禁存 GameHandle）
ccb.state.world.set("my_mod.counter", 1)
local n = ccb.state.world.get("my_mod.counter", 0)
ccb.state.character.set("visited", true)
local page = ccb.state.character.keys(nil, 50)

-- 持久定时任务（跨存档恢复）
local task_id = ccb.tasks.after(10, "my_handler", { step = 1 }, 1, "character", avatar)
ccb.tasks.cancel(task_id)
```

- 其余 `ccb.tasks` 方法：`after_character_turn` · `has_character_turn` · `after_avatar_turn` · `ensure_avatar_turn` · `has_avatar_turn` · `every` · `get` · `list` · `next`。
- 详情：[状态、任务与界面表现](reference/state-tasks-presentation.md)。

<a id="presentation-and-canvas"></a>

## 6. 非阻塞 UI 与 Canvas 键鼠输入 `ccb.presentation`

```lua
local choice = ccb.presentation.choose("选择行动", {
    { id = "yes", label = "继续" },
    { id = "no", label = "取消" },
})
local text = ccb.presentation.input_text("输入名称", {})
local ok = ccb.presentation.confirm("确认执行？")
ccb.presentation.notice("完成")

-- 交互式画布（新增键盘/鼠标轮询）
ccb.presentation.canvas({ title = "Demo", width = 320, height = 200 }, function(ctx)
    if ctx:key_pressed("escape") then ctx:close() return end
    local mouse = ctx:mouse()
    ctx:rect(0, 0, 320, 200, 16, 20, 28, 255)
    ctx:text(12, 12, string.format("mouse: %d,%d", mouse.x, mouse.y), 255, 255, 255, 255)
    if ctx:button("close", "关闭", 12, 48, 80, 28, false) then ctx:close() end
end)
```

- `PlatformCanvasContext` 完整方法：`:is_open()` · `:close()` · `:key_down(key)` · `:key_pressed(key)` · `:mouse()` · `:rect(...)` · `:text(...)` · `:sprite(...)` · `:button(...)`。
- 详情：[状态、任务与界面表现](reference/state-tasks-presentation.md#platformcanvascontext)。

<a id="dialogue"></a>

## 7. 对话：`ccb.dialogue` 与声明式 `define_dialogue_topic`

- **运行时回调对话：** `ccb.dialogue.register_topic(descriptor)` · `ccb.dialogue.extend_topic(descriptor)` · `ccb.dialogue.limits()`。
- **有序声明式对话（`.data.lua`）：** `ccb.content.define_dialogue_topic(options)` + `ccb.content.dialogue_predicates.*`（18 个）+ `ccb.content.dialogue_actions.*`（24 个）。
- 详情：[NPC 对话系统](reference/dialogue.md) · [声明式对话与 Widget 参考](reference/declarative-dialogue.md)。

<a id="native-hooks-and-std"></a>

## 8. 原生 Hook SDK（`require("ccb_hooks")`）与 `std.*`

```lua
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:sample.greet",
    kind = "action", -- "action" | "query" | "event"
    params = { actor = "character?" },
    run = function(p)
        ccb.services.message("Hello from hook!")
    end,
}
hooks.wrap("my_mod:sample.greet", function(next_fn, p)
    return next_fn(p)
end)
-- hooks_frozen 之后调用：
hooks.call("my_mod:sample.greet", { actor = avatar }, { optional = true })
hooks.schedule(5, "my_mod:sample.greet", { actor = avatar })
```

- **引擎钩子（62 个）：** `ccb.runtime.hook("on_craft_result", "my_handler")` / `ccb.runtime.on("world_ready", "my_handler")`。
- **标准模块：** `require("std.table")` · `require("std.math")` · `require("std.variables")` · `require("std.task_migrations")`。
- 详情：[原生 Hooks 与事件字典](hooks-reference.md)。

<a id="cli-and-tooling"></a>

## 9. 脚手架、检查与无头验证 CLI

```sh
# 生成新 Mod 脚手架与 LuaLS 配置
python3 tools/create_lua_mod.py /path/to/my_mod --template complete

# 刷新 LuaLS 声明并做静态诊断
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod

# 无头校验、确定性运行与 Hook 检查
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --list-hooks --json
```
