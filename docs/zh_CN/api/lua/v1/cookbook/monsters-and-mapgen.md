---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.monsters-and-mapgen
title: Cookbook：怪物、特殊攻击、掉落组与地图生成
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
- data/mods/Lua_First_Example/content/monsters_and_ai.lua
- data/mods/Lua_First_Example/content/environment_and_emissions.lua
- data/mods/dda/exodii_crash_mapgen.lua
source_symbols:
- define_monster
- define_monster_attack
- extend_item_group
- add_nested_mapgen
source_queries:
- on_postprocess
- spawns
- ScriptMapgenContext
source_fingerprint: 1794317f08f3005114749f31945c7b5eade3ac144f73234adc8d05796c9a94f8
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 6999ce0bd12ec931c8232f250404feae418614a4ae0486987807f80b3d9f820e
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/monsters-and-mapgen/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/monsters-and-mapgen/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/monsters_and_ai.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/monsters_and_ai.lua
- path: data/mods/Lua_First_Example/content/environment_and_emissions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/content/environment_and_emissions.lua
- path: data/mods/dda/exodii_crash_mapgen.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/dda/exodii_crash_mapgen.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.monsters-and-mapgen%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.monsters-and-mapgen%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 怪物、特殊攻击、掉落组与地图生成（实战手册）

在 CCB 中，你可以一步步用 Lua 拼出新怪物、自定义它的特殊技能和 AI 决策、安全往原版掉落组里加物品，还能在生成地图时摆房间、刷怪和放 NPC。

下面把这些事拆成 **6 个互不打架的小场景**，每个例子都短小好读，随抄随改。

---

## 1. 创建物种、阵营与怪物原型

怪物通常挂在一个“物种（`Species`）”和一个“阵营（`MonsterFaction`）”下。先建好这两项，再把它们填进 `content.Monster { ... }`：

```lua
local ccb = require("ccb")
local content = ccb.content

content.add(content.Species { id = "MY_SYNTH_GUARD" })
local fac = content.MonsterFaction { id = "my_fac_sentry", base = "passive_machine" }
fac:attitude("neutral", "human")
content.add(fac)

local mon = content.Monster {
    id = "my_mon_sentry", name = "净水巡逻哨兵", plural_name = "净水巡逻哨兵",
    description = "一台会发出警戒脉冲的自动无人机。",
    symbol = "d", color = "c_cyan", default_faction = "my_fac_sentry",
    hp = 45, speed = 100, aggression = 0, morale = 100,
}
mon:material("steel", 2)
mon:species("MY_SYNTH_GUARD")
mon:flag("SEES")
content.add(mon)
```

### 逐项看懂它

- **`MonsterFaction`**：`base`（可选）指定默认继承的关系树，不填时默认挂在引擎根阵营下；`:attitude("neutral", "human")` 设置它对人类的态度。
- **`Monster { ... }` 常见默认值**：
  - `id`（必填）：全游戏唯一怪物 ID；`symbol` 必须正好是 **1 个**显示字符。
  - `harvest`（解剖掉落表）：**默认 `"human"`**。
  - `death_corpse_type`（尸体处理）：**默认 `"NORMAL"`**（还可选 `'SPLATTER'`、`'BROKEN'`、`'NO_CORPSE'`）。
  - `grab_strength`（抓取强度）：**默认 `1`**。
  - `aggression`：范围 `-100` 到 `100`；`tracking_distance` 若填写，至少为 `3` 格。

---

## 2. 给怪物加一个 Lua 特殊攻击（`MonsterAttack`）

想让怪物隔几回合放一次自定义技能？先注册一个返回布尔值的回调函数，再绑到 `MonsterAttack` 并挂到怪物上：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_sentry_pulse", function(payload)
    if payload.target and payload.target:is_valid() then
        ccb.services.message("哨兵发出一道警告脉冲！")
        return true
    end
    return false
end, 1)

local atk = ccb.content.MonsterAttack {
    id = "my_atk_sentry_pulse",
    cooldown = 5,
}
atk:policy("my_sentry_pulse")
ccb.content.add(atk)
-- 挂到怪物上：mon:attack("my_atk_sentry_pulse", 5)
```

### 逐项看懂它

- **`cooldown`（数字，可选）**：默认冷却回合数，必须是非负有限数，**不填默认 `1` 回合**。
- **`:policy(handler_id)`**：回调函数返回 `true` 表示本次特殊攻击成功发动并进入冷却，返回 `false` 表示跳过。

---

## 3. 给怪物写一条简单的 AI 行为条件（`Behavior`）

`Behavior` 用来决定怪物什么时候执行某个目标（如巡逻 `patrol`），你可以用 `:when(...)` 绑一个纯判断回调：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_should_patrol", function()
    return true
end, 1)

local patrol = ccb.content.Behavior {
    id = "my_bhv_sentry_patrol",
    goal = "patrol",
}
patrol:when("my_should_patrol", "nearby", false)
ccb.content.add(patrol)
-- 挂到怪物上：mon:goal("my_bhv_sentry_patrol")
```

### 逐项看懂它

- **`goal` vs `:child(...)`**：叶子节点填 `goal`，分支节点填 `strategy`（如 `"sequential"`、`"fallback"`、`"utility"`）并用 `:child(...)` 挂子节点，**两者不能混用**。
- **`:when(handler_id, scope, default_bool)`**：把“是否启用这条行为”交给 Lua 判断函数动态决定。

