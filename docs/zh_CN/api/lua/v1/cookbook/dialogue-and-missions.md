---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.dialogue-and-missions
title: 做 NPC 对话和任务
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
translation_source_fingerprint: 166add9fbe0d360c9697a7b288381c9f857cc0a4d6119befd27bd93ad58b028a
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

# 做 NPC 对话和任务

在 CCB 中，NPC 交互围绕四套紧密衔接的机制构建：**话题节点状态机**、**口才检定与好感反馈**、**按玩家隔离的任务生命周期**，以及**阵营声望与营地物资管理**。本页从引擎对话解析流程讲起，覆盖声明式与动态脚本两种对话写法、任务全流程控制以及据点营地操作。

---

## 对话系统工作原理

每当玩家与一名 NPC、可对话怪物、无线电对象或电脑终端交谈时，引擎会开启一个带独立代数编号的对话会话，并按固定流水线反复求值当前话题 ID（如 `"TALK_STRANGER_NEUTRAL"`）：

1. **生成候选回复**：按注册顺序扫描当前话题的全部回复项（含其他 Mod 追加的扩展项），运行只读条件过滤掉不可见按钮。
2. **执行进入副作用与渲染台词**：运行话题的 `on_enter`（或 `speaker_effects`），再计算 NPC 本轮显示的 `line` / `dynamic_line` 以及各按钮的最终文本。
3. **结算玩家选择**：玩家点击某项后，先进行口才或技能检定（`trial`），再在**可写阶段**依次运行成功或失败分支的 `actions` / `on_action`、结算 NPC 个人好感（`opinion`）与敌对变化，最后跳转到下一个 `topic`（`"TALK_NONE"` 留在当前话题刷新界面，`"TALK_DONE"` 正常关闭对话窗口）。

### 说话者与对话对象

> [!IMPORTANT]
> 写对话脚本最容易弄反的两个角色术语，请在动手前牢记：
> - **`speaker` = 正在发起对话的玩家角色**（对应引擎原生对话里的 `alpha` / `u`）。
> - **`interlocutor` = 对面的受访者**（对应引擎原生对话里的 `beta` / `npc`，可能是人类 NPC、宠物/怪物、电脑终端或无线电对端）。
>
> 给玩家发奖励物品调用 `ctx:grant_item_to_speaker(...)`；检查对面 NPC 是否挂着某个状态调用 `ctx:has_interlocutor_effect(...)`。在多人联机中，引擎绝不会偷偷假设“唯一主角”，始终通过当前会话的 `speaker` 精确定位正在说话的那名玩家。

### 静态规则与动态脚本

CCB 提供两套互补的对话注册接口，分别运行在不同加载阶段：

| 方案 | 编写位置与入口 | 适用场景与核心限制 |
| --- | --- | --- |
| 声明式静态规则 | `*.data.lua` 中的 `ccb.content.define_dialogue_topic` | 使用 `dialogue_predicates` 与 `dialogue_actions` 声明海量分支、原版内置对话动作和重复背包扫描选项，按 Mod 依赖顺序自然合并。 |
| 运行时动态话题 | `main.lua` 中的 `ccb.dialogue.register_topic` 与 `extend_topic` | 在纯 Lua 回调里直接操作 `PlatformDialogueContext`、读写 `ccb.state` 或调用 `ccb.services`。**同一话题 ID 不可同时用 `register_topic` 与底层 `runtime.dialogue_topic` 重复注册**。 |

关于多语言翻译提取：在 `ccb.dialogue` 动态话题中，所有需要进入 GNU gettext 翻译表的静态字符串，**必须显式配对附上 `text_translation = {}`、`false_text_translation = {}` 或 `dynamic_line_translation = {}`**（空表代表无额外上下文，也可填 `{ context = "..." }`）；如果 `dynamic_line` 是 Lua 函数，请在函数内部对每段固定短语单独调用 `ccb.services.translate("...")` 后再用 `..` 拼接动态数字，切勿把拼好数字的整句喂给 `translate`。

---

## 声明式对话话题

在 `*.data.lua` 有序数据加载期，`ccb.content.define_dialogue_topic` 可以新建话题，也可以直接向同名既有话题追加回复项（除非显式设置 `replace_native_replies = true` 才会清空前序回复）。

### 台词变体与拼接规则

