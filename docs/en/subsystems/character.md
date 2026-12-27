---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.character
title: Characters & Creatures
language: en
status: active
doc_type: explanation
audiences:
- mod-author
- api-user
- experienced-contributor
- maintainer
owners:
- CCB maintainers
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 90
last_human_reviewer: LYHGLYTX
source_paths:
- src/domains/character/character.h
- src/domains/character/player_session_state.h
- src/domains/creatures/creature.h
- src/domains/creatures/monster.h
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- 'class Character : public Creature, public visitable'
- struct PlayerSessionState
- CcbCharactersApi.hp
- CcbEffectsApi.add
source_queries: []
source_fingerprint: 29a0f95db9bf98ccbab0a33256ef6f11fcbd6d26008cb4f2dd1f87d75aaf44f1
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 84cb23b5c658ca0b191480aabfc2f48085d9417f9310eb2f1c76d31c3c54ef56
prerequisites:
- architecture.overview
depends_on:
- cpp.character
- api.lua.platform-v1.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/character/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/character/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/character/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/character/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/character.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/character/player_session_state.h
- path: src/domains/creatures/creature.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/creature.h
- path: src/domains/creatures/monster.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/creatures/monster.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.character%29%3A+&body=Document+ID%3A+subsystems.character%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Characters and Creatures Manual

Think of a character in CCB as two parts: **one shared body, plus a player-only notebook.** Players and NPCs use the exact same body class (`Character`), while player-specific state such as map memory, followers, and diary lives separately in `PlayerSessionState`.

Because everyone shares one body model, players, NPCs, and monsters follow the same injury, armor, and status-effect rules instead of drifting apart.

> **Important change**: Legacy `class avatar` and `game.*` / `events.on` APIs have been removed. Scripts use `require("ccb")` and generation-checked `GameHandle` values.

## 1. Core Concepts and C++ Locations

| Concept | Plain meaning | C++ class & file |
| --- | --- | --- |
| Creature base | Shared traits for all moving beings: position, move points, speed, HP, active effects | `Creature` (`src/domains/creatures/creature.h`) |
| Humanoid body | Shared by players and NPCs: 12 body parts, worn gear, wielded item, skills, mutations | `Character` (`src/domains/character/character.h`) |
| Player session notebook | Player-only extras: `map_memory`, points of interest, follower IDs, move counter, calories | `PlayerSessionState` (`src/domains/character/player_session_state.h`) |
| Control ownership | Decides which body the player possesses and where the camera follows | `player_control_registry` / `player_control_modes` |
| Monster actor | Wraps a monster template (`mtype`), pathfinding AI, and special attacks | `monster` (`src/domains/creatures/monster.h`) |

## 2. The 12 Body Parts

| `body_part` ID | Region | Gameplay impact |
| --- | --- | --- |
| `"head"` / `"torso"` | Head / Torso | Vital parts (0 HP is fatal); torso anchors core load and armor |
| `"eyes"` / `"mouth"` | Eyes / Mouth | Vision clarity, flash resistance, and gas-mask protection |
| `"arm_l"` / `"arm_r"` | Left / Right Arm | Melee swing cost, aiming steadiness, and blocking |
| `"hand_l"` / `"hand_r"` | Left / Right Hand | Fine crafting speed, holding capacity, and dexterity checks |
| `"leg_l"` / `"leg_r"` / `"foot_l"` / `"foot_r"` | Legs / Feet | Movement speed, climbing, and sprinting stamina |

## 3. Lua Example: Check HP, Ease Pain, and Add an Effect

Convert string IDs into typed `GameId` values with `ccb.services.types.id`, then call `characters` and `effects`:

```lua
local ccb = require("ccb")
local function calm_if_hurt(actor)
    -- Build a typed body_part GameId so category typos fail early
    local torso = ccb.services.types.id("body_part", "torso")
    local hp_res = ccb.services.characters.hp(actor, torso)
    -- Check hp_res.ok first in case actor is stale, then test for < 20 HP
    if hp_res.ok and hp_res.value < 20 then
        -- Reduce pain by 10; omitted stats (stamina, hunger, moves) stay unchanged
        ccb.services.characters.adjust(actor, { pain = -10 })
        local eff = ccb.services.types.id("effect", "adrenaline")
        -- Apply adrenaline for 60 turns ("turn" unit)
        local dur = ccb.services.time.duration(60, "turn")
        ccb.services.effects.add(actor, eff, dur)
    end
end
```

**Parameters and return values:**
- `actor` (`GameHandle`, required): Target character handle from a callback context or event payload.
- `ccb.services.types.id(kind, name)` (required): Builds a typed `GameId` (e.g. `"body_part"` or `"effect"`) so mismatched categories fail early.
- `ccb.services.characters.hp(actor, body_part)`: Returns a result table with `ok` and `value`; always check `hp_res.ok` before reading `hp_res.value`.
- `ccb.services.characters.adjust(actor, adjustments)`: Applies integer deltas such as `pain`, `moves`, `stamina`, `hunger`, or `thirst` (omitted fields stay unchanged).
- `ccb.services.effects.add(actor, effect, duration)`: Adds a timed effect using a duration created via `ccb.services.time.duration(amount, "turn")`.

## 4. Lua Example: Subscribe to Effect Gains Safely

Always read `event.actors.character` instead of assuming the local player so multiplayer co-op and NPCs stay isolated:

```lua
local ccb = require("ccb")
-- Register a named callback with payload version 1
ccb.runtime.handler("log_effect_gain", function(event)
    -- Read the exact triggering character handle instead of assuming the local avatar
    local actor = event.actors and event.actors.character
    if actor == nil then return end
    -- Increment persistent character-scoped state (defaults to 0 when unset)
    local n = ccb.state.character.get("effect_triggers", 0) + 1
    ccb.state.character.set("effect_triggers", n)
end, 1)
ccb.runtime.on("game:character_gains_effect", "log_effect_gain")
```

- `ccb.runtime.handler(name, fn, version)`: Registers a versioned callback handler (`1` is the handler version).
- `event.actors.character`: The exact character that gained the effect; guard against `nil` before using it.
- `ccb.state.character.get(key, default)`: Reads persistent character-scoped data, returning `default` (`0`) when unset.

Further reading: [C++ Character Subsystem](../cpp/character.md), [Services Reference](../api/lua/v1/reference/services.md), and [Hooks, State & Co-op Cookbook](../api/lua/v1/cookbook/hooks-state-and-coop.md).
