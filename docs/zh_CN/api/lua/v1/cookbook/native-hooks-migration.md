---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.native-hooks-migration
title: 旧版 Mod 迁移指南
language: zh_CN
status: active
doc_type: how-to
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
- data/lua/ccb_hooks.lua
- data/lua/std/task_migrations.lua
- data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
- data/mods/aftershock_exoplanet/jmath.lua
- data/mods/Isolation-Protocol/Player/sorcery.data.lua
- data/mods/immortal_path/magic/realms.data.lua
- data/mods/TEST_DATA/widgets.data.lua
source_symbols:
- task_migrations
- hooks.define
source_queries:
- migrate_task_handler
- ccb_hooks
source_fingerprint: eb29b9cabc2062eba6486621539ae26627d75bab8931ba584b5451c191133483
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 7995ebb8724ea9c06ea082d3b0999abfc355d062d5b983b83750686c79f9ee82
prerequisites:
- api.lua.v1.reference.native-hooks
- api.lua.v1.reference.declarative-dialogue
- api.lua.platform-v1.cookbook.hooks-state-and-coop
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/native-hooks-migration/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/native-hooks-migration/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/native-hooks-migration/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/native-hooks-migration/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/ccb_hooks.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/ccb_hooks.lua
- path: data/lua/std/task_migrations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/std/task_migrations.lua
- path: data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/aftershock_exoplanet/logic/cybernetics_hacking.lua
- path: data/mods/aftershock_exoplanet/jmath.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/aftershock_exoplanet/jmath.lua
- path: data/mods/Isolation-Protocol/Player/sorcery.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Isolation-Protocol/Player/sorcery.data.lua
- path: data/mods/immortal_path/magic/realms.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/immortal_path/magic/realms.data.lua
- path: data/mods/TEST_DATA/widgets.data.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/TEST_DATA/widgets.data.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.native-hooks-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.native-hooks-migration%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 旧版 Mod 迁移指南

把大型遗留 Mod（如魔法扩展、超能力体系、外星义体或近战专精包）彻底改造为纯 Lua 架构时，核心工作远不止“新增几个物品”，而是把以前散落在字符串回调、内联公式、流派触发器和存档队列里的逻辑归位到类型化接口中。

本指南完整讲透跨 Mod 钩子（`ccb_hooks`）、附魔脱离态公式、魔法与法术成长公式、武术十一阶段与招式回调、声明式对话/状态栏规则，以及老存档排队任务的无损迁移方法。

---

## 迁移职责划分

动手改写前，先按职责将旧回调分入对应的四类机制，避免把所有逻辑都塞进全局钩子：

| 旧版遗留机制 | 迁移目标接口 | 加载阶段与适用理由 |
| --- | --- | --- |
| 跨 Mod 互调或供附属包覆写的 `"EOC_..."` | `require("ccb_hooks")`（`define` / `wrap` / `override` / `on`） | `main.lua` 加载期注册，`hooks_frozen` 时按 Mod 依赖拓扑锁定胜出链 |
| 附魔数值加成、穿戴激活条件、魔法等级/失败率公式 | `ccb.runtime.handler` + `Enchantment` / `define_magic_type` / `define_spell` | 支持读档重建期脱离态快照计算，具备严格数值边界校验 |
| 武术流派生命周期触发器与招式条件/擒拿计划 | `ccb.runtime.handler` + `:on(phase, id)` / `set_martial_art_handler` / `define_technique` | 引擎在对应战斗阶段结束后同步传入强类型上下文，无需轮询 |
| 静态 `talk_topic` 与侧边栏 `widget` 条件树 | `*.data.lua` 中的 `dialogue_predicates`、`dialogue_actions`、`widget_conditions` | 按 Mod 数据文件顺序声明式叠加，由原生 C++ 引擎零开销求值 |
| 旧存档中尚未到期的 `"eoc:..."` / `"eoc_glob:..."` 任务 | `require("std.task_migrations")`（底层调 `ccb.runtime.migrate_task_handler`） | 读档校验任务前自动重写目标与参数，或静默清理已废弃功能 |

---

## 跨 Mod 钩子改造

### 声明与可选调用

以前两个 Mod 联动常靠硬编码字符串名互调。现在统一在 `main.lua` 加载期（`hooks_frozen` 之前）用 `hooks.define` 声明带参数契约的扩展点：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

