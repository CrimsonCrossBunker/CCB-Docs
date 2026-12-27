---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.declarative-dialogue
title: 对话条件与动作列表
language: zh_CN
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- src/scripting/lua_platform/loader/static_dialogue_rules.cpp
- src/scripting/lua_platform/loader/static_dialogue_topic.cpp
- src/scripting/lua_platform/loader/static_regions_misc.cpp
- src/scripting/lua_platform/rt_dialogue/ordered_dialogue.cpp
- src/domains/dialogue/dialogue_predicates.cpp
- src/domains/systems/widget_registry_data.cpp
- data/lua/types/ccb_platform_v1.d.lua
source_symbols:
- define_dialogue_topic
- widget_conditions
source_queries:
- dialogue_predicates
- dialogue_actions
source_fingerprint: 954577847262d3cdadf557e69e732c166f16079ac9100e77ca36a90338f94021
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 654ae0c1b044c615f476165909310bdd6cda37c04885f08f932f245d8ec715fd
prerequisites:
- api.lua.platform-v1.lifecycle-and-architecture
- api.lua.v1.reference.native-hooks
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/declarative-dialogue/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/declarative-dialogue/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/declarative-dialogue/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/declarative-dialogue/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/scripting/lua_platform/loader/static_dialogue_rules.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/static_dialogue_rules.cpp
- path: src/scripting/lua_platform/loader/static_dialogue_topic.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/static_dialogue_topic.cpp
- path: src/scripting/lua_platform/loader/static_regions_misc.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/static_regions_misc.cpp
- path: src/scripting/lua_platform/rt_dialogue/ordered_dialogue.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/rt_dialogue/ordered_dialogue.cpp
- path: src/domains/dialogue/dialogue_predicates.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/dialogue/dialogue_predicates.cpp
- path: src/domains/systems/widget_registry_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/widget_registry_data.cpp
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.declarative-dialogue%29%3A+&body=Document+ID%3A+api.lua.v1.reference.declarative-dialogue%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 对话条件与动作列表

在有序数据文件（`*.data.lua`）中编写 NPC 台词、条件分支、任务阶段奖励和侧边栏 HUD 状态条时，CCB 提供了一整套编译期直接落为原生 C++ 规则树的声明式构造器：`ccb.content.define_dialogue_topic`、`ccb.content.dialogue_predicates`、`ccb.content.dialogue_actions` 以及 `ccb.content.widget_conditions`。

这套声明式接口无需手拼旧版字符串算式，在游玩对话与每帧刷新侧边栏时全程零 Lua 跨界开销；同时保留 `handler(id)` 插口，遇到复杂逻辑可随时切回 `main.lua` 运行时回调。

---

## 声明式规则机制

### 静态与动态对话选型

CCB 提供两套对话定义接口，请按文件阶段与动态程度选择，**切勿对同一个新建主话题 ID 同时混用两套注册**：

- **`*.data.lua` 中的 `ccb.content.define_dialogue_topic`**（需在 `mod.lua` 开启 `ordered_data_files = true`）：按 Mod 数据文件加载顺序直接融入原生话题表。对已存在的同名话题 ID（如 `"TALK_DONE"` 或 `"TALK_STRANGER_FRIENDLY"`）再次调用会自动追加选项或覆盖台词，最适合大批量静态分支和原版 NPC 兼容扩写。
- **`main.lua` 中的 `ccb.dialogue.register_topic` / `extend_topic`**：运行期动态回调模型，每次打开对话时实时执行 Lua 函数生成台词和回应列表，详见 [动态对话接口参考](dialogue.md)。

### 参与方角色与变量表

所有声明式对话谓词与动作统一采用明确的参与方称谓和类型化变量引用表：

- **两个固定参与方角色（`StaticDialogueParticipant`）**：
    - `"speaker"`：代表**发起对话的主控玩家**（对应 C++ 原生 `alpha` / `u`）。
    - `"interlocutor"`：代表**对话另一端的 NPC、可对话怪物或计算机终端家具**（对应 C++ 原生 `beta` / `npc`）。
- **动态字符串与变量引用表（`StaticDialogueVariable`）**：在下方谓词与动作表中，凡是参数标注为 `StaticDialogueStringValue` 的位置，既可以传普通字符串字面量（如 `"water_clean"`），也可以传一张运行时动态读取的变量引用表：

