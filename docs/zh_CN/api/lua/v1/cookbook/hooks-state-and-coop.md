---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.hooks-state-and-coop
title: Cookbook：事件钩子、交互拦截、持久状态与多人协同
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
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/ccb_runtime_helpers.lua
- src/scripting/lua_platform/lua_platform_hooks.cpp
- src/domains/character/player_session_state.h
- data/mods/Sky_Island/island_heart.lua
- data/mods/Sky_Island/island_defenses.lua
- src/scripting/lua_platform/rt_hooks/hook_specs.cpp
source_symbols:
- on_character_try_move
- on_creature_melee_attacked
- on_avatar_fatal
source_queries:
- CcbPlatformState
- services.types.null
- stale_avatar_identity
source_fingerprint: 21aaeeafeaa5aec78eceb0b1ead08ec392e72d70c432c2090ad205450d2acb6c
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: baf3367f1940cccc6d51c19c48c14359355cfa052c12a98b4f9a34cccbe34c79
prerequisites:
- api.lua.platform-v1.lifecycle-and-architecture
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/hooks-state-and-coop/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/hooks-state-and-coop/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/hooks-state-and-coop/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/hooks-state-and-coop/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/ccb_runtime_helpers.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_runtime_helpers.lua
- path: src/scripting/lua_platform/lua_platform_hooks.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_hooks.cpp
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: data/mods/Sky_Island/island_heart.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Sky_Island/island_heart.lua
- path: data/mods/Sky_Island/island_defenses.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Sky_Island/island_defenses.lua
- path: src/scripting/lua_platform/rt_hooks/hook_specs.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/rt_hooks/hook_specs.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.hooks-state-and-coop%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.hooks-state-and-coop%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 事件钩子、持久状态与多人协同（实战手册）

写 Lua Mod 时，最常遇到三件事：在原版动作发生前后插一段自己的逻辑、把数据稳稳存进存档、以及保证多人合作时**甲玩家的状态不会串到乙玩家身上**。

CCB 提供了 **62 个内置引擎钩子**（其中 **47 个只读通知 `observe`**，**15 个可拦截改写 `intercept`**）。下面拆成 4 个短小例子带你分清用法。

---

## 1. 只读通知（`observe`）vs 拦截改写（`intercept`）

使用 `ccb.runtime.hook(hook_name, handler_id, { priority = 整数 })` 挂载钩子。`priority` 数字越大越先执行。

### 1.1 只读通知：统计近战命中次数（`observe`）

`observe` 钩子只是通知你“这件事发生了”，返回值会被忽略，不会打断原版流程：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_track_melee", function(payload)
    local attacker = payload.attacker
    if not attacker or not attacker:is_valid() then return end
    if attacker.subtype == "avatar" or attacker.subtype == "npc" then
        local count = ccb.state.character.get("my_melee_hits", 0) + 1
        ccb.state.character.set("my_melee_hits", count)
    end
end, 1)

ccb.runtime.hook("on_creature_melee_attacked", "my_track_melee", { priority = 0 })
```

### 1.2 拦截阻止：定身时禁止移动（`intercept`）

`intercept` 钩子允许你决定“能不能继续”。对支持 `allow` 的拦截钩子（如移动、交互、致命伤害），返回 **`false`** 或 **`{ allow = false }`** 都会直接拦下原版动作（返回 `true` 或不返回则放行）：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_block_move", function(payload)
    local mover = payload.character
    if not mover or not mover:is_valid() then return true end
    if ccb.state.character.get("my_rooted", false) then
        ccb.services.characters.add_msg_if_player(mover, "%s", "你被锚定了，暂时无法移动。")
        return false
    end
    return true
end, 1)

ccb.runtime.hook("on_character_try_move", "my_block_move", { priority = 10 })
```

### 1.3 常见可拦截钩子与免死例子（`on_avatar_fatal`）

遇到致命伤害前，`on_avatar_fatal` 返回 `false`（或 `{ allow = false }`）就能替主角保命一次：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_second_wind", function(payload)
    local actor = payload.character
    if not actor or not actor:is_valid() then return true end
    if not ccb.state.character.get("my_saved_once", false) then
        ccb.state.character.set("my_saved_once", true)
        ccb.services.characters.add_msg_if_player(actor, "%s", "应急稳定器替你挡下了致命一击！")
        return { allow = false }
    end
    return true
