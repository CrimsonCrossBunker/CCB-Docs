---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.dialogue-and-missions
title: Cookbook：NPC 对话树、阵营、营地与任务
language: zh_CN
status: active
doc_type: how-to
audiences:
- mod-author
- api-user
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/dda/dialogue_effects.lua
- data/mods/dda/factions.lua
- data/mods/dda/faction_missions.lua
source_symbols:
- extend_topic
- register_topic
- define_mission
- Faction
source_queries:
- PlatformDialogueContext
- CcbMissionsApi
source_fingerprint: c610e072fc1ee01eeea93a2a672020671ce075737652a651eac113a195423ef6
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: b433f209e5c4fe7545bb5e2c039929490bfab6821f1a0c2db186b24f933ef974
prerequisites:
- api.lua.platform-v1.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/dialogue-and-missions/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/dialogue-and-missions/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/dialogue-and-missions/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/dialogue-and-missions/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/dda/dialogue_effects.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/dialogue_effects.lua
- path: data/mods/dda/factions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/factions.lua
- path: data/mods/dda/faction_missions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/faction_missions.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.dialogue-and-missions%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.dialogue-and-missions%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# NPC 对话树、阵营、营地与任务（实战手册）

在 CCB 中，你可以直接用 Lua 写会动态变台词、能做口才检定、还能发奖励和派任务的 NPC 对话，不用再拼复杂的静态 JSON。

> **最容易写反的两个词，先记住！**
> - **`speaker` = 正在说话的玩家（或当前发起对话的角色）**
> - **`interlocutor` = 对面的 NPC（对话对象）**
>
> 例如想给玩家发一瓶净水，调用的是 `grant_item_to_speaker`；想检查对面 NPC 身上有没有某状态，调用的是 `has_interlocutor_effect`。

---

## 1. 写一段带检定和奖励的新对话（`register_topic`）

用 `ccb.dialogue.register_topic` 注册一个全新对话节点，可以在 `dynamic_line` 里按实时状态拼接台词，在 `on_action` 里做口才检定并给玩家发道具：

```lua
local ccb = require("ccb")
local services = ccb.services

local function try_persuade(ctx)
    if ctx:roll_trial("PERSUADE", 40, "speech") then
        ctx:grant_item_to_speaker(services.types.id("item", "water_clean"))
    else
        ctx:end_interlocutor_conversation()
    end
end
```

再把这个函数挂到对话节点 `MY_TALK_RELAY_HUB` 的选项上：

```lua
ccb.dialogue.register_topic {
    id = "MY_TALK_RELAY_HUB",
    dynamic_line = function(ctx)
        return services.translate("滤芯正常。任务数：") .. tostring(ctx:assigned_mission_count())
    end,
    responses = {
        {
            text = "[说服] 分一点净水。", text_translation = {}, topic = "TALK_NONE",
            on_action = try_persuade, success_opinion = { trust = 2, value = 1 },
        },
        { text = "再见。", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

### 逐项看懂它

- **`dynamic_line`**：可以写固定字符串，也可以写返回字符串的函数。**函数里**请把需要翻译的固定片段逐个包进 `services.translate(...)`，再用 `..` 拼接数字或变量，避免破坏翻译键。
- **`text_translation = {}` / `dynamic_line_translation = {}`**：静态台词需要进入翻译文件提取时，请显式附上这个空表；不加的话字符串会保持原样不提取。
- **`ctx:roll_trial(kind, difficulty, skill)`**：发起口才检定（如 `"PERSUADE"`），成功返回 `true`。
- **`topic = "TALK_NONE"`**：停留在当前菜单；`"TALK_DONE"` 表示正常结束对话。
- **打开交易**：另加一个选项并在 `on_action` 里调用 `ctx:start_trade()` 即可进入交易界面。

---

## 2. 给原版 NPC 对话安全插入一个新选项（`extend_topic`）

不想覆盖原版 NPC 整段台词？用 `ccb.dialogue.extend_topic` 只往原版话题（如 `TALK_STRANGER_NEUTRAL`）里追加自己的按钮：

```lua
local ccb = require("ccb")