```lua
-- 定义运行时动态解析的变量引用表，可替代任意 StaticDialogueStringValue 字面量
local target_item_var = {
    scope = "interlocutor", -- 作用域：'speaker'|'interlocutor'|'global'|'conversation'|'indirect'
    key = "requested_supply_id", -- 读取对方 NPC 或终端身上的实体变量键名
    fallback = "water_clean", -- 变量未设置时的回退物品 ID（省略时默认为空字符串 ""）
}
```

- **5 种 `scope` 作用域含义**：`"speaker"` 读玩家身上的实体变量；`"interlocutor"` 读对方 NPC/终端上的实体变量；`"global"` 读世界全局变量；`"conversation"` 读当次对话帧临时上下文变量；`"indirect"` 先读变量值再将其作为二次键名间接解析。本地化消息位置还支持 `fallback` 为 `ccb.content.text(...)` 的 `StaticDialogueLocalizedVariable`。

---

## 对话话题结构定义

### 顶层话题与多种台词

`ccb.content.define_dialogue_topic(options)` 支持一次挂载到单个话题或一组同构话题列表上，并提供 8 种丰富的 NPC 开场台词形态：

```lua
local ccb = require("ccb")
local pred = ccb.content.dialogue_predicates

-- 在 *.data.lua 中同时为两个同构医疗兵话题注册声明式开场台词
ccb.content.define_dialogue_topic {
    id = { "TALK_MY_MEDIC_A", "TALK_MY_MEDIC_B" },
    line = {
        -- 检查主控玩家（speaker）全身是否带有流血状态（默认强度阈值 -1，即任意强度均命中）
        when = pred.has_effect("speaker", "bleed"),
        yes = ccb.content.text("你正在流血，快坐下包扎！"),
        no = {
            -- 未流血时用原生对话随机数从候选台词中等权抽取一句
            choices = {
                ccb.content.text("今天营地一切平稳。"),
                -- 按主控玩家的语法性别实时选择合适的本地化译文
                ccb.content.gendered_line("照顾好自己，旅人。", { "speaker" }),
            },
        },
    },
    -- 将本批次新增的回应按钮插在标准“再见/离开”退出项之前（默认 false）
    insert_before_standard_exits = true,
}
```

| 顶层字段 | 类型 | 作用与默认值说明 |
| --- | --- | --- |
| `id` | `string \| string[]` | **必填**。单个话题 ID（如 `"TALK_MY_GUARD"`）或非空话题别名数组 |
| `line` | `StaticDialogueLine?` | NPC 台词。支持以下任意形态：<br>1. 普通 `string` 或 `ccb.content.text(...)` 本地化文本；<br>2. `{ choices = StaticDialogueLine[] }`（用原生对话随机数等权抽一句）；<br>3. `{ joined = StaticDialogueLine[] }`（按顺序拼接多段台词）；<br>4. `{ when = 谓词, yes = 台词?, no = 台词? }`（条件分支台词）；<br>5. `ccb.content.gendered_line(text, participants)`（按 `{"speaker"}` / `{"interlocutor"}` 语法性别实时翻译）；<br>6. `{ special = 'hint'\|'consume_reason'\|'list_faction_camp_sites' }`（特殊内置行）；<br>7. `{ handler = "my_line_handler" }`（调用返回字符串的运行时处理器） |
| `replies` | `StaticDialogueReply[]?` | 有序的玩家回应按钮数组 |
| `repeat_replies` | `StaticDialogueRepeatReply[]?` | 按背包中匹配物品或物品分类自动展开的批量按钮模板 |
| `on_enter` | `StaticDialogueEntryRule[]?` | 每次进入该话题并生成完回应列表后按顺序执行的进场规则 |
| `insert_before_standard_exits` | `boolean?` | 为 `true` 时将本次新增按钮插在标准“再见/离开”退出选项之前 |
| `replace_native_replies` | `boolean?` | 为 `true` 时清空同话题此前由低优先级数据定义的内置回应列表 |

### 回应按钮与口才检定

每个 `StaticDialogueReply` 同时支持显示过滤、双态动态文案、说服/恐吓/欺骗/技能检定（`trial`）以及成功失败分流：