-- 在 main.lua 加载期（hooks_frozen 之前）声明跨 Mod 动作钩子，前缀须与当前 Mod 规范前缀一致
hooks.define {
    id = "my_mod:needs.reset_dream_counter",
    kind = "action",
    params = { actor = "creature?" }, -- 末尾 "?" 表示该参数可省略（可选活体生物句柄）
    run = function(p)
        -- 传入了实体句柄时先用 :is_valid() 校验代数有效性，再清零角色与全局计数器
        if p.actor and p.actor:is_valid() then
            ccb.services.variables.set(p.actor, "dream_counter", 0)
        end
        ccb.services.variables.set_global("dream_counter", 0)
        return true
    end,
}
```

在运行时调用可选联动 Mod 的钩子时，传入 `{ optional = true }`，玩家未启用该联动 Mod 时就不会报错：

```lua
local hooks = require("ccb_hooks")

-- 延迟 1 回合（1 秒）持久化调度钩子；actor 会自动提取为稳定身份并在触发时还原
hooks.schedule(1, "my_mod:needs.reset_dream_counter", { actor = actor })

-- optional = true（默认 false）：若对方 Mod 未启用，call 安全返回 nil，query 安全返回 false
hooks.call("other_mod:compat.on_tick", { actor = actor }, { optional = true })
if hooks.query("other_mod:compat.can_activate", { actor = actor }, { optional = true }) then
    -- 仅当对方 Mod 已安装且条件返回 true 时进入
end
```

- **规范前缀校验**：`id` 必须符合 `<规范前缀>:<领域>.<动作>`（全小写字母、数字与下划线），冒号前的前缀必须与当前定义方 Mod 的规范前缀一致（如核心 `ccb` 对应 `dda`，其他特殊映射见 [钩子进阶与工具库](../reference/native-hooks.md)）。
- **三种 `kind` 分工**：`"action"` 用于会产生副作用的动作（用 `hooks.call` 调用）；`"query"` 用于只读判断（用 `hooks.query` 调用）；`"event"` 用于一对多广播通知（不可定义 `run`/`when`，用 `hooks.on` 监听、`hooks.emit` 触发）。
- **`{ optional = true }` 时机**：仅在 `hooks_frozen` 之后生效——若目标未注册，`hooks.call` 返回 `nil`，`hooks.query` 返回 `false`；在加载期锁定前调用任何钩子都会直接报错。

### 洋葱包裹与局部覆写

多个扩展 Mod 同时修改原版规则（例如“什么情况下免疫传送门风暴”）时，**优先使用 `hooks.wrap` 而非 `hooks.override`**。包裹函数会按 Mod 依赖拓扑顺序套成洋葱链，互不覆盖：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

-- 按 Mod 依赖拓扑顺序包裹原版钩子，避免多个附属包直接 override 互相覆盖
hooks.wrap("dda:portal_storm.condition_flag_portal_proof", function(next_fn, p)
    -- 先执行内层钩子链，若原版或其他前置 Mod 已判定不满足则直接短路返回 false
    if next_fn(p) ~= true then
        return false
    end
    -- 用 safe_id 安全解析可选标志（目标标志未注册时返回 nil 而不抛错）
    local flag = std_var.safe_id("json_flag", "MAGICAL_MIND_PROTECTION")
    if p and p.actor and p.actor:is_valid() and flag then
        -- 检查 CcbResult.ok 与布尔结果 value，拥有精神防护标志时豁免该负面检定
        local r = ccb.services.characters.has_flag(p.actor, flag)
        if r.ok and r.value == true then return false end
    end
    return true
end)
```

- **`next_fn(p)` 调用权**：你可以先检查自身短路条件再决定是否调用 `next_fn(p)`，也可以像上例一样先调内层逻辑再追加过滤，或修改 `p` 中的字段后传给内层。
- **兄弟冲突告警**：若两个没有依赖关系的兄弟 Mod 同时对同一钩子调用 `hooks.override`，引擎会在日志中发出冲突警告并建议使用 `hooks.wrap`。确需使用 `hooks.override(id, { when = ..., run = ... })` 时，支持只传 `run` 或只传 `when` 进行局部替换，未传的另一半会保留低优先级提供方的实现。

### 无副作用纯查询

`"query"` 钩子的整个执行链（含包裹它的 `wrap`）以及 `"action"` 钩子的 `when` 预览条件，在运行期均受原生纯度守卫（`purity_guard`）保护：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")
local std_var = require("std.variables")

