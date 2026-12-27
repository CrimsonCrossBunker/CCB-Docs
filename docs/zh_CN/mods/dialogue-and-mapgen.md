---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.dialogue-and-mapgen
title: 声明式 NPC 对话与脚本化地图生成
language: zh_CN
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Sky_Island/raid_information.lua
source_symbols:
- CcbPlatformDialogueApi.register_topic
- CcbPlatformDialogueApi.extend_topic
- CcbPlatformDialogueApi.limits
- PlatformDialogueContext
- ScriptMapgenContext
- MapgenPatch
- CcbMapgenApi.apply
- CcbMapgenApi.run_update
- CcbMapgenApi.on_postprocess
source_queries: []
source_fingerprint: e2c29ed5170d2bbf7f5c541fe9924d2a83045e20eb1ad1a6da6fb2eb66ce9867
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 324a5cfb64bc0d30ed1a08cd39b30febc8c48f037749ededdec26f5810a456aa
prerequisites:
- mods.native-hooks-and-events
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/dialogue-and-mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/dialogue-and-mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/dialogue-and-mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/dialogue-and-mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Sky_Island/raid_information.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Sky_Island/raid_information.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.dialogue-and-mapgen%29%3A+&body=Document+ID%3A+mods.dialogue-and-mapgen%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 声明式 NPC 对话与脚本化地图生成

本章覆盖两个最常用于打造叙事与世界观内容的系统：**声明式 NPC 对话（`ccb.dialogue`）** 与 **脚本化/声明式地图生成（`MapgenPatch` / `ScriptMapgenContext`）**。

本章配套字典：[对话字典](../api/lua/v1/reference/dialogue.md) · [声明式对话指南](../api/lua/v1/reference/declarative-dialogue.md) · [服务字典：地图与地图生成](../api/lua/v1/reference/services.md)。

## 第一部分：声明式 NPC 对话（`ccb.dialogue`）

`ccb.dialogue` 将对话主题直接注册到原生 NPC 对话窗口，支持延迟翻译、条件过滤、好感变动、检定与回调动作。

### 1. 注册主题：`ccb.dialogue.register_topic`

```lua
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "SAMPLE_SCOUT_GREETING",
    -- 静态文本如需翻译，需显式附带 dynamic_line_translation = {}（可含 context）
    dynamic_line = function(ctx)
        if ctx:by_radio() then
            return ccb.services.translate("Static crackles: State your business.")
        end
        local name = ctx:get_string("last_topic_tag") or "traveler"
        return ccb.services.translate("Stay sharp, ") .. name .. "."
    end,
    on_enter = function(ctx)
        ctx:set_conditional("sample_greeted", true)
    end,
    responses = {
        {
            text = "Can you spare a purification filter?",
            text_translation = {},
            condition = function(ctx)
                return not ctx:evaluate_conditional("sample_gave_filter")
            end,
            on_action = function(ctx, trial_success)
                if trial_success then
                    ctx:set_conditional("sample_gave_filter", true)
                    ctx:grant_item_to_speaker("sample_filter_core")
                end
            end,
            success_opinion = { trust = 1 },
            topic = "SAMPLE_SCOUT_GREETING",
        },
        {
            text = "Let's trade.",
            text_translation = {},
            on_action = function(ctx)
                ctx:start_trade()
            end,
            topic = "TALK_DONE",
        },
        {
            text = "I have to go.",
            text_translation = {},
            topic = "TALK_DONE",
        },
    },
}
```

### 2. 扩展已有主题：`ccb.dialogue.extend_topic`

不覆盖原主题，而是把额外选项安全插入原生或他方 Mod 的对话主题：

```lua
local ccb = require("ccb")

ccb.dialogue.extend_topic {
    id = "TALK_FRIEND",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "Tell me about the clean-water relay.",
            text_translation = {},
            topic = "SAMPLE_SCOUT_GREETING",
        },
    },
}
```

### 3. `PlatformDialogueContext` 与限制

常用上下文方法：

- 参与者与场景：`ctx:speaker()`、`ctx:interlocutor()`、`ctx:has_speaker()`、`ctx:has_interlocutor()`、`ctx:by_radio()`、`ctx:reason()`。
- 变量与标记：`ctx:get/set/remove`、`ctx:get_string/get_number`、`ctx:set_conditional/evaluate_conditional`、`ctx:speaker_variable_string/interlocutor_variable_string`。
- 检定与原生动作：`ctx:trial_chance(kind, difficulty, skill)`、`ctx:roll_trial(...)`、`ctx:start_trade()`、`ctx:end_interlocutor_conversation()`、`ctx:purchase_pet(monster_type, options)`。
- 配额查询：`ccb.dialogue.limits()` 返回主题数、扩展数、每主题选项数、ID 与文本字节上限。
- 选项级进阶字段：`text_condition` + `false_text`（动态改写禁用/未满足选项文案）、`switch` / `default`（互斥分支）、`success_consequence`（`'none'|'hostile'|'helpless'|'action'`）、`on_select`（覆盖下一主题）。