```lua
local ccb = require("ccb")
local p, a = ccb.content.dialogue_predicates, ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_GATEKEEPER",
    replies = {
        {
            text = ccb.content.text("让我进去，我是总部派来的检查员。"),
            -- 仅当玩家当前智力 >= 9 时显示并允许选择该回应（未设 show_always 时不满足默认隐藏）
            when = p.minimum_attribute("speaker", "intelligence", 9),
            -- 发起欺骗检定：基础成功率 35，并按对方当前信任度 × 2 叠加检定修正
            trial = { kind = "lie", difficulty = 35, modifiers = { { score = "trust", scale = 2 } } },
            -- 启用 trial 时，跳转话题、好感增减与后续动作必须分别写进 success 与 failure 子表
            success = {
                next_topic = "TALK_GATE_OPEN", opinion = { trust = 2, value = 1 },
                actions = { a.notify_player(ccb.content.text("守卫信以为真。"), "good") },
            },
            failure = {
                -- 检定失败后直接结束会话，触发内置无参动作 "hostile" 转入敌对并扣减信任
                next_topic = "TALK_DONE", actions = { "hostile" }, opinion = { anger = 3, trust = -2 },
            },
        },
    },
}
```

- **按钮显示与双文案控制**：
    - `text`（`string | LocalizedText`）：按钮主文本。若希望按条件切换按钮文字，必须**成对提供** `text_when`（谓词）与 `false_text`（为假时的替代文本）。
    - `when`（`StaticDialoguePredicate?`）：控制该回应是否可用；未通过时默认隐藏，除非配置了 `show_when`、`show_always = true`（注意 `show_when` 与 `show_always = true` 互斥，不可同时设置）、`show_reason`、`failure_topic` 或 `failure_explanation`。
    - `switch` 与 `default`（`boolean?`）：在一组连续带 `switch = true` 的选项中，首个满足条件的选项胜出并阻断后续 `switch` 项；`default = true` 标记兜底项。
- **检定配置 `trial`（`StaticDialogueTrial`）**：
    - `kind`：取值为 `'none'|'lie'|'persuade'|'intimidate'|'skill_check'|'condition'`。
    - `difficulty`（`integer?`）：启用检定时的基础成功率/难度值；当 `kind == "skill_check"` 时还须必填 `skill`（技能 ID）；当 `kind == "condition"` 时须必填 `when`（谓词）。
    - `modifiers`（`{ score: string, scale: integer }[]?`）：按原生对话评分因子缩放检定修正。
- **跳转与动作互斥规则**：
    - 无检定时，直接在按钮顶层写 `next_topic`、`actions`（或二选一写 `native_actions`）、`opinion`、`mission_opinion`（注意：**若在按钮顶层写了 `actions`，不可同时写 `success` 子表，且必须显式填写 `next_topic`**）。
    - 有检定时，将成功与失败后的 `{ next_topic, actions, opinion, mission_opinion }` 分别放进 `success` 和 `failure` 子表。其中好感表 `StaticDialogueOpinion` 支持整数增减字段：`trust`、`fear`、`value`、`anger`、`owed`、`sold`。

### 物品遍历与进场规则

使用 `repeat_replies` 可针对玩家或 NPC 背包中符合条件的每一种物品自动生成独立选项；使用 `on_enter` 可在首次打开话题时自动发放奖励或记录标记：

```lua
local ccb = require("ccb")
local a = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_COLLECTOR",
    on_enter = {
        -- once 会在玩家身上按主话题 ID 持久化一次性标记，避免每次刷新话题重复弹出提示
        { once = "greeted_collector", actions = { a.notify_player(ccb.content.text("收藏家打量着你的背包。")) } },
    },
    repeat_replies = {
        {
            -- 默认扫描玩家背包（interlocutor_inventory 默认 false），并连同容器内部一并检索书籍分类
            categories = { "books" }, include_containers = true,
            reply = {
                -- [<topic_item>] 会自动替换为当前匹配物品的本地化名称
                text = ccb.content.text("把这本书卖给你：[<topic_item>]"),
                -- 在可写动作回调内可通过 ctx:topic_item() 读取当前选中条目的原始物品 ID
                next_topic = "TALK_MY_COLLECTOR", actions = { a.handler("my_sell_topic_item") },
            },
        },
    },
}
```

- **`StaticDialogueRepeatReply` 字段**：`items`（匹配指定物品 ID 数组）、`categories`（匹配指定物品分类 ID 数组）、`interlocutor_inventory`（为 `true` 时扫描对方 NPC 背包，默认扫描玩家背包）、`include_containers`（为 `true` 时连同容器内物品一并匹配分类）以及必填模板 `reply`（在动态回调中可通过 `ctx:topic_item()` 读取当前选中条目的原始物品 ID）。
- **`StaticDialogueEntryRule` 字段**：`when`（进场触发条件，在回应生成完毕后检查）、`once`（按主话题 ID 在说话者身上持久化一次性标记键，防止重复触发）、`actions`、`opinion`、`mission_opinion`。

