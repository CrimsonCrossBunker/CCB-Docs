---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.cookbook.cdda-eoc-migration
title: Cookbook：CDDA JSON + EOC 迁入 CCB Lua 速查表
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
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/main.lua
- data/mods/Lua_First_Example/runtime/nano_tonic.lua
source_symbols:
- ModDefinition
- EffectType
- define_item
source_queries:
- CcbCharactersApi
- CcbPlatformTasks
source_fingerprint: 31556be73f79c777955939afb586e2ddbc3929679c2c2eda48c39e80b74c6baf
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 001b893a9413463a14bab563f0aec555feffdf4839f13469fdebeabc75cf9b1a
prerequisites:
- api.lua.platform-v1.overview
depends_on:
- json.overview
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cookbook/cdda-eoc-migration/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cookbook/cdda-eoc-migration/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/main.lua
- path: data/mods/Lua_First_Example/runtime/nano_tonic.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/mods/Lua_First_Example/runtime/nano_tonic.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.cookbook.cdda-eoc-migration%29%3A+&body=Document+ID%3A+api.lua.platform-v1.cookbook.cdda-eoc-migration%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Cookbook：CDDA JSON + EOC 到 CCB Lua Platform v1 迁移速查表

CCB 引擎已 **100% 移除 `effect_on_condition`（EOC）**。任何从上游 CDDA 移植或重构的 Mod，都需要将原本写在 `effect_on_condition`、`use_action` 与静态 JSON 里的逻辑改写为 **CCB Lua Platform v1** 原生 Lua 代码。

---

## 1. 一眼对照表（CDDA JSON + EOC vs. CCB Lua Platform v1）

| 上游 CDDA 概念 / 写法 | CCB Lua Platform v1 等价方案 | 说明 |
| --- | --- | --- |
| `modinfo.json` | 根目录 `main.lua` + 可选 `mod.lua` (`ccb.ModDefinition`) | 目录即 Mod，无需 JSON Manifest |
| `type: "TOOL"` / `"GENERIC"` / `"ARMOR"` JSON | `ccb.content.Item { ... }` 或 `ccb.content.define_item { ... }` | `main.lua` 用 Builder；`*.data.lua` 用 `define_item` |
| `use_action` / `iuse` / `effect_on_condition` 激活 | `item:on_use("handler_id", label)` + `ccb.runtime.handler` | 回调接收 `ItemUseContext` |
| `eoc_type: "EVENT"` / `required_event` | `ccb.runtime.on("game:<event>", "handler_id")` 或 `ccb.runtime.hook(...)` | 使用原生事件总线与受检同步钩子 |
| `eoc_type: "RECURRING"` / `run_eoc_with_beta` + `time_in_future` | `ccb.tasks.after(...)` / `ccb.tasks.every(...)` | 持久任务自动跨存档恢复并重解析 `task.actor` |
| `u_val` / `npc_val` / `global_val` | `ccb.state.character` / `ccb.state.world`（或 `ccb.services.variables`） | `ccb.state` 按 Mod 隔离且支持显式 `services.types.null` 与稠密数组 |
| `condition` / `u_has_effect` / `u_has_trait` / `u_has_items` | 原生 Lua `if` + `ccb.services.effects.has` / `mutations.has` / `inventory.has_items` | 用普通 Lua 控制流取代嵌套 JSON 条件树 |
| `u_add_effect` / `u_consume_item` / `u_spawn_monster` | `ccb.services.effects.add` / `inventory.consume` / `spawns.monster` | 返回结构化 `CcbResult` (`ok`, `value`, `error`) |
| `math` 表达式数组 | 普通 Lua 数学表达式与 `math.*` / `ccb.services.random` | 无需字符串公式解析器 |
| `foreach`（遍历物品组/怪物/角色） | 普通 Lua `for` 循环遍历 `ccb.services.*` 分页快照 | 支持明确边界与早退 |
| `type: "talk_topic"` 内嵌 EOC 效果 | `ccb.dialogue.register_topic` / `extend_topic` | 类型化 `condition`、`on_action` 与 `PlatformDialogueContext` |
| `type: "item_group"` 修改原生物品组 | `ccb.content.extend_item_group(patch)` | 非破坏性条目追加与候选回滚 |
| 旧版 Lua v5 `game.*` 全局表 | `local ccb = require("ccb")` | 唯一受支持的运行时入口 |

