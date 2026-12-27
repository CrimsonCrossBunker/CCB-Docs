---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.dialogue-and-mapgen
title: 对话树、动态台词与任务链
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
translation_source_fingerprint: 5695fb51603f7d9947b7a4c5e4bbf160ebe5145ca586b02d5cff7a08e8150f9a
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

# 对话树、动态台词与任务链

想在废土上安置一位能当面交谈也能无线电联络的侦察员 NPC，让他做口才检定、展开随机台词片段、往玩家的传闻档案里记下关键线索、派发多阶段任务链，甚至在任务推进后当场改造中继站地图？本章把**对话树**、**动态文本片段与传闻档案**、**任务定义与运行期调度**以及**联动地图生成补丁**完整串成一条剧情线。

如果你想深入调控 NPC 生成、AI 战术规则、阵营好感度与据点建设，请配合阅读 **[NPC 生成、派系关系与营地](npcs-factions-and-camps.md)**；如果你想专门研究局部地形读写、陷阱烟雾场与完整建筑生成，请继续阅读 **[局部地图读写与建筑生成](local-map-and-mapgen.md)**。配套字典：[NPC 对话接口](../api/lua/v1/reference/dialogue.md) · [对话条件与动作列表](../api/lua/v1/reference/declarative-dialogue.md) · [NPC、派系与任务接口](../api/lua/v1/reference/services-npcs.md) · [世界、地图与载具接口](../api/lua/v1/reference/services-world.md#ccbmapgenapi)。

---

## 对话系统机制

写任何对话代码之前，先牢记一条最容易写反的角色命名规则：

> 在 CCB 对话系统中，**`speaker` 永远是主动开口的玩家角色**（对应原生 `alpha` / `u`），**`interlocutor` 才是对面的 NPC、可对话怪物或计算机终端**（对应原生 `beta` / `npc`）。

CCB 把对话拆成每个节点一个唯一字符串 `id`（例如 `"TALK_FRIEND"`、`"SAMPLE_SCOUT_HUB"`；跳转到 `"TALK_DONE"` 会立即关闭对话窗口，`"TALK_NONE"` 退回上一话题）。你可以按需求选择两套定义入口：

| 编写方式 | 所在文件 | 核心入口 | 适合什么场景 |
| --- | --- | --- | --- |
| **静态声明式对话** | `*.data.lua`（需在 `mod.lua` 开启 `ordered_data_files = true`） | `ccb.content.define_dialogue_topic`、`dialogue_predicates`、`dialogue_actions` | 按数据加载顺序声明大量分支、说服/恐吓检定、任务交付、按背包物品自动展开列表，天然支持纯数据校验。 |
| **动态脚本对话** | `main.lua`（或它 `require` 的脚本） | `ccb.dialogue.register_topic`、`ccb.dialogue.extend_topic` | 需要运行任意 Lua 计算、动态拼装选项列表、读写 `ccb.state` 或借助 `PlatformDialogueContext` 现场交互（热重载脚本后即刻生效）。 |

- **互斥约束**：同一个自定义话题 `id` 不要同时在 `ccb.dialogue.register_topic` 和底层 `ccb.runtime.dialogue_topic` 里重复注册；需要往原版已有话题（如 `TALK_FRIEND`）追加入口时，用 `define_dialogue_topic` 或 `ccb.dialogue.extend_topic` 即可。

---

## 静态声明式对话

在 `*.data.lua` 中，`ccb.content.define_dialogue_topic(options)` 用来新增一个话题，或者按 Mod 加载顺序向已有话题追加台词和回应按钮：

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates
local act = ccb.content.dialogue_actions

-- 定义或扩展静态话题；insert_before_standard_exits 把新选项排在“再见”之前
ccb.content.define_dialogue_topic {
    id = "TALK_SAMPLE_TRADER",
    line = ccb.content.text("废土上干净水比子弹还金贵，想换点什么？"),
    insert_before_standard_exits = true,
    replies = {
        {
            text = ccb.content.text("用净水片换一包干粮。"),
            -- speaker 指发起对话的玩家；只有玩家携带净水片时才允许触发该回应
            when = pred.has_item("speaker", "water_purifier"),
            next_topic = "TALK_SAMPLE_TRADER",
            actions = {
                act.remove_items("speaker", "water_purifier"),
                -- transfer_items 默认发放 1 件且不记欠账（debt 默认为 0）
                act.transfer_items("protein_bar_evac", 1),
                act.notify_player("交易达成！", "good"),
            },
        },
    },
}
```

`define_dialogue_topic` 支持的顶层配置字段如下：

- `id`（`string | string[]`，必填）：单个话题 ID，或一次要批量追加相同选项的多个话题 ID 列表。
- `line`（`StaticDialogueLine`，可选）：NPC 开口显示的台词（详看下一小节）。
- `replies`（`StaticDialogueReply[]`，可选）：玩家可选的回应按钮列表。
- `repeat_replies`（`StaticDialogueRepeatReply[]`，可选）：按双方背包中的指定物品或分类自动循环生成多条按钮，格式为 `{ items?, categories?, interlocutor_inventory?, include_containers?, reply = ... }`。
- `on_enter`（`StaticDialogueEntryRule[]`，可选）：每次进入该话题时自动触发的规则列表，每项支持 `when`、`once`（只运行一次）、`actions` / `native_actions`、`opinion` 和 `mission_opinion`。
- `insert_before_standard_exits`（`boolean`，可选）：为 `true` 时把新增按钮排在“再见”等标准退出项前面。
- `replace_native_replies`（`boolean`，可选）：为 `true` 时清空并替换低优先级原版数据里同话题的旧按钮。

### 静态分支与随机台词

静态话题里的 `line` 并不局限于死板的一句话，它支持 6 种免写回调的动态结构：

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

-- 通过无线电交谈时显示信号干扰台词，当面交谈时从 choices 池中等权随机挑一句
local dynamic_greeting = {
    when = pred.conversation_state("radio"),
    yes = ccb.content.text("滋滋……信号很弱，有话快说。"),
    no = {
        choices = {
            ccb.content.text("把武器收好，我们就能好好聊。"),
            ccb.content.text("这附近刚刮过传送门风暴，小心脚下。"),
        },
    },
}
```

- **纯文本或本地化文本**：直接传字符串或 `ccb.content.text("...")`。
- **条件分支 `{ when = 条件, yes = 台词A, no = 台词B }`**：支持多层嵌套（`no` 可省略）。
- **等权随机池 `{ choices = { 台词1, 台词2, ... } }`**：每次打开话题随机挑一句。
- **片段拼接 `{ joined = { 片段1, 片段2, ... } }`**：按顺序把多段分支台词拼成整段话。
- **按性别变格 `ccb.content.gendered_line(text, participants)`**：传入 `{ "speaker" }` 或 `{ "speaker", "interlocutor" }` 匹配多语种语法性别。
- **转交 Lua 处理器 `{ handler = "my_line_handler" }`**：调用已注册的只读 `ccb.runtime.handler` 返回字符串。

### 对话条件与动作

每条回应按钮（`StaticDialogueReply`）都可以组合条件判断、口才/技能检定以及选中后的动作：

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates
local act = ccb.content.dialogue_actions

-- show_when 为假时直接隐藏按钮；使用 trial 时必须在 success 与 failure 内分别指定跳转和动作
local persuade_reply = {
    text = ccb.content.text("相信我，把备用滤芯借我应急。"),
    show_when = pred.all({
        pred.negate(pred.actor_state("interlocutor", "hostile")),
        pred.minimum_attribute("speaker", "intelligence", 9),
    }),
    -- difficulty = 30 为说服检定难度参数
    trial = { kind = "persuade", difficulty = 30 },
    success = {
        next_topic = "TALK_DONE",
        opinion = { trust = 2, value = 1 },
        actions = { act.transfer_items("sample_filter_core", 1) },
    },
    failure = {
        next_topic = "TALK_DONE",
        opinion = { anger = 1 },
        actions = { act.notify_player("对方摇了摇头，拒绝了你的请求。", "warning") },
    },
}
```

按钮字段与检定规则：

- **显示与可用性**：`show_when` 为假时直接隐藏按钮（不可与 `show_always = true` 同写）；`when` 控制能否命中；`text_when` 必须与 `false_text` 成对出现，用于在条件不满足时切换按钮文案。
- **`trial` 检定表**：`kind` 支持 `"none"`、`"persuade"`（说服）、`"lie"`（欺骗）、`"intimidate"`（恐吓）、`"skill_check"`（需补 `skill = "技能ID"`）和 `"condition"`（需补 `when`）；`difficulty` 为检定难度或基础成功率参数。使用 `trial` 时通过 `success` 和 `failure` 分别指定 `next_topic`、`actions` 与 `opinion`；不使用 `trial` 时直接在按钮顶层写 `next_topic` 和 `actions`（二者不要混写）。
- **常用 `ccb.content.dialogue_predicates`（共 18 个）**：
  - 逻辑与回调：`all(list)`、`any(list)`、`negate(cond)`、`any_equal(values)`、`handler(id)`（只读回调）。
  - 物品与角色特征：`has_item(role, id)`、`has_inventory(role, id, count?, charges?)`、`wears(role, id)`、`has_trait(role, id)`、`has_any_trait(role, ids)`、`has_flag(role, id)`、`has_effect(role, id, intensity?, body_part?)`（`intensity` 默认 `-1`）。
  - 状态与任务：`actor_state(role, state)`（如 `"friendly"`、`"following"`、`"hostile"`、`"has_weapon"`、`"outside"`）、`conversation_state(state)`（如 `"radio"`、`"daylight"`）、`minimum_attribute(role, attr, min)`、`has_mission(id)`、`assigned_missions(min, max?)`、`available_missions(role, min, max?)`。
- **常用 `ccb.content.dialogue_actions`（共 24 个构造器 + 118 个内置快捷名）**：
  - 物品与状态：`transfer_items(id, count?, debt?)`（`count` 默认 `1`，`debt` 默认 `0`）、`remove_items(role, id)`、`add_effect(role, id, { turns = n } | { permanent = true })`、`remove_effects(role, ids, body_part?)`、`replace_mutation(role, id, variant?)`、`purchase_pet(id, opts)`、`give_equipment(allowance)`。
  - 任务、关系与地图：`assign_mission(id, deadline?)`、`offer_mission(id)`、`finish_mission(id, { success = true } | { step = n })`、`adjust_faction_trust(amount)`、`set_ally_rule(rule, enabled)`、`set_first_topic(topic)`、`open_conversation(topic)`、`update_map(update_id, terrain?)`、`notify_player(msg, severity?)`。
  - 变量与脚本：`set_actor_value(role, key, val)`、`clear_actor_value(role, key)`、`record_turn(role, key)`、`record_time(var_tbl)`、`conditional(when, then_acts, else_acts?)`、`handler(id)`。
  - 内置无参字符串动作（可直接混入 `actions` 数组）：如 `"start_trade"`、`"follow"`、`"stop_following"`、`"assign_guard"`、`"give_aid"`、`"bionic_install"`、`"hostile"`、`"flee"`、`"end_conversation"`。完整 118 个名字见 [对话条件与动作列表](../api/lua/v1/reference/declarative-dialogue.md)。

---

## 动态脚本对话

当对话台词或奖励逻辑需要读取 `ccb.state`、计算复杂公式或在运行时动态生成选项数组时，在 `main.lua` 中使用 `ccb.dialogue.register_topic(descriptor)`。先组装一条只允许领取一次滤芯并加 1 点信任的奖励选项：

```lua
local ccb = require("ccb")

-- 附带 text_translation = {} 才会让提取脚本把按钮英文源文本纳入多语言词条
local filter_response = {
    text = "Can you spare a purification filter?",
    text_translation = {},
    -- condition 处于只读阶段：仅检查标记，严禁在里面发物品或改存档
    condition = function(ctx)
        return not ctx:evaluate_conditional("sample_gave_filter")
    end,
    -- on_action 在玩家点选后的可写阶段触发；检定通过后写标记并发放强类型物品 ID
    on_action = function(ctx, trial_success)
        if trial_success then
            ctx:set_conditional("sample_gave_filter", true)
            ctx:grant_item_to_speaker(ccb.services.types.id("item", "sample_filter_core"))
        end
    end,
    success_opinion = { trust = 1 },
    topic = "SAMPLE_SCOUT_GREETING",
}
```

再把它放进 `register_topic` 的 `responses` 数组里，配合区分无线电与当面交谈的 `dynamic_line`：

```lua
-- 注册动态话题：dynamic_line 函数内对每段原文调用 translate 实现实时本地化
ccb.dialogue.register_topic {
    id = "SAMPLE_SCOUT_GREETING",
    dynamic_line = function(ctx)
        if ctx:by_radio() then
            return ccb.services.translate("Static crackles: State your business.")
        end
        return ccb.services.translate("Stay sharp, traveler.")
    end,
    responses = {
        filter_response,
        -- 跳转到 TALK_DONE 会立即关闭对话界面
        { text = "I have to go.", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

话题与回应选项的核心字段及默认值：

- **话题描述符（`CcbPlatformDialogueTopicDescriptor`）**：
  - `id`（`string`，必填）：话题 ID（≤ 256 字节）。
  - `dynamic_line`（`string | fun(ctx): string`，必填）：传静态字符串时，只有附带 `dynamic_line_translation = { context? = "..." }` 才会交给翻译系统提取；传函数时，在函数内对每个原文片段调用 `ccb.services.translate(...)` 再用 `..` 拼接。
  - `responses`（`数组 | fun(ctx): 数组`，必填）：固定回应表，或根据 `ctx` 动态返回回应数组的函数（单话题上限 `1024` 条，可通过 `ccb.dialogue.limits()` 查询全部配额）。
  - `on_enter`（`fun(ctx)`，可选）：进入话题、生成完选项后运行的可写回调；若同时写了 `speaker_effects`（单个函数或函数数组），则 `speaker_effects` 优先。
- **回应描述符（`CcbPlatformDialogueResponseDescriptor`）**：
  - `text`（`string`，必填，≤ 4096 字节）与 `text_translation`（`table`，可选，不填则保持原字面不翻译）。
  - `topic`（`string`，可选）：默认 `"TALK_NONE"`；填 `"TALK_DONE"` 结束对话。
  - `condition`（`boolean | fun(ctx): boolean`，可选）：返回 `false` 时隐藏该选项。
  - `text_condition` + `false_text`（+ 可选 `false_text_translation`）：条件为假时仍保留按钮，但替换显示为 `false_text`。
  - `switch` 与 `default`（`boolean`，可选）：在一组带 `switch = true` 的选项中只展示第一条满足 `condition` 的分支，`default = true` 作为兜底分支。
  - `on_action(ctx, trial_success)`（可选）：玩家点选后在可写阶段运行（返回值忽略）。
  - `success_opinion`（`table`，可选）：在 `on_action` 之后调整 NPC 对玩家看法，支持 `trust`、`fear`、`value`、`anger`、`owed`、`sold` 六个整数增量。
  - `success_consequence`（可选）：`'none' | 'hostile' | 'helpless' | 'action'`，默认 `'none'`。
  - `on_select(ctx)`（可选）：在动作运行完毕后触发，可返回新的话题 ID 字符串（或 `{ topic = "..." }`）动态改写本次跳转目标。

### 扩展原版话题

不想覆盖原版友好 NPC 的 `TALK_FRIEND` 或营地菜单，只想塞进一个跳转到你自定义话题的入口？直接调 `ccb.dialogue.extend_topic`：

```lua
local ccb = require("ccb")

-- 向原版友好 NPC 根话题 TALK_FRIEND 追加入口按钮，不破坏其他 Mod 的选项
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

- 每个运行时最多支持登记 `8192` 条 `extend_topic` 扩展，`responses` 同样既可以传静态表也可以传 `function(ctx) ... end`。

### 对话上下文方法

动态回调收到的 `ctx`（`PlatformDialogueContext`）仅在**当次回调运行期间有效**（切勿存进全局变量复用，可用 `ctx:valid()` 检查）。注意：`dynamic_line`、`responses` 生成函数和 `condition` 处于**只读阶段**，修改世界或发物品的方法只能在 `on_action`、`on_enter` 或 `speaker_effects` 等**可写阶段**调用。

| 分类 | 常用 `PlatformDialogueContext` 方法 | 说明与阶段要求 |
| --- | --- | --- |
| **会话与参与者** | `ctx:by_radio()`、`ctx:topic()`、`ctx:has_speaker()`、`ctx:has_interlocutor()`、`ctx:speaker()`、`ctx:interlocutor()`、`ctx:interlocutor_at_safe_space()` | 只读可用；安全读取双方信息及是否无线电通话、对方身处安全处。 |
| **条件与变量** | `ctx:evaluate_conditional(key)`、`ctx:get(key)`、`ctx:get_string(key)`、`ctx:get_number(key)`、`ctx:speaker_variable_string(key)`、`ctx:interlocutor_variable_string(key)` | 只读可用；无 `interlocutor` 时读对方变量安全返回 `nil`。 |
| **写入标记与变量** | `ctx:set_conditional(key, bool)`、`ctx:set(key, val)`、`ctx:remove(key)`、`ctx:set_speaker_variable_string(key, val)`、`ctx:set_interlocutor_variable_string(key, val)` | 需可写阶段；`set_interlocutor_variable_string` 兼容 NPC、怪物与计算机终端。 |
| **物品、交易与宠物** | `ctx:grant_item_to_speaker(item_id)`、`ctx:start_trade()`、`ctx:purchase_pet(mon_id, opts?)`、`ctx:offer_item_to_interlocutor(use_item)` | 需**可写 `on_action`**；`item_id` 与 `mon_id` 须传 `ccb.services.types.id(...)` 强类型 ID。 |
| **检定、任务与文本** | `ctx:trial_chance(kind, diff, skill?)`、`ctx:roll_trial(kind, diff, skill?)`、`ctx:assigned_mission_count()`、`ctx:succeed_selected_mission()`、`ctx:fail_selected_mission()`、`ctx:clear_selected_mission()`、`ctx:expand_text(text, item_id?)`、`ctx:gendered_text(text, participants)` | 查询与文本展开只读可用；任务结算方法仅限可写 `on_action`。 |

---

## 动态文本片段与传闻档案

除了对话选项本身，剧情丰富度还来自随处可见的便签、终端日志与随机传闻。CCB 把这部分拆为负责**词条抽取与 `<标签>` 展开**的 `ccb.services.snippets`，以及负责**记录主角已收集过哪些传闻 ID** 的 `ccb.services.lore`。

### 定义与展开文本片段

在 `main.lua` 加载期，你可以用 `ccb.content.SnippetCategory` 注册带尖括号标签的片段分类，既可以填入带唯一 `id`（可被传闻档案追踪）的具名词条，也可以填入匿名随机句子：

```lua
local ccb = require("ccb")

-- 注册片段分类 "<relay_log>"，可在任何展开文本中直接写 "<relay_log>" 递归引用
local logs = ccb.content.SnippetCategory { id = "<relay_log>" }
logs:entry({
    id = "relay_log_01",
    name = ccb.content.text("东区中继日志 #01"),
    text = ccb.content.text("三号净水阀已在风暴前封存，备用滤芯留在北侧机柜。"),
    -- weight 默认为 1；设为 2 使该词条抽中权重翻倍
    weight = 2,
    on_examine = "sample_on_examine_relay_log",
})
logs:text(ccb.content.text("纸页被酸雨泡糊了，只能辨认出半截无线电频段。"), 1)
ccb.content.add(logs)
```

进入运行期回调后，通过 `ccb.services.snippets` 按 ID 精确查询、按分类随机抽取或递归展开包含 `<标签>` 的复合文本：

```lua
local ccb = require("ccb")
local snippets = ccb.services.snippets

-- 先确认分类已注册，再用本 Mod 独立随机流抽取并展开文本（不会扰动原版战斗随机数）
if snippets.has_category("<relay_log>") then
    local line = snippets.expand("终端屏幕闪烁着残存记录：<relay_log>")
    ccb.services.message(line)

    -- random_named 只从带唯一 id 的具名词条中抽取，返回 { id, text, name? } 或 nil
    local entry = snippets.random_named("<relay_log>")
    if entry then
        ccb.services.messages.add("读到词条 [" .. entry.id .. "]：" .. entry.text, "info")
    end
end
```

`ccb.services.snippets` 与 `text.expand_for` 常用方法对比：

- **查存与精确读取**：`snippets.has_category(category)`、`snippets.has(id)` 返回布尔值；`snippets.get(id)` 返回 `{ id = string, text = string, name? = string }`（不存在时返回 `nil`）。
- **Mod 隔离随机流展开（首选）**：`snippets.expand(text)`、`snippets.random(category)` 与 `snippets.random_named(category)` 使用当前 Mod 独立的随机种子，抽几百次台词也不会改变世界刷怪或掉落结果。
- **共享原生随机流展开**：`snippets.native_expand(text)`、`snippets.native_random(category)` 与 `snippets.native_random_id(category)`（无匹配时返回 `"null"` 哨兵字符串）消耗全局共享原生 RNG，仅在存活运行期回调内可用。
- **同时展开对话人称标签**：如果文本里既有 `<relay_log>` 又有 `<u_name>`、`<npc_name>`，调用 `ccb.services.text.expand_for(text, speaker_handle, interlocutor_handle, item_id?, context?, fallback_to_avatar?)` 即可一次走完原生解析器。

### 记录与查询已知传闻

玩家在游戏界面打开“已知传闻 / Lore”档案时，看到的就是通过具名 `snippet_id` 登记过的词条。使用 `ccb.services.lore` 可以在玩家读完终端、搜到日记或听完 NPC 秘密后解锁对应档案，甚至把“是否已读过某条线索”作为后续隐藏对话的开启条件：

```lua
local ccb = require("ccb")
local lore = ccb.services.lore

-- 在可写回调中把具名片段记入主角传闻档案；首次解锁时 remember_snippet 返回 true
local function unlock_relay_clue()
    local clue_id = "relay_log_01"
    if not ccb.services.snippets.has(clue_id) then
        return
    end
    if not lore.knows_snippet(clue_id) then
        local newly_added = lore.remember_snippet(clue_id)
        if newly_added then
            local all_known = lore.known_snippets()
            ccb.services.messages.add(
                string.format("已收录新情报！当前共掌握 %d 条传闻。", #all_known),
                "good"
            )
        end
    end
end
```

`ccb.services.lore` 三个核心接口说明：

- `lore.knows_snippet(id)`：只读阶段可用，返回布尔值，判断当前主角是否已记录该片段 ID。
- `lore.remember_snippet(id)`：**需可写回调**，参数必须是已存在的具名 `snippet` ID（或 `"null"` 哨兵，传不存在的 ID 会抛参数错误）。若此前未记录过则写入并返回 `true`，已记录过则返回 `false`。
- `lore.known_snippets()`：只读阶段可用，返回主角当前已收集的全部片段 ID 字符串数组（`1..N`）。

---

## 任务定义与任务链

想让玩家在任务面板（`M`）看到清晰的目标、大地图红标、剩余期限和预计报酬，并在完成后自动衔接下一环任务？这由加载期的 `MissionDefinition`（或静态 `define_mission`）与运行期的 `ccb.services.missions` 共同配合完成。

### 定义任务与阶段回调

在 `main.lua` 中，使用 `ccb.content.Mission` 构建 `MissionDefinition`，挂上启动/成功/失败阶段的 `ccb.runtime.handler` 回调，最后调用 `ccb.content.add` 提交注册：

```lua
local ccb = require("ccb")

-- 任务成功结算回调（接收 MissionPhasePayload）：真正向角色发放奖励物品
ccb.runtime.handler("sample_relay_mission_finish", function(payload)
    if not payload.character or not payload.character:is_valid() then
        return
    end
    -- 使用 receive_item 派发 2 枚滤芯，背包满时安全掉在脚下
    ccb.services.inventory.receive_item(
        payload.character,
        ccb.services.types.id("item", "sample_filter_core"),
        2
    )
    ccb.services.messages.add("中继站滤芯任务已圆满交付！", "good")
end, 1)

-- 构建任务类型：value 单位为美分（cents，250000 = 2500 美元任务估值）
local relay_mission = ccb.content.Mission {
    id = "MISSION_SAMPLE_RELAY_FILTERS",
    name = ccb.content.text("回收中继站滤芯"),
    description = ccb.content.text("搜集 2 枚净化滤芯交还侦察员。"),
    goal = "MGOAL_FIND_ITEM",
    item = "sample_filter_core",
    item_count = 2,
    difficulty = 2,
    value = 250000,
    followup = "MISSION_SAMPLE_RELAY_BOOT",
}

-- 设定来源、随机期限区间（单位：回合 turns，43200..86400 即 12..24 小时）、界面奖励预览与完成回调
relay_mission:origin("ORIGIN_SECONDARY")
    :deadline(43200, 86400)
    :dialogue("offer", "中继站缺两枚滤芯，能帮我找回来吗？")
    :dialogue("inquire", "滤芯找齐了吗？")
    :dialogue("success", "太及时了，净水泵终于能重新运转了！")
    :reward(2, "sample_filter_core")
    :finish_with("sample_relay_mission_finish")

ccb.content.add(relay_mission)
```

`MissionDefinition` 构建器与静态 `ccb.content.define_mission` 要点：

- **常用链式方法**：
  - `:origin(origin_enum)`：登记任务来源（如 `"ORIGIN_OPENER_NPC"`、`"ORIGIN_SECONDARY"`）。
  - `:dialogue(phase, text)`：配置任务专属对话文案，支持 `'describe'`、`'offer'`、`'accepted'`、`'rejected'`、`'advice'`、`'inquire'`、`'success'`、`'success_lie'`、`'failure'`。
  - `:reward(count, item_id, quantity_variable?)`：向任务面板声明奖励预览元数据（实际发物品请写在 `:finish_with` 回调或静态 `finish.item_rewards` 中）。
  - `:deadline(min_turns, max_turns?)` 或 `:dynamic_deadline(handler_id)`：按回合数设置固定/区间期限，或由回调函数动态算出截止时间。
  - `:start_with(handler_id)`、`:finish_with(handler_id)`、`:fail_with(handler_id)`：阶段回调收到的 `MissionPhasePayload` 包含 `mission`（`MissionToken`）、`mission_type`（`GameId`）、`phase`（`'start'|'success'|'failure'`）、`character`（`GameHandle`）及可选 `giver`（NPC `GameHandle`）。
  - `:complete_when(handler_id)` 与 `:place_when(handler_id)`：`complete_when` 会自动将 `goal` 设为 `"MGOAL_CONDITION"` 并调用你的布尔判定回调。
  - **多阶段任务链**：在选项表里填 `followup = "下一环任务ID"`，当前任务完成时引擎会自动衔接下一环！
- **纯静态 `*.data.lua` 写法**：也可在有序数据文件中调用 `ccb.content.define_mission(options)`，直接在 `start`、`finish`、`failure` 表里声明 `item_rewards`、`target`（自动大地图搜点揭露并标红星）和 `map_updates`。

### 派发推进与结算任务

除了在对话里用 `act.assign_mission` 派发任务，你还可以在任何机关、终端或事件回调中通过 `ccb.services.missions` 用代码预约、指派、设定大地图目标、推进步骤并完结任务：

```lua
local ccb = require("ccb")
local missions = ccb.services.missions
local types = ccb.services.types

local function assign_or_advance_relay_mission(avatar, target_omt_pos)
    if not avatar or not avatar:is_valid() then return end
    local m_id = types.id("mission", "MISSION_SAMPLE_RELAY_FILTERS")

    -- 先查角色身上是否已激活该类型任务；避免重复派发同一任务
    local active_check = missions.has_active(avatar, m_id)
    if not active_check.ok then return end

    if not active_check.value then
        -- 第一步：reserve 生成待分配任务实例并取得带代数校验的 MissionToken（无发布 NPC 时填 nil）
        local reserved = missions.reserve(m_id, nil)
        if not reserved.ok then return end
        local token = reserved.value.token

        -- 第二步：assign 正式指派给主角，选中为当前追踪任务，并把红星标在大地图 abs_omt 坐标上
        if token:is_valid() and missions.assign(avatar, token).ok then
            missions.select(avatar, token)
            missions.set_target(avatar, token, target_omt_pos)
        end
        return
    end

    -- 已接取时：分页遍历当前活跃任务，推进步骤并在达成目标后正式完结
    local page = missions.active(avatar, { limit = 32 })
    for _, snap in ipairs(page.items) do
        if snap.id == m_id and snap.token:is_valid() then
            missions.step_complete(avatar, snap.token, 1)
            local done = missions.is_complete(avatar, snap.token)
            if done.ok and done.value then
                -- complete 会校验目标完成度（传第二个布尔参数 true 可强制完成）
                missions.complete(avatar, snap.token, false)
            end
        end
    end
end
```

`ccb.services.missions` 全流程方法速查（NPC 身上的可接任务池管理另见 `ccb.services.npcs.missions.*` 与 **[NPC 生成、派系关系与营地](npcs-factions-and-camps.md)**）：

- **创建与指派**：
  - `missions.reserve(mission_id, npc_id?)`（或按来源枚举随机抽取的 `missions.reserve_random( enums.value("MissionOrigin", "ORIGIN_SECONDARY"), abs_omt_pos, npc_id? )`）：创建状态为 `'reserved'` 的任务实例并返回 `CcbMissionSnapshot`（内含 `token`）；若放弃指派可调 `missions.cancel(token)` 销毁预留实例。
  - `missions.assign(owner, token)`：把预留任务正式挂到主角或同伴 NPC 身上；`missions.select(owner, token)` 将其设为主角任务界面当前高亮项。
  - `missions.set_target(owner, token, abs_omt_pos)` 与 `missions.set_deadline(token, time_point?)`：动态更新大地图导航目标格或截止时间点。
- **查询进度**：
  - `missions.has_active(owner, mission_id)`、`missions.selected(owner)`、`missions.get(token)`：返回 `CcbResult`。
  - `missions.active(owner, { offset?, limit? })` 与 `missions.list(owner, { offset?, limit?, status? })`：直接返回分页表（`page.items`、`page.has_more`）；`missions.definitions(options?)` / `missions.definition(mission_id)` 查询静态任务定义。
- **推进与收尾**：
  - `missions.step_complete(owner, token, step)`：推进分步任务阶段。
  - `missions.is_complete(owner, token, npc_id?)`：按原生任务目标检查是否已满足交付条件。
  - `missions.complete(owner, token, force?)` vs `missions.finish(owner, token)`：`complete` 尊重原生目标判定（`force = true` 才强制通关），而 `finish` 不再复查目标条件直接按成功收尾（等同于对话动作 `finish_mission`）；失败与放弃则分别调用 `missions.fail(owner, token)` 与 `missions.abandon(owner, token)`。

---

## 剧情联动地图生成与补丁

任务和对话往往需要真实的场景承载：比如在野外刷出一座放着终端与侦察员的中继小屋，等玩家交完滤芯任务后再把小屋里的损坏设备一键替换成运转中的电子机组。

CCB 的每块 **大地图格（Overmap Terrain，简称 OMT）** 固定展开为 **`24×24` 个局部小方格**（`x = 0..23`、`y = 0..23`）。下面展示最常与对话和任务联动的三种地图构造与热改造方式；关于单格地形家具即时读写、烟雾火焰场与完整建筑生成的系统教程，请阅读 **[局部地图读写与建筑生成](local-map-and-mapgen.md)**。

### 调色板与字符画小屋

在 `main.lua` 启动期（`world_ready` 之前），用 `ccb.services.mapgen.register_palette` 定义字符到地形/家具/掉落组的映射，再用 `ccb.services.mapgen.define` 把小屋叠加到草地（`field`）上：

```lua
local ccb = require("ccb")

-- 启动期注册调色板：把单个符号映射为地形、终端家具与 80% 概率刷工具的货架
ccb.services.mapgen.register_palette {
    id = "sample_relay_palette",
    symbols = {
        ["#"] = "t_wall_metal",
        ["."] = "t_metal_floor",
        ["+"] = "t_door_metal_c",
        ["T"] = { terrain = "t_metal_floor", furniture = "f_console" },
        ["L"] = { terrain = "t_metal_floor", furniture = "f_rack", item_group = "tools_common", item_group_chance = 80 },
    },
}

-- primary = false 表示在原版 field 草地生成完毕后叠加绘制；offset_x/y 免去手写 24 行空白
ccb.services.mapgen.define {
    id = "sample_field_relay_cabin",
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
    primary = false,
    offset_x = 8,
    offset_y = 9,
    palettes = { "sample_relay_palette" },
    rows = {
        "########",
        "#T....L#",
        "#......#",
        "#......#",
        "#......#",
        "###+####",
    },
}
```

### 脚本过程生成与摆放 NPC

需要按确定性随机概率刷墙、放阵营物资并排队刷出剧情静态 NPC 时，注册 `ccb.runtime.handler` 并挂载到 `ccb.services.mapgen.on_postprocess`（或 `on_generate`）：

```lua
local ccb = require("ccb")

-- 地图生成回调受子地图事务保护：中途报错会自动完整回滚，期间严禁调用普通 services 写接口
ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
    -- 务必使用 ctx 自带的确定性随机函数；这里以 1/5 概率在野地砌出 12x12 金属哨站
    if not ctx or not ctx:valid() or not ctx:random_chance(1, 5) then
        return
    end
    for x = 6, 17 do
        for y = 6, 17 do
            local is_wall = (x == 6 or x == 17 or y == 6 or y == 17)
            ctx:set_terrain_id(x, y, is_wall and "t_wall_metal" or "t_metal_floor")
        end
    end
    ctx:set_terrain_id(11, 17, "t_door_metal_c")
    ctx:set_furniture_id(11, 11, "f_console")
    ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")

    -- 区域与静态 NPC 必须通过 queue_* 延迟排队（各限 128 条）；unique_id 防止重复刷出同名侦察员
    ctx:queue_zone(7, 7, 16, 16, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
    ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
end, 1)

ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

### 对话与任务触发地图补丁

想在玩家交付滤芯任务或点选对话动作 `act.update_map("sample_relay_activate_update")` 时，把已经探索过的中继站升级成通电运转状态？先在加载期用 `ccb.content.add_update_mapgen` 注册命名补丁：

```lua
local ccb = require("ccb")

-- 预注册可被对话 act.update_map、任务 map_updates 与运行时 mapgen.apply 共同复用的地图补丁
ccb.content.add_update_mapgen {
    id = "sample_relay_activate_update",
    build = function(layout)
        -- 保持大地图格原有旋转朝向，并在改铺金属地板时保留格内已有物品与家具
        layout:keep_orientation()
        layout:preserve_tile_contents()
        layout:terrain({ 8, 15 }, { 8, 15 }, "t_metal_floor")
        layout:furniture(11, 11, "f_machinery_electronic")
        layout:place_item_group("tools_electronics", { 9, 10 }, 11, { chance = 100 })
        layout:spawn_npc("sample_scout_npc", 12, 12, { unique_id = "sample_relay_tech" })
    end,
}
```

进入运行期后，拿到目标大地图格的 `OvermapTileToken`（例如通过 `ccb.services.overmap.tile_at(abs_omt_coord)`），即可按事务级别调用 `mapgen.apply`、`mapgen.run_update` 或延时 `mapgen.schedule_update`：

```lua
local ccb = require("ccb")

-- 严格事务升级：先取已注册补丁令牌，预检冲突失败或中途异常时自动回滚
local function upgrade_outpost_safely(omt_token)
    local tok_res = ccb.services.mapgen.update_token(
        ccb.services.types.id("update_mapgen", "sample_relay_activate_update")
    )
    if not tok_res.ok then
        return tok_res
    end
    return ccb.services.mapgen.apply(omt_token, tok_res.value)
end

-- 临时动态补丁：现场构造 MapgenPatch 清空旧家具并换上格栅地板
local function patch_grating_now(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_grate")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

三个运行时补丁执行函数的差异一目了然：

| 函数签名 | 接受的补丁参数 | 碰撞/失败时自动回滚？ | 返回值与适用场景 |
| --- | --- | --- | --- |
| `mapgen.apply(target, token, opts?)` | 仅已注册的 `MapgenUpdateToken` | **严格事务回滚**（先做安全预检） | 仅当 `value.state == "committed"` 时 `ok = true`；失败在 `error.state` 标明 `'rejected' \| 'rolled_back' \| 'rollback_failed'`。适合绝不允许留半截改动的基地升级。 |
| `mapgen.run_update(target, update, opts?)` | `MapgenUpdateToken` 或临时 `MapgenPatch` | **不回滚外部副作用** | `opts` 支持 `{ mission?, mission_source?, cancel_on_collision? = true }`。适合现场 `patch()` 即时改动或绑定当前任务目标。 |
| `mapgen.schedule_update(target, token, delay, key?)` | 仅已注册的 `MapgenUpdateToken` | 到期按原生定时事件运行 | `delay` 须为正数 `TimeDuration`，成功时 `value` 返回预定 `TimePoint`。适合“工程队 3 小时后完工”等延时改造。 |

下一章我们把开发效率拉满——配好 VS Code 自动补全、玩转游戏内调试控制台与热重载，并用无界面工具和自动化测试替 Mod 保驾护航：**[调试、热重载、补全与测试](debugging-and-testing.md)**。
