---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.combat
title: 战斗、伤害与护甲结算技术手册
language: zh_CN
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/combat/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.combat%29%3A+&body=Document+ID%3A+subsystems.combat%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 战斗、伤害与护甲结算技术手册

本手册介绍 **Cataclysm: Cleanwater Bomb（CCB）** 的四层战斗结算管线（L1 `src/domains/combat/`）、伤害类型、部位覆盖率与护甲吸收机制，以及通过 **Lua Platform v1（`ccb.runtime.hook` / `ccb.services.characters`）** 安全接入战斗事件的方式。

---

## 1. L1 战斗架构边界（`src/domains/combat/`）

重构后的战斗子系统位于 `src/domains/combat/`，全部状态修改围绕显式 `WorldRuntime&`、`Creature` / `Character` 与 `WorldMutationLog` 执行：

* **`damage.h` / `damage.cpp`**：定义 `damage_type`、`damage_instance` 与 `dealt_damage_instance`。
* **`combat_system.h` / `combat_system.cpp` & `melee_attack.cpp`**：执行近战命中、闪避、格挡、招式选择与部位命中；需要交互确认（如误伤提示或目标重选）时通过 `ChoiceSpec` / `ChoiceSession` 返回 `need_choice`，严禁阻塞弹窗。
* **`ballistics.cpp` / `ranged.cpp` / `dispersion.cpp`**：处理弹道、后坐力、散射角与跨格穿透。
* **`explosion.cpp` / `turret.cpp`**：处理爆破冲击波、破片与自动炮塔调度。

---

## 2. 伤害类型与护甲吸收流程

| 伤害类型 | 常见物理特征 |
| --- | --- |
| `"bash"`（钝击） | 动能冲击；即使未穿透刚性护甲也可引发内伤与骨折 |
| `"cut"`（斩击） | 刃口切割；易被硬质护甲阻挡，穿透后易触发流血 |
| `"pierce"`（穿刺） | 尖端集中穿透；对织物/护甲缝隙穿透力强 |
| `"bullet"`（弹道） | 高速动能枪弹；依赖防弹插板与护甲层级吸收 |
| `"acid"` / `"electric"` / `"heat"` | 腐蚀装备、导电痹伤与高温燃烧伤害 |

```mermaid
flowchart TD
    Attack["攻击发起: damage_instance"] --> RollCoverage{"判定部位覆盖率 coverage"}
    RollCoverage -- "命中防具层" --> ArmorAbsorption["逐层护甲吸收与耐久度磨损"]
    RollCoverage -- "穿透缝隙" --> RawFlesh["直接命中裸露部位"]
    ArmorAbsorption --> ResidualDamage["计算残余穿透伤害"]
    ResidualDamage --> BodyDamage["扣减目标部位 HP 并生成 WorldMutationLog 事件"]
    RawFlesh --> BodyDamage
```

---

## 3. Lua Platform v1 战斗钩子（`ccb.runtime.hook`）

脚本通过 `IScriptHookRegistry` / `LuaScriptHookAdapter` 反转接口接收同步战斗钩子；下面的 Platform v1 示例监听 `on_creature_melee_attacked` 并结合 `ccb.services.effects` 与 `ccb.state.character` 统计反击触发（不使用已移除的 `game.hooks.on`）：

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

更多战斗命令与近战/远程服务接口请查阅 [Platform v1 运行时与事件参考](../api/lua/v1/reference/runtime-and-events.md)与[钩子、状态与合作实战](../api/lua/v1/cookbook/hooks-state-and-coop.md)。
