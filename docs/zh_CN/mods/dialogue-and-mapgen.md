---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.dialogue-and-mapgen
title: NPC 对话与地图生成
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
translation_source_fingerprint: 96f44ac6cf2d4938e6d621d4d067d2d7a834e55d74ba6de3e2e7801bcc5e0e2a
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

# 编写对话树与地图生成

想在荒野上刷出一座属于你自己的中继哨站，再放一位能聊天、做口才检定、送奖励甚至触发地图改造的侦察员 NPC？本章把这两套最能做出“剧情味”的系统一次讲透：前半章搭 NPC 对话树，后半章画自定义地图与动态补丁。

查阅完整字典：[NPC 对话接口](../api/lua/v1/reference/dialogue.md) · [对话条件与动作列表](../api/lua/v1/reference/declarative-dialogue.md) · [世界、地图与载具接口](../api/lua/v1/reference/services-world.md#ccbmapgenapi) · [NPC、派系与任务接口](../api/lua/v1/reference/services-npcs.md)。

---

## 对话系统机制

写任何对话代码之前，先牢记一条最容易写反的角色命名规则：

> 在 CCB 对话系统中，**`speaker` 永远是主动开口的玩家角色**（对应原生 `alpha` / `u`），**`interlocutor` 才是对面的 NPC、可对话怪物或计算机终端**（对应原生 `beta` / `npc`）。

CCB 把对话拆成每个节点一个唯一字符串 `id`（例如 `"TALK_FRIEND"`、`"SAMPLE_SCOUT_HUB"`；跳转到 `"TALK_DONE"` 会立即关闭对话窗口，`"TALK_NONE"` 退回上一话题）。你可以按需求选择两套定义入口：

| 编写方式 | 所在文件 | 核心入口 | 适合什么场景 |
| --- | --- | --- | --- |
| **静态声明式对话** | `*.data.lua`（需在 `mod.lua` 开启 `ordered_data_files = true`） | `ccb.content.define_dialogue_topic`、`dialogue_predicates`、`dialogue_actions` | 按数据加载顺序声明大量分支、说服/恐吓检定、任务交付、按背包物品自动展开列表，天然支持热重载不改指纹外的纯数据校验。 |
| **动态脚本对话** | `main.lua`（或它 `require` 的脚本） | `ccb.dialogue.register_topic`、`ccb.dialogue.extend_topic` | 需要运行任意 Lua 计算、动态拼装选项列表、读写 `ccb.state` 或借助 `PlatformDialogueContext` 现场交互（热重载脚本后即刻生效）。 |

- **互斥约束**：同一个自定义话题 `id` 不要同时在 `ccb.dialogue.register_topic` 和底层 `ccb.runtime.dialogue_topic` 里重复注册；需要往原版已有话题（如 `TALK_FRIEND`）追加入口时，用 `define_dialogue_topic` 或 `ccb.dialogue.extend_topic` 即可。

---

## 静态声明式对话

在 `*.data.lua` 中，`ccb.content.define_dialogue_topic(options)` 用来新增一个话题，或者按 Mod 加载顺序向已有话题追加台词和回应按钮：

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates
local act = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_SAMPLE_TRADER",
    line = ccb.content.text("废土上干净水比子弹还金贵，想换点什么？"),
    insert_before_standard_exits = true,
    replies = {
        {
            text = ccb.content.text("用净水片换一包干粮。"),
            when = pred.has_item("speaker", "water_purifier"),
            next_topic = "TALK_SAMPLE_TRADER",
            actions = {
                act.remove_items("speaker", "water_purifier"),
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
- `on_enter`（`StaticDialogueEntryRule[]`，可选）：每次进入该话题时自动触发的规则列表，每项支持 `when`、`once`（只执行一次）、`actions` / `native_actions`、`opinion` 和 `mission_opinion`。
- `insert_before_standard_exits`（`boolean`，可选）：为 `true` 时把新增按钮排在“再见”等标准退出项前面。
- `replace_native_replies`（`boolean`，可选）：为 `true` 时清空并替换低优先级原版数据里同话题的旧按钮。

### 动态台词写法

静态话题里的 `line` 并不局限于死板的一句话，它支持 6 种免写回调的动态结构：

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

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

local persuade_reply = {
    text = ccb.content.text("相信我，把备用滤芯借我应急。"),
    show_when = pred.all({
        pred.negate(pred.actor_state("interlocutor", "hostile")),
        pred.minimum_attribute("speaker", "intelligence", 9),
    }),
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

local filter_response = {
    text = "Can you spare a purification filter?",
    text_translation = {},
    condition = function(ctx)
        return not ctx:evaluate_conditional("sample_gave_filter")
    end,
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
        { text = "I have to go.", text_translation = {}, topic = "TALK_DONE" },
    },
}
```

话题与回应选项的核心字段及默认值：

- **话题描述符（`CcbPlatformDialogueTopicDescriptor`）**：
  - `id`（`string`，必填）：话题 ID（≤ 256 字节）。
  - `dynamic_line`（`string | fun(ctx): string`，必填）：传静态字符串时，只有附带 `dynamic_line_translation = { context? = "..." }` 才会交给翻译系统提取；传函数时，在函数内对每个原文片段调用 `ccb.services.translate(...)` 再用 `..` 拼接。
  - `responses`（`数组 | fun(ctx): 数组`，必填）：固定回应表，或根据 `ctx` 动态返回回应数组的函数（单话题上限 `1024` 条，可通过 `ccb.dialogue.limits()` 查询全部配额）。
  - `on_enter`（`fun(ctx)`，可选）：进入话题、生成完选项后执行的可写回调；若同时写了 `speaker_effects`（单个函数或函数数组），则 `speaker_effects` 优先。
- **回应描述符（`CcbPlatformDialogueResponseDescriptor`）**：
  - `text`（`string`，必填，≤ 4096 字节）与 `text_translation`（`table`，可选，不填则保持原字面不翻译）。
  - `topic`（`string`，可选）：默认 `"TALK_NONE"`；填 `"TALK_DONE"` 结束对话。
  - `condition`（`boolean | fun(ctx): boolean`，可选）：返回 `false` 时隐藏该选项。
  - `text_condition` + `false_text`（+ 可选 `false_text_translation`）：条件为假时仍保留按钮，但替换显示为 `false_text`。
  - `switch` 与 `default`（`boolean`，可选）：在一组带 `switch = true` 的选项中只展示第一条满足 `condition` 的分支，`default = true` 作为兜底分支。
  - `on_action(ctx, trial_success)`（可选）：玩家点选后在可写阶段运行（返回值忽略）。
  - `success_opinion`（`table`，可选）：在 `on_action` 之后调整 NPC 对玩家看法，支持 `trust`、`fear`、`value`、`anger`、`owed`、`sold` 六个整数增量。
  - `success_consequence`（可选）：`'none' | 'hostile' | 'helpless' | 'action'`，默认 `'none'`。
  - `on_select(ctx)`（可选）：在动作执行完毕后运行，可返回新的话题 ID 字符串（或 `{ topic = "..." }`）动态改写本次跳转目标。

### 扩展原版话题

不想覆盖原版友好 NPC 的 `TALK_FRIEND` 或营地菜单，只想塞进一个跳转到你自定义话题的入口？直接调 `ccb.dialogue.extend_topic`：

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

- 每个运行时最多支持登记 `8192` 条 `extend_topic` 扩展，`responses` 同样既可以传静态表也可以传 `function(ctx) ... end`。

### 对话上下文方法

动态回调收到的 `ctx`（`PlatformDialogueContext`）仅在**当次回调执行期间有效**（切勿存进全局变量复用，可用 `ctx:valid()` 检查）。注意：`dynamic_line`、`responses` 生成函数和 `condition` 处于**只读阶段**，修改世界或发物品的方法只能在 `on_action`、`on_enter` 或 `speaker_effects` 等**可写阶段**调用。

| 分类 | 常用 `PlatformDialogueContext` 方法 | 说明与阶段要求 |
| --- | --- | --- |
| **会话与参与者** | `ctx:by_radio()`、`ctx:topic()`、`ctx:has_speaker()`、`ctx:has_interlocutor()`、`ctx:speaker()`、`ctx:interlocutor()`、`ctx:interlocutor_at_safe_space()` | 只读可用；安全读取双方信息及是否无线电通话、对方身处安全处。 |
| **条件与变量** | `ctx:evaluate_conditional(key)`、`ctx:get(key)`、`ctx:get_string(key)`、`ctx:get_number(key)`、`ctx:speaker_variable_string(key)`、`ctx:interlocutor_variable_string(key)` | 只读可用；无 `interlocutor` 时读对方变量安全返回 `nil`。 |
| **写入标记与变量** | `ctx:set_conditional(key, bool)`、`ctx:set(key, val)`、`ctx:remove(key)`、`ctx:set_speaker_variable_string(key, val)`、`ctx:set_interlocutor_variable_string(key, val)` | 需可写阶段；`set_interlocutor_variable_string` 兼容 NPC、怪物与计算机终端。 |
| **物品、交易与宠物** | `ctx:grant_item_to_speaker(item_id)`、`ctx:start_trade()`、`ctx:purchase_pet(mon_id, opts?)`、`ctx:offer_item_to_interlocutor(use_item)` | 需**可写 `on_action`**；`item_id` 与 `mon_id` 须传 `ccb.services.types.id(...)` 强类型 ID。 |
| **检定、任务与文本** | `ctx:trial_chance(kind, diff, skill?)`、`ctx:roll_trial(kind, diff, skill?)`、`ctx:assigned_mission_count()`、`ctx:succeed_selected_mission()`、`ctx:fail_selected_mission()`、`ctx:clear_selected_mission()`、`ctx:expand_text(text, item_id?)`、`ctx:gendered_text(text, participants)` | 查询与文本展开只读可用；任务结算方法仅限可写 `on_action`。 |

---

## 地图生成机制

CCB 的大地图由一块块 **大地图格（Overmap Terrain，简称 OMT）** 拼接而成，每一格在地面局部地图上固定展开为 **`24×24` 个小方格**（局部坐标 `x = 0..23`、`y = 0..23`）。

按“你在什么时候、想怎么画房间”，引擎提供三套互补工具：

1. **调色板与 `24×24` 字符画**：像画平面图一样用 ASCII 字符摆出墙壁、地板、家具和战利品，适合结构规整的建筑。
2. **脚本过程生成 `ScriptMapgenContext`**：在 OMT 生成时（`on_generate`）或原版生成后（`on_postprocess`）跑一段 `for` 循环算法，适合随机迷宫、破损掩体或给原版野地加随机设施。
3. **地图更新补丁 `add_update_mapgen` 与 `MapgenPatch`**：把局部改动打包成补丁，在对话完成、任务推进或机关触发时动态改造已经探索过的地图格。

---

## 调色板与字符画

想用直观的字符网格画建筑，可以先注册一张**调色板（Palette）**把符号映射到地形、家具、物品组和怪物，再在定义里填入 `rows` 字符行。

在 `main.lua` 启动期，使用 `ccb.services.mapgen.register_palette` 与 `ccb.services.mapgen.define`（如果你偏好纯静态 `*.data.lua` 文件，对应入口是 `ccb.content.define_mapgen_palette` 与 `ccb.content.define_mapgen`）：

```lua
local ccb = require("ccb")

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
```

接着用 `ccb.services.mapgen.define` 把一间 `8×6` 的金属中继小屋叠放到地面草地（`field`）中央（通过 `offset_x` / `offset_y` 偏移，不必手写满 24 行空格）：

```lua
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

`register_palette` 与 `define` 的关键字段和规则：

- **只能在启动期调用**：世界就绪（`world_ready`）后再调 `register_palette` 或 `define` 会直接报错。配额可通过 `ccb.services.mapgen.limits()` 查询（最多 `4096` 张调色板、`4096` 条定义，单图 `24×24`）。
- **`symbols`（或别名 `mapping`）的三种写法**：
  - **字符串**：如 `["#"] = "t_wall_metal"`，直接把该格设为对应地形 ID。
  - **函数 `function(ctx, x, y, glyph)`**：扫到该符号时执行自定义回调。
  - **描述符表**：支持 `chance`（`0..100`，默认 `100`）、`repeat`（`1..64`，默认 `1`）、`one_of`（随机挑一项）、`sequence`（顺序执行多项）、`terrain`、`furniture`、`trap`、`field`（配 `field_intensity` / `field_age_turns`）、`item`（配 `item_quantity` / `item_charges` / `item_faction`）、`item_group`（配 `item_group_chance`）、`monster`（配 `monster_chance` / `monster_count` / `monster_friendly`）、`monster_group`、`computer`（含 `name`、`security`、`options`、`failures`、`access_handler`、`chat_topics`）、`sealed_item`、`vending`、`gas_pump`、`sign`、`graffiti`、`rubble`、`corpse` 和 `callback`。其中 `terrain` / `furniture` / `item` 等字段还支持加权随机池（如 `{ "t_metal_floor", { "t_grate", 2 } }`）。
- **`define` 布局参数**：
  - `primary`（`boolean`，默认 `true`）：`true` 作为该 `terrain_ids` 的主生成器；设为 `false` 则在原版地形生成完之后叠加绘制（正适合往原版 `field` 上盖小屋）。
  - `z_min` / `z_max`（`integer`，可选）：限制生效的 Z 轴楼层（地面为 `0`）。
  - `offset_x` / `offset_y`（`0..23`，默认 `0`）与 `rows`（最多 `24` 行等宽字符串，且 `offset_x + 宽度 <= 24`、`offset_y + 高度 <= 24`）。
  - `fill_terrain`（`string`，可选）：绘制 `rows` 前先整格铺底的地形 ID。
  - `palettes`（`string[]`，可选）：按顺序引用的调色板 ID 列表，本地 `symbols` 会覆盖调色板里的同名符号。
  - `before_generate` / `after_generate`（`fun(ctx)`，可选）：在字符画落盘前或落盘后补充运行一段 `ScriptMapgenContext` 逻辑。

---

## 脚本过程生成

当房间尺寸、隔断或战利品需要按随机数或相邻大地图朝向动态计算时，注册一个 `ccb.runtime.handler`，再用 `ccb.services.mapgen.on_generate`（从零接管主生成）或 `ccb.services.mapgen.on_postprocess`（在主生成结束后加工）挂载上去：

```lua
local ccb = require("ccb")

ccb.runtime.handler("sample_build_relay_omt", function(payload)
    local ctx = payload and payload.context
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
end, 1)

ccb.services.mapgen.on_postprocess("sample_build_relay_omt", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

**事务沙箱铁律**：

- 回调运行期间，**严禁调用普通 `ccb.services.*` 写入接口**，所有地图改动都必须通过 `payload.context`（`ScriptMapgenContext`）完成。
- 整个回调受子地图事务保护：一旦中途抛错，已放置的墙壁、物品和排队的请求都会**自动完整回滚**，绝不留半截烂尾楼。
- 每个上下文拥有操作配额上限，写复杂循环时可用 `ctx:operations_remaining()`（及 `ctx:operations_used()`）查看剩余步数；随机分支务必用确定性的 `ctx:random_int(min, max)` 与 `ctx:random_chance(num, den)`。

### 摆放物件与生物

在同一个 `sample_build_relay_omt` 回调里，`ctx` 提供齐全的查询、摆放与延迟排队方法：

```lua
-- 摆终端家具、掉落滤芯，并把区域内地面物品标为友好阵营财产
ctx:set_furniture_id(11, 11, "f_console")
ctx:place_item(12, 11, "sample_filter_core", 1, 0, "your_followers")
ctx:set_item_faction(7, 7, 16, 16, "your_followers")

if ctx:random_chance(1, 2) then
    ctx:place_monster(13, 13, "mon_zombie_scientist", 1, false, "", false)
end

-- 区域与静态 NPC 必须通过 queue_* 排队（各最多 128 条）
ctx:queue_zone(7, 7, 16, 16, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
ctx:queue_npc(10, 12, "sample_scout_npc", "sample_relay_scout_01")
```

`ScriptMapgenContext` 常用方法速查：

- **查邻居与当前格**：`ctx:id()`、`ctx:zlevel()`、`ctx:north()` / `east()` / `south()` / `west()` / `above()` / `below()`（返回相邻大地图地形 `GameId`）、`ctx:get_rotation()`、`ctx:terrain_at(x, y)`、`ctx:furniture_at(x, y)`、`ctx:trap_at(x, y)`。
- **改地形、家具、陷阱与场**：`ctx:reset(terrain_id)`、`ctx:set_terrain_id(x, y, id)`、`ctx:set_furniture_id(x, y, id)`、`ctx:set_trap_id(x, y, id)`（也提供收 `GameId` 的 `set_terrain` / `set_furniture` / `set_trap`，后两者传 `nil` 可清除）、`ctx:add_field(x, y, field_id, intensity, age_turns)`、`ctx:remove_field(x, y, field_id)`、`ctx:make_rubble(...)`、`ctx:fill_groundcover()`。
- **摆物品、设施与计算机**：`ctx:place_item(x, y, item_id, qty, charges, faction_id)`、`ctx:place_item_group(x1, y1, x2, y2, group_id, chance, faction_id)`、`ctx:set_item_faction(x1, y1, x2, y2, faction)`、`ctx:place_sealed_item(...)`、`ctx:place_liquid(x, y, item_id, charges)`、`ctx:place_vending_machine(...)`、`ctx:place_gas_pump(...)`、`ctx:place_sign(x, y, text, furn_id)`、`ctx:set_graffiti(x, y, text)`、`ctx:place_computer(x, y, name, security, denied_msg, mission_target)`（配合 `add_computer_option`、`add_computer_failure`、`set_computer_access_handler`、`add_computer_chat_topic`）。
- **刷怪物与尸体**：`ctx:place_monster(x, y, mon_id, count, friendly, name, mission_target)`、`ctx:place_monster_group(x1, y1, x2, y2, group_id, chance, density, individual, friendly, name, mission_target)`、`ctx:place_corpse(x, y, mon_id, age_days)`。
- **排队刷区域与 NPC**：回调内没有即时 `place_npc` 或 `place_zone`，必须调用 `ctx:queue_zone(x1, y1, x2, y2, zone_type, faction, name, filter)` 与 `ctx:queue_npc(x, y, template_id, unique_id)`（每个上下文各限 **128** 条）。地图事务提交成功后，引擎会**先发布区域、再生成 NPC**；若 `unique_id`（≤ 256 字节）在世界里已存在则自动跳过，防止刷出克隆人。

---

## 地图更新与补丁

想在玩家完成对话、拉下电闸或推进任务阶段后，把远处或脚下的某块大地图格“升级”成新模样？用 `MapgenPatch` 就能做到。

你可以在加载期用 `ccb.content.add_update_mapgen` 预注册一个带 ID 的可复用更新（不仅 Lua 能调，前面讲过的静态对话动作 `act.update_map("id")` 也能直接调用它！），或者用 `ccb.content.add_nested_mapgen` 注册 `1..24` 尺寸的嵌套小块：

```lua
local ccb = require("ccb")

ccb.content.add_update_mapgen {
    id = "sample_relay_activate_update",
    build = function(layout)
        layout:keep_orientation()
        layout:preserve_tile_contents()
        layout:terrain({ 8, 15 }, { 8, 15 }, "t_metal_floor")
        layout:furniture(11, 11, "f_machinery_electronic")
        layout:place_item_group("tools_electronics", { 9, 10 }, 11, { chance = 100 })
        layout:spawn_npc("sample_scout_npc", 12, 12, { unique_id = "sample_relay_tech" })
    end,
}
```

`MapgenPatch`（即 `build` 回调里的 `layout`，或运行时 `ccb.services.mapgen.patch()` 创建的对象）的全部常用方法：

- **朝向与清理策略**：`keep_orientation()`（固定按 OMT 原始朝向落点）、`preserve_tile_contents()`（改地形时保留原有家具、陷阱与物品）、`erase_before_terrain()`（改地形前先清空该格原有的家具、陷阱与物品）、`clear_items(x1, y1, x2, y2)`。
- **地形与家具**（`x` 和 `y` 均可传单个整数 `0..23` 或闭区间 `{ 起, 止 }`；ID 支持单个字符串或 `{ "t_a", { "t_b", 权重 } }` 加权表）：`terrain(x, y, id_or_choices)`、`furniture(x, y, id_or_choices)`。
- **物品与归属**：`place_item_group(group, x, y, { chance? = 100, repetitions? = 1 })`、`set_faction_owner(faction, x, y)`。
- **生物与 NPC**：`spawn_monster(mon_id, x, y, { chance?, repetitions? })`、`spawn_group(group_id, x, y, { repetitions?, pack_size?, mission_target?, name? })`、`spawn_npc(template_id, x, y, { repetitions?, mission_target?, unique_id? })`、`remove_npc(template_id, unique_id)`。
- **嵌套盖章**：`stamp_named(nested_id_or_choices, x, y, z?)`、`stamp(other_patch, x, y, { z? = 0, chance? = 100 })`。

### 运行时应用补丁

进入世界后，先拿到目标大地图格的 `OvermapTileToken`（例如通过 `ccb.services.overmap.tile_at(abs_omt_coord)`），再按需求从 `ccb.services.mapgen` 的三个执行函数里选一个：

```lua
local ccb = require("ccb")

local function upgrade_outpost_safely(omt_token)
    local tok_res = ccb.services.mapgen.update_token(
        ccb.services.types.id("update_mapgen", "sample_relay_activate_update")
    )
    if not tok_res.ok then
        return tok_res
    end
    return ccb.services.mapgen.apply(omt_token, tok_res.value)
end

local function patch_grating_now(omt_token)
    local patch = ccb.services.mapgen.patch()
    patch:erase_before_terrain()
    patch:terrain(10, 10, "t_grate")
    return ccb.services.mapgen.run_update(omt_token, patch)
end
```

三个运行时应用函数的差异一目了然：

| 函数签名 | 接受的补丁参数 | 碰撞/失败时自动回滚？ | 返回值与适用场景 |
| --- | --- | --- | --- |
| `mapgen.apply(target, token, opts?)` | 仅已注册的 `MapgenUpdateToken` | **严格事务回滚**（会先做安全预检） | 仅当 `value.state == "committed"` 时 `ok = true`；被拒绝或回滚时在 `error.state` 标明 `'rejected' \| 'rolled_back' \| 'rollback_failed'`。适合绝不允许留半截改动的正式基地升级。 |
| `mapgen.run_update(target, update, opts?)` | `MapgenUpdateToken` 或临时 `MapgenPatch` | **不回滚外部副作用** | `opts` 支持 `{ mission?, mission_source?, cancel_on_collision? = true }`，`value` 为布尔执行结果。适合临时拼 `patch()` 即时改动或绑定当前对话任务目标。 |
| `mapgen.schedule_update(target, token, delay, key?)` | 仅已注册的 `MapgenUpdateToken` | 到期按原生定时事件执行 | `delay` 必须为正数 `TimeDuration`（在请求延迟后 1 秒通过 `UPDATE_MAPGEN` 事件触发），成功时 `value` 返回预定 `TimePoint`。适合“工程队 3 小时后完工”等延时改造。 |

下一章我们把开发效率拉满——配好 VS Code 自动补全、玩转游戏内调试控制台与热重载，并用无界面工具和自动化测试替 Mod 保驾护航：**[调试、热重载与补全](./debugging-and-testing.md)**。
