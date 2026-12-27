---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.cheatsheet
title: 常用写法速查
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
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- PlatformCanvasContext
- CcbSpaceApi
source_queries:
- require("ccb_hooks")
source_fingerprint: 3a3e74c01b5a23fefc835f487f9928b20b93bca76f3cc6cc16a07ed3f3a356b4
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: ac6e744b2aacb30e87b60ec6b53cf34b55a5d2a68653b117e2b138ddf1cdd830
prerequisites:
- api.lua.v1.index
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.cheatsheet%29%3A+&body=Document+ID%3A+api.lua.v1.cheatsheet%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 常用写法速查

本页汇总《大灾变：净化协议》Lua Mod 最常用的核心写法、关键参数默认值与避坑规则。每段示例均可直接复制到你的 Mod 中修改运行；需要查阅全量参数与类型结构时，点击各节末尾的分卷字典链接即可。

> 返回 [Mod API 首页](index.md) · [脚本入门与总览](overview.md) · [加载顺序与存档规则](lifecycle-and-architecture.md) · [游戏事件与钩子字典](hooks-reference.md) · [全部类与函数索引](reference/class-index.md) · [循序渐进教程](../../../mods/index.md)

<a id="entrypoint-and-mod-lua"></a>

## 入口与项目配置

CCB 采用零 JSON 清单发现机制：在 `mods/` 下新建一个目录并放入 `main.lua`，引擎就能直接识别并加载。需要声明显示名称、加载依赖、世界选项或启用 `*.data.lua` 静态数据文件时，再在根目录放置可选的 `mod.lua`。

### 元数据声明

`mod.lua` 在发现阶段由独立轻量状态机执行，必须且只能返回**一个** `ccb.ModDefinition` 对象：

```lua
-- mod.lua：发现阶段元数据声明，整个文件必须且只能返回单个 ModDefinition 对象
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_mod", -- Mod 唯一 ID（省略时默认取文件夹名）
    name = ccb.content.text("净水侦测包"), -- 延迟翻译单数名称（禁用 plural_text）
    description = ccb.content.text("添加便携水质检测仪与配套任务。"),
    version = "0.1.0",
    dependencies = { "ccb" }, -- 声明前置依赖，确保在核心数据之后加载
    ordered_data_files = true, -- 开启后按序扫描 *.data.lua（默认 false）
}
```

- **`id`**：Mod 唯一标识（1–256 字节，禁止含 `#`），省略时默认取当前文件夹名。
- **`name` / `description`**：支持普通字符串或 `ccb.content.text(原文, 语境)` 延迟翻译文本（仅单数，不接受复数文本）；`name` 省略时回退为 `id`。
- **`entry`**：主脚本相对路径，默认 `"main.lua"`。仅提供静态数据或 `world_options` 的纯数据 Mod 可省略 `main.lua`。
- **`data_path` 与 `ordered_data_files`**：`ordered_data_files` 默认 `false`；设为 `true` 后，引擎会在静态加载阶段按顺序扫描 `data_path`（默认 Mod 根目录 `""`）下的 `*.data.lua`。
- **`dependencies` / `conflicts`**：最多 256 项的稠密字符串数组，声明前置依赖与互斥 Mod ID。
- **单返回值红线**：Lua 5.4 的 `require("...")` 首次加载会返回模块与路径两个值。若 `mod.lua` 转发子模块结果，必须加括号写 `return (require("meta"))` 截断为单值。

### 主脚本与十大入口

`main.lua` 在独立的 Lua 5.4 环境中运行。所有平台能力均通过唯一的 `require("ccb")` 获取，不存在全局 `game` 表：

```lua
-- main.lua：通过唯一的 require("ccb") 获取平台入口（不存在全局 game 表）
local ccb = require("ccb")
-- 断言当前引擎平台主版本号为 1，防止跨大版本误加载
assert(ccb.platform_version == 1, "需要 Lua Platform v1")
```