声明式话题的 `line` 字段（`StaticDialogueLine`）远不止普通字符串，支持 7 种动态组合结构：

```lua
local ccb = require("ccb")
local content = ccb.content
local pred = content.dialogue_predicates

-- 在 *.data.lua 中声明话题台词：根据是否处于无线电通话实时切换显示文本
content.define_dialogue_topic {
    id = "MY_TALK_WATER_TECH",
    line = {
        when = pred.conversation_state("radio"),
        yes = "【无线电杂音】中继站信号稳定，请讲。",
        no = {
            -- 非无线电面谈时，从两条候选台词中等权随机抽一句（分别演示按说话者性别翻译与多段拼接）
            choices = {
                content.gendered_line("欢迎来到水站，朋友。", { "speaker" }),
                { joined = { "主滤芯运转正常。", "当前气压良好。" } },
            },
        },
    },
}
```

`StaticDialogueLine` 支持的全部写法与 `on_enter` 规则：

- **纯文本与性别语法**：直接传字符串、`content.text(...)` 或 `content.gendered_line(text, { "speaker", "interlocutor" })`（按在场角色语法性别动态翻译）。
- **随机与拼接**：`{ choices = { line1, line2, ... } }` 用原生对话随机数等权抽一句；`{ joined = { line1, line2, ... } }` 按顺序无缝拼接多段子台词。
- **条件分支与特殊占位**：`{ when = 谓词, yes = 台词, no = 台词 }` 按实时条件切换；`{ special = "hint" | "consume_reason" | "list_faction_camp_sites" }` 调用原生特殊台词生成器；`{ handler = "my_line_fn" }` 委托给返回字符串的已注册运行时回调。
- **进入话题规则（`on_enter`）**：接收 `StaticDialogueEntryRule[]` 数组，每条支持 `when` 条件、`once = "标记名"`（自动在当前 `speaker` 身上持久化“每个玩家仅触发一次”的标记）、`actions` 动作数组以及 `opinion` / `mission_opinion` 修正。

### 条件谓词与逻辑组合

只有在有序数据加载期，`ccb.content.dialogue_predicates` 才可用。通过组合器可以把任意复杂的角色属性、背包物品和会话状态拼成可读性极高的判断树：

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