-- kind = "query" 全程受原生纯度守卫保护，严禁在内部掷随机数、发消息或写存档状态
hooks.define {
    id = "my_mod:mind.has_mind",
    kind = "query",
    params = { actor = "creature?", target = "creature?" },
    run = function(p)
        -- 优先检查显式传入的 target，未传时回退检查 actor，并用 :is_valid() 验证句柄有效
        local who = p.target or p.actor
        if not who or not who:is_valid() then return false end
        local flag = std_var.safe_id("json_flag", "HAS_MIND")
        -- 校验返回结果 r.ok 为真且 r.value 为 true，确保失效句柄或缺失标志安全返回 false
        local r = flag and ccb.services.characters.has_flag(who, flag)
        return r ~= nil and r.ok and r.value == true
    end,
}
```

- **禁止副作用清单**：在 `hooks.query` 求值期间调用随机数（`services.random.*`）、发送消息（`services.message*`）、修改持久化变量或 `ccb.state`、操作 `ccb.tasks.*` 或调用 `hooks.schedule`，引擎会立即抛出纯度违规错误。因此若计算下一次风暴间隔需要掷骰子，必须将其声明为 `kind = "action"`。

### 延时钩子与句柄还原

使用 `hooks.schedule(turns, hook_id, args?, opts?)` 跨回合调度钩子时，**直接把活体 `actor`、`target` 句柄和 `TripointCoord` 坐标放进 `args` 表即可**：

```lua
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:travel.arrive",
    kind = "action",
    params = { actor = "character?", target = "creature?", destination = "tripoint?" },
    run = function(p)
        -- 跨回合读档触发后先用 :is_valid() 确认还原出的角色句柄与绝对地图方格坐标有效
        if not p.actor or not p.actor:is_valid() or not p.destination then
            return false
        end
        -- 调用角色安全传送服务，并同时检查 res.ok（调用合法）与 res.value.accepted（落点被接受）
        local res = ccb.services.relocation.teleport_character(p.actor, p.destination)
        return res.ok and res.value.accepted == true
    end,
}

-- 运行时排程 30 回合（30 秒）：actor 与 target 会自动抽离为稳定身份持久化，到期后还原回 p
-- hooks.schedule(30, "my_mod:travel.arrive", { actor = player, target = guide, destination = pos })
```

- **自动句柄提升规则**：`hooks.schedule` 会自动把 `args.actor` 提升到底层任务的 `actor` 槽位（并将默认 `scope` 设为 `"character"`），把 `args.target` 提升到 `participants.target` 槽位，读档到期后再无损注入回 `p.actor` 与 `p.target`。
- **其他句柄键名限制**：除 `actor` 与 `target` 之外，`args` 表中的其他键不可直接存放 `GameHandle`（否则存档序列化会拒绝）；若有第三个实体参与方，请显式通过第 4 个参数 `opts = { participants = { escort = npc_handle } }` 传入。

---

## 附魔条件与数值公式

旧版 Mod 常在 `enchantment` 里写满长串内联算式（依赖智力、法术等级、穿戴标志或昼夜环境）。迁移附魔时最关键的一条引擎机制是：**角色读档重建（Save Reconstruction）发生在 `world_ready` 之前**——此时引擎就要计算属性、负重与速度加成，但活体世界服务和 `ctx.speaker` 句柄尚不可用！

因此，CCB 的 `ccb.content.Enchantment` 采用**声明式脱离态输入快照（Detached Inputs）**：你在定义附魔时用 `load_skills`、`load_spell_levels` 或 `load_character_inputs` 声明需要读取哪些角色/环境数据，引擎在读档重建期和正常游玩期都会把准备好的纯数据快照填进 `ctx` 交给回调。

### 动态属性加成公式

以下写法改编自 `aftershock_exoplanet/shared_enchantment_values.lua`，根据施法者当前智力与指定法术等级动态加成射程和散布：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 附魔数值回调会在 world_ready 之前的读档重建期运行，只读取脱离态快照 ctx，不依赖活体句柄
ccb.runtime.handler("my_precog_range_add", function(ctx)
    -- 未知法术在 ctx.spell_levels 中默认记为 -1，用 math.max 钳位到 0 起算
    local lvl = math.max(0, ctx.spell_levels["my_precog_aim"] or 0)
    local int_stat = (ctx.stats and ctx.stats.intelligence) or 8 -- 无属性快照时按标准智力 8 保底
    return 1 + (lvl * 0.25) * (int_stat / 8.0) -- 返回射程加成格数（tiles）
end)

content.add(content.Enchantment {
    id = "ENCH_MY_PRECOG_AIM",
    native_modifier_order = true, -- 按引擎原生属性与伤害槽位顺序求值
}
    :value("RANGE", {
        add_handler = "my_precog_range_add",
        -- 传入空表 load_skills = {} 与 load_spell_levels 即可启用读档重建期数值计算
        load_skills = {},
        load_spell_levels = { "my_precog_aim" },
    })
    :value("MOVE_COST", { multiply = 0.1 }))
```