---

## 十八种对话条件谓词

通过 `local p = ccb.content.dialogue_predicates` 访问全部 **18** 个谓词构造器。

### 逻辑组合与自定义检查

```lua
local p = require("ccb").content.dialogue_predicates

-- 组合逻辑谓词：p.all 按顺序短路求值，要求对方未处于敌对状态且玩家具备准入资格
local can_enter = p.all {
    p.negate(p.actor_state("interlocutor", "hostile")),
    -- p.any 命中任一即返回 true；注意 p.handler 必须保持严格只读，不可修改任何存档状态
    p.any { p.has_flag("speaker", "BADGE_MARSHAL"), p.handler("my_custom_clearance") },
}
```

| 谓词函数签名 | 参数要求与求值行为 |
| --- | --- |
| `p.handler(id)` | 调用通过 `ccb.runtime.handler(id, fn)` 注册的**只读**处理器，接收 `PlatformDialogueContext` 并返回 `boolean`（严禁在其中修改游戏状态） |
| `p.all(conditions)` | 逻辑与（AND）：按数组顺序求值 `StaticDialoguePredicate[]`，遇到首个假值立即短路返回 `false` |
| `p.any(conditions)` | 逻辑或（OR）：按数组顺序求值 `StaticDialoguePredicate[]`，遇到首个真值立即短路返回 `true` |
| `p.negate(condition)` | 逻辑非（NOT）：对传入的单个谓词结果取反 |
| `p.any_equal(values)` | 接收 `StaticDialogueStringValue[]`（字面量或动态变量引用表数组），只要其中任意两项解析后的字符串相等即返回 `true` |

### 特性装备与状态效果

| 谓词函数签名 | 参数含义、默认值与校验规则 |
| --- | --- |
| `p.has_trait(role, id)` | `role`（`"speaker"` 或 `"interlocutor"`）是否拥有指定特性或变异 `id`（支持字符串或变量表） |
| `p.has_any_trait(role, ids)` | `role` 是否拥有非空数组 `ids` 中的任意一项特性或变异 |
| `p.has_flag(role, id)` | `role` 当前是否生效指定的角色 JSON 标志 `id`（来自变异、义体、穿戴物或效果） |
| `p.wears(role, id)` | `role` 当前是否正穿戴物品 `id` |
| `p.has_item(role, id)` | `role` 是否至少携带 `1` 件（或至少 `1` 点充能的）物品 `id` |
| `p.has_inventory(role, id, count?, charges?)` | 按原生计件/计充能规则检查库存数量或充能数；**`count` 与 `charges` 至少须提供一个**（省略的一侧按 `0` 处理） |
| `p.has_effect(role, id, intensity?, body_part?)` | 检查 `role` 是否带有状态效果 `id`。最小强度 `intensity` 默认为 `-1`（任意强度即满足）；`body_part` 省略时沿用当前对话上下文 `reason` 指定的身体部位（若无则查全身） |

### 角色态势属性与任务

| 谓词函数签名 | 支持的枚举值与区间规则 |
| --- | --- |
| `p.has_mission(id)` | 主控说话者（`"speaker"`）当前是否持有处于激活状态的任务类型 `id` |
| `p.actor_state(role, state)` | 检查 `role` 的 20 种内置角色态势之一：<br>• 身份与性别：`"male"`、`"female"`、`"is_avatar"`、`"is_npc"`、`"is_character"`<br>• 关系与跟随：`"available"`、`"following"`、`"friendly"`、`"hostile"`<br>• 教学能力：`"offers_skill_training"`、`"offers_style_training"`、`"offers_spell_training"`<br>• 任务进度：`"mission_complete"`、`"mission_incomplete"`、`"mission_failed"`<br>• 感官与行动：`"has_activity"`、`"has_weapon"`、`"outside"`、`"can_see"`、`"deaf"` |
| `p.conversation_state(state)` | 检查 5 种全局会话状态之一：`"daylight"`（当前处于白昼时段）、`"has_speaker"`、`"radio"`（通过无线电通话）、`"has_reason"`（携带对话事由）、`"mission_offers_generic_rewards"` |
| `p.minimum_attribute(role, attribute, minimum)` | 检查 `role` 的四维属性 `attribute`（`"strength"\|"dexterity"\|"intelligence"\|"perception"`）是否 `>= minimum` |
| `p.assigned_missions(minimum, maximum?)` | 检查当前对话名下已接取的任务数量是否 `>= minimum`（若提供 `maximum` 则同时要求 `<= maximum`） |
| `p.available_missions(role, minimum, maximum?)` | 检查 `role` 当前可提供的待接取任务数量是否在 `[minimum, maximum?]` 区间内 |

