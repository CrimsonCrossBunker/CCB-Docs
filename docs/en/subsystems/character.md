---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.character
title: Characters and Creatures Manual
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
source_fingerprint: 448b82f1a425f6d5445e2d466b5b1ab60b7c59ba88a5ac7f1f98c76afc09da79
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 2d2dfdabab3e6a69c35ec8b374bd05f7d9958b1a5b1d98e302f9c7a96d8cf24b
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/character/character.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/character.h
- path: src/domains/character/player_session_state.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/character/player_session_state.h
- path: src/domains/creatures/creature.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/creature.h
- path: src/domains/creatures/monster.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/creatures/monster.h
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.character%29%3A+&body=Document+ID%3A+subsystems.character%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Characters and Creatures Manual

This manual explains the post-refactor **Cataclysm: Cleanwater Bomb (CCB)** architecture for `Character`, `PlayerSessionState`, and `Creature` / `monster` / `npc`, along with the **Lua Platform v1 (`require("ccb")`)** contracts for mutating characters and effects.

> **Architectural update**: Legacy `class avatar` and `game.*` / `events.on` APIs have been retired. Player-controlled characters and NPCs share the isomorphic `Character` class, and scripts interact exclusively via generation-checked `GameHandle` values.

---

## 1. Entity Hierarchy and Layer Boundaries (L1 `src/domains/character/` & `src/domains/creatures/`)

* **`Creature` (`src/domains/creatures/creature.h`)**: Base biological entity storing grid position, move points (`moves`), speed, attributes, active `effects_map`, and damage resolution (decoupled from UI `viewer`).
* **`Character` (`src/domains/character/character.h`)**: Isomorphic humanoid actor shared by players and NPCs; manages 12 body parts, worn gear, wielded items, skills, proficiencies, mutations, and activities.
* **`PlayerSessionState` (`src/domains/character/player_session_state.h`)**: Composed player-session state holding `local_player_id`, `map_memory`, points of interest, `follower_ids`, `movecounter`, and `daily_calories`, coordinated via `player_control_registry` / `player_control_modes`.
* **`monster` (`src/domains/creatures/monster.h`)**: Wraps `mtype` definitions, pathfinding, and special attacks.

---

## 2. Body Anatomy Model

`Character` tracks hit points, coverage, and effects per registered `body_part` ID:

| `body_part` ID | Region | Gameplay Impact |
| --- | --- | --- |
| `"head"` / `"torso"` | Head / Torso | Vital parts; dropping to 0 HP is fatal; torso anchors core armor and encumbrance |
| `"eyes"` / `"mouth"` | Eyes / Mouth | Affects vision clarity, glare resistance, and gas-mask filtration |
| `"arm_l"` / `"arm_r"` | Left / Right Arm | Affects melee swing cost, aiming steadiness, and blocking |
| `"hand_l"` / `"hand_r"` | Left / Right Hand | Affects fine crafting speed, wielding capacity, and dexterity checks |
| `"leg_l"` / `"leg_r"` / `"foot_l"` / `"foot_r"` | Legs / Feet | Governs movement cost, climbing, and sprinting stamina |

---

## 3. Core Character & Effect APIs in Lua Platform v1

Obtain a generation-safe `GameHandle` from a callback or event context and pass typed `GameId` values built with `ccb.services.types.id(...)`:

```lua
local ccb = require("ccb")

ccb.runtime.handler("example_adrenaline_check", function(context)
    local actor = context.character
    local torso_res = ccb.services.characters.hp(
        actor, ccb.services.types.id("body_part", "torso")
    )
    if torso_res.ok and torso_res.value < 20 then
        ccb.services.characters.adjust(actor, { pain = -10 })
        ccb.services.effects.add(
            actor,
            ccb.services.types.id("effect", "adrenaline"),
            ccb.services.time.duration(60, "turn")
        )
        context:message("Emergency adrenaline surge reduces pain.")
    end
    return 0
end, 1)
```

---

## 4. Event Subscription & Co-op Ownership (`ccb.runtime.on`)

When handling character events, always read `event.actors.character` rather than assuming `ccb.services.characters.avatar()`, keeping multiplayer co-op and NPC handling isolated:

```lua
local ccb = require("ccb")

ccb.runtime.handler("on_gain_effect_log", function(event)
    local actor = event.actors and event.actors.character
    if actor == nil then
        return
    end
    local count = ccb.state.character.get("effect_triggers", 0) + 1
    ccb.state.character.set("effect_triggers", count)
end, 1)

ccb.runtime.on("game:character_gains_effect", "on_gain_effect_log")
```

See [C++ Character Subsystem](../cpp/character.md), [Platform v1 Services Reference](../api/lua/v1/reference/services.md), and [Hooks, State & Co-op Cookbook](../api/lua/v1/cookbook/hooks-state-and-coop.md).