ccb.content.define_dialogue_topic {
    id = "MY_TALK_WATER_TECH",
    -- 将扩展选项插在“再见”等标准退出项上方，防止被多 Mod 挤到底部
    insert_before_standard_exits = true,
    replies = {
        {
            text = "我带够了替换滤芯和维修扳手。",
            -- pred.all 遇假短路：要求面谈（非无线电）、玩家（speaker）携带至少 2 个净水器且智力 >= 9
            when = pred.all({
                pred.negate(pred.conversation_state("radio")),
                pred.has_inventory("speaker", "water_purifier", 2),
                pred.minimum_attribute("speaker", "intelligence", 9),
            }),
            next_topic = "MY_TALK_TECH_REWARD",
        },
    },
}
```

`dialogue_predicates` 四大类常用谓词速查（其中 `role` 填 `"speaker"` 或 `"interlocutor"`）：

- **逻辑组合与自定义回调**：
  - `pred.all({ p1, p2, ... })`：按顺序求值，全部为真才返回真（遇假短路）。
  - `pred.any({ p1, p2, ... })`：按顺序求值，任一为真即返回真（遇真短路）。
  - `pred.negate(p)`：对子谓词取反；`pred.any_equal({ v1, v2, ... })`：至少两个字符串或变量值相等时为真。
  - `pred.handler(handler_id)`：调用接收只读对话上下文并返回布尔值的运行时处理器。
- **特征、装备、背包与状态效果**：
  - `pred.has_trait(role, id)`、`pred.has_any_trait(role, { id1, id2 })`、`pred.has_flag(role, flag_id)`、`pred.wears(role, item_id)`。
  - `pred.has_item(role, item_id)`：拥有至少 1 件该物品或至少 1 点充能。
  - `pred.has_inventory(role, item_id, count?, charges?)`：按引擎原生计件/计充能规则核验足够数量。
  - `pred.has_effect(role, effect_id, intensity?, body_part?)`：核验状态效果及最低强度。
- **角色、会话与任务进度**：
  - `pred.actor_state(role, state)`：支持 `'following'`、`'friendly'`、`'hostile'`、`'available'`、`'has_weapon'`、`'outside'`、`'is_avatar'`、`'is_npc'`、`'can_see'`、`'deaf'`、`'mission_complete'`、`'mission_incomplete'`、`'offers_skill_training'` 等 20 种原生状态。
  - `pred.conversation_state(state)`：支持 `'daylight'`、`'has_speaker'`、`'radio'`、`'has_reason'`、`'mission_offers_generic_rewards'`。
  - `pred.minimum_attribute(role, attr, min)`：检查 `'strength'`、`'dexterity'`、`'intelligence'` 或 `'perception'` 不低于 `min`。
  - `pred.has_mission(mission_id)`、`pred.assigned_missions(min, max?)`、`pred.available_missions(role, min, max?)`。
- **变量引用表（`StaticDialogueVariable`）**：凡是接受 `StaticDialogueStringValue` 的参数，除直接传字面量字符串外，均可传 `{ scope = "speaker"|"interlocutor"|"global"|"conversation"|"indirect", key = "变量名", fallback = "默认值" }` 动态解引用。

### 响应动作与口才检定

声明式回复项（`StaticDialogueReply`）内建了完整的口才/技能检定（`trial`）以及检定成败双分支（`success` / `failure`），配合 `ccb.content.dialogue_actions` 可在点击瞬间完成扣物、加状态、派任务、改地图与改好感：

```lua
local ccb = require("ccb")
local act = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "MY_TALK_TECH_REWARD",
    line = "这些滤芯正好救急，你要换点什么？",
    replies = {
        {
            text = "[说服] 先赊给我一套工具，外加开放水站仓库。",
            -- 发起难度系数 45 的说服检定，按成败分别跳转并修正 NPC 个人好感
            trial = { kind = "persuade", difficulty = 45 },
            success = {
                next_topic = "TALK_DONE", opinion = { trust = 2, value = 1 },
                actions = {
                    -- 从玩家移交 2 个净水器给 NPC，执行已注册的地图开门补丁并弹出绿色提示
                    act.transfer_items("water_purifier", 2),
                    act.update_map("my_upd_unlock_relay"),
                    act.notify_player("工程师打开了中继站铁门！", "good"),
                },
            },
            failure = { next_topic = "TALK_DONE", opinion = { trust = -1, anger = 1 } },
        },
    },
}
```

声明式动作、检定与高级选项的完整规则：

- **检定类型（`trial.kind`）**：可选 `'none'`、`'lie'`（撒谎）、`'persuade'`（说服）、`'intimidate'`（威慑）、`'skill_check'`（需同时指定 `skill = "mechanics"` 等技能 ID）或 `'condition'`（用 `when` 谓词决定成败）。`difficulty` 为检定基础成功率或难度参数，还可用 `modifiers = { { score = "...", scale = ... } }` 叠加原生修正。
- **`dialogue_actions` 核心类别**：
  - **物品与状态**：`transfer_items(id, count?, debt?)`（从玩家转交 NPC）、`remove_items(role, id)`、`give_equipment(allowance)`、`purchase_pet(mon_id, { cost, count, pacified, name })`、`add_effect(role, id, { turns, permanent, body_part, intensity, force })`、`remove_effects(role, ids, body_part?)`、`replace_mutation(role, id, variant?)`。
  - **任务、阵营与地图**：`offer_mission(id)`、`assign_mission(id, deadline?)`、`finish_mission(id, { success = true } | { step = N })`、`adjust_faction_trust(amount)`、`set_ally_rule(rule, enabled)`、`update_map(update_id, terrain?)`。
  - **变量、提示与流程控制**：`set_actor_value(role, key, val)`、`clear_actor_value(role, key)`、`record_turn(role, key)`、`record_time(var)`、`set_string(var, values, expand_tags?)`、`set_translated_string(...)`、`notify_player(msg, severity?)`、`set_first_topic(topic)`、`open_conversation(topic)`、`conditional(when, then_actions, else_actions?)` 及调用自定义写回调的 `handler(id)`。
  - **原生内置动作名（`StaticDialogueNativeAction`）**：`actions` 列表里可直接混写内置动作字符串，如 `"start_trade"`（打开交易）、`"follow"`（招募入队）、`"stop_following"`、`"assign_guard"`、`"give_aid"`、`"start_camp"`、`"basecamp_mission"`、`"hostile"`、`"flee"`、`"end_conversation"`。
- **动态按钮文本与批量物品选项**：回复项支持 `text_when` + `false_text` 切换按钮文案；支持 `switch = true` 与 `default = true` 实现多路互斥只显示首个命中项；`repeat_replies` 则可按 `items` 或 `categories` 自动遍历玩家或 NPC 背包，为每件匹配物品生成一条独立对话选项。完整谓词与动作清单请查 [对话条件与动作列表](../reference/declarative-dialogue.md)。

---

## 运行时动态对话

当你的对话台词需要实时读取 `ccb.state` 存档表、查询复杂的游戏服务快照，或在点击选项后执行任意 Lua 逻辑时，请在 `main.lua` 中使用 `ccb.dialogue`。

### 注册全新动态话题

先编写动作函数处理检定与发奖，再用 `ccb.dialogue.register_topic` 注册话题节点：

```lua
local ccb = require("ccb")
local services = ccb.services

