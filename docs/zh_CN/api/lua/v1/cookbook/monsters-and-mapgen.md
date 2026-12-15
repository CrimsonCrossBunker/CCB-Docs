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
source_fingerprint: 626cb16a9001bea5d5098d38d6b7797b20274694fedbf5928fe388c6f50cb139
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 562c0a33c04779dd3d65a65178be4f5d32a67677134b91685d0d31b37570698e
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/monsters_and_ai.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/content/monsters_and_ai.lua
- path: data/mods/Lua_First_Example/content/environment_and_emissions.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/content/environment_and_emissions.lua
- path: data/mods/dda/exodii_crash_mapgen.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/exodii_crash_mapgen.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.monsters-and-mapgen%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.monsters-and-mapgen%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook：怪物、特殊攻击、物品组、Mapgen 与脚本刷怪

本指南覆盖自定义怪物及其行为树、物品组非破坏性扩展、程序化 Mapgen 生成器与运行时脚本刷怪。

---

## 1. 自定义怪物、特殊攻击、AI 行为树与物品组扩展

使用 `ccb.content` 定义 `MonsterFaction`、`Species`、`MonsterAttack`（绑定命名策略）、`Behavior`（`:when` 与 `:score`）、`ItemGroup` 与 `Monster`；若要向**原生或其他 Mod 已有的物品组**追加掉落条目，必须使用 `ccb.content.extend_item_group`（纯条目补丁，保留已有内容与回滚边界）：

```lua
local ccb = require("ccb")
local content = ccb.content

content.add(content.Species { id = "CB_SYNTH_GUARD" })

local fac = content.MonsterFaction {
    id = "cb_fac_sentry",
    base = "passive_machine",
}
fac:attitude("neutral", "human")
content.add(fac)

ccb.runtime.handler("cb_sentry_pulse", function(payload)
    if payload.target and payload.target:is_valid() then
        ccb.services.message("The sentry emits a warning pulse.")
        return true
    end
    return false
end, 1)

local atk = content.MonsterAttack {
    id = "cb_atk_sentry_pulse",
    cooldown = 5,
}
atk:policy("cb_sentry_pulse")
content.add(atk)

ccb.runtime.handler("cb_sentry_should_patrol", function()
    return true
end, 1)

local patrol = content.Behavior {
    id = "cb_bhv_sentry_patrol",
    goal = "patrol",
}
patrol:when("cb_sentry_should_patrol", "nearby", false)
content.add(patrol)

-- 新建自定义掉落物品组
local drops = content.ItemGroup {
    id = "cb_ig_sentry_drops",
    kind = "collection",
}
drops:item("scrap", 70)
drops:item("battery", 40)
content.add(drops)

-- 非破坏性向原生物品组追加物品条目
local patch_group = content.ItemGroup {
    id = "electronics",
    kind = "distribution",
}
patch_group:item("battery", 15)
content.extend_item_group(patch_group)

local mon = content.Monster {
    id = "cb_mon_sentry_unit",
    name = content.text("cleanwater sentry"),
    plural_name = "cleanwater sentries",
    description = content.text("An autonomous patrol drone with a warning pulse."),
    symbol = "d",
    color = "c_cyan",
    default_faction = "cb_fac_sentry",
    death_drops = "cb_ig_sentry_drops",
    hp = 45,
    speed = 100,
    aggression = 0,
    morale = 100,
}
mon:material("steel", 2)
mon:species("CB_SYNTH_GUARD")
mon:flag("SEES")
mon:flag("ELECTRONIC")
mon:attack("cb_atk_sentry_pulse", 5)
mon:goal("cb_bhv_sentry_patrol")
content.add(mon)
```

---

## 2. 嵌套 Mapgen、程序化生成与事务化更新

### 方式 A：`add_nested_mapgen` / `add_update_mapgen`（加载期蓝图）

在 `main.lua` 中使用 `MapgenPatch` 构建可复用建筑块：

```lua
local ccb = require("ccb")

ccb.content.add_nested_mapgen {
    id = "cb_nest_relay_pad",
    size = 4,
    build = function(layout)
        layout:erase_before_terrain()
        for x = 0, 3 do
            for y = 0, 3 do
                layout:terrain(x, y, "t_metal_floor")
            end
        end
        layout:furniture(1, 1, "f_console_broken")
        layout:place_item_group("cb_ig_sentry_drops", 2, 2, { chance = 100, repetitions = 1 })
    end,
}
```

### 方式 B：`ccb.services.mapgen.on_generate` / `on_postprocess`

在运行时注册 OMT 生成或后处理回调（接收 `{ context = ScriptMapgenContext }`）。回调内部处于子地图事务中：可以设置地形/家具、投放物品组，并通过 `context:queue_zone` / `context:queue_npc`（每次最多各 128 条）在地图提交后发布全局区域与静态 NPC：

```lua
local ccb = require("ccb")

ccb.runtime.handler("cb_mapgen_outpost_hook", function(payload)
    local ctx = payload.context
    if not ctx or not ctx:valid() then
        return
    end
    ctx:set_terrain_id(12, 12, "t_metal_floor")
    ctx:set_furniture_id(12, 13, "f_table")
    ctx:place_item_group(12, 13, 12, 13, "cb_ig_sentry_drops", 100, "")
    ctx:queue_zone(10, 10, 14, 14, "LOOT_UNSORTED", "your_followers", "Relay Depot", "")
end, 1)

ccb.services.mapgen.on_postprocess("cb_mapgen_outpost_hook", {
    terrain_ids = { "field" },
    z_min = 0,
    z_max = 0,
})
```

若要在游戏进行中触发注册好的 `update_mapgen`，先获取 `OvermapTileToken` 与 `MapgenUpdateToken`，再通过 `ccb.services.mapgen.apply(target, update)` 执行严格事务化应用（碰撞时取消并回滚）或 `schedule_update` 定时执行。

---

## 3. 脚本刷怪与 NPC 放置（`ccb.services.spawns`）

在事件、物品或定时任务回调中使用 `ccb.services.spawns` 安全生成实体，并检查返回 `CcbResult`：

```lua
local ccb = require("ccb")
local services = ccb.services

ccb.runtime.handler("cb_spawn_patrol_squad", function()
    local avatar = services.handles.avatar()
    local snap = services.creatures.snapshot(avatar)
    if not snap.ok or not snap.value then
        return
    end
    local pos = snap.value.position

    -- 在附近 2..6 格室外空地生成 2 只哨兵
    local pop = services.spawns.population(
        services.types.id("monster", "cb_mon_sentry_unit"),
        pos,
        {
            count = 2,
            min_radius = 2,
            max_radius = 6,
            outdoor_only = true,
            friendly = true,
            lifespan = services.time.duration(120, "turn"),
        }
    )
    if pop.ok and pop.value then
        services.message("Deployed sentries: " .. tostring(pop.value.spawned))
    end
end, 1)
```

单个怪物定点放置使用 `services.spawns.monster(monster_type, position, radius, upgrade)`；从模板生成单个 NPC 使用 `services.spawns.npc(template_id, position, { unique_id = ... })`。