---

## 2. 实战改写前后对比

### 移植前：上游 CDDA `JSON + EOC` 写法（CCB 中已无效）

```json
[
  {
    "type": "TOOL",
    "id": "purifier_badge",
    "name": "purifier badge",
    "use_action": {
      "type": "effect_on_condition",
      "effect_on_conditions": [ "EOC_PURIFIER_PULSE" ]
    }
  },
  {
    "type": "effect_on_condition",
    "id": "EOC_PURIFIER_PULSE",
    "condition": { "and": [ { "u_has_item": "battery" }, { "not": { "u_has_effect": "purified_aura" } } ] },
    "effect": [
      { "u_consume_item": "battery", "count": 1 },
      { "u_add_effect": "purified_aura", "duration": "60 s" },
      { "run_eocs": [ "EOC_PURIFIER_FOLLOWUP" ], "time_in_future": "10 s" }
    ]
  }
]
```

### 移植后：CCB `Lua Platform v1` 原生写法（`main.lua`）

```lua
local ccb = require("ccb")
local content = ccb.content
local services = ccb.services

-- 1. 静态内容定义（EffectType + Item）
content.add(content.EffectType {
    id = "purified_aura",
    name = "Purified Aura",
    description = "Protected by active purification pulses.",
    maximum_intensity = 1,
})

local badge = content.Item {
    id = "purifier_badge",
    name = content.text("purifier badge"),
    description = content.text("Consumes a battery to emit a purifying aura."),
    symbol = "*",
}
badge:mass_grams(50)
badge:volume_ml(30)
badge:on_use("use_purifier_badge", content.text("Activate purifier badge"))
content.add(badge)

-- 2. 用普通 Lua 替代 EOC condition + effect + time_in_future
ccb.runtime.handler("use_purifier_badge", function(context)
    local actor = context.character
    if not actor or not actor:is_valid() then
        return 0
    end
    local eff_id = services.types.id("effect", "purified_aura")
    local has_eff = services.effects.has(actor, eff_id)
    if has_eff.ok and has_eff.value then
        context:message("Purified aura is already active.")
        return 0
    end
    local consumed = services.inventory.consume(actor, services.types.id("item", "battery"), 1)
    if not consumed.ok then
        context:message("Requires 1 battery.")
        return 0
    end
    services.effects.add(actor, eff_id, services.time.duration(60, "turn"))
    ccb.tasks.after(10, "purifier_followup", { step = 1 }, 1, "character", actor)
    context:message("Purifier badge activated.")
    return 0
end, 1)

ccb.runtime.handler("purifier_followup", function(task)
    local actor = task.actor
    if not actor or not actor:is_valid() then
        return
    end
    services.characters.adjust(actor, { sleepiness = -5 })
end, 1)
```

---

## 3. 迁移常见陷阱与避坑

1. **不要试图寻找“通用 JSON/EOC 加载器”**：`ccb.content` 是强类型 Lua Builder/Registrar，不会透传旧 JSON 键树或 `effect_on_condition`。
2. **显式检查 `CcbResult.ok`**：EOC 往往静默跳过失败步骤，而 CCB 原生服务通过 `result.ok` 明确返回状态，需要由 Lua 代码决定如何处理 `not result.ok`。
3. **区分玩家与 NPC 参与者**：不要依赖隐式全局玩家；在物品激活中取 `context.character`，在任务中取 `task.actor`，在对话中取 `context:speaker()` / `context:interlocutor()`。
4. **查阅自动化 7 卷参考**：迁移任何条件或效果前，直接查阅[领域服务 API 参考](../reference/services.md)或 `data/lua/types/ccb_platform_v1.d.lua` 确认精确参数与返回结构。
