---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.combat
title: 战斗、伤害与护甲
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/combat/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.combat%29%3A+&body=Document+ID%3A+subsystems.combat%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 战斗、伤害与护甲结算技术手册

你可以把一次攻击想成**过四道关卡**：先看打没打中、有没有被格挡；再抽签看打中身体哪个部位的护甲；接着一层一层算防具吸走多少伤害；最后才扣剩下的血并通知 Lua 钩子。

## 1. 四步结算流程

```mermaid
flowchart TD
    A["1. 发起攻击 (damage_instance)"] --> B{"2. 掷部位护甲覆盖率"}
    B -- "打中护甲" --> C["3. 逐层减伤并磨损防具"]
    B -- "打中缝隙" --> D["4. 直接扣血并写变更日志"]
    C --> D
```

## 2. 常见伤害类型与 C++ 源码位置

| 伤害类型 | 通俗特点 |
| --- | --- |
| `"bash"`（钝击） | 砸击冲击力；隔着硬壳也可能震伤内部 |
| `"cut"`（斩击） | 刃口切割；硬甲很好挡，打穿肉容易流血 |
| `"pierce"`（穿刺） | 尖端集中穿透；更容易钻过护甲缝隙 |
| `"bullet"`（弹道） | 高速枪弹；主要靠防弹插板吸收 |
| `"acid"` / `"electric"` / `"heat"` | 腐蚀装备、电击麻痹与高温灼烧 |

| 战斗环节 | C++ 权威路径（`src/domains/combat/`） |
| --- | --- |
| 伤害结构定义 | `damage.h` / `damage.cpp`（`damage_type`、`damage_instance`） |
| 近战命中、格挡与部位选择 | `combat_system.{h,cpp}`、`melee_attack.cpp`（确认提示走 `ChoiceSpec`，不直接弹窗） |
| 枪械弹道、后坐力与散射 | `ballistics.cpp`、`ranged.cpp`、`dispersion.cpp` |
| 爆炸冲击波与炮塔 | `explosion.cpp`、`turret.cpp` |

## 3. Lua 示例：近战受击时统计护盾触发次数

引擎算完一次近战攻击后，会触发只读观察钩子 `on_creature_melee_attacked`：

```lua
local ccb = require("ccb")
-- 注册载荷版本为 1 的近战受击观察回调
ccb.runtime.handler("count_barrier_blocks", function(payload)
    -- 先校验载荷与受击者句柄非空，防止空引用报错
    if not payload or payload.target == nil then return end
    local barrier = ccb.services.types.id("effect", "energy_barrier")
    -- 不传身体部位时默认检查全身任意部位是否带有该状态
    local res = ccb.services.effects.has(payload.target, barrier)
    -- 先确认句柄有效（res.ok），且目标确实处于护盾状态（res.value）
    if res.ok and res.value then
        local n = ccb.state.character.get("barrier_melee_blocks", 0) + 1
        ccb.state.character.set("barrier_melee_blocks", n)
    end
end, 1)
ccb.runtime.hook("on_creature_melee_attacked", "count_barrier_blocks")
```

**参数与载荷字段说明：**
- `payload` 包含 `attacker`（攻击者句柄）、`target`（受击者句柄）与 `weapon`（武器句柄）；调用前先判空。
- `ccb.services.effects.has(creature, effect)`：检查目标是否带指定状态，可选第 3 参数指定部位、第 4 参数指定最低层数；返回值在 `res.value`（`boolean`）里。
- `ccb.runtime.hook` 取代了已移除的旧接口 `game.hooks.on`。

延伸阅读：[运行时与事件参考](../api/lua/v1/reference/runtime-and-events.md)、[钩子、状态与合作实战](../api/lua/v1/cookbook/hooks-state-and-coop.md)。
