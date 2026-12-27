---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.npcs-factions-and-camps
title: NPC、队友、派系与营地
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
- src/scripting/lua_platform/camps/camps_core.cpp
- src/scripting/lua_platform/trade/trade_service.cpp
source_symbols:
- CcbNpcsApi
- CcbFollowersApi
- CcbFactionsApi
- CcbTradeApi
- CcbCampsApi
source_queries: []
source_fingerprint: 16c298cac245aa117cf95125e530ae53b3d7e7f8d17cc618a59c1b5c68869333
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: be7b37a1e8fac9c1761d7b5377884800f17bf9856b802e380912c5736909285c
prerequisites:
- mods.scripting-and-services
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
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/npcs-factions-and-camps/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/npcs-factions-and-camps/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/npcs-factions-and-camps/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/npcs-factions-and-camps/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/camps/camps_core.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/camps/camps_core.cpp
- path: src/scripting/lua_platform/trade/trade_service.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/trade/trade_service.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.npcs-factions-and-camps%29%3A+&body=Document+ID%3A+mods.npcs-factions-and-camps%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# NPC、队友、派系与营地

从单打独斗的荒野拾荒，到招募小队、与幸存者聚落通商结盟、再到圈地建起自动化据点营地，NPC 与派系系统是大型剧情和经营类 Mod 的核心骨架。本章把这套体系从头到尾串起来：先在加载期定义派系、商人职业与人物模板，再在运行期刷出并指挥同伴、操控派系外交与双边原子交易，最后落地派系营地、扩建蓝图与工人派工。