---

## 二十四种对话执行动作

通过 `local a = ccb.content.dialogue_actions` 访问全部 **24** 个结构化动作构造器。

### 流程跳转与消息地图

```lua
local ccb = require("ccb")
local p = ccb.content.dialogue_predicates
local a = ccb.content.dialogue_actions

-- 运行时按谓词分流：检查玩家是否携带至少 1 张军方门禁卡（或至少 1 点充能）
local act = a.conditional(
    p.has_item("speaker", "id_military"),
    -- 条件为真：在最近匹配的 bunker_entrance 大地图格应用地图更新补丁并刷缓存，再发绿色提示
    { a.update_map("my_bunker_door_open", "bunker_entrance"), a.notify_player("闸门已解锁！", "good") },
    -- 条件为假：弹出红色警告日志（severity 省略时默认为 "neutral"）
    { a.notify_player("缺少军方门禁卡。", "bad") }
)
```

| 动作函数签名 | 参数含义与执行行为 |
| --- | --- |
| `a.handler(id)` | 调用可写 `ccb.runtime.handler(id, fn)`，传入活体 `PlatformDialogueContext` |
| `a.conditional(when, then_actions, else_actions?)` | 运行时评估谓词 `when`：为真执行 `then_actions`（单个动作或动作数组），为假执行可选的 `else_actions` |
| `a.open_conversation(topic)` | 为主角说话者跳转打开话题 `topic`；传入空字符串时打开当前对方默认对话 |
| `a.notify_player(message, severity?)` | 向玩家弹出本地化提示（如正处于长耗时活动中会询问是否中断）并写入消息日志；`severity` 默认为 `"neutral"`（常取 `"good"`、`"bad"`、`"warning"`） |
| `a.update_map(id, terrain?)` | 在说话者当前大地图格或最近匹配的 `terrain` 上执行具名地图更新补丁 `id`，并自动刷新受影响的地图缓存 |

### 变量读写与时间记录

| 动作函数签名 | 参数含义与默认值 |
| --- | --- |
| `a.record_time(target)` | 将当前游戏回合数以**数值**形式写入变量表 `target`（`StaticDialogueVariable`） |
| `a.record_turn(role, key)` | 将当前游戏回合数以**字符串**形式写入 `role` 的实体变量 `key` |
| `a.set_actor_value(role, key, value)` | 给 `role` 写入实体字符串变量 `key` 并触发变量变更事件；`value` 传非空 `string[]` 数组时会随机抽取其中一项写入 |
| `a.clear_actor_value(role, key)` | 删除 `role` 身上的实体变量 `key` |
| `a.set_string(target, values, expand_tags?)` | 从非空候选数组 `values`（`StaticDialogueStringValue[]`）中随机选一项解析后写入变量表 `target`；`expand_tags` 默认为 `false`（设为 `true` 时展开 `<u_name>` 等对话文本标签） |
| `a.set_translated_string(target, values, expand_tags?)` | 与 `set_string` 相同，但候选数组 `values` 支持 `ccb.content.text(...)` 本地化文本与 `StaticDialogueLocalizedVariable` |

### 任务推进与阵营好感

| 动作函数签名 | 参数含义与校验规则 |
| --- | --- |
| `a.assign_mission(id, deadline?)` | 给说话者分配新任务 `id`。`deadline` 为从第 0 回合起算的**绝对截止回合数**；省略或传 `0` 时使用任务定义自身的期限设置 |
| `a.offer_mission(id)` | 将任务类型 `id` 加入对方可提供的任务列表 |
| `a.finish_mission(id, result)` | 完结或推进任务 `id`：**必须二选一**传 `{ success = boolean }`（彻底完结成功/失败）或 `{ step = integer }`（推进到指定阶段步数），同时提供或都省略都会抛错 |
| `a.set_first_topic(topic)` | 修改对方此后的默认开场话题 `first_topic` |
| `a.adjust_faction_trust(amount)` | 将对方所属阵营对玩家的信任度增减 `amount` |

### 状态变异物品与队友