- **基础与元数据**：`ccb.platform_version`（固定为整数 `1`）、`ccb.ModDefinition`（仅在 `mod.lua` 中构造元数据）。
- **加载期注册入口**：`ccb.content`（注册静态定义与事务化构建器）、`ccb.runtime`（注册命名回调与事件钩子）、`ccb.dialogue`（注册或扩展动态对话主题）。
- **世界就绪后玩法入口**：`ccb.services`（68 个游戏服务模块与 22 个快捷函数）、`ccb.state`（世界与角色跨存档状态）、`ccb.tasks`（持久化回合定时器）、`ccb.presentation`（菜单弹窗与自绘窗口）。
- **底层桥接字段**：`ccb._hooks_native`（供 `require("ccb_hooks")` 内部使用，业务脚本请直接引入 `ccb_hooks`）。
- 完整类型定义见 [入口与核心类型](reference/entrypoint-and-core.md)。

<a id="content-builders-and-data-lua"></a>

## 内容定义与构建器

静态游戏内容支持两种注册通道：放在 `*.data.lua` 中使用 `ccb.content.define_*`（参与原生 JSON 顺序继承并自动生成 FlatBuffer 二进制缓存），或在 `main.lua` 中使用 `ccb.content.<Builder>` 链式构建后调用 `ccb.content.add(...)` 原子提交。

### 静态物品与怪物

在 `*.data.lua` 中直接调用 `define_*` 即可完成注册，无需额外调用 `add(...)`：

```lua
-- content/items.data.lua：静态数据文件中直接调用 define_* 注册，无需再调 add()
local ccb = require("ccb")

ccb.content.define_item {
    id = "my_sensor",
    category = "tools",
    -- 可计数物品名称支持英文单复数；description 只能用单数 text()
    name = ccb.content.plural_text("pocket water sensor", "pocket water sensors"),
    description = ccb.content.text("轻轻一按即可读出重金属与辐射指标。"),
    symbol = "?",
    color = "light_cyan",
    mass = "120 g", -- .data.lua 使用带单位字符串（克 g / 毫升 ml）
    volume = "100 ml",
}
```

```lua
-- content/monsters.data.lua：注册静态怪物原型
local ccb = require("ccb")

ccb.content.define_monster {
    id = "my_scout_bot",
    name = ccb.content.text("巡逻小机器人"),
    description = ccb.content.text("绕着净水站低速巡航的四轮探测盒。"),
    symbol = "r", -- 终端/无贴图回退字符图标
    color = "light_blue",
}
```

- **本地化文本**：名称需区分英文单复数时用 `ccb.content.plural_text(单数, 复数, 语境?)`；普通单数文本与 `description` 用 `ccb.content.text(文本, 语境?)`（说明字段传入 `plural_text` 会直接报错）。
- **条件兼容**：在 `.data.lua` 中可用 `ccb.content.is_mod_active("other_mod")` 按已启用 Mod 决定是否注册兼容条目（调用后该文件跳过二进制缓存，自动回退常规执行）。

### 配方与链式构建

在 `main.lua` 中创建的构建器对象会暂存进当前 Mod 的内容事务，全部校验通过后一次性写入引擎注册表；任意条目校验失败都会整批逆序回滚：

```lua
-- main.lua：使用链式构建器声明合成配方，最后通过 add() 原子提交
local ccb = require("ccb")

local recipe = ccb.content.Recipe {
    id = "my_sensor",
    result = "my_sensor",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 500, -- 耗时 500 行动点（标准速度 100 下约 5 回合/5 秒）
    autolearn = true, -- 默认即为 true；仅书籍解锁配方请显式设为 false
}
-- 任选其一满足材料槽：2 块废金属 或 1 块钢块
recipe:component_any { { id = "scrap", count = 2 }, { id = "steel_chunk", count = 1 } }
-- count = -1 表示只需持有螺丝刀工具，制作时不消耗充能或本体
recipe:tool_any { { id = "screwdriver", count = -1 } }
ccb.content.add(recipe)
```

- **新增与覆盖**：`ccb.content.add(def)` 新增定义；`upsert_*`（如 `upsert_enchantment`）按加载顺序新增或替换；`edit_*`（如 `edit_item`、`edit_recipe`）克隆并修改本 Mod 之前暂存的条目。
- **扩展原版列表**：想向原版或前置 Mod 的物品组追加掉落，必须用 `ccb.content.extend_item_group(group_def)`（保留既有条目与弹药默认概率），不要误用只克隆本 Mod 暂存定义的 `edit_item_group`。局部修改职业或侧边栏可用 `patch_profession(id, opts)` 与 `extend_sidebar(id, children)`。
- 全量构建器与字段字典见 [内容定义与构建器](reference/content.md) · [教程：做物品、护甲和配方](../../../mods/content-data-lua.md)。

