---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: subsystems.character
title: 角色与生物系统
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/subsystems/character/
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
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28subsystems.character%29%3A+&body=Document+ID%3A+subsystems.character%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 角色与生物系统技术手册

你可以把游戏里的角色拆成两样东西来理解：**一副“身体”，加上一份“谁在操作这副身体”的笔记。** 在 CCB 里，玩家和 NPC 共用同一套身体结构（`Character`），只有玩家独有的地图记忆、随从列表和日记才单独放在会话笔记（`PlayerSessionState`）里。

这样设计以后，怪物、NPC 和玩家走同一套受伤、穿衣和状态效果规则，不会再出现“玩家一套代码、NPC 另一套代码”的老毛病。

> **重要变化**：旧版 `class avatar` 以及 `game.*` / `events.on` 接口已移除。Lua 脚本一律通过 `require("ccb")` 和带安全编号检查的 `GameHandle` 操作角色。

## 1. 核心概念与 C++ 源码位置

| 概念 | 大白话作用 | C++ 类与文件 |
| --- | --- | --- |
| 生物底座 | 所有会动的生物共有的属性：位置、行动点数、速度、血量、状态效果 | `Creature`（`src/domains/creatures/creature.h`） |
| 人形身体 | 玩家和 NPC 共用：12 个身体部位、穿戴装备、手持武器、技能和变异 | `Character`（`src/domains/character/character.h`） |
| 玩家会话笔记 | 只有玩家需要保存的东西：地图记忆、兴趣点、随从 ID、步数与热量记录 | `PlayerSessionState`（`src/domains/character/player_session_state.h`） |
| 控制权归属 | 决定当前镜头跟着谁、玩家正在控制哪副身体 | `player_control_registry` / `player_control_modes` |
| 怪物实体 | 挂着怪物模板（`mtype`），负责寻路 AI 和特殊攻击 | `monster`（`src/domains/creatures/monster.h`） |

## 2. 12 个身体部位各自管什么

| 部位编号（`body_part`） | 对应部位 | 受伤或穿戴后的影响 |
| --- | --- | --- |
| `"head"` / `"torso"` | 头部 / 躯干 | 致命部位，归零即死亡；躯干承载核心负重和护甲 |
| `"eyes"` / `"mouth"` | 眼部 / 嘴部 | 影响视野清晰度、强光致盲以及防毒面具防护 |
| `"arm_l"` / `"arm_r"` | 左臂 / 右臂 | 影响挥击速度、瞄准稳度和格挡能力 |
| `"hand_l"` / `"hand_r"` | 左手 / 右手 | 影响精细制作、握持物品与灵巧判定 |
| `"leg_l"` / `"leg_r"` / `"foot_l"` / `"foot_r"` | 双腿 / 双脚 | 影响移动速度、翻越地形和奔跑耐力消耗 |

## 3. Lua 示例：检查血量、减轻疼痛并加状态

先用 `ccb.services.types.id` 把字符串转成强类型编号，再调用 `ccb.services.characters` 和 `ccb.services.effects`：

```lua
local ccb = require("ccb")
local function calm_if_hurt(actor)
    -- 将部位名转为强类型 GameId，避免拼错类别
    local torso = ccb.services.types.id("body_part", "torso")
    local hp_res = ccb.services.characters.hp(actor, torso)
    -- 先检查 ok（防止句柄失效），躯干血量低于 20 点时再处理
    if hp_res.ok and hp_res.value < 20 then
        -- 减轻 10 点疼痛；未填写的饥饿、耐力等属性保持不变
        ccb.services.characters.adjust(actor, { pain = -10 })
        local eff = ccb.services.types.id("effect", "adrenaline")
        -- 构造 60 回合（turn）的持续时间并施加肾上腺素状态
        local dur = ccb.services.time.duration(60, "turn")
        ccb.services.effects.add(actor, eff, dur)
    end
end
```

**参数与返回值说明：**
- `actor`（`GameHandle`，必填）：要操作的角色句柄，通常来自回调上下文或事件载荷。
- `ccb.services.types.id(kind, name)`（必填）：把 `"body_part"`、`"effect"` 等类别和名称转成强类型 `GameId`，防止拼错类别。
- `ccb.services.characters.hp(actor, body_part)`：返回结果表（含 `ok` 和 `value`），先判断 `hp_res.ok` 再读 `hp_res.value`。
- `ccb.services.characters.adjust(actor, adjustments)`：按整数差值调整状态，支持 `pain`、`moves`、`stamina`、`hunger`、`thirst` 等字段（未填项不变）。
- `ccb.services.effects.add(actor, effect, duration)`：给角色添加指定持续时间的状态效果；时间长度用 `ccb.services.time.duration(数值, "turn")` 构造。

## 4. Lua 示例：监听角色获得状态效果

联机时可能同时有多个玩家和 NPC，事件里一定从 `event.actors.character` 取真正触发事件的那个人：

```lua
local ccb = require("ccb")
-- 注册载荷版本为 1 的事件回调，确保读档后仍能稳定分发
ccb.runtime.handler("log_effect_gain", function(event)
    -- 从事件载荷取实际触发角色句柄，避免在联机或 NPC 场景误当成本地玩家
    local actor = event.actors and event.actors.character
    if actor == nil then return end
    -- 读取角色持久计数（未设置时默认回退为 0），累加后写回存档状态
    local n = ccb.state.character.get("effect_triggers", 0) + 1
    ccb.state.character.set("effect_triggers", n)
end, 1)
ccb.runtime.on("game:character_gains_effect", "log_effect_gain")
```

- `ccb.runtime.handler(name, fn, version)`：注册可存档识别的处理函数，末尾 `1` 是版本号。
- `event.actors.character`：触发这次事件的角色句柄；判空后再使用更安全。
- `ccb.state.character.get(key, default)`：读取挂在该角色身上的持久变量，没有时返回 `default`（这里为 `0`）。

延伸阅读：[C++ Character 子系统](../cpp/character.md)、[服务字典参考](../api/lua/v1/reference/services.md)、[钩子、状态与合作实战](../api/lua/v1/cookbook/hooks-state-and-coop.md)。
