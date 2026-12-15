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
source_symbols:
- on_character_try_move
- on_creature_melee_attacked
- on_avatar_fatal
source_queries:
- CcbPlatformState
- services.types.null
- stale_avatar_identity
source_fingerprint: ef51ac99e5f71ab01cfb7c9a225528fc8380a45b62e8169ea766f5a7c4f02b67
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: a8f56000e033ddd5576c93641889830d50da05948d297802437eb62417d0dd3a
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/ccb_runtime_helpers.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/ccb_runtime_helpers.lua
- path: src/scripting/lua_platform/lua_platform_hooks.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/lua_platform_hooks.cpp
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: data/mods/Sky_Island/island_heart.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Sky_Island/island_heart.lua
- path: data/mods/Sky_Island/island_defenses.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Sky_Island/island_defenses.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.hooks-state-and-coop%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.hooks-state-and-coop%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook：事件钩子、行为拦截、状态持久化与多人 Co-op 所有权规则

本指南总结运行时事件订阅（`ccb.runtime.on`）、可拦截同步钩子（`ccb.runtime.hook`）、`ccb.state` 安全持久化边界以及 **CCB 多人 Co-op 模式下的玩家所有权规范**。

---

## 1. 生命周期事件（`ccb.runtime.on`）与同步钩子（`ccb.runtime.hook`）

### 观测事件 vs. 同步拦截

- `ccb.runtime.on(event_name, handler_id)` 订阅引擎生命周期与事件总线事件（`world_ready`、`character_ready`、`character_conditions_changed`、`before_save`、`after_save`、`shutdown`、`avatar_death` 以及所有 `game:<event>`）。
- `ccb.runtime.hook(hook_name, handler_id, { priority = ... })` 挂载到受检原生钩子目录；优先级整数越大越先执行。**观测钩子**（如 `on_craft_result`、`on_creature_melee_attacked`）只读通知；**拦截钩子**（`on_character_try_move`、`on_player_try_move`、`on_npc_try_move`、`on_monster_try_move`、`on_avatar_fatal`、`on_npc_fatal`、`on_try_npc_interaction`、`on_try_monster_interaction`、`on_elevator_try_use`）允许返回 `false` 或 `{ allow = false }` 否决原生动作：

```lua
local ccb = require("ccb")
local services = ccb.services

-- 1) 观测近战攻击钩子（不拦截）
ccb.runtime.handler("cb_track_melee_hits", function(payload)
    local attacker = payload.attacker
    if not attacker or not attacker:is_valid() then
        return
    end
    if attacker.subtype == "avatar" or attacker.subtype == "npc" then
        local count = ccb.state.character.get("cb_melee_hits", 0) + 1
        ccb.state.character.set("cb_melee_hits", count)
    end
end, 1)
ccb.runtime.hook("on_creature_melee_attacked", "cb_track_melee_hits", { priority = 0 })

-- 2) 拦截移动钩子（返回 false 阻止移动）
ccb.runtime.handler("cb_guard_restricted_tile", function(payload)
    local mover = payload.character
    if not mover or not mover:is_valid() then
        return true
    end
    if ccb.state.character.get("cb_rooted", false) then
        services.characters.add_msg_if_player(mover, "%s", "You cannot move while anchored.")
        return false
    end
    return true
end, 1)
ccb.runtime.hook("on_character_try_move", "cb_guard_restricted_tile", { priority = 10 })

-- 3) 拦截致命伤害（on_avatar_fatal 返回 false 触发原生保命恢复 1 HP）
ccb.runtime.handler("cb_second_wind_save", function(payload)
    local actor = payload.character
    if not actor or not actor:is_valid() then
        return true
    end
    if not ccb.state.character.get("cb_second_wind_used", false) then
        ccb.state.character.set("cb_second_wind_used", true)
        services.characters.add_msg_if_player(
            actor,
            "%s",
            "Your emergency stabilizer prevents fatal trauma!"
        )
        return false
    end
    return true
end, 1)
ccb.runtime.hook("on_avatar_fatal", "cb_second_wind_save", { priority = 100 })
```

---

## 2. `ccb.state` 持久化边界与显式空值

- `ccb.state.character` 自动绑定当前回调的角色（见下节 Co-op 规则）；`ccb.state.world` 绑定当前世界的该 Mod 命名空间。
- 若需在不删除键的前提下保存“显式空值”，使用 `ccb.services.types.null`（写入 `nil` 会删除键）；检查键列表可使用 `keys(after_key?, limit?)` 分页枚举。
- **严禁将 `GameHandle`、`MapTileToken` 或 Lua 函数存入 `ccb.state` 或任务 `payload`**；跨回合只存稳定字符串 ID、`TripointCoord`（`tripoint_abs_ms`）、布尔/数值、标量或不超过 512 节点 / 8 层嵌套的稠密数组。

```lua
local ccb = require("ccb")

ccb.runtime.handler("cb_list_world_keys", function()
    local page = ccb.state.world.keys(nil, 20)
    for _, key in ipairs(page.items) do
        local val = ccb.state.world.get(key)
        if val == ccb.services.types.null then
            ccb.services.message("Key '" .. key .. "' holds explicit null.")
        end
    end
end, 1)
```

---

## 3. 多人 Co-op 玩家所有权规则（必须遵守）

CCB 的底层已从单人 `avatar` 单例演进为 **`Character + PlayerSessionState`** 架构，且部分服务支持多人 Co-op 会话隔离。编写跨场景健壮的 Lua Mod 必须遵守以下五条所有权铁律：

1. **优先使用回调传入的显式 Actor 句柄，禁止到处硬编码 `handles.avatar()`**
   - 在 `on_use` 中使用 `context.character`；
   - 在 `on_character_try_move` / `on_avatar_fatal` / `on_craft_result` 中使用 `payload.character`（在 `on_player_try_move` 中使用 `payload.player`）；
   - 在 `dialogue` 中使用 `context:speaker()` 与 `context:interlocutor()`；
   - 在 `ccb.tasks` 中使用 `task.actor` 与 `task.participants`。
2. **`ccb.state.character` 自动按回调 Actor 绑定所有权**
   - 引擎在派发字符回调（如 `on_use`、`on_player_try_move`、`on_npc_try_move`、`on_avatar_fatal`、`character_ready`）时，会自动将当前状态的 `callback_character` 设为该操作主体；因此 `ccb.state.character.get/set` 在 Co-op 下会准确读写触发该回调的对应玩家数据，而不会污染其他玩家。
3. **跨实体操作必须显式传递 Owner / Manager / Buyer**
   - `ccb.services.missions.*`、`ccb.services.camps.*` 与 `ccb.services.trade.open(npc, buyer, ...)` 严格校验传入的 `owner` / `manager` / `buyer` 句柄归属及玩家会话权限（`has_player_session` / `assigned_player_id`），**没有隐式全局玩家回退**。
4. **不在模块级 Lua 表中长期缓存 `GameHandle`**
   - 在角色切换控制（`on_control_npc`）或玩家变更时，旧的 avatar 句柄会因身份代次不匹配立即失效（返回 `stale_avatar_identity`）。请每次从当前回调载荷重新获取句柄，或通过稳定 ID + `ccb.tasks` 重新解析。
5. **留意多人模式禁用边界**
   - 部分仅针对单人本地世界的全局玩家迁移操作（如玩家跨维/强制重定位）在多人会话下会显式返回 `"multiplayer"` 错误码；始终检查 `result.ok` 并妥善处理失败分支。
