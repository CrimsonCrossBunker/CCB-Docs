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
translation_source_fingerprint: 753fe9c6607e5bf3f32678238ba6c4024262975782f943a228f0b38ab4fdcc1b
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

# 写 NPC 对话与自定义房间

想让 NPC 跟玩家聊天、选选项拿奖励？想在荒野里刷出你亲手布置的小房间？这一章一步一步带你做出来。

写代码时随时翻字典：[对话字典](../api/lua/v1/reference/dialogue.md) · [声明式对话指南](../api/lua/v1/reference/declarative-dialogue.md) · [领域服务字典：地图与地图生成](../api/lua/v1/reference/services.md)。

## 第一部分：做一棵会送奖励的 NPC 对话树（`ccb.dialogue`）

我们要做的对话很简单：**侦察兵先打个招呼 → 玩家选 A（讨一个滤芯，没拿过就送一个并加好感）或 B（直接交易）或 C（再见）**。

### 1. 注册一个新对话节点：`ccb.dialogue.register_topic`

```lua
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "SAMPLE_SCOUT_GREETING",
    -- NPC 说的那句话；如果写固定字符串又想进翻译表，记得加 dynamic_line_translation = {}
    dynamic_line = function(ctx)
        if ctx:by_radio() then
            return ccb.services.translate("Static crackles: State your business.")
        end
        local name = ctx:get_string("last_topic_tag") or "traveler"
        return ccb.services.translate("Stay sharp, ") .. name .. "."
    end,
    -- 每次进入这段对话时顺手记个标记
    on_enter = function(ctx)
        ctx:set_conditional("sample_greeted", true)
    end,
    -- 玩家能点选的三个选项
    responses = {
        {
            text = "Can you spare a purification filter?",
            text_translation = {},
            -- 没拿过滤芯时才显示这个选项
            condition = function(ctx)
                return not ctx:evaluate_conditional("sample_gave_filter")
            end,
            -- 选下去后送物品（记得传带类型的物品 ID）
            on_action = function(ctx, trial_success)
                if trial_success then
                    ctx:set_conditional("sample_gave_filter", true)
                    local filter_id = ccb.services.types.id("item", "sample_filter_core")
                    ctx:grant_item_to_speaker(filter_id)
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

逐块看懂它：

- `id`：这段对话的唯一代号；选项里的 `topic` 填谁，点下去就跳到哪段对话（`TALK_DONE` 就是结束聊天）。
- `dynamic_line`：NPC 开口说什么。写成函数就能根据条件换台词，比如用对讲机说话时加一句“滋滋的电流声”。
- `condition`：决定玩家能不能看到这个选项。这里检查 `sample_gave_filter` 标记，送过一次就隐藏，防止无限白嫖。
- `on_action`：玩家点选后执行的事情。注意一个小常识：在 CCB 对话里，**`speaker` 指正在说话的玩家，`interlocutor` 指对面的 NPC**；而且 `ctx:grant_item_to_speaker(...)` 需要传 `ccb.services.types.id("item", "...")`。
- `success_opinion = { trust = 1 }`：顺手让 NPC 对你的信任度 +1。
- `text_translation = {}`：告诉翻译工具“这句选项文字也需要提取去翻译”。

### 2. 不重写原版对话，只往里面加一个新选项：`ccb.dialogue.extend_topic`

想让玩家在跟普通友好 NPC 聊天时，多出一个通往你这段剧情的入口？不用覆盖 `TALK_FRIEND`，直接往里插一项就行：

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

`insert_before_standard_exits = true` 会把新选项贴心地放在“再见”那些告别按钮前面。

### 3. 对话里常用的小帮手

- **看是谁在聊、怎么聊**：`ctx:speaker()`、`ctx:interlocutor()`、`ctx:has_speaker()`、`ctx:has_interlocutor()`、`ctx:by_radio()`、`ctx:reason()`。
- **记标记、读写变量**：`ctx:get/set/remove`、`ctx:get_string/get_number`、`ctx:set_conditional/evaluate_conditional`、`ctx:speaker_variable_string/interlocutor_variable_string`。
- **口才检定与原版动作**：`ctx:trial_chance(kind, difficulty, skill)`、`ctx:roll_trial(...)`、`ctx:start_trade()`、`ctx:end_interlocutor_conversation()`、`ctx:purchase_pet(monster_type, options)`。
- **看看数量上限**：`ccb.dialogue.limits()` 返回最多能注册多少主题、每个主题多少选项和文字长度上限。
- **选项进阶花样**：`text_condition` + `false_text`（条件不满足时改写提示文字）、`switch` / `default`（只显示第一条命中的选项）、`success_consequence`（`'none'|'hostile'|'helpless'|'action'`）、`on_select`（动态决定下一步跳哪个主题）。

> **小提醒**：同一个对话 `topic_id` 不能同时用 `ccb.dialogue.register_topic` 和更底层的 `ccb.runtime.dialogue_topic` 注册，选一种就行。

## 第二部分：搭一个你自己的小房间（地图生成）

想往地图上放东西，按省事程度有三种选择：

1. **最省事（静态模板）**：在 `.data.lua` 里用 `ccb.content.define_mapgen` / `define_mapgen_palette` 画现成蓝图。
2. **最适合改旧建筑（地图小补丁 `MapgenPatch`）**：写一小段 Lua 声明“把这几格铺成铁板、放台终端、刷只无人机”，既能在加载阶段挂上，也能进游戏后临时调用。
3. **最自由（逐格写代码 `ScriptMapgenContext`）**：地图块刚生成出来时，用循环一格一格砌墙、铺地板、摆物品、排 NPC。

### 1. 用 `MapgenPatch` 给地图打个小补丁

```lua
local ccb = require("ccb")