<a id="services-quick-reference"></a>

## 玩家句柄与消息服务

世界加载完成（触发 `world_ready`）后，`ccb.services` 才会开放读写。游戏中的实体（角色、怪物、物品、载具）全部通过代际安全的临时句柄 `GameHandle` 访问：

```lua
local ccb = require("ccb")

-- 获取当前玩家角色临时句柄；GameHandle 带代际校验，使用前必须先调 :is_valid()
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

-- turn() 直接返回当前总回合整数（1 回合 = 1 秒）
local turn = ccb.services.turn()
local msg = ccb.services.format(
    ccb.services.translate("巡检已启动，当前回合：%1$s"),
    { tostring(turn) }
)
-- message 输出到底部玩家消息栏；diagnostic 仅写入 debug.log 供排查
ccb.services.message(msg)
ccb.services.diagnostic("my_mod: patrol check ran at turn " .. tostring(turn))
```

### 顶层快捷函数

- **时间与环境快照**：`ccb.services.turn()` 返回当前总回合整数；`time_snapshot()` 返回含回合、年份、季节的表；`weather_snapshot()` 返回当前天气 ID、摄氏温度 `temperature_c`、风速与风向。
- **日志与多语言拼接**：`message(text)` 写入游戏底部消息栏；`diagnostic(text)` 仅写入调试日志；`translate(text, context?)` 与 `translate_plural(s, p, count, context?)` 查询当前语言译文；`format(template, args_array)` 支持 `%1$s` 位置占位符。
- **一键角色快照**：`character_snapshot`、`inventory_snapshot`、`item_contents_snapshot`、`equipment_snapshot`、`effects_snapshot`、`bionics_snapshot`、`mutations_snapshot`、`skills_snapshot`、`missions_snapshot`、`activity_snapshot`、`movement_modes_snapshot`、`current_tile_snapshot`、`nearby_creatures_snapshot` 均返回 `CcbResult`，适合快速只读检查。

### 六大服务分卷

`ccb.services` 下辖 68 个子模块，按玩法拆分为 6 卷参考字典：

| 玩法方向 | 参考字典分卷 | 高频子模块 |
| --- | --- | --- |
| 角色躯体、属性与成长 | [角色与属性](reference/services-characters.md) | `handles`、`characters`、`needs`、`wounds`、`skills`、`proficiencies`、`mutations`、`bionics`、`morale`、`activities` |
| 生物搜索、状态与法术 | [战斗、怪物与法术](reference/services-combat.md) | `creatures`、`monsters`、`effects`、`spells`、`martial_arts`、`targeting`、`spawns`、`hordes` |
| 物品流转、穿戴与制作 | [物品、背包与交易](reference/services-items.md) | `items`、`inventory`、`equipment`、`crafting`、`recipes`、`requirements`、`trade` |
| 坐标、地形、载具与轨道 | [世界、地图与载具](reference/services-world.md) | `world`、`map`、`mapgen`、`overmap`、`relocation`、`vehicles`、`weather`、`zones`、`space`、`coords` |
| 对话交互、营地与任务 | [NPC、派系与任务](reference/services-npcs.md) | `npcs`、`factions`、`followers`、`camps`、`missions`、`interaction`、`lore`、`snippets` |
| 日历、单位、随机与变量 | [时间、弹窗与工具](reference/services-utility.md) | `time`、`units`、`random`、`types`、`enums`、`variables`、`registry`、`messages`、`sound` |

- 顶层快捷函数完整签名见 [游戏接口总览](reference/services.md)。

<a id="ccbresult-and-gamehandle"></a>

## 血量状态与返回结果

调用 `ccb.services` 时会遇到三种返回形态，混用字段是最常见的脚本错误来源：

1. **标准结果信封 `CcbResult`**：绝大部分单对象读写函数返回 `{ ok = boolean, value = ..., error = { code, message } }`，必须先判断 `if res.ok then` 再读取 `res.value`。
2. **直出分页或摘要表**：`creatures.nearby`、`creatures.visible_monsters` 这类高频查询在句柄合法时**直接返回结果表本身**（此时 `page.ok` 为 `nil`），仅在句柄失效或地图不可用时返回 `{ ok = false, error = ... }`，因此应写 `if page.ok == false then return end`。
3. **纯值与强类型构造器**：`ccb.services.turn()`、`types.id(kind, val)`、`time.duration(n, unit)`、`coords.tripoint_abs_ms(x, y, z)` 直接返回值，传入非法类型名会立即抛出 Lua 错误。