- **开启读档期数值求值**：在 `:value(slot, opts)`（以及 `:incoming_damage`、`:melee_damage`、`:post_armor_damage`）中，只要提供 `load_skills`（仅需四维属性时传空数组 `{}`）或 `load_spell_levels`，即可允许该 `add_handler` / `multiply_handler` 在读档重建期安全运行。
- **回调输入 `ctx`（`CcbEnchantmentNumericInputs`）**：
    - `ctx.stats`：`{ strength, dexterity, intelligence, perception }` 当前四维快照。
    - `ctx.skills`：`load_skills` 请求的技能等级表 `table<string, integer>`。
    - `ctx.spell_levels`：`load_spell_levels` 请求的法术有效等级表（未知法术值为 `-1`）。
    - `ctx.speaker`：仅在 `world_ready` 之后才存在活体 `GameHandle`；公式回调应只依赖脱离态字段，如需复用跨模块纯数学函数可调用 `ccb.runtime.call_number(handler_id, ...)`。
- **`native_modifier_order = true`**：让多个动态修正处理器严格按引擎原生属性与伤害槽位顺序求值；注意若设置 `item_instance = true`（把固定常数存进单件遗物实例），则不可绑定动态数值或距离回调。

### 穿戴与环境激活条件

当附魔需要按穿戴标志、穿戴物品或昼夜天气动态开关时，在 `Enchantment` 顶层声明 `condition_handler` 与 `load_character_inputs`：

```lua
local ccb = require("ccb")
local content = ccb.content

-- 从预先声明的脱离态快照 ctx.character_inputs 判断穿戴标志与室外环境，读档期同样安全可用
ccb.runtime.handler("my_wears_active_cryosuit", function(ctx)
    local inp = ctx.character_inputs
    return inp ~= nil
        and inp.worn_flags["ACTIVE_CRYOSUIT"] == true
        and inp.environment.outside == true
end)

content.add(content.Enchantment {
    id = "ENCH_MY_CRYOSUIT_CLIMATE",
    name = content.text("低温防护力场"),
    has = "WORN", -- 仅当附魔载体处于穿戴状态时参与判定
    condition_handler = "my_wears_active_cryosuit",
    -- 显式勾选回调需要读取的穿戴标志与环境字段，未勾选字段不会填入快照
    load_character_inputs = {
        worn_flags = { "ACTIVE_CRYOSUIT" },
        environment = { outside = true },
    },
}
    :value("CLIMATE_CONTROL_HEAT", { add = 75 })) -- 激活时提供 75 点恒温供暖补偿
```

- **`load_character_inputs` 常用字段**：支持按需勾选 `stats`、`base_stats`、`physiology`（饥渴/疲劳/专注/感知疼痛/体型）、`mana`、`pain`、`morale`、`radiation`、`move_mode`、`armed`、`traits`、`active_traits`、`effects`、`effect_intensities`、`worn_items`、`worn_flags`、`wielded_flags`、`character_flags`、`character_variables`、`global_variables`、`nearby_monsters`、`environment`（`daylight`、`outside`、`weather`、`season`、`moon_phase`、`terrain_flags`、`fields` 等）。
- **特殊感知视野（`:vision(opts)`）**：同样支持 `distance_handler`（返回探测格数）、`condition_handler`（判断目标是否高亮）及 `target_inputs`（请求目标的 `species`、`flags`、`hostile`、`warm`、`line_of_sight` 等脱离态事实快照 `ctx.target_inputs`）。

---

## 法术与魔法体系公式

旧版在 `magic_type` 或 `spell` JSON 里编写的等级经验公式与施法失败率表达式已全面退役，改为绑定 `ccb.runtime.handler` 处理器 ID。引擎按 **单法术定义（`define_spell` / `Spell`）→ 所属魔法体系（`define_magic_type` / `MagicType`）→ 内置默认公式** 三级顺序回退查找。

