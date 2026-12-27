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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/hooks-state-and-coop/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.hooks-state-and-coop%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.hooks-state-and-coop%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Hooks, Persistent State & Co-op Ownership (Cookbook)

Three things come up in almost every Lua Mod: reacting to (or stopping) vanilla engine actions, saving data across restarts, and making sure **Player A's state never leaks into Player B's game** in co-op.

CCB exposes **62 built-in engine hooks** (**47 read-only `observe` hooks** and **15 `intercept` hooks**). Below are 4 short, focused examples.

---

## 1. Read-Only (`observe`) vs Blocking (`intercept`) Hooks

Attach any built-in hook with `ccb.runtime.hook(hook_name, handler_id, { priority = integer })`. Higher `priority` numbers run first.

### 1.1 Read-Only Notification: Count Melee Hits (`observe`)

An `observe` hook simply notifies you after or during an event—its return value is ignored:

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

### 1.2 Intercept & Cancel: Root a Character in Place (`intercept`)

For `intercept` hooks that support `allow` (movement, interactions, fatal damage), returning **`false`** or **`{ allow = false }`** cancels the vanilla action (`true` or `nil` lets it proceed):

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_block_move", function(payload)
    local mover = payload.character
    if not mover or not mover:is_valid() then return true end
    if ccb.state.character.get("my_rooted", false) then
        ccb.services.characters.add_msg_if_player(mover, "%s", "You are anchored and cannot move.")
        return false
    end
    return true
end, 1)

ccb.runtime.hook("on_character_try_move", "my_block_move", { priority = 10 })
```

### 1.3 Prevent Fatal Damage (`on_avatar_fatal`)

Returning `{ allow = false }` (or `false`) inside `on_avatar_fatal` saves the character once:

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_second_wind", function(payload)
    local actor = payload.character
    if not actor or not actor:is_valid() then return true end
    if not ccb.state.character.get("my_saved_once", false) then
        ccb.state.character.set("my_saved_once", true)
        ccb.services.characters.add_msg_if_player(actor, "%s", "Your stabilizer blocked a fatal blow!")
        return { allow = false }
    end
    return true
end, 1)

ccb.runtime.hook("on_avatar_fatal", "my_second_wind", { priority = 100 })
```

- **Return fields vary by hook**: The 15 `intercept` hooks read their own supported fields—such as `allow` (also accepted as `allowed`), `handled`, `text`, or `entries`. See the full list of all 62 hooks in the [Hooks & Events Reference](../hooks-reference.md).
- **Lifecycle events (`ccb.runtime.on`)**: Subscribe to `world_ready`, `character_ready`, `before_save`, `after_save`, `shutdown`, `avatar_death`, or `game:<event>` with `ccb.runtime.on(event_name, handler_id)`.

---

## 2. Save Data Safely with `ccb.state`

Plain Lua variables vanish on restart. Store persistent values in `ccb.state.character` (isolated per character) or `ccb.state.world` (shared across the save):

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_list_world_keys", function()
    local page = ccb.state.world.keys(nil, 20)
    for _, key in ipairs(page.items) do
        local val = ccb.state.world.get(key)
        if val == ccb.services.types.null then
            ccb.services.message("Key '" .. key .. "' stores an explicit null.")
        end
    end
end, 1)
```

### What You Can & Cannot Store

- **`services.types.null` vs `nil`**: Writing `nil` **deletes** the key. Write `ccb.services.types.null` when you want to keep the key present with an explicit empty value.
- **Allowed**: Numbers, booleans, strings, `TripointCoord` (`tripoint_abs_ms`), `null`, and dense arrays up to **512 nodes / 8 nesting levels**.
- **Forbidden**: `GameHandle`, map tokens, or Lua functions—they become invalid after save/reload or scene changes.

---

## 3. Co-op Ownership: Bad vs Good Pattern

CCB separates a character body from the player session controlling it. In multiplayer, **caching `handles.avatar()` or writing per-player flags into `state.world` breaks ownership**.

### Bad (shares state across players & holds stale handles)

```lua
local ccb = require("ccb")
local cached_player = ccb.services.handles.avatar() -- Wrong: stale after reload or swap!

ccb.runtime.handler("my_bad_flag", function()
    ccb.state.world.set("has_shield", true) -- Wrong: every player shares this key!
    if cached_player:is_valid() then
        ccb.services.message("Shield enabled")
    end
end, 1)
```

### Good (reads the callback's actor & writes to `state.character`)

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_good_flag", function(payload)
    local actor = payload.character -- Right: fresh handle from this callback!
    if not actor or not actor:is_valid() then return end
    ccb.state.character.set("has_shield", true) -- Right: scoped to this character!
    ccb.services.characters.add_msg_if_player(actor, "%s", "Shield enabled")
end, 1)
```

### 4 Habits to Keep

1. **Always prefer the callback's actor handle**: `ctx.character` in `on_use`, `payload.character` in movement/fatal/craft hooks (`payload.player` in `on_player_try_move`), `ctx:speaker()` / `ctx:interlocutor()` in dialogue, and `task.actor` in scheduled tasks.
2. **Never cache `GameHandle` long-term**: Switching characters or reloading bumps the generation ID and fails with `stale_avatar_identity`.
3. **Pass explicit actors for cross-entity services**: `missions`, `camps`, and `trade.open` never guess a hidden global player.
4. **Expect `"multiplayer"` errors on single-player-only calls**: Always check `res.ok` before reading `res.value`.

> **Next steps:** Browse all 62 hooks in the [Hooks & Events Reference](../hooks-reference.md) or read about loading stages and storage limits in [Lifecycle & Architecture](../lifecycle-and-architecture.md).