```lua
-- 读取角色快照并治疗全身
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
-- 句柄在实体卸载或失效后会过期，调用服务前务必先校验 :is_valid()
if not avatar:is_valid() then return end

-- 单对象服务返回 CcbResult 信封，必须先判断 .ok 再读取 .value
local snap = ccb.services.characters.snapshot(avatar)
if not snap.ok then return end

-- 为所有身体部位各恢复 10 点生命值（有效范围 1..10000）
local healed = ccb.services.characters.heal_all(avatar, 10)
if healed.ok then
    ccb.services.message(snap.value.name .. " 全身恢复了 10 点生命。")
end
```

```lua
-- 构造强类型 GameId（类型名填 "effect" 而非 "effect_type"）与 30 回合时长
local eff_id = ccb.services.types.id("effect", "adrenaline")
local dur = ccb.services.time.duration(30, "turn")
-- intensity 默认为 0（走原生叠层规则），此处显式指定初始强度为 1 层
ccb.services.effects.add(avatar, eff_id, dur, { intensity = 1 })
```

```lua
-- 搜索周围 12 格内的可见敌对怪物
local page = ccb.services.creatures.nearby(avatar, {
    radius = 12, -- 搜索半径（地图格）
    kind = "monster",
    attitude = "hostile",
    visible_only = true,
    limit = 32,
})
-- 高频分页查询成功时直接返回表（page.ok 为 nil），仅失败时返回 { ok = false }
if page.ok == false then return end
for _, entry in ipairs(page.items) do
    -- entry.handle 为该怪物的临时 GameHandle，仅在当次回调内使用，切勿跨回合缓存
end
```