```lua
local a = require("ccb").content.dialogue_actions

local reward_actions = {
    -- 从玩家向对方交接 2 份净水（count 默认 1），debt = 0 表示不增加对方欠款（单位：美分）
    a.transfer_items("water_clean", 2, 0),
    -- 给玩家施加持续 3600 回合的碘片抗辐射效果（省略 body_part 时默认作用于全身）
    a.add_effect("speaker", "iodine", { turns = 3600, intensity = 1 }),
    -- 花费 500 美分（$5.00）向对方购买 1 只已驯化（pacified = true）的家犬宠物
    a.purchase_pet("mon_dog", { cost = 500, count = 1, pacified = true }),
}
```

| 动作函数签名 | 参数含义、默认值与注意事项 |
| --- | --- |
| `a.add_effect(role, id, options)` | 给 `role` 施加状态效果 `id`。`options` **必须设置** `turns = 整数回合`（临时效果）或 `permanent = true`（永久效果）；可选 `body_part`（默认全身）、`force`（忽略常规免疫）、`intensity`（默认初始强度） |
| `a.remove_effects(role, ids, body_part?)` | 移除 `role` 身上匹配的 `ids` 状态效果列表；`body_part` 可传具体部位名、`"bp_null"`（默认）或 `"ALL"` |
| `a.replace_mutation(role, id, variant?)` | 为 `role` 添加或按进化链替换变异 `id`（可指定外观变体 `variant`） |
| `a.remove_items(role, id)` | 从 `role` 背包中**移除全部**匹配 `id` 的物品（若只想交接固定数量，请用下方的 `transfer_items`） |
| `a.transfer_items(id, count?, debt?)` | 从玩家向对方转移指定数量的物品或充能（自动更新归属权与提示）；`count` 默认 `1`，成功后可将对方欠款增加 `debt`（默认 `0`） |
| `a.purchase_pet(id, options)` | 向对方购买怪物宠物 `id`，`options` 支持 `{ cost?: integer, count?: integer, pacified?: boolean, name?: string\|LocalizedText }` |
| `a.set_ally_rule(rule, enabled)` | 开启或关闭队友 NPC 的指定 AI 行为规则覆写 `rule`（`enabled` 为 `boolean`） |
| `a.give_equipment(allowance)` | 允许玩家从 NPC 身上免费领取不超过额度 `allowance`（固定整数预算或 `StaticDialogueTrialModifier[]` 修正表）的装备 |

---

## 内置快捷动作与奖励

### 内置无参动作字符串

除 `dialogue_actions.*` 构造器外，以下 **118** 个原生无参动作名可直接写成字符串放进 `actions` 或 `native_actions` 数组中（由 `static_dialogue_rules.cpp` 静态校验，拼写错误会在加载期直接拦截）：

- **任务与交易会话（12 个）**：`"assign_mission"`、`"mission_success"`、`"mission_failure"`、`"clear_mission"`、`"mission_reward"`、`"start_trade"`、`"reveal_stats"`、`"end_conversation"`、`"open_dialogue"`、`"u_wants_to_talk"`、`"npc_wants_to_talk"`、`"morale_chat_activity"`
- **守卫、跟随与冲突态度（25 个）**：`"assign_guard"`、`"stop_guard"`、`"insult_combat"`、`"hostile"`、`"flee"`、`"leave"`、`"follow"`、`"follow_only"`、`"deny_follow"`、`"deny_lead"`、`"deny_equipment"`、`"deny_train"`、`"deny_personal_info"`、`"stop_following"`、`"goto_location"`、`"stranger_neutral"`、`"start_mugging"`、`"player_leaving"`、`"lead_to_safety"`、`"npc_rules_menu"`、`"clear_overrides"`、`"npc_thankful"`、`"copy_npc_rules"`、`"set_npc_pickup"`、`"nothing"`
- **武器、赃物与批量交易（13 个）**：`"drop_weapon"`、`"drop_stolen_item"`、`"remove_stolen_status"`、`"player_weapon_away"`、`"player_weapon_drop"`、`"drop_items_in_place"`、`"sort_loot"`、`"npc_gets_item"`、`"npc_gets_item_to_use"`、`"u_bulk_trade_accept"`、`"npc_bulk_trade_accept"`、`"u_bulk_donate"`、`"npc_bulk_donate"`
- **医疗、义体手术与角色状态（32 个）**：`"give_equipment"`、`"give_aid"`、`"give_all_aid"`、`"lesser_give_aid"`、`"lesser_give_all_aid"`、`"bionic_install"`、`"bionic_remove"`、`"repair_bionic_limbs"`、`"bionic_install_allies"`、`"bionic_remove_allies"`、`"wake_up"`、`"npc_die"`、`"u_die"`、`"u_prevent_death"`、`"npc_prevent_death"`、`"u_vomit"`、`"npc_vomit"`、`"u_marlossify"`、`"npc_marlossify"`、`"u_cancel_activity"`、`"npc_cancel_activity"`、`"u_ranged_attack"`、`"npc_ranged_attack"`、`"barber_beard"`、`"barber_hair"`、`"buy_haircut"`、`"buy_shave"`、`"pick_style"`、`"take_control"`、`"take_control_menu"`、`"u_make_radio_representative"`、`"npc_make_radio_representative"`
- **训练、坐骑、载具维修与营地作业（34 个）**：`"start_training"`、`"start_training_npc"`、`"start_training_seminar"`、`"dismount"`、`"find_mount"`、`"buy_cow"`、`"buy_chicken"`、`"buy_horse"`、`"start_camp"`、`"basecamp_mission"`、`"return_to_camp_duties"`、`"assign_camp"`、`"abandon_camp"`、`"distribute_food_auto"`、`"do_chop_plank"`、`"do_vehicle_deconstruct"`、`"do_vehicle_repair"`、`"select_vehicle_part_service"`、`"quote_vehicle_full_repair"`、`"start_vehicle_full_repair"`、`"do_chop_trees"`、`"do_fishing"`、`"do_construction"`、`"do_mining"`、`"do_mopping"`、`"do_read"`、`"do_eread"`、`"do_read_repeatedly"`、`"do_study"`、`"do_craft"`、`"do_butcher"`、`"do_farming"`、`"do_disassembly"`、`"revert_activity"`
- **天气与环境（2 个）**：`"lightning"`、`"next_weather"`

