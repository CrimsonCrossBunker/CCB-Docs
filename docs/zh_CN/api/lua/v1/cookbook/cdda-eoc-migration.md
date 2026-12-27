---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.cdda-eoc-migration
title: Cookbook：CDDA JSON + EOC 迁入 CCB Lua 速查表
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
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/main.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
source_symbols:
- ModDefinition
- EffectType
- define_item
source_queries:
- CcbCharactersApi
- CcbPlatformTasks
source_fingerprint: 9bd488b0e30984736f6516d0a1d30e83cda47769ef028a2d9d97ff2fed339a19
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 607519c7413eb7c467e787b4a70e8326e27b9a7da6e2e3077ecadfe415ce0795
prerequisites:
- api.lua.platform-v1.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/cdda-eoc-migration/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/runtime/nano_tonic.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.cdda-eoc-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.cdda-eoc-migration%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# CDDA JSON + EOC 迁入 CCB Lua 速查表（实战手册）

CCB 已经**彻底移除了 `effect_on_condition`（EOC）**。以前靠堆叠 JSON 条件树和 `EOC` 拼出来的玩法，现在直接用普通的 Lua `if`、`for` 和 CCB 服务函数就能写出来——更短、更好调试，也更容易查错。

先看一张最常用对照表，再直接抄 **5 组“以前 vs 现在”**短对比。

---

## 常用概念一眼对照

| 以前的 CDDA 写法 | 现在的 CCB Lua 写法 | 一句话说明 |
| --- | --- | --- |
| `modinfo.json` | 根目录 `main.lua` + 可选 `mod.lua` | 放进目录就能识别，不需要另写清单 JSON |
| `type: "TOOL"` / `"ARMOR"` | `ccb.content.Item` / `define_item` | `main.lua` 用链式写法，`.data.lua` 用 `define_item` |
| `use_action` + EOC | `item:on_use` + `ccb.runtime.handler` | 回调拿到 `ctx.character` 等强类型参数 |
| `eoc_type: "EVENT"` | `ccb.runtime.on` / `ccb.runtime.hook` | 监听游戏事件或拦截原生动作 |
| `time_in_future` / `RECURRING` | `ccb.tasks.after` / `ccb.tasks.every` | 自动写入存档，读档后照常触发 |
| `u_val` / `global_val` | `ccb.state.character` / `ccb.state.world` | 按 Mod 和角色隔离，不会互相污染 |
| `condition` / `u_has_*` | Lua `if` + `services.*` 查询函数 | 普通代码逻辑代替嵌套 JSON |
| 旧版 `game.*` 全局表 | `local ccb = require("ccb")` | 唯一受支持的脚本入口 |

---

## 1. 场景一：开局或游戏事件触发

### 以前（JSON + EOC，CCB 中已无效）

```json
{
  "type": "effect_on_condition",
  "id": "EOC_WELCOME",
  "eoc_type": "EVENT",
  "required_event": "game_begin",
  "effect": [ { "u_message": "欢迎来到净水协议！" } ]
}
```

### 现在（CCB Lua）

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_welcome", function()
    ccb.services.message("欢迎来到净水协议！")
end, 1)

ccb.runtime.on("world_ready", "my_welcome")
```

- **好处**：`world_ready`、`character_ready`、`before_save`、`game:<事件名>` 全走同一套 `ccb.runtime.on`，不用再拼事件 JSON。

---

## 2. 场景二：延迟或定时触发

### 以前（JSON + EOC，CCB 中已无效）

```json
{
  "type": "effect_on_condition",
  "id": "EOC_DELAY_PULSE",
  "effect": [
    { "run_eocs": [ "EOC_FOLLOWUP" ], "time_in_future": "10 s" }
  ]
}
```

### 现在（CCB Lua）

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_followup", function(task)
    if task.actor and task.actor:is_valid() then
        ccb.services.characters.adjust(task.actor, { sleepiness = -5 })
    end
end, 1)

-- 在物品使用或事件回调里安排 10 回合后执行
-- ccb.tasks.after(10, "my_followup", {}, 1, "character", actor)
```