- **`types.id(kind, value)` 类型名必须精确**：物品填 `"item"`（不是 `"itype"`），状态效果填 `"effect"`（不是 `"effect_type"`），身体部位填 `"body_part"`，怪物填 `"monster"`，突变填 `"mutation"`，仿生填 `"bionic"`。不确定某个 ID 是否存在时，可用内置辅助 `require("std.variables").safe_id(kind, name)` 安全探测。
- **`effects.add` 可选表字段**：`body_part`（`GameId<body_part>`，省略按默认部位处理）、`intensity`（整数，默认 `0`，走原生默认层数与叠层规则）、`permanent`（默认 `false`）、`force`（跳过免疫检查，默认 `false`）。
- **常用血量与生理接口**：按部位回血用 `characters.heal(ch, bp_id, amount)`（`1..10000`），无视上限直接设血量用 `characters.set_hp(ch, bp_id, hp, native_fallback?)`，造成伤害用 `characters.damage(ch, dmg_type_id, amount, opts?)`，调整耐力/饥渴/疲劳用 `needs.modify(ch, { stamina = 100 })`。
- 详见 [角色与属性](reference/services-characters.md#ccbcharactersapi) · [战斗、怪物与法术](reference/services-combat.md#ccbeffectsapi) · [接口返回值与常见坑](reference/services-contracts.md)。

<a id="give-items-and-inventory"></a>

## 发放物品与背包装备

给玩家发奖励、扣材料或刷地面战利品时，应根据物品去向选择对应的服务接口：

```lua
-- 1) 直接发进角色背包（装不下时自动掉在脚下）并按类型扣除耗材
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end -- 先校验角色句柄合法性

local sensor_id = ccb.services.types.id("item", "my_sensor")
local got = ccb.services.inventory.receive_item(avatar, sensor_id, 1)
if got.ok then -- 确认发放成功后再读取返回的物品快照 value
    ccb.services.message("已发放：" .. got.value.name)
end

-- 检查并消耗 1 个指定物品（不足时返回 ok = false 且不扣部分物品，也不弹缺失窗口）
local cell_id = ccb.services.types.id("item", "battery")
local used = ccb.services.inventory.consume(avatar, cell_id, 1)
```

```lua
-- 2) 在角色所在地图格刷出物品，并检查当前手持与穿戴状态
local snap = ccb.services.creatures.snapshot(avatar)
if snap.ok then
    -- 第 4 个参数 allow_overflow = true 允许本格装满时溢出到邻格（默认 false）
    ccb.services.world.spawn_item(snap.value.position, sensor_id, 1, true)
end

-- wielded 空手时 value 为 nil；is_wearing 仅匹配穿在身上的装备 ID（不含口袋内部）
local wielded = ccb.services.inventory.wielded(avatar)
local pack_id = ccb.services.types.id("item", "backpack")
local has_pack = ccb.services.inventory.is_wearing(avatar, pack_id)
if wielded.ok and wielded.value == nil and has_pack.ok and has_pack.value then
    ccb.services.message("当前空手，且背着背包。")
end
```

- **`inventory.receive_item` 与 `inventory.give`**：`receive_item(ch, item_id, qty, { force_equip = false, container = ... })` 走原生 `i_add_or_drop` 通道，保留默认弹药并在背包满时自动落到脚下（按充能计数的物品 `qty` 即充能数）；`give(ch, item_id, qty, { charges = ..., birthday = ... })` 可定制出厂时间与充能。按物品组发放用 `receive_group` 或 `give_group`。
- **`world.spawn_item` 数量边界**：`quantity` 正整数上限 `1,000,000`；非充能堆叠物品单次最多生成 `100` 个实例，`allow_overflow` 默认为 `false`。
- **`inventory.wielded` 与 `is_wearing`**：`wielded(ch)` 返回 `CcbResult`，空手时 `res.value` 为 `nil`；`is_wearing(ch, item_id)` 仅匹配精确穿戴的 `item_id`（不含手持物品与口袋内容物）。
- **精确实例转移与穿脱**：在地面、容器口袋、载具货舱与角色背包之间搬运特定 `item_handle`，用 `ccb.services.items.transfer(item_handle, src_holder, dst_holder, qty?)`；原子化手持、穿戴或卸下装备用 `ccb.services.equipment.wield / wear / unequip / stow_current_weapon`（容量不足时整步拒绝，绝不吞物品）。
- 详见 [物品、背包与交易](reference/services-items.md#ccbplatforminventoryapi) · [世界、地图与载具](reference/services-world.md#ccbworldapi)。

<a id="state-and-tasks"></a>

## 存档状态与定时任务

普通 Lua 变量在退回主菜单、读档或热重载脚本后都会清空。需要跨存档持久化的数据必须写入 `ccb.state`，跨回合延后执行的逻辑必须交给 `ccb.tasks`：

```lua
local ccb = require("ccb")

-- 世界级存档状态（当前 Mod 独立命名空间）与角色级存档状态（联机每人独立）
local runs = ccb.state.world.get("patrol_runs", 0)
ccb.state.world.set("patrol_runs", runs + 1)
ccb.state.character.set("met_guide", true)

-- 传入 nil 删除键；若要保留键名但存“空值”，传 ccb.services.types.null
ccb.state.character.set("temp_marker", nil)
local keys_page = ccb.state.character.keys(nil, 50) -- 默认每页 20 条，范围 1..200
```

```lua
-- 先在 main.lua 顶层注册命名回调（第 3 个参数 1 为存档载荷版本号）
ccb.runtime.handler("my_pulse_tick", function(task)
    -- 定时器跨多回合或读档后触发时，必须重新检查 actor 句柄是否仍有效
    if task.actor and task.actor:is_valid() then
        ccb.services.needs.modify(task.actor, { stamina = 100 })
    end
end, 1)

-- 在世界就绪后的任意回调里安排 10 回合后执行（scope 设为 "character" 绑定角色存档）
local avatar = ccb.services.handles.avatar()
if avatar:is_valid() then
    local task_id = ccb.tasks.after(10, "my_pulse_tick", { step = 1 }, 1, "character", avatar)
    -- 需要提前终止时（哪怕同一回合尚未派发）：
    ccb.tasks.cancel(task_id)
end
```

- **`ccb.state` 可存类型与红线**：支持数字、布尔值、字符串（`<= 64 KiB`）、绝对地图格坐标 `TripointCoord`（`tripoint_abs_ms`）、`ccb.services.types.null` 与稠密数组（最多 `512` 节点、`8` 层嵌套）；单作用域最多 `1,024` 个键，键名 `1..256` 字节。**严禁存入 `GameHandle`、函数或带空洞的稀疏表**。
- **`ccb.tasks.after` 与 `every` 参数**：`(turns_or_interval, handler_id, payload?, payload_version?, scope?, actor?, participants?)`。`payload_version` 默认 `1`，`scope` 默认 `"world"`（可选 `"character"` 或 `"world"`）。`actor` 与最多 `4` 个命名 `participants` 在存档时自动转为永久实体 UID，到期时重新解析为新鲜 `GameHandle`；若实体处于未加载地图块，自动顺延 `3,600` 回合重试。单 Mod 最多同时挂起 `1,024` 个任务。
- **角色回合队列**：想严格贴合某个角色的行动回合触发，可用 `ccb.tasks.after_character_turn(ch, turns, handler_id, data?)` 或全局去重队列 `ccb.tasks.ensure_avatar_turn(turns, handler_id)`。
- 详见 [状态、任务与界面表现](reference/state-tasks-presentation.md#ccbplatformstate) · [加载顺序与存档规则](lifecycle-and-architecture.md)。

<a id="presentation-and-canvas"></a>

## 弹窗菜单与自绘窗口

`ccb.presentation` 提供回放安全的标准交互弹窗，以及基于原生 ImGui 与图块集的实时自绘小窗口 `canvas`：

```lua
local ccb = require("ccb")

-- 弹出单选菜单：enabled 默认为 true；玩家按 ESC 取消时返回 nil
local choice = ccb.presentation.choose("发现一处密封净水阀，要怎么处理？", {
    { id = "open", label = "拧开阀门", description = "消耗 10 秒放出净水" },
    { id = "leave", label = "暂时不动", enabled = true },
})
-- 二次确认通过后弹出文本输入框（max_length 限制最多 32 个字符）
if choice == "open" and ccb.presentation.confirm("确认立即开启阀门？") then
    local tag = ccb.presentation.input_text("输入巡检备注", { initial = "正常", max_length = 32 })
    ccb.presentation.notice("已记录备注：" .. tostring(tag or ""))
end
```

```lua
-- 打开一个 320x200 逻辑像素的自绘窗口（注意颜色 RGBA 范围必须是 0.0..1.0 浮点数，传 255 会报错！）
ccb.presentation.canvas({ title = "水质示波器", width = 320, height = 200, fps = 60 }, function(ctx)
    -- ctx 仅在当帧回调内有效，按 ESC 时主动关闭画布循环
    if ctx:key_pressed("escape") then ctx:close() return end
    local m = ctx:mouse()
    ctx:rect(0, 0, 320, 200, 0.06, 0.08, 0.11, 1.0) -- 绘制深色背景底板
    ctx:text(12, 14, string.format("光标: %d, %d (%d ms)", m.x, m.y, ctx.elapsed_ms), 1.0, 1.0, 1.0, 1.0)
    if ctx:button("btn_close", "关闭窗口", 12, 48, 96, 28, false) then
        ctx:close()
    end
end)
```

- **标准弹窗细节**：`choose` 选项数组必须稠密、`id`（`1..96` 字节）在同菜单内唯一、`enabled` 默认 `true`，用户按取消时返回 `nil`；若给选项附带地图标记 `position`（`tripoint_abs_ms`），则菜单中**每一项**都必须同时提供 `position`。`input_text` 支持 `initial`、`description`、`width`（`0..240`，默认 `0`）、`max_length`（`1..32768`）、`only_digits`；另有 `notice_any_key`、`notice_large`、`notice_top` 与播放本 Mod 内部音频的 `play_sound(rel_path, volume?)`（音量 `0..128`，默认 `100`）。
- **`canvas` 参数与常见踩坑**：
  - `options` 默认值：`width = 960`、`height = 720`（范围 `1..2048` 逻辑像素，自动等比缩放适配屏幕）、`fps = 60`（`15..120`）、`allow_quit = true`（设为 `false` 时回调内必须自己画关闭按钮）、`music`（Mod 目录内相对音频路径，关闭窗口自动恢复原背景乐）。
  - **颜色范围红线**：`ctx:rect(x, y, w, h, r, g, b, a)` 与 `ctx:text(x, y, str, r, g, b, a)` 的 `r, g, b, a` **必须是 `0.0` 到 `1.0` 之间的浮点数**，传 `255` 会直接抛参数越界错误！
  - **单帧限制与生命周期**：每帧最多绘制 `4,096` 个图元，画布不推进游戏回合，禁止嵌套打开第二个 `canvas`，且严禁把 `ctx` 保存到帧回调外部复用；无图形渲染器（如 `ccb_headless`）时 `canvas` 直接返回 `false` 且不执行回调。
- 需要让玩家在地图上选格子或方向时，请用 `ccb.services.targeting.choose_map_square / choose_adjacent / choose_direction`，详见 [战斗、怪物与法术](reference/services-combat.md#ccbtargetingapi) 与 [状态、任务与界面表现](reference/state-tasks-presentation.md#platformcanvascontext)。

<a id="native-hooks-and-std"></a>

## 事件监听与扩展钩子

CCB 提供两层事件机制：用 `ccb.runtime.on` / `ccb.runtime.hook` 订阅引擎原生生命周期与同步玩法钩子；用 `require("ccb_hooks")` 定义跨 Mod 可覆盖、可包装（`wrap`）的自定义业务钩子。

```lua
local ccb = require("ccb")

-- 1) 订阅生命周期事件（world_ready 在世界加载完毕后触发，new_game 仅新开档为 true）
ccb.runtime.handler("on_ready_greet", function(payload)
    if payload and payload.new_game then
        ccb.services.message("新世界初始化完成！")
    end
end, 1)
ccb.runtime.on("world_ready", "on_ready_greet")

-- 2) 订阅引擎同步玩法钩子（priority 默认 0，数值越大越先执行）
ccb.runtime.handler("after_craft", function(payload)
    ccb.services.diagnostic("合成事件触发")
end, 1)
ccb.runtime.hook("on_craft_result", "after_craft", { priority = 10 })
```

```lua
-- 3) 用 ccb_hooks 定义允许其他 Mod 包装或重写的业务钩子（ID 前缀须匹配本 Mod）
local ccb = require("ccb")
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:purifier.activate",
    kind = "action", -- "action" | "query" | "event"
    params = { actor = "character?" },
    run = function(p)
        ccb.services.message("净水模块已激活！")
    end,
}

hooks.wrap("my_mod:purifier.activate", function(next_fn, p)
    return next_fn(p) -- 可在调用原逻辑前后追加效果
end)
-- 待 hooks_frozen / world_ready 之后即可调用或定时派发：
-- hooks.call("my_mod:purifier.activate", { actor = avatar }, { optional = true })
```

- **`ccb.runtime.on` 常用事件名**：`hooks_frozen`、`character_ready`（含 `payload.actors.character` 与 `payload.new_character`）、`world_ready`（含 `payload.new_game`）、`character_conditions_changed`、`before_save`、`after_save`、`avatar_death`（传复制坐标与 ID，无活体句柄）、`shutdown`，以及 `game:character_gains_effect`、`game:befor_installs_cbm`（返回 `false` 可拦截手术）等原生事件流。
- **`ccb_hooks` 阶段铁律**：`hooks.define`、`override`、`wrap`、`on` 只能在 Mod 加载期（`hooks_frozen` 之前）调用；`hooks.call`、`query`、`emit`、`schedule`、`provider_info` 只能在 `hooks_frozen` 之后调用。注意 `action` 钩子的 `when` 仅用于只读预览检查（`hooks.query`），调用 `hooks.call` 时**不会**自动根据 `when` 短路跳过 `run`。
- **内置纯 Lua 标准辅助库**：`require("std.table")`（浅拷贝、合并、判空）、`require("std.math")`（数值夹逼、切比雪夫距离 `rl_dist`、日出日落回合差）、`require("std.variables")`（`safe_id`、全局/角色变量与坐标读写）、`require("std.task_migrations")`（旧档定时任务迁移与静默退役）。
- 全部 62 个引擎钩子载荷见 [游戏事件与钩子字典](hooks-reference.md) · [事件回调与数据](reference/runtime-and-events.md) · [跨 Mod 钩子 SDK](reference/native-hooks.md)。

<a id="dialogue"></a>

## 对话节点与动态台词

固定分支与原生条件对话推荐写在 `*.data.lua` 中（使用 `ccb.content.define_dialogue_topic`）；需要运行任意 Lua 代码实时拼接台词、计算自定义奖励或向原版 NPC 注入新选项时，在 `main.lua` 中使用 `ccb.dialogue`：

```lua
-- content/dialogue.data.lua：静态声明式对话，直接使用 text() 包装可翻译台词
local ccb = require("ccb")

ccb.content.define_dialogue_topic {
    id = "TALK_MY_GUIDE",
    line = ccb.content.text("你好，净水站今天一切正常。需要看哪份简报？"),
    replies = {
        { text = ccb.content.text("查看周边水源"), success = { topic = "TALK_MY_GUIDE_WATER" } },
        -- TALK_DONE 为引擎内置的结束对话话题 ID
        { text = ccb.content.text("先忙别的，再见"), success = { topic = "TALK_DONE" } },
    },
}
```

```lua
-- main.lua：在加载期注册动态 Lua 台词与回复动作（replace_built_in_responses 默认为 true）
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "TALK_MY_GUIDE_WATER",
    dynamic_line = function(ctx)
        -- 动态回调内调用 translate + format 实时拼接当前回合数
        return ccb.services.format(
            ccb.services.translate("当前是第 %1$s 回合，滤芯状态良好。"),
            { tostring(ccb.services.turn()) }
        )
    end,
    responses = {
        -- 附带 text_translation = {} 让静态选项走 gettext 翻译；on_action 为可写阶段
        { text = "收下备用滤芯", text_translation = {}, topic = "TALK_DONE",
          on_action = function(ctx)
              ctx:grant_item_to_speaker(ccb.services.types.id("item", "my_sensor"))
          end },
    },
}
```

- **`register_topic` 与 `extend_topic` 规则**：只能在 `main.lua` 启动加载期调用（`world_ready` 后调用会报错），且同一 `id` 不能与底层 `ccb.runtime.dialogue_topic` 重复注册。`register_topic` 的 `replace_built_in_responses` 默认为 `true`；若只想给原版话题（如 `"TALK_EVAC_MERCHANT"`）插入几条新回复而不覆盖原选项，请调用 `ccb.dialogue.extend_topic { id = "...", insert_before_standard_exits = true, responses = { ... } }`。
- **翻译与上下文读写边界**：`register_topic` 中的静态字符串默认按字面原文显示，只有显式附上 `dynamic_line_translation = {}` 或 `text_translation = {}`（可填 `{ context = "..." }`）才会走原生延迟翻译；动态函数内请对各片段调用 `ccb.services.translate` 再拼接。回调收到的 `PlatformDialogueContext`（`ctx`）仅在当次回调内有效，`start_trade()`、`grant_item_to_speaker(...)`、`succeed_selected_mission()` 等写操作只能在可写的 `on_action` / `on_enter` 阶段调用。
- 详见 [NPC 对话系统](reference/dialogue.md) · [静态对话与界面组件参考](reference/declarative-dialogue.md) · [NPC、派系与任务](reference/services-npcs.md)。

<a id="cli-and-tooling"></a>

## 脚手架与无界面测试

开发期间无需反复点开图形客户端，仓库内置脚手架、LuaLS 静态类型检查器与 `ccb_headless` 无界面运行器可覆盖创建、补全与回归测试全流程：

```sh
# 1. 生成带 VS Code / LuaLS 智能补全的完整示例骨架（默认 minimal，可选 complete）
python3 tools/create_lua_mod.py /path/to/my_mod --template complete

# 2. 为已有 Mod 注入 .luarc.json 与 .ccb-sdk 类型声明并运行 LuaLS 静态检查
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod

# 3. 无界面验证 Mod 加载、跑 20 回合确定性模拟、导出全部已注册钩子清单
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --list-hooks --json
```

- **编辑器 SDK 说明**：`create_lua_mod.py`（可加 `--no-editor` 跳过补全文件）与 `mod_sdk.py init` 生成的 `.luarc.json` 和 `.ccb-sdk/` 仅供编辑器推导 `require("ccb")` 类型，引擎运行时完全忽略它们；游戏版本升级后可用 `mod_sdk.py compare /path/to/my_mod --declarations ...` 对比 API 声明变更。
- **离线检查存档与游戏内热调试**：不启动游戏排查存档状态时，运行 `python3 tools/lua_api/inspect_state.py` 查看 `lua_platform_world.json` 或角色状态文件；在游戏内调试时，可通过 **调试菜单 → 游戏 → 重新加载 Lua Mod 脚本** 热重载未改动静态数据的 `main.lua` 逻辑，或在 **调试菜单 → 控制台 → Lua** 中选定已加载的 Mod 实时执行测试代码并用 `return` 查看结果。
- 完整排错流程见 [调试、测试与排错教程](../../../mods/debugging-and-testing.md)。