local function bargain_for_water(ctx)
    -- 在可写 on_action 阶段推进共享 RNG 投说服骰（难度 45，使用演讲技能 "speech"）
    if ctx:roll_trial("PERSUADE", 45, "speech") then
        -- 发给正在说话的玩家（speaker，装不下会自动掉在脚下），并在该玩家名下记录已领取标记
        ctx:grant_item_to_speaker(services.types.id("item", "water_clean"))
        ctx:set_speaker_variable_string("relay_water_claimed", "yes")
    else
        ctx:end_interlocutor_conversation()
    end
end
```

将上述回调绑定到话题 `MY_TALK_RELAY_HUB` 的回复列表，并利用 `dynamic_line` 实时展示检定成功率与已接任务数：

```lua
ccb.dialogue.register_topic {
    id = "MY_TALK_RELAY_HUB",
    dynamic_line = function(ctx)
        -- trial_chance 仅只读预览百分比成功率，不消耗随机数；每段固定文案单独走 translate
        local chance = ctx:trial_chance("PERSUADE", 45, "speech")
        return services.translate("滤芯运转正常。当前任务数：")
            .. tostring(ctx:assigned_mission_count())
            .. services.translate("，说服成功率：") .. tostring(chance) .. "%"
    end,
    responses = {
        {
            -- text_translation = {} 显式登记静态按钮文本进入 gettext 翻译表；TALK_NONE 留在当前话题刷新
            text = "[说服] 申请一瓶应急净水。", text_translation = {},
            topic = "TALK_NONE", on_action = bargain_for_water,
            success_opinion = { trust = 2, value = 1 },
            condition = function(ctx)
                return ctx:speaker_variable_string("relay_water_claimed") ~= "yes"
            end,
        },
        { text = "打开物资交易。", text_translation = {}, topic = "TALK_NONE",
          on_action = function(ctx) ctx:start_trade() end },
        { text = "先聊到这里。", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

`register_topic` 与回复描述符（`CcbPlatformDialogueResponseDescriptor`）的关键字段与执行时机：

- **`responses` 支持静态数组或动态生成函数**：既可传固定表数组，也可传 `function(ctx) return { ... } end` 按实时库存动态拼出任意条回复。可用 `ccb.dialogue.limits()` 查询引擎对话配额上限（话题数、扩展数、单话题回复数与 `id_bytes = 256` / `text_bytes = 4096`）。
- **进入话题可写回调（`on_enter` vs `speaker_effects`）**：两者都在回复列表生成完毕后的可写阶段执行；若同时提供，**`speaker_effects` 优先级高于 `on_enter`**（且支持传按序执行的函数数组）。若需“仅首次进入触发”，请在回调里显式把标记存到目标角色名下。
- **回复点击三阶段顺序**：
  1. `on_action(ctx, trial_success)`：在原生成功/失败效果阶段执行（可写），先于好感与敌对判定，返回值被忽略。
  2. `success_opinion` / `success_consequence`：应用 `trust`、`fear`、`value`、`anger`、`owed`、`sold` 好感增减与 `'none'|'hostile'|'helpless'|'action'` 后果。
  3. `on_select(ctx)`：在原生效果结算完毕后最后运行，返回字符串或 `{ topic = "..." }` **可动态覆写下一跳话题 ID**（返回 `nil` 则沿用静态配置的 `topic`，静态 `topic` 不填默认 `"TALK_NONE"`）。
- **双态按钮文案**：配合 `text_condition = function(ctx) ... end`、`false_text` 与 `false_text_translation = {}`，可在同一按钮上根据条件切换正反两套显示文本。

### 无冲突扩展原版话题

想在原版中立幸存者、商人或同伴的聊天菜单里加一个入口按钮时，**千万不要重新注册原版话题 ID**，而应调用 `ccb.dialogue.extend_topic`：

```lua
local ccb = require("ccb")

-- 使用 extend_topic 向原版中立陌生人话题无损追加入口，绝不覆盖原版分支
ccb.dialogue.extend_topic {
    id = "TALK_STRANGER_NEUTRAL",
    insert_before_standard_exits = true,
    responses = {
        {
            text = "你知道附近的净水中继站在哪吗？",
            text_translation = {},
            topic = "MY_TALK_RELAY_HUB",
            condition = function(ctx)
                -- 先守卫说话者与受访者均在场且非无线电会话，避免空终端异常
                return ctx:has_speaker() and ctx:has_interlocutor() and not ctx:by_radio()
            end,
        },
    },
}
```

- **`insert_before_standard_exits = true`**：将你的新选项插在“再见”等标准退出选项上方，防止多个 Mod 同时扩展时新选项沉底。
- **安全在场检查**：某些特殊对话可能通过电脑终端、物品或无实体话题触发；用 `ctx:has_speaker()`、`ctx:has_interlocutor()` 和 `not ctx:by_radio()` 先做守卫，能杜绝空对象访问。

### 对话上下文方法速查

`PlatformDialogueContext` 是回调期专属的会话句柄（每次对话步进都会刷新 `ctx:generation()`，**严禁把 `ctx` 缓存到回调外部**）。它的方法严格区分**任意回调可读**与**仅限可写阶段（`on_action` / `on_enter` / `speaker_effects`）调用**：

| 分类 | 常用方法 | 读写权限与关键行为说明 |
| --- | --- | --- |
| 会话与环境检查 | `ctx:valid()`、`generation()`、`topic()`、`topic_item()`、`by_radio()`、`has_reason()`、`reason()` | **只读可用**。确认上下文有效、是否处于无线电通话，以及读取当前对话携带的物品 ID 或原因文本。 |
| 参与者与状态查询 | `ctx:has_speaker()`、`has_interlocutor()`、`speaker()`、`interlocutor()`、`interlocutor_at_safe_space()`、`has_interlocutor_effect(effect_id)` | **只读可用**。`speaker()` / `interlocutor()` 返回存活实体的 `GameHandle` 或非实体终端的只读快照（`CcbDetachedDialogueParticipant`）。 |
| 检定与文本展开 | `ctx:trial_chance(kind, diff, skill?)`、`roll_trial(kind, diff, skill?)`、`expand_text(text, item_id?)`、`gendered_text(text, roles)` | `trial_chance` / `expand_text` / `gendered_text` 可在渲染期读取；`roll_trial` 实际投骰推进共享 RNG 并返回布尔成败。 |
| 会话与角色变量 | `ctx:get(k)`、`get_string(k)`、`get_number(k)`、`speaker_variable_string(k)`、`interlocutor_variable_string(k)`、`evaluate_conditional(k)` | **只读可用**。写操作 `set(k, v)`、`remove(k)`、`set_conditional(k, bool)` 以及 `set_speaker_variable_string` / `set_interlocutor_variable_string` **仅限可写阶段**。 |
| 交易、赠予与宠物 | `ctx:start_trade()`、`grant_item_to_speaker(item_id)`、`offer_item_to_interlocutor(use_item)`、`purchase_pet(mon_id, opts?)` | **仅限可写 `on_action`**。`grant_item_to_speaker` 接收强类型 `GameId<item>`（装不下会自动掉在脚下并弹出原生提示）；`start_trade` 支持多人远程玩家排队打开交易窗。 |
| 任务结算与退场 | `ctx:assigned_mission_count()`；可写：`succeed_selected_mission()`、`fail_selected_mission()`、`clear_selected_mission()`、`end_interlocutor_conversation()` | `assigned_mission_count` 可在渲染期读取当前玩家在该对话下的已接任务数；其余四个方法在 `on_action` 中触发原生任务完结好感奖惩或强制结束对话。 |

完整方法参数与返回值详见 [对话接口字典](../reference/dialogue.md)。

---

## 任务定义与生命周期

CCB 的任务拆成两层：**内容加载期定义的任务原型**（`MissionDefinition`）和**运行期挂在具体玩家名下的任务实例**（由 `MissionToken` 唯一标识，通过 `CcbMissionsApi` 即 `ccb.services.missions` 操作）。

### 任务目标与阶段回调

在 `main.lua` 中使用 `ccb.content.Mission` 定义任务目标、起源渠道、UI 奖励预览以及开始/成功/失败三阶段 Lua 回调（若在 `*.data.lua` 中编写纯声明式任务、内联地图揭示与后续任务链 `followup`，也可使用 `ccb.content.define_mission`）：

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_cell_mission_start", function(payload)
    -- 仅向接任务的那名玩家发送提示，联机下不会干扰其他玩家日志
    services.characters.add_msg_if_player(payload.character, "%s", "已记录中继站坐标，请带好电容前往。")
end, 1)

ccb.runtime.handler("my_cell_mission_finish", function(payload)
    -- 校验任务归属角色句柄仍然存活有效后再实际发放 3 份净水奖励
    if payload.character and payload.character:is_valid() then
        services.inventory.give(payload.character, services.types.id("item", "water_clean"), 3)
    end
end, 1)
```

注册好阶段回调后，构建 `content.Mission` 并绑定奖励预览与生命周期钩子：

```lua
local m = ccb.content.Mission {
    id = "my_deliver_cell",
    name = "运送净水电容",
    description = "携带一块蓄电电容前往外围净水中继站。",
    -- value 单位为美分（1500 cents = $15.00）；MGOAL_FIND_ITEM 的 item_count 默认为 1
    goal = "MGOAL_FIND_ITEM", difficulty = 2, value = 1500,
    origins = { "ORIGIN_SECONDARY" }, item = "battery", item_count = 1,
}
-- :reward 仅声明任务面板的预期奖励元数据，真正发物品由下方 :finish_with 完成
m:reward(3, "water_clean")
m:start_with("my_cell_mission_start")
m:finish_with("my_cell_mission_finish")
ccb.content.add(m)
```

`MissionDefinition` 关键配置与回调契约：

- **目标枚举（`goal`）与找物参数**：常见原生目标包括 `"MGOAL_FIND_ITEM"`（搜集指定物品，`item_count` **默认 `1`**）、`"MGOAL_GO_TO_TYPE"`（抵达目标大地图地形）、`"MGOAL_KILL_MONSTER"` / `"MGOAL_KILL_MONSTER_SPEC"`（击杀目标或指定物种数量）、`"MGOAL_ASSASSINATE"`、`"MGOAL_CONDITION"`（在 `define_mission` 中配合 `complete_when` 自定义达成判断）。
- **任务来源（`origins`）与后续链**：如 `"ORIGIN_OPENER_NPC"`（初次交谈派发）、`"ORIGIN_SECONDARY"`（后续分支派发）、`"ORIGIN_COMPUTER"`（电脑终端派发）。在 `define_mission` 中还可设置 `followup = "下一环任务ID"`、`deadline`（限时区间）以及 `dialogue`（9 段原生任务标准台词表：`describe`、`offer`、`accepted`、`rejected`、`advice`、`inquire`、`success`、`success_lie`、`failure`）。
- **`:reward(count, item_id, quantity_variable?)`**：仅用于在任务面板和查询快照中**声明预期奖励元数据**，真正的物品发放应在 `:finish_with`（或 `define_mission` 的 `finish.item_rewards`）中执行，避免预览与实发脱节。
- **三阶段回调载荷（`MissionPhasePayload`）**：`:start_with`、`:finish_with`、`:fail_with` 均收到 `{ mission = MissionToken, mission_type = GameId, phase = "start"|"success"|"failure", character = GameHandle, giver = GameHandle? }`。

### 运行时派发与推进

在自定义对话 `on_action`、电脑终端或事件钩子里手动给玩家发任务时，通过 `ccb.services.missions`（`CcbMissionsApi`）按 **预留实例（`reserve`）→ 绑定所有者（`assign`）→ 设定目标与期限（`set_target` / `set_deadline`）→ 设为当前追踪（`select`）** 四步执行：

```lua
local ccb = require("ccb")
local services = ccb.services

local function assign_relay_mission(speaker, target_omt, npc_giver_id)
    -- 任务归属按玩家隔离，必须先校验显式传入的 speaker 句柄有效且未重复接取
    if not speaker or not speaker:is_valid() then return false end
    local m_id = services.types.id("mission", "my_deliver_cell")
    if services.missions.has_active(speaker, m_id).value == true then return false end

    -- 第一步：预留任务实例并检查 res.ok 再读取 MissionToken
    local res = services.missions.reserve(m_id, npc_giver_id)
    if not res.ok or not res.value then return false end
    local token = res.value.token

    -- 第二步：绑定给该玩家；若失败务必 cancel 回收悬空预留令牌
    if not services.missions.assign(speaker, token).ok then
        services.missions.cancel(token)
        return false
    end
    -- 第三步：写入目标大地图坐标并设为玩家当前追踪任务
    services.missions.set_target(speaker, token, target_omt)
    services.missions.select(speaker, token)
    return true
end
```

运行时查询、推进与完结任务的注意事项：

- **显式玩家归属与分页遍历**：多人合作下每位玩家拥有独立的任务列表，`missions.list(owner, { offset, limit, status })`、`missions.active(owner, { offset = 0, limit = 256 })`、`missions.selected(owner)` 和 `missions.has_active(owner, id)` **全部强制要求显式传入 `owner` 句柄**。遍历 `active` 时若返回页的 `page.has_more == true`，请累加 `offset = offset + page.returned` 继续翻页。
- **`complete` vs `finish` 的区别**：`missions.is_complete(owner, token, npc_id?)` 检查目标条件是否已满足；`missions.complete(owner, token, force?)` 按原生完成判定结算（`force = true` 强制达成）；而 `missions.finish(owner, token)` 则跳过目标条件检查直接按成功收尾（等价于对话动作 `finish_mission` 的成功结算）。
- **分步推进、失败与清理**：多阶段任务用 `missions.step_complete(owner, token, step)`；宣告失败用 `missions.fail(owner, token)`；已分配任务放弃用 `missions.abandon(owner, token)`；仅 `reserve` 尚未 `assign` 的悬空预留实例用 `missions.cancel(token)` 回收。任何时候操作前都可用 `token:is_valid()` 检查令牌是否跨读档失效。

---

## 阵营声望与据点营地

阵营（`Faction`）不仅决定 NPC 群体与玩家的外交关系、交易加价和专属货币，还直接拥有地图上的据点营地（Basecamp）。

### 阵营定义与关系控制

在 `main.lua` 中使用 `ccb.content.Faction` 定义新阵营，进入世界后使用 `ccb.services.factions` 实时读写声望、共享卡路里储备与阵营关系：

```lua
local ccb = require("ccb")
local services = ccb.services

-- 注册阵营：wealth 为初始财富值，food_calories 单位为千卡（kcal），monster_faction 默认为 "human"
ccb.content.add(ccb.content.Faction {
    id = "my_cleanwater_guild",
    name = "净水行会",
    description = "负责维护市政净水节点与管网的幸存工程师团体。",
    likes = 15, respects = 15, trusts = 10,
    known = true, size = 35, power = 100, wealth = 500000,
    currency = "water_clean", monster_faction = "human",
    consumes_food = true, food_calories = 120000,
    relations = {
        ["your_followers"] = { "watch your back", "lets you in", "knows your voice" },
    },
})

ccb.runtime.handler("my_boost_guild_rep", function()
    local fac = services.types.id("faction", "my_cleanwater_guild")
    -- 按有符号增量上调阵营声望，并向阵营共享食物池注入 3500 千卡（kcal）口粮
    services.factions.modify_reputation(fac, { likes = 5, respects = 5, trusts = 8 })
    services.factions.modify_food(fac, 3500)
end, 1)
```

`Faction` 构建器与 `services.factions` 核心细节：

- **构建器默认值与限制**：`name` 不填默认取 `id`；**`description` 与 `price_rules` 的提示文本均不接受 `plural_text`**；`monster_faction`（关联的怪物阵营 ID）**默认 `"human"`**；`currency` 可绑定一件已有物品作为阵营专属交易货币；`relations` 以目标阵营 ID 为键，挂载 `"watch your back"`、`"share my stuff"`、`"guard your stuff"`、`"lets you in"`、`"defends your space"`、`"knows your voice"`、`"kill on sight"` 等外交关系旗标。
- **运行时声望与资源修改**：`factions.modify_reputation(id, { likes, respects, trusts })` 按有符号增量增减，而 `factions.set_reputation(id, values)` 直接设为绝对值（未传字段保持原值）；`factions.modify_resources(id, { size, power, wealth })` 修改规模、战力与财富；`factions.food(id, opts)` 与 `factions.modify_food(id, kcal)` 读写阵营食物池热量与维生素；`factions.for_character(char)` 查询指定角色所属阵营快照（无全局主角回退）。

### 营地派遣与物资管理

营地系统分两部分：加载期用 `ccb.content.FactionMission` 注册公告板上的派遣工种卡片，运行期用 `ccb.services.camps` 管理据点建制、口粮、扩建地块与带托管保护（Escrow）的同伴工单。

```lua
local ccb = require("ccb")
local services = ccb.services

-- 注册营地公告板派遣卡片：positions 岗位数范围 0..65535，所有文本字段只接受单数文本（禁传 plural_text）
local job = ccb.content.FactionMission {
    id = "my_camp_filter_run",
    name = "巡检外围滤水站",
    desc = "派遣同伴清理外围泵房并带回可用滤材。",
    skill = "mechanics", difficulty = "LOW", risk = "VERY_LOW",
    activity = "LIGHT_EXERCISE", time = "约 4 小时", positions = 2,
    items_label = "预计带回物资",
}
job:add_items_possibility("净水片与备用滤芯")
job:add_effect("小幅补充营地净水储备")
ccb.content.add(job)
```

在运行时查询某片区域的营地、补充营地口粮或读取营地储物格时，**必须显式传入大地图查询中心 `omt_pos` 与有权限的操作者 `manager` 句柄**：

```lua
local function supply_nearest_camp(manager, omt_pos)
    -- 营地接口不假设隐式主角，先校验操作者句柄存活，再在半径 4 个 OMT 格内检索营地
    if not manager or not manager:is_valid() then return false end
    local page = services.camps.list(omt_pos, { radius_omt = 4, limit = 10 })
    if not page.ok or not page.value or #page.value.items == 0 then return false end

    -- 向首座匹配营地注入 4000 千卡（kcal）口粮，并通过 res.ok 确认权限核验与写入成功
    local camp_handle = page.value.items[1].handle
    local res = services.camps.food.add(camp_handle, manager, 4000)
    return res.ok
end
```

`FactionMission` 与 `services.camps` 的关键边界：

- **`FactionMission` 限制**：`id`、`name`、`desc`（也可用别名 `description`）必填；`positions` 岗位数范围为 `0..65535`；**该定义上的所有文本字段（含 `time`、`items_label`、`effects`、`footer`）一律拒绝 `plural_text`**。
- **为什么 `services.camps` 处处要求 `manager` 与显式坐标？** 多人合作世界中可能同时存在多个阵营和多座营地，`camps.list(center_omt, { radius_omt = 0..360, limit = 0..256 })` 绝不从某个隐式主角推断中心坐标；所有子接口（`camps.create`、`camps.remove`、`camps.food`、`camps.resources`、`camps.inventory.storage_tiles`、`camps.expansions`、`camps.tasks`）都会核验传入的 `manager` 角色是否有权管理该营地。
- **营地工单物资托管（`camps.tasks`）**：通过 `tasks.create(camp, manager, worker, kind, descriptor)` 与 `tasks.start(...)` 启动配方制造或营地升级工单时，投入的材料会进入任务专属托管仓（Escrow）。即使中途调用 `tasks.cancel` / `tasks.recall` 或完工进入 `completed_unclaimed` / `refund_pending` 状态，托管物资也绝不会静默丢失，必须通过 `tasks.claim` 或 `tasks.retry` 原子退回给显式指定的接收容器。

> **继续查阅与下一步**：NPC、任务、阵营与营地服务的完整签名详见 [NPC 与阵营任务服务](../reference/services-npcs.md)；对话接口与静态规则详见 [对话接口字典](../reference/dialogue.md) 和 [对话条件与动作列表](../reference/declarative-dialogue.md)。下一步进入整套脚本开发最关键的收官主题——如何在不串号、不丢档的前提下挂接引擎事件与多人联机：[事件、存档与联机](hooks-state-and-coop.md)。