查阅完整字典：[NPC、派系与任务接口](../api/lua/v1/reference/services-npcs.md) · [物品、背包与交易接口](../api/lua/v1/reference/services-items.md#ccbtradeapi) · [战斗、怪物与刷怪接口](../api/lua/v1/reference/services-combat.md#ccbspawnsapi) · [内容定义字典](../api/lua/v1/reference/content.md)。

---

## 系统运作与安全契约

写任何与幸存者或据点相关的脚本前，先厘清引擎对静态注册与实时运行期的分工，以及数值单位和令牌失效规则：

1. **静态注册与运行期读写分离**：
    - **数据加载期**：在 `main.lua` 中使用 `ccb.content.Faction`、`ccb.content.NpcClass`、`ccb.content.Npc`（以及商店白名单 `ShopkeeperWhitelist`、带 `:camp_blueprint` 的 `Recipe`），或在启用了 `ordered_data_files = true` 的 `*.data.lua` 中调用 `ccb.content.define_npc_class` 与 `ccb.content.define_npc`。同一 Mod 的加载处于原子事务保护下，字段或引用校验失败会自动整包回滚。
    - **世界运行期**：进入 `world_ready` 后的可写回调（物品 `:on_use`、对话 `on_action`、定时任务或事件钩子）中，才可调用 `ccb.services.spawns.npc`、`npcs`、`followers`、`factions`、`trade` 与 `camps` 修改世界状态。
2. **显式参与者原则**：所有交易、医疗、招募和营地接口都**严禁隐式猜测全局主角**。无论是买方 `buyer`、领队 `leader` 还是营地管理员 `manager`，都必须显式传入存活角色的 `GameHandle`（如 `context.character` 或 `ccb.services.handles.avatar()`）。
3. **统一计量单位与坐标空间**：
    - **金钱与标价**：统一按整数**美分**（`cents`，`100` 美分 = 1 美元）结算。
    - **派系与营地口粮**：统一使用整数**千卡**（`kcal`）。
    - **身高、时间与坐标**：固定身高用**厘米**（`cm`），报价有效期与营地工时用**回合**（`turns`）；刷出 NPC 和设警戒点传绝对地图格坐标 `abs_ms`，而建立营地与领地分部必须传绝对大地图格坐标 `abs_omt`。
4. **代数句柄与一次性业务令牌**：
    - `GameHandle` 指向实时存活的角色、NPC 或营地，调用前养成检查 `handle:is_valid()` 与结果 `res.ok` 的习惯，切勿跨回合缓存。
    - 交易报价返回 `TradeQuoteToken`（任何一方背包变动、好感变动或跨回合过期都会立即将其作废，且成功提交后永久单次消费）；营地分部与派工分别返回 `CampExpansionToken` 与 `CampTaskToken`，与所属营地、管理员及工人的身份代数严格绑定。

---

## 定义派系、职业与模板

一个可交互的自定义 NPC 通常由三块静态拼图组成：归属哪个**派系**、担任什么**职业**（决定属性分布、初始装备与商店货架）、以及具体的**人物模板**（决定姓名、起始对话与专属死亡回调）。

### 创建幸存者派系

在 `main.lua`（或它加载的静态模块）中调用 `ccb.content.Faction(options)` 注册一个新派系，配置它的初始声望、储备粮、交易货币与跨派系关系：

```lua
local ccb = require("ccb")

-- 注册净水护卫队派系：初始储备 50000 kcal 口粮，使用净水电池作内部货币
ccb.content.Faction {
    id = "cleanwater_wardens",
    name = ccb.content.text("净水护卫队"),
    description = ccb.content.text("守护地下净水泵站与过滤管网的技术幸存者组织。"),
    known = true,
    likes = 15,
    respects = 15,
    trusts = 10,
    size = 18,
    power = 40,
    wealth = 120000, -- 初始财富值（美分基准）
    food_calories = 50000, -- 初始共享粮仓热量（单位：kcal）
    consumes_food = true,
    lone_wolf = false,
    currency = "lua_first_cleanwater_cell",
    -- 对玩家派系开启并肩作战、看守物资与允许入内
    relations = { your_followers = { "watch your back", "guard your stuff", "lets you in" } },
}
```

`Faction`（`FactionDefinitionOptions`）核心字段与默认值：

- **身份与可见性**：`id`（必填，唯一派系 ID）；`name`（默认回退为 `id`，采用无上下文翻译）；`description`（**仅接受单数文本**，传 `plural_text` 会报错）；`known`（`boolean`，玩家开局是否已知晓该派系）。
- **好感与实力规模**：`likes`（好感）、`respects`（敬重）、`trusts`（信任）；`size`（成员人数）、`power`（武力评分）、`wealth`（财富分值）。
- **口粮与领地策略**：`food_calories`（初始千卡储备 `kcal`）、`food_vitamins`（`table<string, integer>` 初始维生素储量）、`consumes_food`（成员是否消耗共享口粮）、`lone_wolf`（是否为独行侠派系）、`limited_area`（是否限制领地宣称范围）。
- **贸易与外交**：`currency`（作为派系本位币的已存在物品 ID）；`monster_faction`（关联的怪物阵营 ID，默认 `"human"`）；`relations`（按目标派系 ID 映射原生关系旗标数组，如 `"kill on sight"`、`"watch your back"`、`"share my stuff"`、`"guard your stuff"`、`"lets you in"`）；`price_rules`（派系级调价规则数组，结构与下文职业调价一致）。

### 配置职业与商人进货

职业决定了一类 NPC 生成时的四维属性骰子、技能等级、身上穿戴与背负的物品组，以及作为商人时的补货货架与加价倍率。你可以在 `main.lua` 用 `ccb.content.NpcClass` 定义，也可以在 `*.data.lua` 里用功能更全的 `ccb.content.define_npc_class`（额外支持 `copy_from`、`bionics`、`spells`、`proficiencies`、`restock_interval` 与 `work_hours`）：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中定义净水军需官职业，配置随机属性、义体与商人补货组
ccb.content.define_npc_class {
    id = "NC_CLEANWATER_QUARTERMASTER",
    name = ccb.content.text("净水军需官"),
    job_description = ccb.content.text("负责看管滤芯库存与补给兑换。"),
    common = false, -- false 表示不在荒野随机路人池中自然刷出
    sells_belongings = false, -- 禁止把身上穿的私人物品摆上货架
    strength = { rng = { 8, 11 } },
    intelligence = { dice = { 2, 3 }, add = 6 },
    worn = "NC_SOLDIER_worn",
    carry = "tools_electronics",
    weapon = "guns_pistol_common",
    skills = { { skill = "barter", level = { rng = { 4, 6 } } } },
    bionics = { { id = "bio_ups", chance = 60 } },
    restock_interval = "3 days",
    -- 信任达 5 才开放该补货组；净水片按 1.5 倍出售、1.2 倍高价回收
    shop_groups = { { id = "tools_common", trust = 5, refusal = ccb.content.text("仅限受信任盟友。") } },
    price_rules = { { item = "water_purifier", markup = 1.5, premium = 1.2 } },
}
```

职业与商店配套规则速查：

- **随机分布表（`NpcDistribution`）**：四维属性与技能等级均支持 `{ constant = 10 }`、`{ rng = { 8, 12 } }`（闭区间随机）、`{ dice = { 2, 4 }, add = 3 }`、`{ one_in = 3 }`，以及组合多项的 `sum` / `mul`。注意在 `main.lua` 的 `ccb.content.NpcClass` 中，技能写为键值映射 `skills = { barter = { rng = { 4, 6 } } }` 与 `bonus_skills = { ... }`；而在 `define_npc_class` 中写为有序列表 `skills = { { skill = "barter", level = ... } }`。
- **超凡能力与特质**：`traits` 可引用特质组 ID（`define_npc_class` 还支持内联概率数组）；`define_npc_class` 支持 `bionics = { { id = "...", chance = 0..100 } }`、`spells = { { id = "法术ID", level = 2 } }` 与 `proficiencies = { "熟练度ID" }`。
- **商人货架（`shop_groups`）与调价（`price_rules`）**：
    - 每条 `shop_groups` 支持：`id`（物品组 ID）、`trust`（最低派系信任门槛）、`strict`（严格匹配）、`rigid`（全套固定生成而不按预算裁切）、`refusal`（信任不足时的单数拒绝文本）及 `condition_handler`（接收 `CcbNpcShopConditionContext` 的命名布尔回调）。
    - 每条 `price_rules` 通过 `item`、`group` 或 `category` 锁定商品，支持 `price`（固定价格，单位**美分** `cents`）、`fixed_adjustment`（固定差价）、`markup`（售出倍率，默认 `1`）、`premium`（收购溢价倍率，默认 `1`）、`message`（单数说明文字）与 `condition_handler`。
    - 需要精细管控商人收售黑白名单与消化库存速度时，还可在 `main.lua` 配套定义 `ccb.content.ShopkeeperWhitelist`、`ShopkeeperBlacklist` 与 `ShopkeeperConsumptionRates`，再把 ID 填入职业的 `whitelist`、`blacklist` 或 `consumption_rates`。

### 声明具体人物模板

有了派系与职业，再用 `ccb.content.Npc`（`main.lua`）或 `ccb.content.define_npc`（`*.data.lua`）声明具名或量产人物模板。**特别注意**：在运行期构造强类型 ID 时，人物模板对应的种类名固定为 `"npc_template"`（即 `ccb.services.types.id("npc_template", "模板ID")`）：

```lua
local ccb = require("ccb")

-- 注册泵站军需官模板，绑定起始对话话题与濒死免死回调
ccb.content.Npc {
    id = "cleanwater_quartermaster_npc",
    unique_name = ccb.content.text("林恩"),
    suffix = ccb.content.text("军需官"),
    gender = "female",
    class = "NC_CLEANWATER_QUARTERMASTER",
    faction = "cleanwater_wardens",
    attitude = 0, -- 0 对应原生中立交谈态度（NPCATT_NULL）
    chat = "TALK_SAMPLE_TRADER",
    age = 34,
    height = 172, -- 固定生成身高，单位：厘米（cm）
    personality = { aggression = -1, bravery = 4, collector = 2, altruism = 5 },
    on_death = "my_mod_quartermaster_death",
}
```

人物模板核心字段与死亡钩子：

- **外观与归属**：`id`（必填模板 ID）、`unique_name`（固定名字）、`suffix` / `temporary_suffix`（头衔后缀，均禁传复数文本）、`gender`（`"male"` / `"female"` / `"random"`）、`age`、`height`（厘米 `cm`）、`class`（必填职业 ID）、`faction`（派系 ID）。
- **AI 与对话**：`attitude`（原生整数态度枚举）、`mission`（驻留职责枚举名，如看店或巡逻）、`chat`（初始对话话题 ID）、`stole_item_chat`（抓获偷窃时触发的话题 ID）、`personality`（`aggression`、`bravery`、`collector`、`altruism` 四个整数性格修正）。`define_npc` 还额外支持 `friend_chat`、`friend_guard_chat`、`farewell` 与 `missions_offered`。
- **`on_death` 死亡拦截回调**：绑定的 `ccb.runtime.handler` 会收到 `CcbNpcDeathContext`（含 `npc_template_id`、`npc`、`killer`、绝对地图格 `position`），在回调内调用 `ctx.prevent_death()` 可走原生免死通道直接救回致命伤部位血量，或调用 `ctx.cast_spell(types.id("spell", "..."))` 触发临终法术。

---

## 生成、查询与控制角色

世界就绪后，我们通过 `ccb.services.spawns.npc` 将人物模板投放到地图上，并用 `ccb.services.npcs` 及其 6 个专业子表（`orders`、`medical`、`grooming`、`training`、`missions`、`dialogue`）精细操控 NPC 的一言一行。

### 动态刷出与查找角色

想在主角附近刷出一位带有全服唯一标识的 NPC，或者按 `unique_id` 找回之前刷出的关键剧情人物，配合 `spawns.npc` 与 `npcs.find_unique` 即可防止重复刷出克隆人：

```lua
local ccb = require("ccb")
local types = ccb.services.types

-- 先按唯一 ID 查找是否已存在于世界中，避免重复生成剧情人物
local found = ccb.services.npcs.find_unique("warden_lynn_01")
if found.ok then
    return found.value.handle
end

-- 读取主角当前绝对地图格坐标（abs_ms），在周围 2..5 格室内或空地刷出 NPC
local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then return nil end
local pos = ccb.services.creatures.snapshot(avatar).value.position

local spawned = ccb.services.spawns.npc(
    types.id("npc_template", "cleanwater_quartermaster_npc"),
    pos,
    { min_radius = 2, max_radius = 5, unique_id = "warden_lynn_01" }
)
if spawned.ok then
    return spawned.value.handle
end
```

刷出与检索 NPC 的常用函数及参数边界：

- `ccb.services.spawns.npc(template_id, position, options?)`：
    - `template_id` 必须为 `GameId<npc_template>`，`position` 必须为已加载地图内的 `abs_ms` 坐标。
    - `options`（`CcbNpcSpawnOptions`）：`min_radius` / `max_radius`（`0..60` 格，默认均为 `0` 且 `max >= min`）；互斥的 `outdoor_only` / `indoor_only` 与 `open_air_allowed`；`unique_id`（最长 `256` 字节，不含 `NUL`）；`traits`（最多 `128` 个额外 `GameId<mutation>`）；`hallucination`（设为幻觉并清空 `unique_id`）；`lifespan`（限时存在时长 `TimeDuration` 或 `{ minimum, maximum }` 区间，上限 `10000` 天）。落点被堵时 `res.error.code` 返回 `blocked` 或 `spawn_rejected`。
- **`ccb.services.npcs` 查询家族**：
    - `npcs.get(handle)` 与 `npcs.find_unique(unique_id)`：返回 `CcbResult`，`value` 为脱离底层指针的 `CcbNpcSnapshot`（含 `handle`、姓名、坐标、职业、派系、态度与看法快照）。
    - `npcs.loaded()` 与 `npcs.visible_allies()`：分别返回当前现实气泡内全部已加载 NPC，或主角视野内所有友方 NPC 的完整快照数组（移动 NPC 前先拍一次快照，后续坐标变化不会打乱本次遍历列表）。
    - `npcs.list(options?)`、`npcs.classes(options?)`、`npcs.class(class_id)`：支持 `{ offset, limit, query }` 分页检索活跃 NPC 或静态职业定义（注意 `classes` 和 `class` 为纯定义读取，直接返回裸表而非 `CcbResult`）。
    - `npcs.has_role_nearby(origin, role, radius?)` 与 `npcs.has_follower_nearby(origin, class_id, radius?)`：检查同一 Z 层指定半径（`0..1000` 格，默认 `48` 格）内是否存在对应职责或职业的 NPC。

### 好感态度与驻守指令

在脚本中调整 NPC 对玩家的个人看法（信任、畏惧、欠款）、指派原地驻守哨位或下达战术动作，全部由 `npcs` 主表与 `npcs.orders` 完成：

```lua
local ccb = require("ccb")

-- 确认 NPC 句柄依然存活有效，再提升信任度并记入 500 美分人情额度
if npc and npc:is_valid() then
    local op_res = ccb.services.npcs.modify_opinion(npc, {
        trust = 3,
        value = 2,
        fear = -1,
    })
    -- 增加 NPC 欠玩家的信用额度（单位：美分 cents），可在后续交易中抵扣
    ccb.services.npcs.add_debt(npc, 500)

    -- 命令 NPC 卸下坐骑并在指定绝对地图格（abs_ms）进入定点驻守状态
    ccb.services.npcs.orders.run(npc, "dismount")
    ccb.services.npcs.set_guard_position(npc, guard_pos)
    ccb.services.npcs.set_guarding(npc, true)
end
```

看法、社交状态与行动指令速查：

- **个人看法与欠款**：
    - `npcs.modify_opinion(npc, deltas)`：增减 `trust`（信任）、`fear`（畏惧）、`value`（重视）、`anger`（愤怒）、`owed`（欠款）与 `sold`（累计售出额）。
    - `npcs.add_debt(npc, amount_cents)` 与 `npcs.add_faction_rep(npc, amount)`：单独调整欠玩家的信用金额（美分）或通过该 NPC 增加其所属派系声望。
- **态度切换与主动搭话**：
    - `npcs.set_attitude(npc, attitude)`、`make_thankful(npc)`、`make_neutral(npc)`、`become_hostile(npc)`、`start_fleeing(npc)`、`start_mugging(npc)`：直接切换敌友与逃跑/抢劫状态；在活跃对话中挑起战斗或立即结束对话用 `npcs.dialogue.provoke_combat(npc)` 与 `npcs.dialogue.finish(npc)`。
    - `npcs.request_talk(npc)`（让看见主角的 NPC 主动上前搭话）、`npcs.set_first_topic(npc, topic_id)`、`npcs.open_dialogue(target, speaker, topic?)`（显式传入主角 `speaker`，同步打开对话界面并在关闭后返回 `CcbNpcDialogueResult`）。
    - 物品转交与赃物化解：`npcs.offer_item(recipient, giver, item_handle, use_item?)`、`clear_stolen_item_claim(npc)`、`drop_stolen_items(npc)`、`drop_weapon(npc)`。
- **驻守、行军与快捷命令（`npcs.orders`）**：
    - 路径与哨位：`npcs.set_guarding(npc, enabled)`、`set_guard_position(npc, abs_ms_pos)`、`plan_travel(npc, goal_pos)`、`set_goal(npc, goal_pos)`、`lead_to(npc, goal_pos)` 与查询路径点的 `destinations(npc)`。
    - `npcs.orders.run(npc, order)`：支持 `"dismount"`（下马）、`"drop_carried_items"`（丢下背负物）、`"drop_weapon"`（弃械）、`"wake"`（唤醒）、`"clear_temporary_rules"`（清空临时交战覆盖）与 `"lead_to_safety"`（带往安全处）。
    - 打开原生配置面板：`orders.open_pickup_rules(npc)`、`orders.choose_combat_style(npc)`、`orders.open_character_sheet(npc)`。

### 医疗义体与技能教学

想做出驻地军医帮玩家包扎手术、或者老兵教官给全队开办武术与法术研讨班？直接调用 `npcs.medical` 与 `npcs.training` 子模块：

```lua
local ccb = require("ccb")

-- 请军医 NPC 为主角及同行盟友执行高级医疗救治，并修复受损义体肢体
local aid_res = ccb.services.npcs.medical.provide_aid(medic_npc, avatar, "advanced", true)
if aid_res.ok then
    ccb.services.npcs.medical.repair_bionic_limbs(medic_npc, avatar)
end

-- 查询教官可传授给主角的全部课程，若有可教技能则立即开课培训第一项
local offers = ccb.services.npcs.training.offerings(trainer_npc, avatar)
if offers.ok and offers.value.skill_count > 0 then
    local first_skill = offers.value.skills[1] -- 元素本身已是强类型 GameId<skill>
    ccb.services.npcs.training.start(trainer_npc, { avatar }, first_skill)
end
```

专业服务子模块能力一览：

- **医疗与义体手术（`ccb.services.npcs.medical`）**：
    - `provide_aid(provider, patient, level?, include_allies?)`：`patient` 须为当前活跃主角；`level` 可选 `"basic"` 或 `"advanced"`，`include_allies` 为 `true` 时顺带救治随行同伴。
    - `open_bionic_service(provider, operation, patient)`：`operation` 取 `"install"`（安装 CBM）或 `"remove"`（拆除 CBM），`patient` 可传任意存活角色（含医生自己，不限盟友）。
    - `repair_bionic_limbs(provider, patient)`：修复主角受损的仿生义肢。
- **课程查询与开班授课（`ccb.services.npcs.training`）**：
    - `offerings(teacher, student)`：返回 `CcbNpcTrainingOfferings`，一次列出老师能教给该学生的 `skills`、`proficiencies`、`styles`（武术流派）与 `spells`（法术）四个 `GameId[]` 数组、对应计数以及布尔汇总 `has_any`。
    - `start(teacher, students, subject)`：无需经过对话选课，直接让 `teacher` 向 `students`（`GameHandle[]` 学生列表）传授指定的技能、熟练度、武术或法术 `GameId`。
    - `start_selected(provider, student, mode)`：按对话中已选定的课程启动培训，`mode` 支持 `"player"`（单人受训）、`"seminar"`（研讨班，允许勾选附近合格队友一同听课）与 `"npc"`（反过来由玩家教 NPC）。
- **理发修饰与任务派发（`npcs.grooming` / `npcs.missions`）**：
    - `grooming.open_style(provider, client, "hair" | "beard")` 与 `grooming.provide(provider, client, "haircut" | "shave")`。
    - `missions` 提供完整的 NPC 任务台账控制：`state(provider)`、`available_count(provider)`、`offer(provider, mission_id)`、`add_assigned(provider, avatar, mission_id)`、`select(provider, mission_token)`、`succeed_selected(provider, owner, force?)`、`fail_selected`、`claim_selected_reward` 与 `open_selected_reward_trade`。

---

## 招募队友与战术规则

在 CCB 中，“把 NPC 加入持久化随行名册”与“配置队友的交战、瞄准、拾取及义体用电纪律”配合得十分紧密。日常招募优先使用自动同步阵营与目标的 `npcs.follow`，而底层名册巡检与精准增删则交给 `ccb.services.followers`：

```lua
local ccb = require("ccb")

-- 通过原生招募流程让 NPC 正式追随主角（自动加入名册、切换玩家派系并清空旧驻守目标）
local rec = ccb.services.npcs.follow(scout_npc, avatar)
if rec.ok then
    -- 设定交战策略为仅攻击近身威胁，开启静默行动并禁止使用手雷误伤队友
    ccb.services.npcs.set_ai_policy(scout_npc, "engagement", "close")
    ccb.services.npcs.set_ally_rule(scout_npc, "use_silent", true)
    ccb.services.npcs.set_ally_rule(scout_npc, "use_grenades", false)
end

-- 遍历当前持久化随行队友名册，统计在编人数
local roster = ccb.services.followers.list()
if roster.ok then
    ccb.services.message("当前在编随行队友人数：" .. tostring(#roster.value))
end
```

招募解雇、名册管理与 AI 纪律全解：

- **`ccb.services.followers` 名册接口**：
    - `followers.list()`：返回 `CcbResult`，`value` 为持久化随行队友名单快照（区别于仅统计当前视野加载盟友的 `npcs.visible_allies()`）。
    - `followers.add(npc)` 与 `followers.remove(npc)`：直接将存活 NPC 移入或移出随行名册。
- **高阶入队、离队与视角接管（`ccb.services.npcs`）**：
    - `npcs.follow(follower, leader)` 与 `npcs.join_player(npc, avatar)`：正式加入玩家派系、同步随行名册、移交现金并清理旧任务/驻守目标；解雇离队用 `npcs.leave_player(npc, avatar)`。
    - `npcs.follow_temporarily(npc)` 与 `npcs.stop_temporary_following(npc)`：临时护送跟随，**不改变**该 NPC 原本所属的派系。
    - `npcs.count_allies(global?)`：直接返回盟友整数计数（`global = true` 统计跨大地图全体盟友）。
    - `npcs.set_radio_representative(npc, avatar, enabled)`、`set_companion_role(npc, role)`、`open_companion_missions(npc, role?)`。
    - **化身控制权切换警告**：调用 `npcs.take_control(allied_npc, avatar)` 或 `npcs.open_control_menu(avatar?)` 把玩家操控权切给队友时，务必检查返回结果（如 `res.value.handles_invalidated`），并在切换后重新调用 `handles.avatar()` 获取新主角句柄！
- **交战策略与盟友开关**：
    - 先调 `npcs.ai_rule_catalog()` 可查看引擎支持的全部合法规则名；调 `npcs.ai_rules(npc)` 可读取某位 NPC 当前的完整规则快照。
    - `npcs.set_ai_policy(npc, family, rule)`：`family` 支持 `"aim"`（瞄准耗时档位）、`"engagement"`（交战距离积极度）、`"cbm_recharge"`（义体充电阈值）与 `"cbm_reserve"`（义体保留电量比例）。
    - `npcs.set_ally_rule(npc, rule, enabled?)`（省略 `enabled` 时自动翻转开关）、临时覆盖 `set_ally_override(npc, rule, "inherit" | "allow" | "deny")`、批量复制老队员纪律 `copy_ai_rules(target_npc, source_npc)`，以及弹出可视化规则总面板 `open_rules(npc)`。

---

## 派系外交与原子交易

当玩法上升到聚落合作与大宗物资结算时，`ccb.services.factions` 负责管理整个派系的声望、粮仓与敌友旗标，而 `ccb.services.trade` 则提供图形易物窗口与零刷物漏洞的**报价—提交**双阶段脚本结算。

### 读写声望、粮仓与外交

使用 `types.id("faction", ...)` 构造强类型派系 ID 后，即可查询或修改任意派系对主角的态度、粮仓千卡储备及跨派系外交条例：

```lua
local ccb = require("ccb")
local types = ccb.services.types

local wardens = types.id("faction", "cleanwater_wardens")
local followers = types.id("faction", "your_followers")

-- 任务圆满完成后：提升净水护卫队对玩家的敬重与信任，并向其粮仓注入 12000 kcal 口粮
local rep_res = ccb.services.factions.modify_reputation(wardens, {
    likes = 5,
    respects = 8,
    trusts = 10,
})
if rep_res.ok then
    ccb.services.factions.modify_food(wardens, 12000)
    -- 正式缔结盟约：关闭见面即杀，开启共同防御与门禁通行
    ccb.services.factions.set_relationship(wardens, followers, {
        kill_on_sight = false,
        watch_your_back = true,
        guard_your_stuff = true,
        lets_you_in = true,
    })
end
```

`ccb.services.factions` 全部接口说明：

- **查询快照与名册**：`factions.list(options?)`（支持 `{ offset, limit, query }`）、`factions.get(faction_id)`、`factions.for_character(character)`（必须传具体角色句柄）、`factions.members(faction_id, options?)` 与读取千卡及维生素明细的 `factions.food(faction_id, options?)`。
- **声望、实力与粮仓变更**：
    - `modify_reputation(id, deltas)`（相对加减）与 `set_reputation(id, values)`（设为绝对值，未填字段保持不变）：支持 `likes`、`respects`、`trusts` 三个整数字段。
    - `modify_resources(id, deltas)`：增减 `size`、`power`、`wealth`。
    - `modify_food(id, kcal_delta)`：正数入库、负数消耗（单位：`kcal`）。
    - `rename(id, new_name)`、`set_known(id, boolean)` 与 `set_policy(id, { consumes_food?, stealing? })`。
- **双边外交关系**：`relationship(id, target_id)`、`relationships(id, options?)` 与 `set_relationship(id, target_id, options)`（支持布尔旗标 `kill_on_sight`、`watch_your_back`、`share_my_stuff`、`guard_your_stuff`、`lets_you_in`）。

### 窗口易物与报价结算

如果你只想弹出原版交易界面或扣除一笔服务费，直接调 `trade.open` 或 `trade.pay`；如果你要在脚本里精确把商人货架上的某件实物转移到主角背包并自动记入欠款或任务津贴，则必须走 **`selling_offers` → `quote` → `commit`** 原子通道：

```lua
local ccb = require("ccb")

-- 第一步：读取商人当前可售货架快照，挑出第一件商品生成 1 回合有效的锁定报价单
local offers = ccb.services.trade.selling_offers(trader_npc)
if not offers.ok or #offers.value == 0 then return end
local pick = offers.value[1]

local quoted = ccb.services.trade.quote(trader_npc, avatar, {
    {
        direction = "seller_to_buyer",
        item = pick.item,
        quantity = pick.quantity, -- 按充能计费物品为整组充能数，普通物品固定为 1
        source_holder = pick.source_holder,
        destination_holder = { kind = "character", character = avatar, slot = "inventory" },
    },
}, {
    settlement = { strategy = "npc_debt", currency = "cash" },
    expiry_turns = 1, -- 报价单存活 1 回合（turns），过期自动失效
})
```

拿到只读报价快照 `quoted.value` 后，先检查一次性 `TradeQuoteToken` 是否依然有效，再调用 `trade.commit` 执行原子交割：

```lua
-- 第二步：校验一次性 TradeQuoteToken 仍有效（中途任何背包变动都会令其失效），再原子提交
if quoted.ok and quoted.value.token:is_valid() then
    local done = ccb.services.trade.commit(quoted.value.token, {
        strategy = "npc_debt",
        currency = "cash",
    })
    if not done.ok then
        ccb.services.message("交易提交被拒绝：" .. done.error.code, "warning")
    end
end
```

`ccb.services.trade` 接口分工与防作弊机制：

- **交互窗口与询价**：
    - `trade.open(seller_npc, buyer_avatar, cost_cents, title, use_delegate?)`：打开原生易物界面（`cost_cents` 为附加在账单上的非负服务费美分，`use_delegate` 默认 `false`；仅活跃主角可作 `buyer`），成交时 `res.value == true`。
    - `trade.pay(seller_npc, buyer_avatar, cost_cents)`：优先划扣你在该 NPC 处的既有信用余额，不足时打开易物窗口补齐。
    - `trade.order_price(seller_npc, buyer_char, item_id, count)`：只读试算某类定制商品（`1..1,000,000` 件或充能）应用全部商人与派系调价规则后的总价 `value.cost_cents`，不做实物锁定。
- **双阶段精确实物结算（`TradeQuoteToken`）**：
    - `trade.quote(seller, buyer, lines, options)`：**纯只读预检**，绝不扣钱或挪动物品。每条 `line` 明确声明 `direction`（`"seller_to_buyer"` 或 `"buyer_to_seller"`）、具体 `item` 句柄、`quantity`、`source_holder`（支持 `"inventory"` / `"worn"` / `"wielded"` / `"contained"` 嵌套口袋）和 `destination_holder`（必须为 `{ kind = "character", character = ..., slot = "inventory" }`）。
    - **结算策略（`settlement.strategy`）**：`quote` 预检支持 `"cash"`、`"npc_debt"`（记入 NPC 信用账本）与 `"npc_allowance"`（使用任务或对话授予的津贴 `allowance`，要求单件商品售价严格小于 `owed + allowance`）；正式 `trade.commit` 目前仅发布 `"npc_debt"` 与 `"npc_allowance"` 两种策略（固定 `currency = "cash"`）。
    - **严格失效保护**：从签发 `TradeQuoteToken` 到调用 `trade.commit` 之间，只要世界上发生**任何物品容器变动**、价格/派系/好感/欠款变动，或者到达 `expires_turn`、读档重载，`token:is_valid()` 都会立刻变为 `false`，`commit` 会安全拒绝并返回 `stale_holder`、`pricing_changed`、`consumed_quote` 或 `destination_capacity` 等精确错误码，绝不出现“钱扣了东西没给”的半截账。

---

## 建立营地、蓝图与派工

派系营地（Basecamp）让玩家能够把一块大地图格升级成拥有共享粮仓、虚拟建筑资材池、周边分部领地以及 NPC 工人后台建造队列的基地。

### 注册营地扩建蓝图

营地里的每一项建筑升级，本质上都是一条挂载了 `:camp_blueprint(options)` 的合成配方（`ccb.content.Recipe`），它在完工时会把指定的 `update_mapgen` 地图补丁盖到大地图格上，并解锁新的能力标签（`CampBlueprintToken`）：

```lua
local ccb = require("ccb")

-- 定义营地净水塔扩建配方：需要基础井口能力，完工后应用地图补丁并产出净水塔能力令牌
ccb.content.Recipe {
    id = "faction_base_cleanwater_tower_1",
    result = "faction_base_cleanwater_tower_1",
    category = "CC_BUILDING",
    subcategory = "CSC_BUILDING_BASES",
    skill = "mechanics",
    difficulty = 4,
    duration_moves = 180000, -- 基础工时（移动点，100 点 = 1 秒 = 1 回合）
    autolearn = true,
}:component("pipe", 8):component("sample_filter_core", 2):camp_blueprint {
    update = "sample_relay_activate_update", -- 关联已注册的 add_update_mapgen ID
    name = ccb.content.text("加压净水过滤塔"),
    requires = { { id = "well_water_supply", amount = 1 } },
    provides = { { id = "purified_water_network", amount = 1 } },
    excludes = { { id = "contaminated_cistern", amount = 1 } },
    resources = { "water_clean" },
    check_needs = true, -- 默认 true：结合地图补丁自动校验并合并建筑耗材需求
}
```

`:camp_blueprint`（`CampBlueprintOptions`）核心字段：

- `update`（`string`，必填）：完工时落盘应用的 `update_mapgen` 定义 ID（注册方法见[编写对话树与地图生成](dialogue-and-mapgen.md)）。
- `provides`、`requires`、`excludes`（`CampBlueprintToken[]`，可选）：每项为 `{ id = "能力代号", amount? = 1 }`。配方自身的结果令牌会自动加入 `provides` 与 `excludes`，防止同一设施被重复建造。
- `resources`（`string[]`，可选）：建成后向营地开放的产出物品 ID 列表。
- `needs`（`CampBlueprintNeeds`，可选）与 `check_needs`（`boolean`，默认 `true`）：需要额外追加建造时长、技能、材料或工具质量时填入 `needs`；省略 `needs` 且保留 `check_needs = true` 时由原生生成器自动汇总补丁内的建材消耗。

### 建营、储备与工人调度

进入世界后，`ccb.services.camps` 的所有营地操作都会校验**管理员权限**（`manager` 必须是隶属营地拥有者派系的存活主角或 NPC）：

```lua
local ccb = require("ccb")
local types = ccb.services.types

local faction_id = types.id("faction", "your_followers")
-- 在指定绝对大地图格（abs_omt）建立营地；营地名严格限制为 1..25 字节可见字符
local created = ccb.services.camps.create(
    faction_id,
    avatar,
    omt_pos,
    "Cleanwater Hub",
    { type = "faction_base_bare_bones_NPC_camp_0" }
)
if not created.ok then return end
local camp = created.value.handle

-- 向营地所属派系粮仓调拨 8000 kcal 热量，并指派一名同伴 NPC 驻场当工人
if camp:is_valid() then
    ccb.services.camps.food.add(camp, avatar, 8000)
    ccb.services.camps.assign_worker(camp, avatar, worker_npc)
end
```

营地核心管理、口粮与虚拟资材接口：

- **创建、检索与行政管理（`ccb.services.camps`）**：
    - `camps.create(owner_faction, manager, abs_omt_pos, name, { type = "..." })`：`type` 必须是以 `"faction_base_"` 开头的有效平台营地类型；`name` 限 **`1..25` 字节**且不含控制字符。创建过程采用脱离式候选对象预构建，若目标格已有营地（`camp_conflict`）或地形不合法（`invalid_terrain`）会自动干净回滚。
    - `camps.list(center_abs_omt, { radius_omt? = 0, limit? = 64 })`（半径上限 `360` 格 OMT，条数上限 `256`）、`camps.get(camp, manager)`、`camps.has_player_owned_camp()`。
    - `camps.rename(camp, manager, new_name)`、`camps.set_owner(camp, manager, faction_id)`、`camps.set_board_position(camp, manager, abs_ms_pos)`（移动营地公告板地图格坐标）与退役销毁营地的 `camps.remove(camp, manager)`。
    - **驻场工人进出**：`camps.assign_worker(camp, manager, worker_npc)` 与 `camps.recall_worker(camp, manager, worker_npc)`。
- **口粮、资材池与储物格（`food` / `resources` / `inventory`）**：
    - `camps.food.add(camp, manager, kcal)` 与 `camps.food.consume(camp, manager, kcal)`：增减营地所属派系的千卡储备（上限 `10^9 kcal`），返回变更前后快照 `CcbCampFoodMutation`。
    - `camps.resources.snapshot(camp, manager, { offset?, limit? })`（读取全部虚拟资材与口粮汇总）、单类增减 `resources.add` / `resources.consume(camp, manager, fake_item_id, amount)`，以及整批原子预检变更 `resources.adjust(camp, manager, changes)`（最多 `64` 条 `{ id, delta }`，任一资材不足则整批拒绝）。
    - `camps.inventory.storage_tiles(camp, manager, options?)`：分页返回营地登记的地面储物格 `CcbItemHolder` 列表，可直接传给 `ccb.services.items.page` 遍历实物库存。

### 领地分部与托管任务

当营地向外扩张相邻大地图格，或者派工人执行耗时数小时的资材采集、批量合成与蓝图升级时，分别通过 `camps.expansions`（签发 `CampExpansionToken`）与 `camps.tasks`（签发持久化 `CampTaskToken`）闭环管理：

```lua
local ccb = require("ccb")
local types = ccb.services.types
local wood_id = types.id("item", "2x4")

-- 为驻场工人创建一项耗时 1800 回合（turns）、消耗 300 kcal 产出 12 根木板的资材任务
local task_res = ccb.services.camps.tasks.create(camp, avatar, worker_npc, "resource_work", {
    food_input_kcal = 300,
    resource_outputs = { { id = wood_id, amount = 12 } },
    duration_turns = 1800,
})
if task_res.ok and task_res.value.token and task_res.value.token:is_valid() then
    local tok = task_res.value.token
    -- 启动任务（此刻正式冻结工人与 300 kcal 预留账本）
    ccb.services.camps.tasks.start(camp, avatar, worker_npc, tok, 1800)
end
```

分部令牌与托管任务生命周期要点：

- **领地分部（`ccb.services.camps.expansions`）**：
    - `expansions.create(camp, manager, abs_omt_pos, type, name)`：在营地领地域内开辟分部并返回带 `CampExpansionToken` 的快照；配合 `expansions.list`、`expansions.get(camp, manager, exp_token)` 与 `expansions.remove(camp, manager, exp_token)` 管理分部。
- **持久化派工与物资托管防丢机制（`ccb.services.camps.tasks`）**：
    - **四种任务类型（`kind`）**：纯占坑预约工人的 `"worker_reservation"`（不传描述符）、读写虚拟资材与口粮的 `"resource_work"`、消耗角色真实材料与工具进行合成的 `"recipe_work"`，以及对主营（`kind = "camp_core"`）或分部（`kind = "expansion"`, 传入 `CampExpansionToken`）实施地图升级的 `"upgrade_work"`。
    - **状态流转**：`tasks.create`（`pending`）→ `tasks.start`（进入 `running`，对 `recipe_work` / `upgrade_work` 会把传入的真实材料与借用工具安全抽入任务专属托管仓 `recipe_escrow`）→ 到期后调 `tasks.complete`（或中途 `tasks.cancel` / `tasks.recall`）。
    - **托管仓零丢失保证**：凡是托管了玩家工具或剩余退料的合成与升级任务，完工或取消后**绝不会因为背包塞不下而直接销毁物品**，而是进入 `"completed_unclaimed"` 或 `"refund_pending"` 状态；随后显式调用 `tasks.claim(camp, manager, worker, token, destination_holder)`（或恢复重试 `tasks.retry` / 状态对账 `tasks.resolve`）将产出物与借用工具全数原子领回指定角色背包后，该 `CampTaskToken` 才正式退役。

---

## 延伸阅读与接口字典

- **配套进阶教程**：
    - 想为上面定义的 NPC 编写分支对话、口才检定与营地地图升级补丁，请接续阅读 [编写对话树与地图生成](dialogue-and-mapgen.md)。
    - 想深入了解营地蓝图背后的合成配方、工具质量与建筑地形配方，请参阅 [配方、拆解与建造](recipes-and-construction.md)。
    - 想在大地图上搜索营地落点、划定队友分拣区域或读取天气环境，请参阅 [大地图、区域与天气](overmap-zones-and-weather.md) 与 [给游戏写逻辑](scripting-and-services.md)。
- **完整 API 参考分卷**：
    - [NPC、派系与任务接口](../api/lua/v1/reference/services-npcs.md)（`npcs`、`followers`、`factions`、`camps`、`missions` 全部签名与返回值）
    - [物品、背包与交易接口](../api/lua/v1/reference/services-items.md#ccbtradeapi)（`trade` 报价单、双边容器定位与错误码全表）
    - [战斗、怪物与法术接口](../api/lua/v1/reference/services-combat.md#ccbspawnsapi)（`spawns.npc` 刷人参数详情）
    - [内容定义字典](../api/lua/v1/reference/content.md)（`Faction`、`NpcClass`、`Npc`、`define_npc_class`、`define_npc` 完整字段表）
