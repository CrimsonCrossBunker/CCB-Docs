---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.combat
title: Combat, Damage & Armor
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
- src/domains/combat/combat_system.h
- src/domains/combat/damage.h
- src/domains/combat/melee_attack.cpp
- src/domains/combat/ballistics.cpp
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/main.lua
source_symbols:
- on_creature_melee_attacked
- struct damage_instance
source_queries: []
source_fingerprint: 7f0dea75d9c58022debbc0aea9fad1d2b4cc81722e733e616867c263d8639fe7
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7b87089f2e735e1f504930b26ae1dfa7a2ccb5fe9d65c36620617acafee234ed
prerequisites:
- architecture.overview
depends_on:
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/combat/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/combat/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/subsystems/combat/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/combat/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/domains/combat/combat_system.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/combat/combat_system.h
- path: src/domains/combat/damage.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/combat/damage.h
- path: src/domains/combat/melee_attack.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/combat/melee_attack.cpp
- path: src/domains/combat/ballistics.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/combat/ballistics.cpp
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.combat%29%3A+&body=Document+ID%3A+subsystems.combat%0ALanguage%3A+en%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Combat and Damage Manual

Picture every attack clearing **four checkpoints**: roll to hit and check dodge/block, roll whether it strikes armor coverage or an exposed gap, absorb damage layer by layer from outer gear inward, and finally deduct remaining HP and notify Lua hooks.

## 1. Four-Step Resolution Flow

```mermaid
flowchart TD
    A["1. Attack starts (damage_instance)"] --> B{"2. Roll armor coverage"}
    B -- "Hits armor" --> C["3. Absorb & degrade layers"]
    B -- "Hits gap" --> D["4. Deduct HP & log mutation"]
    C --> D
```

## 2. Damage Types and C++ Locations

| Damage type | Plain behavior |
| --- | --- |
| `"bash"` | Blunt impact; can bruise or fracture even through stiff shells |
| `"cut"` | Slashing edge; blocked well by rigid plates, causes bleeding on bare skin |
| `"pierce"` | Focused tip penetration; slips through armor gaps more easily |
| `"bullet"` | High-velocity rounds; stopped primarily by ballistic plates |
| `"acid"` / `"electric"` / `"heat"` | Gear corrosion, shock stun, and thermal burns |

| Combat stage | Authoritative file (`src/domains/combat/`) |
| --- | --- |
| Damage structs | `damage.h` / `damage.cpp` (`damage_type`, `damage_instance`) |
| Melee rolls, blocks, hit locations | `combat_system.{h,cpp}`, `melee_attack.cpp` (prompts use `ChoiceSpec`, never popups) |
| Ballistics, recoil, dispersion | `ballistics.cpp`, `ranged.cpp`, `dispersion.cpp` |
| Explosions & turrets | `explosion.cpp`, `turret.cpp` |

## 3. Lua Example: Count Melee Hits Against a Barrier Effect

After melee resolution, the engine fires the read-only observe hook `on_creature_melee_attacked`:

```lua
local ccb = require("ccb")
-- Register a post-melee observe callback with payload version 1
ccb.runtime.handler("count_barrier_blocks", function(payload)
    -- Guard against missing payload or target handle before querying services
    if not payload or payload.target == nil then return end
    local barrier = ccb.services.types.id("effect", "energy_barrier")
    -- Omitting body_part checks whether any body part carries the effect
    local res = ccb.services.effects.has(payload.target, barrier)
    -- Check res.ok (live target handle) before reading boolean res.value
    if res.ok and res.value then
        local n = ccb.state.character.get("barrier_melee_blocks", 0) + 1
        ccb.state.character.set("barrier_melee_blocks", n)
    end
end, 1)
ccb.runtime.hook("on_creature_melee_attacked", "count_barrier_blocks")
```

**Payload and parameter notes:**
- `payload` carries `attacker`, `target`, and `weapon` handles; guard against `nil` first.
- `ccb.services.effects.has(creature, effect)` accepts optional body-part and minimum-intensity arguments; check `res.ok` before reading `res.value`.
- `ccb.runtime.hook` replaces the retired `game.hooks.on` API.

Further reading: [Runtime & Events Reference](../api/lua/v1/reference/runtime-and-events.md) and [Hooks, State & Co-op Cookbook](../api/lua/v1/cookbook/hooks-state-and-coop.md).
