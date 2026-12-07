---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.active-items-buffs-and-tasks
title: Cookbook：主动道具、增益效果、突变、CBM、法术与定时任务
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
- data/mods/Lua_First_Example/content/magic_and_spells.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
- data/mods/Lua_First_Example/runtime/tasks_and_state.lua
- data/mods/dda/bionics.lua
- data/mods/dda/mutations.lua
source_symbols:
- on_use
- lua_impact
- EffectType
- define_spell
source_queries:
- ccb.tasks
- CcbPlatformContent.Bionic
- define_mutation
source_fingerprint: 4b559ef7548b144ec9eebce675962f6f18ac8873b8bd2a8f5fe283400845c80a
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 980326d04941479791f9387ba2cb2653444742a56569a617a0e07c4bff3dcf2e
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/active-items-buffs-and-tasks/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/active-items-buffs-and-tasks/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/content/magic_and_spells.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/content/magic_and_spells.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/runtime/nano_tonic.lua
- path: data/mods/Lua_First_Example/runtime/tasks_and_state.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/runtime/tasks_and_state.lua
- path: data/mods/dda/bionics.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/bionics.lua
- path: data/mods/dda/mutations.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/dda/mutations.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.active-items-buffs-and-tasks%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.active-items-buffs-and-tasks%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook：主动物品、Buff、突变、CBM、法术与持久任务

在 CCB 中，传统 `iuse` 硬编码与 `effect_on_condition`（EOC）延时/循环均已由 **Lua Platform v1** 原生对象与服务替代：通过 `ItemDefinition:on_use`、`EffectType`、`Mutation`、`Bionic`、`Spell` 与 `ccb.tasks` 即可组合全部游戏效果，并天然支持保存与读档恢复。

---

## 1. 主动物品（`on_use`）+ Buff（`EffectType`）+ 持久任务（`ccb.tasks`）

参考 `data/mods/Lua_First_Example/runtime/nano_tonic.lua` 的生产级闭环设计：激活物品后施加原生 Buff 并消耗材料，再利用 `ccb.tasks.after` 调度分阶段脉冲恢复（注意 payload 只存标量与稳定参数，通过 `actor` 参数绑定当前角色）：

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

-- 1) 内容定义：效果类型与主动物品
content.add(content.EffectType {
    id = "cb_stim_surge",
    name = "Stimulant Surge",
    description = "Periodic stamina recovery pulses.",
    maximum_intensity = 1,
})

local injector = content.Item {
    id = "cb_stim_injector",
    name = content.text("stim injector"),
    description = content.text("Restores stamina in three pulses over 30 turns."),
    symbol = "!",
}
injector:mass_grams(80)
injector:volume_ml(50)
injector:material("glass", 1)
injector:on_use("cb_use_stim_injector", content.text("Inject stimulant"))
content.add(injector)

-- 2) 激活处理函数（接收 ItemUseContext）
ccb.runtime.handler("cb_use_stim_injector", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then
        return 0
    end
    local now = services.time.now().turn
    local ready_at = ccb.state.character.get("cb_stim_ready_turn", 0)
    if ready_at > now then
        context:message("Injector cooling down.")
        return 0
    end
    ccb.state.character.set("cb_stim_ready_turn", now + 60)

    local eff_id = services.types.id("effect", "cb_stim_surge")
    services.effects.add(actor, eff_id, services.time.duration(31, "turn"), { intensity = 1 })
    ccb.tasks.after(10, "cb_task_stim_pulse", { remaining = 3 }, 1, "character", actor)
    context:message("Stimulant surge started.")
    return 0
end, 1)

