---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.character
title: 角色与生物系统技术手册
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/character/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.character%29%3A+&body=Document+ID%3A+subsystems.character%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 角色与生物系统技术手册

本手册说明 **Cataclysm: Cleanwater Bomb（CCB）** 在四层重构后的角色（`Character`）、玩家会话状态（`PlayerSessionState`）、生物（`Creature` / `monster` / `npc`）实体架构，以及通过 **Lua Platform v1（`require("ccb")`）** 操作角色与状态效果的契约。

> **架构变更**：旧版 `class avatar` 与 `game.*` / `events.on` 接口均已移除。玩家与 NPC 统一由同构 `Character` 建模，脚本调用统一使用代际安全的 `GameHandle`。

---

## 1. 实体模型与分层边界（L1 `src/domains/character/` & `src/domains/creatures/`）

* **`Creature`（`src/domains/creatures/creature.h`）**：生物基础类，封装坐标、移动点数（`moves`）、速度、基础属性、状态效果表（`effects_map`）与伤害接收契约（已剥离 UI `viewer` 耦合）。
* **`Character`（`src/domains/character/character.h`）**：同构人形角色模型，统一服务玩家与 NPC；管理 12 个身体部位、装备穿戴、手持物品、技能、熟练度、变异与活动状态。
* **`PlayerSessionState`（`src/domains/character/player_session_state.h`）**：承载玩家会话独有字段（`local_player_id`、`map_memory`、关注点、`follower_ids`、`movecounter`、`daily_calories`），与 `player_control_registry` / `player_control_modes` 解耦控制权。
* **`monster`（`src/domains/creatures/monster.h`）**：挂载 `mtype` 原型、AI 寻路与特殊攻击。

---

## 2. 身体部位与解剖模型

`Character` 按注册表 `body_part` ID 管理独立部位生命值与护甲覆盖：

| 部位标识符 (`body_part`) | 部位 | 关键机制影响 |
| --- | --- | --- |
| `"head"` / `"torso"` | 头部 / 躯干 | 致命部位，HP 归零导致死亡；躯干承载核心负重与护甲 |
| `"eyes"` / `"mouth"` | 眼部 / 嘴部 | 影响视野清晰度、闪光致盲与防毒/呼吸防护 |
| `"arm_l"` / `"arm_r"` | 左臂 / 右臂 | 影响近战武器挥舞、瞄准稳定性与格挡 |
| `"hand_l"` / `"hand_r"` | 左手 / 右手 | 影响精细制作、握持容量与敏捷检定 |
| `"leg_l"` / `"leg_r"` / `"foot_l"` / `"foot_r"` | 腿部 / 脚部 | 影响移动速度、翻越地形与奔跑耐力消耗 |

---

## 3. Lua Platform v1 核心角色与效果接口

在 Platform v1 中，先通过事件或任务上下文获得代际安全句柄 `GameHandle`，再调用 `ccb.services.characters` 与 `ccb.services.effects`（需传入 `ccb.services.types.id(...)` 构造的强类型 `GameId`）：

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
        context:message("紧急肾上腺素激活，疼痛暂时缓解。")
    end
    return 0
end, 1)
```

---

## 4. 事件订阅与多角色归属（`ccb.runtime.on`）

订阅角色状态事件时，优先从 `event.actors.character` 获取实际触发角色句柄，避免误用本地玩家的 `ccb.services.characters.avatar()` 从而破坏合作联机或 NPC 隔离：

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

更多服务接口与案例请查阅 [C++ Character 子系统](../cpp/character.md)、[状态、任务与表现参考](../api/lua/v1/reference/services.md)与[钩子、状态与合作实战](../api/lua/v1/cookbook/hooks-state-and-coop.md)。
