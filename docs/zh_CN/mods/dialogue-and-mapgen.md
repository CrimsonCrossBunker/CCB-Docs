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
translation_source_fingerprint: 60e5ddd1c526b3c9165c4501e62c256ddea813e4034352e4bf906f81e3fcfad1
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

这一章拆成两部分，每一步只写一小段代码：先搭一棵会送滤芯的 NPC 对话树，再在荒野草地上砌一间金属中继小屋。

查字典：[对话字典](../api/lua/v1/reference/dialogue.md) · [声明式对话指南](../api/lua/v1/reference/declarative-dialogue.md) · [领域服务字典：地图生成](../api/lua/v1/reference/services.md)。

## 第一部分：NPC 对话树（`ccb.dialogue`）

> 先记住一个容易混的词：在 CCB 对话里，**`speaker` 是正在说话的玩家，`interlocutor` 是对面的 NPC**。

### 1. 先写一段最简两句对话

`register_topic` 用来注册一个新的对话节点；`dynamic_line` 决定 NPC 开口说什么，`responses` 列出玩家按钮：

```lua
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "SAMPLE_SCOUT_GREETING",
    dynamic_line = function(ctx)
        if ctx:by_radio() then
            return ccb.services.translate("Static crackles: State your business.")
        end
        return ccb.services.translate("Stay sharp, traveler.")
    end,
    responses = {
        { text = "I have to go.", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

- `id`（必填）：对话节点唯一代号；同 ID 不能再同时用底层 `ccb.runtime.dialogue_topic` 注册。
- `dynamic_line`（必填）：写固定字符串时若要导出翻译，须补 `dynamic_line_translation = {}`；写成函数时，在内部用 `ccb.services.translate(...)` 包住每段原文。
- `responses`（必填）：玩家选项数组；`topic` 省略时默认 `"TALK_NONE"`，填 `"TALK_DONE"` 会结束聊天。
- `text_translation = {}`（可选）：告诉翻译工具提取这句选项；不填则按原字面显示。

### 2. 再加一个带条件和奖励的选项

想让玩家只能领一次滤芯并加 1 点信任？定义下面这个选项表，再放进 `responses` 里即可：

```lua
local filter_response = {
    text = "Can you spare a purification filter?",
    text_translation = {},
    condition = function(ctx)
        return not ctx:evaluate_conditional("sample_gave_filter")
    end,
    on_action = function(ctx, trial_success)
        if trial_success then
            ctx:set_conditional("sample_gave_filter", true)
            local id = ccb.services.types.id("item", "sample_filter_core")
            ctx:grant_item_to_speaker(id)
        end
    end,
    success_opinion = { trust = 1 },
    topic = "SAMPLE_SCOUT_GREETING",
}
```

- `condition`（可选）：返回 `false` 时隐藏该选项；这里用 `evaluate_conditional` 防止重复领取。
- `on_action(ctx, trial_success)`（可选）：选中后执行（返回值忽略）；`ctx:grant_item_to_speaker` 必须传 `ccb.services.types.id("item", "...")` 带类型 ID。
- `success_opinion`（可选）：在 `on_action` 之后调整好感（支持 `trust`、`fear`、`value`、`anger`、`owed`、`sold`）。
- 也可以在主题上加 `on_enter = function(ctx) ... end`（每次进入节点时执行）。

### 3. 往原版友好对话里插一个入口：`extend_topic`

不必重写原版 `TALK_FRIEND`，用 `extend_topic` 只追加一条按钮就行：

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

- `insert_before_standard_exits = true`（可选）：把新按钮放在“再见”等标准退出选项前面。
- 常用辅助：`ctx:start_trade()`、`ctx:trial_chance(...)`、`ctx:purchase_pet(...)`，以及 `ccb.dialogue.limits()`（查看主题、选项与字节上限）。
- 进阶字段：`text_condition` + `false_text`（条件不满足时换文案）、`switch` / `default`（只显示首条命中）、`success_consequence`（`'none'|'hostile'|'helpless'|'action'`）、`on_select`（动态决定跳转目标）。

## 第二部分：搭一个自定义房间（地图生成）

### 4. 用 `MapgenPatch` 铺地板补丁

`add_update_mapgen` 注册一个可复用的地图补丁；世界加载后也能临时 `patch()` 并用 `run_update` 铺下去：

```lua
local ccb = require("ccb")

ccb.content.add_update_mapgen {
    id = "sample_relay_outpost_update",
    build = function(layout)
        layout:keep_orientation()
        layout:preserve_tile_contents()
        layout:terrain({ 8, 15 }, { 8, 15 }, "t_metal_floor")
        layout:furniture(11, 11, "f_sample_terminal")
        layout:spawn_monster("mon_sample_drone", 12, 12, { chance = 100 })
    end,
}
```

临时拼一个单格补丁立刻应用：

```lua
local function patch_tile_immediate(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_sample_grating")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

| 运行时函数 | 失败自动回滚吗？ | 适用场景 |
| --- | --- | --- |
| `ccb.services.mapgen.apply(target, token, opts?)` | **会** | 需要严格保险（`value.state == "committed"` 才算 `ok = true`） |
| `ccb.services.mapgen.run_update(target, token_or_patch, opts?)` | 不会 | 直接传入 `MapgenPatch` 即时改动（外部 NPC/载具/区域不回滚） |
| `ccb.services.mapgen.schedule_update(target, token, delay, key?)` | 定时触发 | 延迟一段正数 `TimeDuration` 后再执行 |

### 5. 用 `ScriptMapgenContext` 围墙铺地板

每个大地图格是 `24×24` 小格。先注册一个回调，在 `6..17` 范围围一圈金属墙并铺上金属地板：

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    if not ctx or not ctx:valid() then return end

    for x = 6, 17 do
        for y = 6, 17 do
            local is_wall = (x == 6 or x == 17 or y == 6 or y == 17)
            local ter = is_wall and "t_wall_metal" or "t_metal_floor"
            ctx:set_terrain_id(x, y, ter)
        end
    end
end, 1)
```

再把它挂到平原草地（`field`）生成之后运行：

```lua
ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

- 想从零完全接管该格生成，把 `on_postprocess` 换成 `on_generate`。

### 6. 放物品、刷怪物，并排队加 NPC 和区域

在同一段 `sample_build_relay_omt` 回调末尾补上下面几行，摆终端、放滤芯、一半概率刷无人机，并排入 NPC 和战利品区：

```lua
-- 放家具、物品，并标记友好阵营归属
ctx:set_furniture_id(11, 11, "f_sample_terminal")
ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")
ctx:set_item_faction(10, 10, 14, 14, "your_followers")

if ctx:random_chance(1, 2) then
    ctx:place_monster(13, 13, "mon_sample_drone", 1, false, "", false)
end

-- NPC 和区域只能先排队（各最多 128 个），提交后先摆区域再摆 NPC
ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
ctx:queue_zone(6, 6, 17, 17, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
```

- **只能用 `ctx` 改当前格子**：回调期间普通 `ccb.services.*` 写入会被锁定，报错时墙壁、物品和队列都会自动撤回。
- **`queue_npc` / `queue_zone`**：每个上下文最多各 **128** 个；`unique_id` 防止同一个人刷出两次。回调内没有即时 `place_npc` / `place_zone`。
- **防止死循环**：随时用 `ctx:operations_remaining()` 检查剩余操作额度。

最后一章学控制台排错、热重载和编辑器补全：**[第 6 章：进游戏调试与热重载](./debugging-and-testing.md)**。