---

## 4. 新建掉落组 vs 安全给原版掉落组加东西

给自己的新怪物做掉落表时用 `content.add`；想往**原版或其他 Mod 已有的掉落组**里加东西时，**必须**用 `content.extend_item_group`——它只追加新条目，不会覆盖掉别人的掉落。

```lua
local ccb = require("ccb")
local content = ccb.content

-- 1) 新建自己的掉落组（kind 可选 "collection" 或 "distribution"）
local drops = content.ItemGroup { id = "my_ig_sentry_drops", kind = "collection" }
drops:item("scrap", 70)
drops:item("battery", 40)
content.add(drops)
-- 绑定到怪物选项：death_drops = "my_ig_sentry_drops"

-- 2) 安全往原版 "electronics" 掉落组追加一条电池
local patch = content.ItemGroup { id = "electronics", kind = "distribution" }
patch:item("battery", 15)
content.extend_item_group(patch)
```

### 逐项看懂它

- **`kind`**：`"collection"` 表示表里每一项独立按概率掉落；`"distribution"` 表示按权重抽选。
- **其他常用选项**：`with_ammo` / `with_magazine`（0–100 概率）、`container`（装在哪个容器里）、`sealed`（容器是否密封，**默认 `true`**）、`overflow`（`'none'` / `'spill'` / `'discard'`）。

---

## 5. 地图生成：拼小块建筑与后处理改图

### 5.1 用 `add_nested_mapgen` 拼一块可复用小建筑

在 `main.lua` 里可以定义一个正方形蓝图（例如 4×4 格），供其他地图生成规则引用放置：

```lua
local ccb = require("ccb")

ccb.content.add_nested_mapgen {
    id = "my_nest_relay_pad",
    size = 4,
    build = function(layout)
        layout:erase_before_terrain()
        for x = 0, 3 do
            for y = 0, 3 do
                layout:terrain(x, y, "t_metal_floor")
            end
        end
        layout:furniture(1, 1, "f_console_broken")
        layout:place_item_group("my_ig_sentry_drops", 2, 2, { chance = 100, repetitions = 1 })
    end,
}
```

### 5.2 用 `services.mapgen.on_postprocess` 在大地图区块生成后补细节

回调会在地图区块提交前的安全编辑窗口里运行；如果想顺便生成区域或静态 NPC，调用 `queue_zone` / `queue_npc`（**每次回调最多各排队 128 条**），引擎会在地图落盘完成后统一添加：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mapgen_outpost", function(payload)
    local ctx = payload.context
    if not ctx or not ctx:valid() then return end
    ctx:set_terrain_id(12, 12, "t_metal_floor")
    ctx:set_furniture_id(12, 13, "f_table")
    ctx:place_item_group(12, 13, 12, 13, "my_ig_sentry_drops", 100, "")
    ctx:queue_zone(10, 10, 14, 14, "LOOT_UNSORTED", "your_followers", "中继站仓库", "")
end, 1)

ccb.services.mapgen.on_postprocess("my_mapgen_outpost", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

- **`ctx:valid()`**：修改地形前先确认上下文仍然有效。
- **游戏进行中局部改图**：若要在运行途中应用 `add_update_mapgen` 注册的更新，先取 `OvermapTileToken` 和 `MapgenUpdateToken`，再用 `ccb.services.mapgen.apply(target, update)` 安全执行（遇到冲突会自动取消并回滚）。

---

## 6. 在脚本里安全刷怪与放置 NPC（`services.spawns`）

想在事件、道具或任务里临时刷出一小队哨兵，使用 `services.spawns.population`，并记得检查返回结果的 `ok`：

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("my_spawn_squad", function()
    local snap = services.creatures.snapshot(services.handles.avatar())
    if not snap.ok or not snap.value then return end
    local mon_id = services.types.id("monster", "my_mon_sentry")
    local pop = services.spawns.population(mon_id, snap.value.position, {
        count = 2, min_radius = 2, max_radius = 6,
        outdoor_only = true, friendly = true,
        lifespan = services.time.duration(120, "turn"),
    })
    if pop.ok and pop.value then
        services.message("已部署哨兵数量：" .. tostring(pop.value.spawned))
    end
end, 1)
```

### 逐项看懂 `spawns.population` 默认值

- **`monster_type`（必填）**：传 `GameId<monster>` 刷同一种怪物，也可传 `GameId<monster_group>` 每次随机抽取。
- **`count`**（默认 `1`）：尝试生成的数量；地面被挡住不会报错。
- **`hallucinations`**（默认 `0`）：尝试生成幻觉怪物的数量。
- **`min_radius` / `max_radius`**：默认 **`1` / `10`**（范围 `0..60`，`max_radius` 不能小于 `min_radius`）。
- **`outdoor_only` / `indoor_only`**：互斥，默认都不限制。
- **`temporary_drop_items`**：限时召唤怪死亡是否掉物品/尸体，**默认 `false`**。
- **单个放置**：单只怪物用 `services.spawns.monster(type, pos, radius, upgrade)`；从模板放一个 NPC 用 `services.spawns.npc(template_id, pos, { unique_id = ... })`。

> **继续查参数与下一步**：地图与刷怪服务完整签名见 [领域服务 API 字典](../reference/services.md)；下一步学习 NPC 对话、阵营与任务：[NPC 对话树、阵营、营地与任务](dialogue-and-missions.md)。
