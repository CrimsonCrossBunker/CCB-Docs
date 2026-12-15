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
- data/mods/dda/dialogue_handlers.lua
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
source_fingerprint: 29c194ccb19866673a21d763e97eacec31d97777ec5b08cbadc16b286c5eea4f
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: d15c83b3ec72c8df11a8da3aa8402e13a984c402d90aa7327e501f67deb71993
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/dda/dialogue_handlers.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/dialogue_handlers.lua
- path: data/mods/dda/factions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/factions.lua
- path: data/mods/dda/faction_missions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/faction_missions.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.dialogue-and-missions%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.dialogue-and-missions%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook：类型化 NPC 对话树、派系、营地与任务

CCB 用 **类型化 Lua 对话表（`ccb.dialogue`）**、**派系/营地/任务服务**与 **原生 `Mission` 构建器**彻底取代传统静态 JSON `talk_topic` + EOC 拼装。

---

## 1. 注册与扩展类型化 NPC 对话树（`ccb.dialogue`）

使用 `ccb.dialogue.register_topic` 创建新话题，用 `ccb.dialogue.extend_topic` 向原版既有话题（如 `TALK_STRANGER_NEUTRAL`）安全插入新选项；所有条件判断、口才检定（`roll_trial`）、交易触发（`start_trade`）和好感调整（`success_opinion`）均通过强类型描述符和 `PlatformDialogueContext` 完成：

```lua
local ccb = require("ccb")
local services = ccb.services

-- 1) 扩展原生对话入口，在标准退出项之前插入分支
ccb.dialogue.extend_topic {
    id = "TALK_STRANGER_NEUTRAL",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "How are the cleanwater relays holding up?",
            text_translation = {},
            topic = "CB_TALK_RELAY_HUB",
            condition = function(context)
                return context:has_speaker() and context:has_interlocutor()
            end,
        },
    },
}

-- 2) 注册全新对话节点，含动态文本、条件分支、检定与交易
ccb.dialogue.register_topic {
    id = "CB_TALK_RELAY_HUB",
    dynamic_line = function(context)
        local count = context:assigned_mission_count()
        return services.translate("The filters are stable. Active assignments: ") .. tostring(count)
    end,
    responses = {
        {
            text = "[Persuade] Share reserve supplies with our team.",
            text_translation = {},
            topic = "TALK_NONE",
            on_action = function(context)
                if context:roll_trial("PERSUADE", 40, "speech") then
                    context:grant_item_to_speaker(services.types.id("item", "water_clean"))
                    context:set_speaker_variable_string("cb_relay_aid_granted", "yes")
                else
                    context:end_interlocutor_conversation()
                end
            end,
            success_opinion = { trust = 2, value = 1 },
        },
        {
            text = "Let's trade gear.",
            text_translation = {},
            topic = "CB_TALK_RELAY_HUB",
            on_action = function(context)
                context:start_trade()
            end,
        },
        {
            text = "Stay sharp. Goodbye.",
            text_translation = {},
            topic = "TALK_DONE",
        },
    },
}
```

> **本地化提示**：静态 `dynamic_line` 和 `text` 若需接入 GNU gettext 翻译目录，必须显式附上 `dynamic_line_translation = {}` / `text_translation = {}`；在 `dynamic_line` 回调函数内，请对每个源文本片段单独调用 `ccb.services.translate(...)` 后用 `..` 拼接。

---

## 2. 派系声望与营地管理（`factions` & `camps`）

使用 `ccb.content.Faction` 声明新派系，在运行时通过 `ccb.services.factions` 与 `ccb.services.camps` 读写声望、外交关系、营地资源与工人调度（注意所有营地操作均须显式传入授权的 `manager` 角色句柄，不隐式假定单人全局玩家）：

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

content.add(content.Faction {
    id = "cb_cleanwater_guild",
    name = content.text("Cleanwater Guild"),
    description = content.text("Engineers maintaining municipal purification relays."),
    likes = 10,
    respects = 10,
    trusts = 5,
    known = true,
    consumes_food = true,
})

ccb.runtime.handler("cb_reward_faction_and_camp", function(speaker, omt_pos)
    local fac_id = services.types.id("faction", "cb_cleanwater_guild")
    services.factions.modify_reputation(fac_id, { trusts = 5, respects = 3 })

    local camp_page = services.camps.list(omt_pos, { limit = 10 })
    if camp_page.ok and camp_page.value and #camp_page.value.items > 0 then
        local camp_handle = camp_page.value.items[1].handle
        services.camps.food.add(camp_handle, speaker, 2500)
    end
end, 1)
```

---

## 3. 原生任务定义与运行时派发（`Mission` & `ccb.services.missions`）

使用 `ccb.content.Mission` 定义任务元数据，绑定 `:start_with`、`:finish_with` 和 `:fail_with` 命名回调；运行时通过 `reserve -> assign -> set_target -> select` 精确绑定到目标角色（多人 Co-op 中每个玩家各自持有独立的任务列表）：

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

ccb.runtime.handler("cb_mission_started", function(payload)
    if payload.character and payload.character:is_valid() then
        services.characters.add_msg_if_player(
            payload.character,
            "Mission started: %s",
            payload.mission_type.value
        )
    end
end, 1)

ccb.runtime.handler("cb_mission_finished", function(payload)
    if payload.character and payload.character:is_valid() then
        services.inventory.give(
            payload.character,
            services.types.id("item", "water_clean"),
            2
        )
    end
end, 1)

local mission_def = content.Mission {
    id = "cb_mission_deliver_cell",
    name = content.text("Deliver Purification Cell"),
    description = content.text("Bring a fresh purification capacitor cell to the relay."),
    goal = "MGOAL_FIND_ITEM",
    difficulty = 2,
    value = 1500,
    origins = { "ORIGIN_SECONDARY" },
    item = "lua_first_cleanwater_cell",
    item_count = 1,
}
mission_def:reward(2, "water_clean")
mission_def:start_with("cb_mission_started")
mission_def:finish_with("cb_mission_finished")
content.add(mission_def)

-- 对话响应中为显式 speaker 分配任务：
local function assign_relay_mission(speaker, omt_target)
    local res = services.missions.reserve(services.types.id("mission", "cb_mission_deliver_cell"))
    if not res.ok or not res.value then
        return false
    end
    local token = res.value.token
    local assigned = services.missions.assign(speaker, token)
    if assigned.ok then
        services.missions.set_target(speaker, token, omt_target)
        services.missions.select(speaker, token)
        return true
    end
    return false
end
```
