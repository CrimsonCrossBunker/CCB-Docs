---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-contracts
title: ccb.services 返回值与常见踩坑指南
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
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/reference/ccb_platform_api_v1_coverage.schema.json
- tools/lua_api/platform_api_reflection.py
- tools/lua_api/check_luals_declarations.py
- tests/lua_platform_luals_reflection_test.cpp
- src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
- src/scripting/lua_platform/creatures/creatures_combat.cpp
- src/scripting/lua_platform/creatures/creatures_queries.cpp
- src/scripting/lua_platform/lua_platform_variables.cpp
- src/scripting/lua_platform/lua_platform_dialogue.cpp
source_symbols:
- monster_configured
- open_dialogue
- knockback
source_queries:
- CcbCreatureSnapshot
- CcbCreatureNearbyOptions
source_fingerprint: d74cb1de9a82eb87d428d10660a65d5ac1e30965e0d7f5f754409caad26b82a9
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 5e8e729c42cad5abb5586c733415bcb3322882fb717e9849874224ea24324625
prerequisites:
- api.lua.platform-v1.overview
- api.lua.v1.reference.services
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-contracts/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-contracts/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/reference/services-contracts/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/reference/services-contracts/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/reference/ccb_platform_api_v1_coverage.schema.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/reference/ccb_platform_api_v1_coverage.schema.json
- path: tools/lua_api/platform_api_reflection.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/platform_api_reflection.py
- path: tools/lua_api/check_luals_declarations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/check_luals_declarations.py
- path: tests/lua_platform_luals_reflection_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tests/lua_platform_luals_reflection_test.cpp
- path: src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
- path: src/scripting/lua_platform/creatures/creatures_combat.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/creatures/creatures_combat.cpp
- path: src/scripting/lua_platform/creatures/creatures_queries.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/creatures/creatures_queries.cpp
- path: src/scripting/lua_platform/lua_platform_variables.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_variables.cpp
- path: src/scripting/lua_platform/lua_platform_dialogue.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/lua_platform_dialogue.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-contracts%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-contracts%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# `ccb.services` 返回值与常见踩坑指南

调用 `ccb.services.*` 时最容易踩的一个坑是：**不是每个函数成功时都会包一层 `{ ok = true, value = ... }`**。记住下面 3 种返回模式，写判断时就不会出错。

---

## 1. 三种返回值写法一眼看懂

### 模式 1：改状态或查实体 — 必须检查 `res.ok`

绝大多数修改游戏状态或读取活体对象的方法返回结果表 `{ ok = true, value = ... }`（失败时 `{ ok = false, error = { code, message } }`）：

```lua
local res = ccb.services.characters.snapshot(avatar)
if not res.ok then
    ccb.services.message("读取失败：" .. res.error.message)
    return
end
local name = res.value.name
```

### 模式 2：周围查询（`nearby` / `visible_monsters`）— 只在失败时带 `ok == false`

这 3 个查询成功时**直接返回结果表**，只有句柄失效或地图不可用时才返回 `{ ok = false, error = ... }`。**千万别写 `if page.ok then`！**

```lua
local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
if page.ok == false then
    return
end
for _, entry in ipairs(page.items) do
    -- entry.handle, entry.snapshot
end
```

### 模式 3：纯只读目录与工具 — 直接返回普通表或值

查原型定义、配置、限额和坐标计算时，直接拿到表、数组或标量，**没有 `.ok` 字段**：

```lua
local limits = ccb.services.recipes.limits()
local def = ccb.services.spells.definition("my_spell")
local active = ccb.services.mods.is_active("dda")
```

---

## 2. 哪些接口属于哪一类？

### A. 成功返回裸表、仅失败时 `ok == false`（3 个）

| 接口 | 成功返回 | 失败返回 |
| --- | --- | --- |
| `services.creatures.nearby(observer, options?)` | `CcbCreatureNearbyPage`（`items`、`total`、`returned`、`offset`、`radius`、`limit`、`kind`、`attitude`、`origin`、`visible_only`、`include_avatar`、`include_hallucinations`、`has_more`、`truncated`） | `{ ok = false, error }` |
| `services.characters.nearby(observer, options?)` | `CcbCharacterNearbyPage`（同上分页与过滤字段） | `{ ok = false, error }` |
| `services.creatures.visible_monsters(observer, direction)` | `CcbVisibleMonsterSummary`（`direction`、`count`、`type_count`、`present`、`dangerous`） | `{ ok = false, error }` |

### B. 直接返回普通表或值（无 `.ok`）