> **互斥提醒**：同一个 `topic_id` 不能同时被 `ccb.dialogue.register_topic` 和底层渲染钩子 `ccb.runtime.dialogue_topic` 注册。

## 第二部分：声明式与脚本化地图生成

CCB 把地图生成分为三层能力，按控制粒度递增：

1. **静态有序布局**：在 `.data.lua` 中使用 `ccb.content.define_mapgen` / `define_mapgen_palette` 定义常规 overmap/nested/update 地图。
2. **结构化补丁 `MapgenPatch`**：用纯 Lua 函数描述地形、家具、怪物组/单体放置，既可用于加载期更新定义，也可在运行时按事务应用。
3. **过程式回调 `ScriptMapgenContext`**：在生成单格 OMT 时逐格读写地形、家具、陷阱、物品、电脑终端与后提交 NPC/区域队列。

### 1. 使用 `MapgenPatch` 编写可复用更新补丁

```lua
local ccb = require("ccb")

-- 注册加载期 update_mapgen
ccb.content.add_update_mapgen {
    id = "sample_relay_outpost_update",
    build = function(layout)
        layout:keep_orientation()
        layout:preserve_tile_contents()
        layout:terrain({ 8, 15 }, { 8, 15 }, "t_metal_floor")
        layout:furniture(11, 11, "f_sample_terminal")
        layout:spawn_monster("mon_sample_drone", 12, 12, { chance = 100, repetitions = 1 })
    end,
}

-- 也可在 world_ready 后动态构建补丁并运行
local function patch_tile_immediate(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_sample_grating")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

运行时应用方式对比：

| API | 事务性 | 说明 |
| --- | --- | --- |
| `ccb.services.mapgen.apply(target, update_token, options?)` | **严格事务** | 仅在 `value.state == "committed"` 时返回 `ok = true`；失败返回 `rejected` / `rolled_back` / `rollback_failed` |
| `ccb.services.mapgen.run_update(target, token_or_patch, options?)` | 非事务立即执行 | 可直接传 `MapgenPatch`，外部 NPC/载具/区域副作用不会回滚 |
| `ccb.services.mapgen.schedule_update(target, update_token, delay, key?)` | 延迟定时事件 | `delay` 必须为正数 `TimeDuration` |

### 2. 使用 `ScriptMapgenContext` 编写脚本化地图回调

通过 `ccb.services.mapgen.on_generate(handler_id, options?)`（主生成器）或 `on_postprocess(handler_id, options?)`（后处理）注册回调。回调接收 `{ context = ScriptMapgenContext }`：

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    if not ctx or not ctx:valid() then
        return
    end

    -- 确定性随机与地形铺设
    for x = 6, 17 do
        for y = 6, 17 do
            if x == 6 or x == 17 or y == 6 or y == 17 then
                ctx:set_terrain_id(x, y, "t_wall_metal")
            else
                ctx:set_terrain_id(x, y, "t_metal_floor")
            end
        end
    end

    ctx:set_furniture_id(11, 11, "f_sample_terminal")
    ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")
    ctx:set_item_faction(10, 10, 14, 14, "your_followers")

    if ctx:random_chance(1, 2) then
        ctx:place_monster(13, 13, "mon_sample_drone", 1, false, "", false)
    end

    -- 外部 NPC 与全局区域必须通过队列在地图事务提交后安装（每回调各上限 128 条）
    ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
    ctx:queue_zone(6, 6, 17, 17, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
end, 1)

ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

### 地图回调事务边界提醒

- 回调期间普通 `ccb.services.*` 写入会被阻止；请只通过 `ScriptMapgenContext` 操作当前 OMT。
- 回调失败时，地形/家具/陷阱/物品与 `set_item_faction` 会随子图回滚，已排队的 `queue_npc` / `queue_zone` 会被丢弃。
- 地图事务提交后，引擎按“先区域、后 NPC（带 `unique_id` 去重）”的顺序执行后提交安装；即时 `place_npc` / `place_zone` 在回调中不可用。
- 使用 `ctx:operations_remaining()` 可检查剩余操作预算，避免失控循环。

下一步：**[第 6 章：调试控制台、热重载、IDE 补全与自动化测试](./debugging-and-testing.md)**。