```lua
local ccb = require("ccb")
local MAX_INT32 = 2147483647 -- 等级与经验公式返回值必须钳位在 [0, 2147483647] 有限非负范围内

ccb.runtime.handler("my_realm_exp_for_level", function(ctx)
    local l = math.max(0, tonumber(ctx.level or ctx.input) or 0)
    return math.min(MAX_INT32, math.floor(86 * l * (l + 1)))
end)

ccb.runtime.handler("my_realm_level_for_exp", function(ctx)
    -- 与上面的经验阈值严格互逆，把累计经验反推为非负整数法术等级
    local xp = math.max(0, tonumber(ctx.experience or ctx.input) or 0)
    local lvl = math.floor((math.sqrt(1 + (4 * xp) / 86) - 1) / 2)
    return math.min(MAX_INT32, math.max(0, lvl))
end)

ccb.runtime.handler("my_realm_fail_chance", function(ctx)
    -- 先校验施法者句柄有效且 snapshot 返回 snap.ok，缺省疼痛按 0 处理
    local snap = (ctx.caster and ctx.caster:is_valid())
        and ccb.services.characters.snapshot(ctx.caster) or nil
    local pain = (snap and snap.ok and snap.value.pain) or 0
    -- 失败率必须严格钳位在 [0.0, 1.0] 概率区间内，越界会触发校验报错
    return math.min(1.0, math.max(0.0, pain * 0.01))
end)
```

在 `*.data.lua` 中将该套公式挂载到自定义魔法体系上：

```lua
local ccb = require("ccb")

-- 在有序 *.data.lua 中定义魔法体系；等级与经验公式必须成对提供
ccb.content.define_magic_type {
    id = "my_qi_realm",
    energy_source = "MANA",
    get_level_formula = "my_realm_level_for_exp",
    exp_for_level_formula = "my_realm_exp_for_level",
    failure_chance_formula = "my_realm_fail_chance",
    failure_cost_fraction = 0.25,      -- 施法失败时扣除 25% 法力消耗（省略时默认为 0）
    failure_experience_fraction = 0.2, -- 施法失败时仍获得 20% 施法经验（引擎默认值即 0.2）
}
```

- **全部可绑定公式与回调槽位**：
    - `get_level_formula` 与 `exp_for_level_formula`（在 `MagicType` 构建器中通过 `:progression(level_h, exp_h)` 成对设置）：分别接收 `phase = "level_for_experience"`（含 `ctx.experience`）与 `phase = "experience_for_level"`（含 `ctx.level`），须返回 `[0, 2147483647]` 范围内的有限非负值。
    - `casting_xp_formula`（构建器 `:casting_experience(id)`）：接收 `{ magic_type_id, spell_id, phase = "casting_experience", input, caster }`，返回 `[0, 2147483647]` 内的施法获得经验。
    - `failure_chance_formula`（构建器 `:failure_chance(id)`）：接收 `phase = "failure_chance"`，**返回值必须严格钳位在 `[0.0, 1.0]` 内**。
    - 失败惩罚与副作用：`define_magic_type` 支持静态比例 `failure_cost_fraction`（默认 `0`）与 `failure_experience_fraction`（默认 `0.2`），`MagicType` 构建器还支持动态处理器 `:failure_cost(id)` 与 `:failure_experience(id)`；施法失败后的额外反噬逻辑绑定在 `on_failure`（接收 `{ magic_type_id, spell_id, caster }`）。

---

## 武术阶段与招式回调

以前像 `perk_melee_system` 这类近战系统不得不在十几个零散的战斗 EOC 里拼凑闪避、格挡、停顿与击杀触发器。CCB 为武术流派和招式提供了原生的阶段处理器与战术计划接口。

### 流派十一阶段回调

引擎在结算完流派自带的阶段 Buff 后，会同步调用绑定的阶段处理器，并传入 `CcbMartialArtPhaseContext`（`{ martial_art_id, phase, character }`）：