| 类别 | 接口 |
| --- | --- |
| **NPC 与载具原型** | `services.npcs.{classes, class}`、`services.vehicles.{definitions, definition}` |
| **其他内容目录** | `achievements.{definitions, definition}`、`addictions.{definitions, definition}`、`bionics.{definitions, definition}`、`martial_arts.{definitions, definition, technique_definitions}`、`mutations.{definitions, definition}`、`proficiencies.{definitions, definition, categories, category}`、`skills.{definitions, definition}`、`spells.{definitions, definition}`、`statistics.{definitions, definition, transformations, event_types}`、`vitamins.{definitions, definition}`、`spawns.group_members` |
| **限额与环境快照** | `recipes.limits()`、`requirements.limits()`、`overmap.limits()`、`time.{snapshot, calendar, limits}`、`constants.snapshot()`、`safety.snapshot()`、`messages.recent(limit?)`、`mods.{active, is_active}`、`options.get(name)` |
| **世界与大地图查询** | `world.{bounds, dimension, has_line_of_sight, tile_has_flag, light_level, field_strength, region, items_nearby, vehicles}`、`overmap.{search, matches, is_camp, is_camp_start, is_in_city}` |
| **值类型、注册表与交互** | `coords.*`、`enums.*`、`serde.*`、`units.*`、`random.real`、`registry.{kinds, get, list, revision, monster_default_faction}`、`registry.definitions.{kinds, describe, exists, get, list, revision}`、`sound.{play, play_ambient, channels}`、`targeting.*` |

### C. 返回 `{ ok, value, error }` 的常见变更接口

除各实体通用接口外，以下接口的返回类型均已统一修正为明确的结果表：

- `services.activities`：`clear_backlog`、`dismount`、`drop_nonfavorite_items`、`read`、`resume`、`socialize`、`start_training`、`suspend`、`target_practice`、`wait_for_npc`。
- `services.gameplay.environment.clear_saved_dimension(dimension)`。
- `services.npcs`：`stop_temporary_following`、`make_neutral`、`start_fleeing`、`start_mugging`、`join_player`、`leave_player`、`set_guarding`、`become_hostile`、`warn_player_departure`、`clear_stolen_item_claim`、`destinations`、`plan_travel`、`set_goal`、`lead_to`、`set_guard_position`、`companion_state`、`set_companion_role`、`open_companion_missions`、`offer_item`、`open_control_menu`、`take_control`。
- `services.overmap`：`closest(origin, options?)`、`closest_city(origin, known?)`、`random(origin, options?)`。

---

## 3. 容易踩坑的签名与类型细节

1. **`services.npcs.open_dialogue(target, speaker, topic?)`**
   - `target` 可以是 NPC 句柄、可对话怪物句柄，或计算机终端（句柄或参与方表）。
   - `topic` 可省略，省略时打开目标默认 `chat_topics`。返回值仍需检查 `.ok`。
2. **`services.npcs.open_control_menu(avatar?)`**
   - `avatar` 可省略（例如主角死亡后的继任回调里），会自动回退到当前主控角色；如果显式传入非玩家角色句柄，会返回 `wrong_subtype` 错误。
3. **`services.characters.knockback(creature, options?)`**
   - 现在同时支持 `Character` 和 `monster`（任何活体生物句柄）。
   - `options` 可填 `force`、`stun`、`dam_mult`、`target`、`direction`。
4. **`services.variables.*`（`get`、`get_string`、`get_number`、`get_tripoint`、`set`、`remove`、`copy`、`resolve`、`set_resolved`）**
   - 直接接受 `GameHandle` 或计算机参与方表，不再报 `expected game_handle, got table`。
5. **`PlatformDialogueContext:set_interlocutor_variable_string(key, value)`**
   - 仅可在可写 `on_action` 回调内调用，支持 NPC、怪物和计算机终端；对话没有对方参与方（`has_interlocutor() == false`）时，读对方变量会安全返回 `nil`。
6. **常用用户类型细节**
   - `ZoneToken.personal`：只读布尔字段，表示是否为个人区域。
   - `PointCoord.xy` 已移除（只有三维 `TripointCoord` 才有 `:xy()`）。
   - `GameHandle.kind` 与 `subtype` 新增 `'computer'`（代表计算机终端家具）。

---

## 4. 新增校准的服务与结构速览

### 10 个补齐的子服务