### 任务物品奖励配置

在 `ccb.content.define_mission` 的阶段表（`start` / `finish` / `failure` 的 `actions` 或 `item_rewards`）中，可使用 `StaticMissionItemReward` 表向玩家发放固定物品或随机掉落组奖励，并自动出现在原生任务奖励预览界面中：

```lua
local ccb = require("ccb")

ccb.content.define_mission {
    id = "MISSION_MY_CLEANWATER_RUN",
    name = ccb.content.text("运送净水样本"),
    goal = "MGOAL_CONDITION",
    difficulty = 2,
    value = 1500, -- 任务基础奖励估值，单位为美分（即 $15.00）
    complete_when = "my_check_sample_delivered", -- 绑定在 main.lua 中注册的只读完成判定处理器
    finish = {
        item_rewards = {
            -- item 与 group 互斥二选一：发放装在塑料壶容器内的 4 份净水，并在任务面板显示预览（preview 默认 true）
            { item = "water_clean", count = 4, container = "jug_plastic", preview = true },
            -- 同时从原生 farming_seeds 物品掉落组随机抽取 1 次奖励
            { group = "farming_seeds", count = 1, preview = true },
        },
    },
}
```

- **字段约束**：`item`（固定物品 ID）与 `group`（原生 `item_group` 掉落组 ID）**互斥二选一**；`count` 为数量或充能数（默认 `1`）；`container` 仅在 `item` 模式下指定外层容器 ID（默认 `""`）；`preview` 控制是否在任务界面展示奖励预览（默认 `true`）。

---

## 侧边栏控件条件规则

在 `*.data.lua` 中调用 `ccb.content.define_widget(options)` 定义侧边栏 HUD 状态组件时，各子句（`clauses`）的 `when` 字段可直接组合 `ccb.content.widget_conditions` 与 `dialogue_predicates`（此时 `"speaker"` 指代当前侧边栏对应的主控角色）。

### 数值比较与状态测试

```lua
local ccb = require("ccb")
local p = ccb.content.dialogue_predicates
local wc = ccb.content.widget_conditions

-- 定义纯原生求值的侧边栏文本警报控件（每帧刷新零 Lua 跨界开销）
ccb.content.define_widget {
    id = "my_combat_alert_widget",
    style = "text",
    label = ccb.content.text("警报"),
    clauses = {
        {
            id = "danger_north",
            text = ccb.content.text("北方接敌且剧痛"),
            color = "red",
            -- 同时满足三个条件时命中该子句：北方视野内有怪物、疼痛值 >= 30、全身流血强度 > 0
            when = p.all {
                wc.test("visible_monsters", "N"),
                wc.compare("pain", ">=", 30),
                wc.compare("effect_intensity", ">", 0, "bleed"),
            },
        },
    },
}
```