```lua
local ccb = require("ccb")

-- 在 main.lua 注册闪避阶段处理器；引擎结算完流派原生闪避 Buff 后同步调用
ccb.runtime.handler("my_style_on_dodge", function(ctx)
    -- 确认战斗角色句柄仍有效，再赋予持续 2 回合（turns，即 2 秒）的反击架势状态
    if not ctx.character or not ctx.character:is_valid() then return end
    local eff = ccb.services.types.id("effect", "my_riposte_poise")
    ccb.services.effects.add(ctx.character, eff, ccb.services.time.duration(2, "turn"))
end)

-- 写法 A：在 *.data.lua 中给已加载的流派绑定阶段回调
-- ccb.content.set_martial_art_handler("style_my_duelist", "dodge", "my_style_on_dodge")

-- 写法 B：在 main.lua 的 MartialArt 构建器上链式绑定
-- ccb.content.MartialArt({ id = "style_my_duelist", name = "决斗流" }):on("dodge", "my_style_on_dodge")
```

- **支持的全部 11 个 `CcbMartialArtPhase` 阶段名**：`"static"`（静态常驻轮询）、`"move"`（移动后）、`"pause"`（原地等待/停顿后）、`"hit"`（命中后）、`"attack"`（发起攻击后）、`"dodge"`（成功闪避后）、`"block"`（成功格挡后）、`"gethit"`（受击后）、`"miss"`（未命中后）、`"crit"`（暴击后）、`"kill"`（击杀目标后）。

### 招式条件与结算计划

在 `*.data.lua` 的 `ccb.content.define_technique`（或 `main.lua` 的 `ccb.content.Technique` 构建器）中，招式本身也拥有细粒度的条件与结算钩子：

```lua
local ccb = require("ccb")

-- 选招前置判定：目标体型超过攻击者 1 级以上或目标已处于眩晕状态时不再触发该招式
ccb.runtime.handler("my_allow_stagger_strike", function(combat)
    if combat.attacker_size + 1 < combat.target_size then return false end
    if not combat.target or not combat.target:is_valid() then return false end
    local stunned = ccb.services.types.id("effect", "stunned")
    -- 检查 r.ok 与 r.value，避免对已眩晕目标重复浪费重击权重
    local r = ccb.services.effects.has(combat.target, stunned)
    return not (r.ok and r.value == true)
end)

-- 招式命中结算后回调：仅在连击最后一击（repeat_index == repeat_count）且目标仍存活时击退 1 格并眩晕 1 回合
ccb.runtime.handler("my_apply_stagger_strike", function(app)
    if app.repeat_index == app.repeat_count and app.target and app.target:is_valid() then
        ccb.services.characters.knockback(app.target, { force = 1, stun = 1 })
    end
end)
```

在有序数据文件中将该条件与结算回调挂到招式上：

```lua
local ccb = require("ccb")

-- 在 *.data.lua 中按数据加载顺序注册近战招式并关联上面的运行时处理器 ID
ccb.content.define_technique {
    id = "tec_my_stagger_strike",
    name = ccb.content.text("破势重击"),
    melee_allowed = true,
    weighting = 2, -- 选招权重设为 2（省略时默认为 1）
    when = "my_allow_stagger_strike",
    on_apply = "my_apply_stagger_strike",
}
```

- **招式回调全景**：
    - `when`（仅 `define_technique` 及其 `effects[i].when`）：自动选招与目标评估时调用，接收 `CcbTechniqueCombatContext`（`attacker`、`target`、`attacker_size`、`target_size`、`attacker_strength`、`target_grab_strength`、`target_bodytype`），返回 `boolean`。
    - `active_when`（`Technique` 构建器）：主动招式菜单与执行检查，接收含 `phase`（`'menu'|'start'|'continue'|'target'`）、`stamina`、`mounted`、`target` 快照的 `CcbTechniqueConditionPayload`，返回 `boolean`。
    - `on_apply`：每次连击重复的原生效果结算完毕后调用，接收 `CcbTechniqueApplicationContext`（`technique_id`、`attacker`、`target`、`repeat_index`、`repeat_count`、`total_damage?`、`weapon_id?`）。
    - 专项战术回调：`cooldown_duration`（主动招式动态冷却）、`charge_damage`（骑乘冲锋伤害倍率，钳位 `1..max_multiplier`）、`grapple_plan`（无器械主动擒拿开销与摔投伤害计划 `CcbTechniqueGrapplePlan`）以及 `position_plan`（破门/碎窗/空地战术位移计划 `CcbTechniquePositionPlan`）。

---

## 声明式对话与状态栏

### 静态对话分支规则

在 `*.data.lua` 中，使用 `ccb.content.dialogue_predicates` 与 `ccb.content.dialogue_actions` 即可彻底取代旧 JSON 对话里的 EOC 条件表达式：