| 子服务 | 类型 | 主要方法 / 常量 |
| --- | --- | --- |
| `services.addictions` | `CcbAddictionsApi` | `definitions`、`definition`、`list`、`get`、`expose`、`remove`、`set`、`run_effect` |
| `services.constants` | `CcbConstantsApi` | `snapshot` |
| `services.enums` | `CcbEnumsApi` | `value`、`kinds`、`describe`、`values`、`has` |
| `services.followers` | `CcbFollowersApi` | `list`、`add`、`remove` |
| `services.mods` | `CcbModsApi` | `is_active`、`active` |
| `services.options` | `CcbOptionsApi` | `get` |
| `services.safety` | `CcbSafetyApi` | `snapshot` |
| `services.serde` | `CcbSerdeApi` | `encode`、`decode`、`types` + `format`、`version`、`max_bytes`、`max_depth`、`max_nodes`、`max_table_entries` |
| `services.statistics` | `CcbStatisticsApi` | `definitions`、`definition`、`values`、`value`、`transformations`、`transformation`、`event_types`、`event`、`scores`、`score` |
| `services.units` | `CcbUnitsApi` | `new`、`kinds`、`units` |

### 既有命名空间补齐的关键方法

- **`ccb.content`**：`edit_martial_art`、`edit_technique`
- **`services.characters`**：`by_id`、`count_nearby`、`can_see_location`、`armor`、`coverage`、`limb_score`、`set_attributes`、`modify_attributes`、`set_kill_xp`、`modify_kill_xp`、`choose_body_part`、`set_faction_relationship`、`is_alive`、`is_underwater`、`has_part_temp`、`set_movement_mode`
- **`services.coords`**：`max_range_points`、`point`、`tripoint`、`kinds`、`project_remain`、`project_combine`、`line`、`rectangle`、`box`、全部 18 个 `point_<kind>` 与 14 个 `tripoint_<kind>`
- **`services.bionics` / `spells` / `mutations` / `martial_arts` / `proficiencies` / `skills` / `vitamins` / `achievements`**：完整目录与读写接口（详见 [领域服务字典](./services.md)）
- **`services.world` / `overmap` / `time` / `spawns` / `sound` / `targeting` / `needs` / `effects` / `monsters` / `messages` / `random` / `recipes` / `requirements` / `registry` / `relocation`**：补齐全部过滤选项与快照字段

### 补齐的常用选项与快照类型

- **`CcbCreatureNearbyOptions` / `CcbCharacterNearbyOptions`**：`offset?`、`limit?`、`radius?`、`visible_only?`、`include_avatar?`、`include_hallucinations?`、`kind?`、`attitude?`、`origin?`。
- **`CcbCreatureSnapshot`**：`hallucination`、`hp_percent`、`moves`、`pain`、`speed`、`power_rating`、`speed_rating`、`ranged_target_size`、`underwater`、`on_ground`、`digging`、`warm`、`has_weapon`、`effect_count`、`type_id` 等。
- **`CcbCharacterSnapshot`**（含感官、移动、NPC 状态、战斗、环境、生理需求、负重等子快照）、**`CcbEffectSnapshot.removes_effects`**、**`CcbVehicleSnapshot`**（`power`、`owner?`、`old_owner?`、`unloaded_mass`、`friendly_passengers`、`hostile_passengers`）与战斗选项类型 `CcbCharacter{Attack,Knockback,Explosion}Options`、`CcbLuaValue`。

---

## 附录：自动反射核对与生成文档同步

<details>
<summary>给引擎开发者：展开查看 C++ 与 Lua 声明的自动核对机制</summary>

- **双源静态门禁**：`tools/lua_api/platform_api_reflection.py`（配合 `check_platform_coverage.py` 与 `ccb_platform_api_v1_coverage.schema.json`）强制校验零遗漏、零幽灵函数与零未映射 `.set_function` 注册。
- **声明文件尾部锁**：`tools/lua_api/check_luals_declarations.py` 保证 `data/lua/types/ccb_platform_v1.d.lua` 只有一个 `return ccb` 且尾部无悬挂声明。
- **实机 VM 测试**：`tests/lua_platform_luals_reflection_test.cpp`（`[lua][platform][luals][reflection]`）启动真实运行时与有序加载模式 VM，递归核对活体表与用户类型元表（含隐藏注册的 `PlatformDialogueContext`、`PlatformCanvasContext` 与 `ModDefinition`）。
- **重新生成参考页**：当 `ccb_platform_native_inventory.json`、`ccb_platform_api_v1.json` 或覆盖清单变更后，运行 `scripts/generate_lua_platform_v1_reference.py` 同步 **1,494** 个类、**2,098** 个函数与 **183** 个 C++ 导出入口（跨 **411** 个源码文件）至 `reference/*.md` 与 [原生 Hooks 与事件字典](../hooks-reference.md)。

</details>