-- 3) 跨存档脉冲任务（接收 PlatformTaskPayload）
ccb.runtime.handler("cb_task_stim_pulse", function(task)
    local actor = task.actor
    if not actor or not actor:is_valid() then
        return
    end
    local res = services.needs.set(actor, { stamina = 10000 })
    if not res.ok then
        return
    end
    local left = (task.payload and task.payload.remaining or 1) - 1
    if left > 0 then
        ccb.tasks.after(10, "cb_task_stim_pulse", { remaining = left }, 1, "character", actor)
    else
        services.effects.remove(actor, services.types.id("effect", "cb_stim_surge"))
    end
end, 1)
```

> **持久任务要点**：`ccb.tasks.after` 第 6 个参数 `actor` 只在内部持久化稳定 `actor_character_id`，读档后引擎重新解析为全新 `task.actor` 句柄传入回调；如果任务需要定期执行，可使用 `ccb.tasks.every(interval_turns, handler_id, payload, version, scope, actor)` 并在需要时调用 `ccb.tasks.cancel(task_id)`。

---

## 2. 突变（`Mutation` & `MutationCategory`）与激活回调

`MutationDefinitionOptions` 原生支持 `on_activate` 与 `on_deactivate` 命名回调（配合 `active = true` 和 `activation_stays_on`），运行时由 `ccb.services.mutations` 管理授予、移除、替换与激活状态：

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

content.add(content.MutationCategory {
    id = "CB_CYBER_CAT",
    name = "Cybernetic Resonance",
    mutagen_message = "Your nervous system hums with conductive clarity.",
    memorial_message = "Adapted to cybernetic resonance.",
    skip_consistency_test = true,
})

ccb.runtime.handler("cb_on_optic_activate", function(payload)
    if payload.character and payload.character:is_valid() then
        services.characters.add_msg_if_player(
            payload.character,
            "Optic resonance enabled for %s.",
            payload.mutation.value
        )
    end
end, 1)

content.add(content.Mutation {
    id = "CB_OPTIC_FILTER",
    name = content.text("Optic Filter"),
    description = content.text("Active optical polarization trait."),
    active = true,
    activation_stays_on = true,
    on_activate = "cb_on_optic_activate",
    category = { "CB_CYBER_CAT" },
})
```

---

## 3. 仿生插件 CBM（`Bionic` & `ccb.services.bionics`）

用 `ccb.content.Bionic` 定义 CBM 占用部位、功耗（单位毫焦 `millijoules`）与标志位，运行时用 `ccb.services.bionics` 检查能量与装卸：

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

content.add(content.Bionic {
    id = "cb_bio_micro_capacitor",
    name = content.text("Micro Capacitor"),
    description = content.text("Stores emergency bionic power in the torso."),
    activation_energy_millijoules = 50000,
    flags = { "BIONIC_TOGGLED", "BIONIC_NPC_USABLE" },
    occupied_bodyparts = {
        { bodypart = "torso", slots = 4 },
    },
})

ccb.runtime.handler("cb_check_bionic_status", function(payload)
    local actor = payload.character
    if not actor or not actor:is_valid() then
        return
    end
    local sum = services.bionics.summary(actor)
    if sum.ok and sum.value then
        local power_mj = sum.value.power:value("millijoule")
        services.messages.add("Bionic power (mJ): " .. tostring(power_mj), "info")
    end
end, 1)
```

---

## 4. 原生法术（`MagicType` & `Spell` & `lua_impact`）

法术使用 `ccb.content.MagicType` 配置能量来源与升级/失败策略，使用 `ccb.content.Spell` 声明射程、形状与 `lua_impact` 命中回调，并可通过 `ccb.services.characters.cast_spell` 从任意 Lua 逻辑施放：

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

content.add(content.MagicType {
    id = "cb_magic_resonant",
    energy = "mana",
    energy_color = "c_light_blue",
    cannot_cast_message = "Resonance channel disrupted.",
    failure_cost_fraction = 0.5,
    failure_experience_fraction = 0.25,
})

ccb.runtime.handler("cb_spell_cleanse_impact", function(impact)
    local target = impact.target_creature
    if target and target:is_valid() then
        if target.subtype == "monster" then
            services.monsters.set_friendly(target, true)
        end
    end
end, 1)

local cleanse_spell = content.Spell {
    id = "cb_spell_pacify_pulse",
    name = content.text("Pacify Pulse"),
    description = content.text("Calms a targeted creature on impact."),
    valid_targets = { "hostile" },
    magic_type = "cb_magic_resonant",
    difficulty = 1,
    min_range = 6,
    max_range = 6,
    base_casting_time = 100,
    shape = "blast",
}
cleanse_spell:lua_impact("cb_spell_cleanse_impact")
content.add(cleanse_spell)
```
