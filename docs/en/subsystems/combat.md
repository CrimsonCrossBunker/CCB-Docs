---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.combat
title: Combat and Damage Manual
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
source_fingerprint: bf791e3b2c7263dd85c8b820b61045691e1312115b035452ea7fc447cdda8425
authority: source-and-tests
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: c54cc18e94defcb1f979b0810ffc7a1e36951949b1fb7f645b7e0adcdeb53929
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: src/domains/combat/combat_system.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/combat_system.h
- path: src/domains/combat/damage.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/damage.h
- path: src/domains/combat/melee_attack.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/melee_attack.cpp
- path: src/domains/combat/ballistics.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/domains/combat/ballistics.cpp
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.combat%29%3A+&body=Document+ID%3A+subsystems.combat%0ALanguage%3A+en%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Combat and Damage Manual

This manual explains the post-refactor **Cataclysm: Cleanwater Bomb (CCB)** combat pipeline in L1 (`src/domains/combat/`), damage types, coverage and armor absorption, and how **Lua Platform v1 (`ccb.runtime.hook` / `ccb.services.characters`)** subscribes safely to combat hooks.

---

## 1. L1 Combat Boundaries (`src/domains/combat/`)

All combat resolution operates through explicit `WorldRuntime&`, `Creature` / `Character` references, and `WorldMutationLog`:

* **`damage.h` / `damage.cpp`**: Defines `damage_type`, `damage_instance`, and `dealt_damage_instance`.
* **`combat_system.h` / `combat_system.cpp` & `melee_attack.cpp`**: Resolves melee hit rolls, dodge, block, martial arts techniques, and body part selection. Any interactive confirmation (such as collateral warning prompts) uses `ChoiceSpec` / `ChoiceSession` rather than modal popups.
* **`ballistics.cpp` / `ranged.cpp` / `dispersion.cpp`**: Handles projectile dispersion, recoil, and line-of-fire traversal.
* **`explosion.cpp` / `turret.cpp`**: Handles blast waves, shrapnel, and automated turret targeting.

---

## 2. Damage Types and Armor Resolution Pipeline

| Damage Type | Physical Behavior |
| --- | --- |
| `"bash"` | Blunt kinetic impact; can bruise or fracture even through flexible outer layers |
| `"cut"` | Edged slashing; resisted strongly by rigid plates, causes bleeding on penetration |
| `"pierce"` | Concentrated point penetration through armor gaps |
| `"bullet"` | High-velocity projectile energy mitigated by ballistic plates |
| `"acid"` / `"electric"` / `"heat"` | Chemical degradation, conductive shock, and thermal burns |

```mermaid
flowchart TD
    Attack["Attack initiated: damage_instance"] --> RollCoverage{"Roll body-part armor coverage"}
    RollCoverage -- "Hits armor layer" --> ArmorAbsorption["Absorb & degrade outer-to-inner armor"]
    RollCoverage -- "Bypasses coverage" --> RawFlesh["Direct hit on exposed body part"]
    ArmorAbsorption --> ResidualDamage["Compute residual penetrating damage"]
    ResidualDamage --> BodyDamage["Apply HP loss & emit WorldMutationLog event"]
    RawFlesh --> BodyDamage
```

---

## 3. Lua Platform v1 Combat Hooks (`ccb.runtime.hook`)

Lua scripts subscribe through the `IScriptHookRegistry` / `LuaScriptHookAdapter` callback inversion boundary using `ccb.runtime.hook` (replacing retired `game.hooks.on`):

```lua
local ccb = require("ccb")

ccb.runtime.handler("example_combat_barrier_hook", function(payload)
    if not payload or payload.target == nil then
        return
    end
    local barrier = ccb.services.types.id("effect", "energy_barrier")
    local has_res = ccb.services.effects.has(payload.target, barrier)
    if has_res.ok and has_res.value then
        local hits = ccb.state.character.get("barrier_melee_blocks", 0) + 1
        ccb.state.character.set("barrier_melee_blocks", hits)
    end
end, 1)

ccb.runtime.hook("on_creature_melee_attacked", "example_combat_barrier_hook")
```

See [Platform v1 Runtime & Events Reference](../api/lua/v1/reference/runtime-and-events.md) and [Hooks, State & Co-op Cookbook](../api/lua/v1/cookbook/hooks-state-and-coop.md).