```lua
local ccb = require("ccb")
-- 在 *.data.lua 中使用原生 C++ 求值的对话条件与动作，零跨界脚本开销
local p = ccb.content.dialogue_predicates
local a = ccb.content.dialogue_actions

ccb.content.define_dialogue_topic {
    id = "TALK_MY_OUTPOST_GUARD",
    line = ccb.content.text("出示你的通行证与补给箱。"),
    replies = {
        {
            text = ccb.content.text("补给箱在这，请签收。"),
            -- p.all 按顺序短路求值：要求玩家（"speaker"）持有指定任务且背包中有补给箱
            when = p.all { p.has_mission("MY_SUPPLY"), p.has_item("speaker", "my_crate") },
            actions = {
                -- 扣除玩家身上匹配的补给箱、标记任务成功完结，并以 "good" 绿色等级提示玩家
                a.remove_items("speaker", "my_crate"),
                a.finish_mission("MY_SUPPLY", { success = true }),
                a.notify_player(ccb.content.text("补给已入库。"), "good"),
            },
            next_topic = "TALK_DONE",
        },
    },
}
```

### 状态栏动态子句

侧边栏 HUD 控件（`define_widget`）同样在 `*.data.lua` 中通过 `ccb.content.widget_conditions`（`compare` 与 `test`）和 `dialogue_predicates` 组合子句条件：

```lua
local ccb = require("ccb")
local p, wc = ccb.content.dialogue_predicates, ccb.content.widget_conditions

-- 在 *.data.lua 中定义侧边栏文本控件，引擎按 clauses 顺序匹配首个满足 when 的子句显示
ccb.content.define_widget {
    id = "my_hydration_widget", style = "text", separator = ": ",
    label = ccb.content.text("水分状态"),
    clauses = {
        {
            id = "parched", text = ccb.content.text("急需补水"), color = "light_red",
            -- 口渴读数处于 (240, 520] 区间时高亮预警
            when = p.all { wc.compare("thirst", ">", 240), wc.compare("thirst", "<=", 520) },
        },
        {
            id = "clear_day", text = ccb.content.text("视野清晰"), color = "yellow",
            -- 复用对话条件：主角未失明且当前处于白昼时段
            when = p.all { p.actor_state("speaker", "can_see"), p.conversation_state("daylight") },
        },
    },
}
```

- **自定义数值读数**：若内置的 22 种 `WidgetReading` 不够用，可将 Widget 设为 `variable = "custom", custom_handler = "my_widget_meter"`，并在 `main.lua` 注册同名 `ccb.runtime.handler`。回调接收 `{ avatar, widget }`，返回 `{ value = 整数, minimum?, normal_minimum?, normal_maximum?, maximum? }`（不需要正常区间时将 `normal_minimum` 与 `normal_maximum` 一并设为 `INT_MIN` / `INT_MAX`）。完整读数清单见 [对话条件与动作列表](../reference/declarative-dialogue.md)。

---

## 周期任务与旧档迁移

### 接管旧档周期循环

用 `hooks.every` 替换旧版全局或角色周期 EOC 时，保留原有的 `start_key`、`deact_key` 和 `legacy_due_key`，老玩家升级 Mod 后读档就会直接继承剩余冷却与停用标志，不会重复启动两份定时器：

```lua
local hooks = require("ccb_hooks")

-- 世界级周期钩子：每 1800 回合（turns，即 30 分钟）触发一次；
-- 沿用旧版 start_key 与 deact_key 可防止老存档读档时重复排程并继承停用状态
hooks.every {
    id = "my_mod:ambient.omen_tick",
    scope = "world",
    interval = 1800,
    start_key = "eoc_glob_started:EOC_MY_OMEN",
    deact_key = "eoc_deact:EOC_MY_OMEN",
}

-- 角色级周期钩子：每 60 回合（1 分钟）触发一次；
-- avatar_only 默认为 true（仅主角运行），legacy_due_key 用于无缝接管老存档剩余到期回合
hooks.every {
    id = "my_mod:aura.character_pulse",
    scope = "character",
    interval = 60,
    deact_key = "eoc_deact:EOC_MY_PULSE",
    legacy_due_key = "__ccb_recurring_1234567890",
    avatar_only = true,
}
```