- **好处**：需要循环触发就换成 `ccb.tasks.every`，读档后引擎会自动把 `task.actor` 重新解析成新鲜的角色句柄。

---

## 3. 场景三：读写角色与世界变量

### 以前（JSON + EOC，CCB 中已无效）

```json
[
  { "math": [ "u_charges = u_charges + 1" ] },
  { "math": [ "global_day_flag = 1" ] }
]
```

### 现在（CCB Lua）

```lua
local ccb = require("ccb")

local charges = ccb.state.character.get("my_charges", 0)
ccb.state.character.set("my_charges", charges + 1)

ccb.state.world.set("my_day_flag", 1)
```

- **好处**：不用再记 `u_` / `global_` 变量表达式语法；`ccb.state.character` 自动按当前玩家隔离，多人模式下不会串号。

---

## 4. 场景四：使用物品时检查状态、扣电池并加 Buff

### 以前（JSON + EOC，CCB 中已无效）

```json
{
  "type": "effect_on_condition",
  "id": "EOC_PURIFIER_PULSE",
  "condition": { "u_has_item": "battery" },
  "effect": [
    { "u_consume_item": "battery", "count": 1 },
    { "u_add_effect": "purified_aura", "duration": "60 s" }
  ]
}
```

### 现在（CCB Lua）

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_use_badge", function(ctx)
    local actor = ctx.character
    if not actor or not actor:is_valid() then return 0 end
    local used = services.inventory.consume(actor, services.types.id("item", "battery"), 1)
    if not used.ok then ctx:message("需要 1 节电池。"); return 0 end
    local eff = services.types.id("effect", "purified_aura")
    services.effects.add(actor, eff, services.time.duration(60, "turn"))
    return 0
end, 1)
```

- **好处**：扣物品失败时 `used.ok` 为 `false`，你可以直接告诉玩家“需要 1 节电池”，而不会像旧 EOC 那样静默跳过。

---

## 5. 场景五：拦截致命伤害（免死一次）

### 以前（JSON + EOC，CCB 中已无效）

```json
{
  "type": "effect_on_condition",
  "id": "EOC_PREVENT_DEATH",
  "eoc_type": "PREVENT_DEATH",
  "effect": [ { "u_message": "免死效果触发！" } ]
}
```

### 现在（CCB Lua）

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_prevent_death", function(payload)
    if not ccb.state.character.get("my_totem_used", false) then
        ccb.state.character.set("my_totem_used", true)
        ccb.services.characters.add_msg_if_player(payload.character, "%s", "护符碎裂，免死触发！")
        return { allow = false }
    end
    return true
end, 1)

ccb.runtime.hook("on_avatar_fatal", "my_prevent_death", { priority = 100 })
```

- **好处**：拦截钩子明确返回 `{ allow = false }`（或 `false`）即可拦下死亡并保命，优先级数字还能控制多个 Mod 的触发顺序。

---

## 迁移时最容易踩的 3 个坑

1. **别再找“JSON/EOC 通用加载器”**：CCB 不接受旧式 `effect_on_condition` 键树。
2. **记得检查 `result.ok`**：服务调用失败不会偷偷跳过，要用 `if not res.ok then ... end` 主动处理。
3. **别忘区分操作者**：物品使用取 `ctx.character`，定时任务取 `task.actor`，对话取 `ctx:speaker()`（玩家）和 `ctx:interlocutor()`（NPC）。

> **继续查参数**：全量服务函数见 [领域服务 API 字典](../reference/services.md)；需要把已有 Mod 的跨 Mod 扩展点迁到原生钩子系统，请看 [迁移到跨 Mod 钩子与类型化规则](native-hooks-migration.md)。