#### `widget_conditions.compare(reading, operator, threshold, argument)`

比较角色实时生理/环境读数与数值阈值 `threshold`。`operator` 支持 `"=="`、`"!="`、`">"`、`">="`、`"<"`、`"<="`：

- **无需传 `argument` 的 15 种 `WidgetReading`**：`"activity_level"`（活动强度）、`"bmi_permil"`（千分比 BMI）、`"body_temp"`（体温）、`"body_temp_delta"`（体温变化量）、`"bodypart_health"`（当前显示部位血量）、`"fine_detail_vision_mod"`（精细视觉修正）、`"health"`（隐藏健康值）、`"instant_thirst"`、`"thirst"`、`"mana_max"`、`"moon_phase"`、`"pain"`、`"power_max"`（义体总电量上限）、`"power_percentage"`（义体电量百分比）、`"sleepiness"`。
- **必须传 `argument` 的 7 种 `WidgetReading`**：`"bodypart_effect_intensity"`（传效果 ID，作用于当前 Widget 绑定的身体部位，未命中时读数为 `-1`）、`"effect_intensity"`（传全身效果 ID）、`"item_radiation"`（传物品标志 ID）、`"spell_level"`（传法术 ID）、`"vitamin"`（传维生素 ID）、`"character_variable"`（传角色数值变量键名）、`"global_variable"`（传全局数值变量键名）。

#### `widget_conditions.test(state, argument)`

测试布尔型状态开关（底层等价于 `compare(state, "!=", 0, argument)`）：

- **无需传 `argument` 的 3 种 `WidgetState`**：`"controlling_vehicle"`（正在驾驶载具）、`"has_bionics"`（装有义体）、`"oxygen_not_full"`（氧气未满）。
- **必须传 `argument` 的 6 种 `WidgetState`**：`"movement_mode"`（传移动姿态 ID，如 `"run"`、`"crouch"`）、`"safe_mode_trigger"`、`"terrain_type"`（传脚下地形 ID）、`"visible_monsters"`（传方位字符串，如 `"N"`、`"NE"`、`"SELF"`）、`"wielded_flag"`（手持物品含有指定标志）、`"worn_flag"`（穿戴物品含有指定标志）。

### 自定义控件与回调守则

```lua
local ccb = require("ccb")

-- 在 main.lua 注册自定义数值表盘计算器（只读回调，切勿在此修改游戏状态）：
ccb.runtime.handler("my_resonance_meter", function(payload)
    -- 读取当前主控角色的 Mod 持久化负载值，未设置时默认回退为 0
    local val = ccb.state.character.get("resonance_load", 0)
    return {
        value = val,
        minimum = 0,
        normal_minimum = 0,  -- 正常健康区间下限（无正常区间时传 -2147483648）
        normal_maximum = 60, -- 超过 60 后侧边栏自动按超标颜色高亮（无正常区间时传 2147483647）
        maximum = 100,
    }
end)

-- 在 *.data.lua 中绑定：
-- ccb.content.define_widget { id = "my_res_bar", style = "graph", variable = "custom", custom_handler = "my_resonance_meter" }
```

- **自定义数值读数协议**：当 `define_widget` 设置 `variable = "custom"` 与 `custom_handler = handler_id` 时，回调接收 `{ avatar = GameHandle, widget = string }`，返回 `{ value, minimum?, normal_minimum?, normal_maximum?, maximum? }`；若该指标不存在“正常区间”，请将 `normal_minimum` 和 `normal_maximum` 同时设为 `-2147483648`（`INT_MIN`）与 `2147483647`（`INT_MAX`）。
- **读写权限红线**：
    - `dialogue_predicates.handler(id)`、话题台词 `{ handler = id }`、任务 `complete_when` 以及 Widget 条件回调接收的都是**只读上下文**，绝对不要在其中发消息、扣物品或写存档状态。
    - 只有在 `dialogue_actions.handler(id)`（或动态对话的 `on_action` / `on_enter`）中才拥有可写 `PlatformDialogueContext`，可安全调用 `ctx:set_speaker_variable_string(k, v)`、`ctx:set_interlocutor_variable_string(k, v)`（统一支持 NPC、怪物与计算机终端）或 `ctx:grant_item_to_speaker(item_id)`。当会话不存在对方实体（`ctx:has_interlocutor() == false`）时，读取对方变量会安全返回 `nil`。主动在脚本里拉起对话窗口的用法详见 [接口返回值与常见坑](services-contracts.md)。