- **`scope = "world"` 关键字段**：`start_key` 防止每次读档触发 `world_ready` 时重复插入新任务；`deact_key` 在 `ccb.state.world` 或全局原生变量为真值（`true`、`"1"`、`"true"` 或非零数字）时停止后续排程；还可通过 `stop_when = function(p) ... end` 动态终止，或通过 `args = { ... }` 传入静态参数。
- **`scope = "character"` 关键字段**：`interval` 支持正整数或 `function(p) return turns end` 动态函数；`avatar_only` **默认为 `true`**（仅对主角运行，需覆盖全体 NPC 时显式设为 `false`）；`legacy_due_key` 用于无缝继承旧版 `__ccb_recurring_<uint64>` 角色到期时间。

### 重写与清理排队任务

老存档里往往还挂着尚未到期的 `"eoc:..."` 或 `"eoc_glob:..."` 持久化任务。新建 `migrations/task_handlers.lua` 并在 `main.lua` 开头 `require("migrations.task_handlers")`，即可用 `std.task_migrations` 在读档时自动改写或静默退役它们：

```lua
local tm = require("std.task_migrations")

-- 读档校验前自动将旧存档中的单次 EOC 任务改写到新钩子，并转换旧版字符串坐标与数值参数
tm.migrate_task("my_mod", "eoc:EOC_OLD_HACK_UNLOCK", "my_mod:hacking.unlock_door", {
    owner = "my_mod",
    map_args = function(args)
        return {
            furn_pos = tm.parse_tripoint_if_string(args.furn_pos), -- "(x, y, z)" 转 tripoint_abs_ms
            difficulty = tonumber(args.difficulty) or 1,           -- 缺省难度保底为 1
        }
    end,
})

-- 将老存档中排队的世界周期 EOC 任务无缝重定向到上面注册的 hooks.every 周期钩子
tm.migrate_world_every("my_mod", "eoc_glob:EOC_MY_OMEN", "my_mod:ambient.omen_tick", nil, "my_mod")

-- 静默清理已彻底删除的遗留定时任务，避免老玩家读档时弹出缺失处理器警告
tm.retire_tasks({
    { "my_mod", "eoc:EOC_REMOVED_LEGACY_EVENT" },
})
```

- **载荷自动展平与坐标转换**：`tm.migrate_task` 会自动将旧 EOC 任务嵌套在 `task.payload.vars` 里的键值展平后交给 `map_args(args, task)`；旧存档里形如 `"(120, -45, 0)"` 的坐标字符串可用 `tm.parse_tripoint_if_string` 一键转为强类型 `tripoint_abs_ms`。
- **静默退役旧任务**：已彻底删除的功能务必列入 `tm.retire_tasks`（底层等价于 `ccb.runtime.migrate_task_handler(old_owner, old_handler, nil)`），这样玩家加载老存档时会干净移除废弃任务，不会弹出“找不到任务处理器”警告。注意原版核心 `dda` 逻辑在存档里的 `old_owner` 为 `"ccb"`。

### 避免重复挂载任务

在 `character_ready` 等每次读档都会触发的事件中手动调用 `hooks.schedule` 前，先扫描 `ccb.tasks.list("__ccb_hook_task", "character", 1024)`，确认该角色的稳定 ID 名下没有同名 `hook_id` 待执行任务再排程：

```lua
local ccb = require("ccb")

local function has_pending_hook_task(character, hook_id)
    -- 先用 :is_valid() 确认角色句柄有效，再通过 :locator() 提取跨读档稳定的角色 ID
    if not character or not character:is_valid() then return false end
    local page = ccb.tasks.list("__ccb_hook_task", "character", 1024) -- 最多枚举 1024 条待执行钩子任务
    local items = type(page) == "table" and page.items or {}
    local loc = character:locator()
    local want_id = type(loc) == "table" and loc.stable_id or nil
    for i = 1, #items do
        local e = items[i]
        -- 同时核对目标 hook_id 与归属角色 stable_id，防止联机多角色之间误判重
        if type(e.payload) == "table" and e.payload.hook_id == hook_id
            and (want_id == nil or e.actor_character_id == want_id) then
            return true
        end
    end
    return false
end
```

> **下一步查阅**：`ccb_hooks` 全部 10 个接口与 `std.table`、`std.math`、`std.variables`、`std.task_migrations` 逐函数签名详见 [钩子进阶与工具库](../reference/native-hooks.md)；声明式对话全部 18 个谓词与 24 个动作详见 [对话条件与动作列表](../reference/declarative-dialogue.md)。