ccb.dialogue.extend_topic {
    id = "TALK_STRANGER_NEUTRAL",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "净水中继站那边情况怎么样？",
            text_translation = {},
            topic = "MY_TALK_RELAY_HUB",
            condition = function(ctx)
                return ctx:has_speaker() and ctx:has_interlocutor()
            end,
        },
    },
}
```

### 逐项看懂它

- **`insert_before_standard_exits = true`**：把新选项插在“再见”等标准退出项前面，避免排到最底部被淹没。
- **`condition(ctx)`**：返回 `true` 才显示这个按钮。检查 `ctx:has_speaker()` 和 `ctx:has_interlocutor()` 能确保双方角色都存在。

---

## 3. 定义阵营并调整声望与营地口粮

先用 `ccb.content.Faction` 定义新阵营，再在运行时用 `services.factions` 改声望、用 `services.camps` 管营地口粮（必须显式传操作者 `speaker` 句柄）：

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.content.add(ccb.content.Faction {
    id = "my_cleanwater_guild", name = "净水行会",
    description = "负责维护城市净水节点的工程师团体。",
    likes = 10, respects = 10, trusts = 5, known = true, consumes_food = true,
})

ccb.runtime.handler("my_reward_faction", function(speaker, omt_pos)
    local fac_id = services.types.id("faction", "my_cleanwater_guild")
    services.factions.modify_reputation(fac_id, { trusts = 5, respects = 3 })
    local camps = services.camps.list(omt_pos, { limit = 10 })
    if camps.ok and camps.value and #camps.value.items > 0 then
        services.camps.food.add(camps.value.items[1].handle, speaker, 2500)
    end
end, 1)
```

### 逐项看懂它

- **`Faction` 字段默认值**：`name` 不填默认取 `id`；`description` **不接受 `plural_text`**。
- **为什么营地操作要传 `speaker`？** 多人模式下没有隐式“唯一主角”，`services.camps.food.add(camp, manager, kcal)` 会严格核对 `manager` 是否有权管理该营地。

---

## 4. 新建任务并派发给指定玩家（`Mission`）

用 `content.Mission` 定义任务内容和奖励回调，运行时按 **预留（`reserve`）-> 分配（`assign`）-> 设目标（`set_target`）-> 选中（`select`）** 四步发给对应的玩家：

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_mission_done", function(payload)
    if payload.character and payload.character:is_valid() then
        services.inventory.give(payload.character, services.types.id("item", "water_clean"), 2)
    end
end, 1)

local m = ccb.content.Mission {
    id = "my_deliver_cell", name = "运送净水电容",
    description = "带一块净水电容前往中继站。",
    goal = "MGOAL_FIND_ITEM", difficulty = 2, value = 1500,
    origins = { "ORIGIN_SECONDARY" }, item = "battery", item_count = 1,
}
m:finish_with("my_mission_done")
ccb.content.add(m)
```

下面把任务正式派发给对话里的 `speaker`（同样适用于 `:start_with` 和 `:fail_with` 回调）：

```lua
local function assign_relay_mission(speaker, omt_target)
    local m_id = ccb.services.types.id("mission", "my_deliver_cell")
    local res = ccb.services.missions.reserve(m_id)
    if not res.ok or not res.value then return false end
    local token = res.value.token
    if ccb.services.missions.assign(speaker, token).ok then
        ccb.services.missions.set_target(speaker, token, omt_target)
        ccb.services.missions.select(speaker, token)
        return true
    end
    return false
end
```

### 逐项看懂它

- **`item_count`（可选）**：找物类任务所需数量，**默认 `1`**。
- **回调阶段**：`:start_with`（接取时）、`:finish_with`（完成时）、`:fail_with`（失败时），都能拿到 `payload.character` 和 `payload.mission_type`。
- **多人隔离**：每位玩家的任务列表各自独立，分配和追踪都必须显式传入 `owner`（即 `speaker`）。

---

## 5. 定义阵营营地外派任务（`FactionMission`）

`FactionMission` 用来定义营地公告板上的派遣任务卡片（名称、难度、风险、耗时描述与岗位数）。注意该类型的所有文本字段都**不接受 `plural_text`**：

```lua
local ccb = require("ccb")

local camp_task = ccb.content.FactionMission {
    id = "my_camp_filter_run",
    name = "检修滤芯管线",
    desc = "派同伴去清理外围水站并带回备用滤材。",
    skill = "mechanics",
    difficulty = "DIFF_EASY",
    risk = "RISK_LOW",
    time = "约 4 小时",
    positions = 2,
    effects = { "恢复营地少量净水产出" },
}
ccb.content.add(camp_task)
```

### 逐项看懂它

- **`id`、`name`、`desc`（必填）**：`description` 可作为 `desc` 的别名；`positions` 范围为 `0..65535`。
- **链式写法**：除了表字段，也可以继续链式调用 `:items_label(...)`、`:add_items_possibility(...)`、`:add_effect(...)`、`:footer(...)` 分步补充。

> **继续查参数与下一步**：完整对话上下文方法见 [对话 API 字典](../reference/dialogue.md)；静态 `.data.lua` 规则版对话写法见 [声明式对话与界面条件参考](../reference/declarative-dialogue.md)；下一步学习钩子与多人隔离：[事件钩子、持久状态与多人协同](hooks-state-and-coop.md)。