-- 在加载时注册一个地图更新补丁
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

-- 也可以等世界加载好后，临时拼一个补丁立刻铺下去
local function patch_tile_immediate(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_sample_grating")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

运行时改地图的三种方式：

| 函数 | 失败会退回吗？ | 适合干什么 |
| --- | --- | --- |
| `ccb.services.mapgen.apply(target, update_token, options?)` | **会，要么全改成功、要么全退回** | 需要严格保险的改动（`value.state == "committed"` 才算 `ok = true`；失败会返回 `rejected` / `rolled_back` / `rollback_failed`） |
| `ccb.services.mapgen.run_update(target, token_or_patch, options?)` | 不会，立刻生效 | 直接传一个 `MapgenPatch` 改地块（外部 NPC、载具和区域变动不会退回） |
| `ccb.services.mapgen.schedule_update(target, update_token, delay, key?)` | 定时触发 | 过一段时间（正数 `TimeDuration`）再应用补丁 |

### 2. 用 `ScriptMapgenContext` 亲手砌一间金属中继小屋

下面这段代码在普通草地（`field`）大地图格生成后，自动围出一圈 `6..17` 的金属小屋（单个大地图格是 `24×24` 小格），摆上一台终端、一块滤芯，有一半概率刷一只巡逻无人机，再安排一位侦察兵 NPC 和一块战利品区域：

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    if not ctx or not ctx:valid() then
        return
    end

    -- 围一圈金属墙，里面铺金属地板
    for x = 6, 17 do
        for y = 6, 17 do
            if x == 6 or x == 17 or y == 6 or y == 17 then
                ctx:set_terrain_id(x, y, "t_wall_metal")
            else
                ctx:set_terrain_id(x, y, "t_metal_floor")
            end
        end
    end

    -- 放家具、放物品，并标记成友好阵营所有
    ctx:set_furniture_id(11, 11, "f_sample_terminal")
    ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")
    ctx:set_item_faction(10, 10, 14, 14, "your_followers")

    -- 一半概率刷一只无人机
    if ctx:random_chance(1, 2) then
        ctx:place_monster(13, 13, "mon_sample_drone", 1, false, "", false)
    end

    -- NPC 和区域要排进队列，等房间造完由游戏统一摆上去（各最多 128 个）
    ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
    ctx:queue_zone(6, 6, 17, 17, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
end, 1)

ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

### 造房间时记住 4 件小事

- **只用 `ctx` 改当前地块**：回调运行期间，普通的 `ccb.services.*` 写入是被锁住的，免得改乱别的地图。想从头完全接管生成，把 `on_postprocess` 换成 `on_generate`。
- **失败会自动撤回**：如果代码半路报错，墙、地板、物品都会自动复原，排队里的 NPC 和区域也会一并取消。
- **先摆区域、再摆 NPC**：房间提交完毕后，游戏会自动按这个顺序落位，还会用 `unique_id` 防止同一个人刷出两次。回调里没有即时 `place_npc` / `place_zone`。
- **别写死循环**：随时可以用 `ctx:operations_remaining()` 看看这一格还剩多少次操作额度。

最后一章，我们学怎么进游戏开控制台排错、不重启刷新脚本，以及配好编辑器自动补全：**[第 6 章：进游戏调试与热重载](./debugging-and-testing.md)**。