end, 1)

ccb.runtime.hook("on_avatar_fatal", "my_second_wind", { priority = 100 })
```

- **关于返回字段**：支持拦截的 15 个钩子按各自规则读取返回表里的字段——例如 `allow`（也可写 `allowed`）、`handled`、`text`、`entries` 等。完整 62 个钩子清单见 [内置钩子与事件字典](../hooks-reference.md)。
- **常用只读事件（`ccb.runtime.on`）**：想监听存档读写或角色就绪等生命周期（如 `world_ready`、`character_ready`、`before_save`、`after_save`、`shutdown`、`avatar_death` 或 `game:<事件名>`），用 `ccb.runtime.on(event_name, handler_id)`。

---

## 2. 安全读写存档数据（`ccb.state`）

普通 Lua 变量一重启就没了。要保存进度，请用 `ccb.state.character`（按角色分开存）或 `ccb.state.world`（全存档共享）：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_list_world_keys", function()
    local page = ccb.state.world.keys(nil, 20)
    for _, key in ipairs(page.items) do
        local val = ccb.state.world.get(key)
        if val == ccb.services.types.null then
            ccb.services.message("键 '" .. key .. "' 存的是显式空值。")
        end
    end
end, 1)
```

### 逐项看懂它

- **`services.types.null` vs `nil`**：写 `nil` 会把键**删掉**；如果你只想保留键名并标记“空值”，写入 `ccb.services.types.null`。
- **允许存什么**：数字、布尔值、字符串、绝对方格坐标 `TripointCoord`（`tripoint_abs_ms`）、`null`，以及不超过 **512 个节点 / 8 层嵌套**的稠密数组。
- **绝对不要存什么**：`GameHandle`、地图令牌或 Lua 函数。这些在读档或切换场景后都会失效。

---

## 3. 多人协同避坑：错误写法 vs 正确写法

CCB 底层把“角色身体”和“玩家控制会话”拆开了。只要多人一起玩，**把玩家个人状态写进 `state.world` 或缓存 `handles.avatar()` 就会出大问题**。

### 错误写法（多人会串号，切换角色也会失效）

```lua
local ccb = require("ccb")
local cached_player = ccb.services.handles.avatar() -- 错：缓存旧句柄会变失效！

ccb.runtime.handler("my_bad_flag", function()
    ccb.state.world.set("has_shield", true) -- 错：所有玩家共享一个世界键！
    if cached_player:is_valid() then
        ccb.services.message("已开启护盾")
    end
end, 1)
```

### 正确写法（从回调拿当前角色，写进 `state.character`）

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_good_flag", function(payload)
    local actor = payload.character -- 对：每次从回调参数取当前角色！
    if not actor or not actor:is_valid() then return end
    ccb.state.character.set("has_shield", true) -- 对：引擎自动绑到该角色名下！
    ccb.services.characters.add_msg_if_player(actor, "%s", "已开启护盾")
end, 1)
```

### 记住这 4 条习惯

1. **优先用回调送来的角色句柄**：`on_use` 用 `ctx.character`；移动/致命伤/制作回调优先用 `payload.character`（`on_player_try_move` 用 `payload.player`）；对话用 `ctx:speaker()` / `ctx:interlocutor()`；定时任务用 `task.actor`。
2. **绝不长期缓存 `GameHandle`**：一旦切换控制角色或读档，旧句柄会因代数不匹配直接报错（`stale_avatar_identity`）。
3. **跨实体操作必须显式传操作者**：任务（`missions`）、营地（`camps`）和交易（`trade.open`）都不会偷偷猜“当前玩家是谁”。
4. **留意多人禁用返回值**：少数仅限单人世界的操作在多人会话下会返回 `"multiplayer"` 错误码，记得先判断 `res.ok`。

> **继续查参数**：全部 62 个内置钩子见 [内置钩子与事件字典](../hooks-reference.md)；底层生命周期与存储配额见 [加载顺序与存档机制](../lifecycle-and-architecture.md)。
