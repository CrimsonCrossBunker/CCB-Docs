---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.hooks-state-and-coop
title: 'Cookbook: Event Hooks, Interception, State & Co-op Multiplayer'
language: en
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/hooks-state-and-coop/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.hooks-state-and-coop%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.hooks-state-and-coop%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook: Event Hooks, Interception, State Persistence & Co-op Ownership Rules

This guide covers lifecycle event subscriptions (`ccb.runtime.on`), synchronous hooks (`ccb.runtime.hook`), `ccb.state` persistence boundaries, and **multiplayer co-op player ownership rules**.

---

## 1. Lifecycle Events (`ccb.runtime.on`) & Synchronous Hooks (`ccb.runtime.hook`)

### Observe vs. Intercept

- `ccb.runtime.on(event_name, handler_id)` subscribes to lifecycle and event-bus notifications (`world_ready`, `character_ready`, `character_conditions_changed`, `before_save`, `after_save`, `shutdown`, `avatar_death`, and `game:<event>`).
- `ccb.runtime.hook(hook_name, handler_id, { priority = ... })` attaches to the checked native hook catalog (higher priority runs first). **Observe hooks** (e.g. `on_craft_result`, `on_creature_melee_attacked`) cannot veto; **intercept hooks** (`on_character_try_move`, `on_player_try_move`, `on_npc_try_move`, `on_monster_try_move`, `on_avatar_fatal`, `on_npc_fatal`, `on_try_npc_interaction`, `on_try_monster_interaction`, `on_elevator_try_use`) veto the action when returning `false` or `{ allow = false }`:

```lua
local ccb = require("ccb")
local services = ccb.services

-- 1) Observe melee combat hook (read-only notification)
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

-- 2) Intercept movement hook (returning false vetoes movement)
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

-- 3) Intercept fatal damage (on_avatar_fatal returning false restores vital parts to 1 HP)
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

## 2. `ccb.state` Persistence Limits & Explicit Null

- `ccb.state.character` binds to the active callback's Character (see co-op rules below); `ccb.state.world` binds to the current world save under the Mod's namespace.
- Use `ccb.services.types.null` when you need a key to stay present with an empty value (passing `nil` deletes the key). Paginate saved keys via `keys(after_key?, limit?)`.
- **Never store `GameHandle`, `MapTileToken`, or Lua functions in `ccb.state` or task payloads**. Persist only scalars, `TripointCoord` (`tripoint_abs_ms`), `services.types.null`, or dense arrays (up to 512 nodes, depth 8).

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

## 3. Multiplayer Co-op Player Ownership Rules (Mandatory)

CCB has retired the legacy global `avatar` singleton in favor of **`Character + PlayerSessionState`** and explicit session ownership. Follow these five rules so your Mod remains safe in multiplayer co-op and multi-actor scenarios:

1. **Always Prefer the Callback's Explicit Actor Handle over `handles.avatar()`**
   - In `on_use`: use `context.character`;
   - In `on_character_try_move` / `on_avatar_fatal` / `on_craft_result`: use `payload.character` (and `payload.player` in `on_player_try_move`);
   - In `dialogue`: use `context:speaker()` and `context:interlocutor()`;
   - In `ccb.tasks`: use `task.actor` and `task.participants`.
2. **`ccb.state.character` Automatically Scopes to the Callback Actor**
   - When dispatching character-scoped callbacks (`on_use`, `on_player_try_move`, `on_npc_try_move`, `on_avatar_fatal`, `character_ready`), the runtime binds `callback_character` to the acting Character, keeping each co-op player's persistent Mod state isolated.
3. **Pass Explicit `owner` / `manager` / `buyer` Handles to Domain Services**
   - `ccb.services.missions.*`, `ccb.services.camps.*`, and `ccb.services.trade.open(npc, buyer, ...)` strictly verify `owner` / `manager` / `buyer` session ownership (`has_player_session` / `assigned_player_id`) with **no ambient global avatar fallback**.
4. **Never Cache `GameHandle` Across Turns or Control Transfers**
   - On character control changes (`on_control_npc`), old avatar handles immediately fail with `stale_avatar_identity`. Always read fresh handles from the current callback payload or rebind via `ccb.tasks`.
5. **Handle Multiplayer-Restricted Operations Gracefully**
   - Single-player-only operations (such as direct player world relocation) return an explicit `"multiplayer"` error code when co-op is active. Always inspect `result.ok` instead of assuming success.
