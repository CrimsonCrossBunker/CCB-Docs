---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-contracts
title: 领域服务校准、返回值与 Stage E 说明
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
source_fingerprint: 2988821ba996cc39d6d7e1135868650bddad4cd2e123a59858a03dee562b4ac7
authority: api-contract
verified_commit: 6fcb4dc9389451a22f23a1322134ce9b4a416300
verified_at: '2026-12-16'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: dd444132b0635c4135aa8d3b5566f7644e858fa5e2d0e96bbf21c04dd42bdb00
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/6fcb4dc9389451a22f23a1322134ce9b4a416300
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/reference/ccb_platform_api_v1_coverage.schema.json
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/data/lua/reference/ccb_platform_api_v1_coverage.schema.json
- path: tools/lua_api/platform_api_reflection.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/tools/lua_api/platform_api_reflection.py
- path: tools/lua_api/check_luals_declarations.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/tools/lua_api/check_luals_declarations.py
- path: tests/lua_platform_luals_reflection_test.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/tests/lua_platform_luals_reflection_test.cpp
- path: src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/npcs/npcs_dialogue_ui.cpp
- path: src/scripting/lua_platform/creatures/creatures_combat.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/creatures/creatures_combat.cpp
- path: src/scripting/lua_platform/creatures/creatures_queries.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/creatures/creatures_queries.cpp
- path: src/scripting/lua_platform/lua_platform_variables.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/lua_platform_variables.cpp
- path: src/scripting/lua_platform/lua_platform_dialogue.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/6fcb4dc9389451a22f23a1322134ce9b4a416300/src/scripting/lua_platform/lua_platform_dialogue.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.reference.services-contracts%29%3A+&body=Document+ID%3A+api.lua.v1.reference.services-contracts%0ALanguage%3A+zh_CN%0AVerified+commit%3A+6fcb4dc9389451a22f23a1322134ce9b4a416300%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 领域服务校准、返回值与 Stage E 说明

本文档说明 Lua-first Platform v1（`require("ccb")`）完成全量双源反射校准后的各服务返回值约定（直接返回表/值 vs 返回带 `ok = true/false` 的 `CcbResult`）、补全后的 `Options` / `Snapshot` 结构、Stage E 句柄与对话接口变更，以及永久化的方法级反射门禁。

> **自动生成文档同步说明**：当 `data/lua/reference/ccb_platform_native_inventory.json`、`ccb_platform_api_v1.json` 与 `ccb_platform_api_v1_coverage.json` 重新生成后，需在 `CCB-Docs` 中重新运行 `scripts/generate_lua_platform_v1_reference.py`，以将全部 **1,494** 个类、**2,098** 个函数与 **183** 个 C++ 内置接口入口（**411** 个源码文件）同步到自动生成的 `reference/{entrypoint-and-core,content,runtime-and-events,services,dialogue,state-tasks-presentation,class-index}.md` 分卷与 [游戏事件与钩子字典](../hooks-reference.md)。

## 1. 双源方法级反射对齐门禁

`data/lua/types/ccb_platform_v1.d.lua` 现已在**函数与成员粒度**上同时与 C++ 注册源码和实机 Lua VM 双向校验：

- **静态 C++ ↔ LuaLS 门禁**（`tools/lua_api/platform_api_reflection.py`，由 `tools/lua_api/check_platform_coverage.py` 与 `data/lua/reference/ccb_platform_api_v1_coverage.schema.json` 强制执行）：
  - 强制要求 **0** 个遗漏的 `ccb.*` 表函数、**0** 个幽灵 `ccb.*` 表函数、**0** 个遗漏的 `sol2` 用户类型成员、**0** 个幽灵用户类型成员、**0** 个未映射的 C++ `.set_function` 注册（覆盖全部 `1,392 / 1,392` 个表函数与 `183` 个导出根下的 `1,178 / 1,178` 个非元方法成员）。
- **`return ccb` 尾部声明锁**（`tools/lua_api/check_luals_declarations.py`）：
  - 强制要求声明文件仅包含一个 `return ccb` 语句，并拒绝任何出现在 `return ccb` 之后的 `---@...` 声明或代码。
- **实机 Lua VM Catch2 反射测试**（`tests/lua_platform_luals_reflection_test.cpp`，标签 `[lua][platform][luals][reflection]`）：
  - 启动真实的运行时模式（`mod_source_type::mod`）与有序内容加载模式（`install_ordered_data_api`）Platform v1 Lua VM，递归遍历所有活体 `ccb.*` 表与 `sol2` 用户类型元表（含隐藏注册的 `PlatformDialogueContext`、`PlatformCanvasContext` 与 `ModDefinition`），断言与 `ccb_platform_v1.d.lua` 达到 100% 一致。

## 2. 返回值约定：`CcbResult` vs 直接返回值

并非所有 `ccb.services.*` 接口都会用 `{ ok = true, value = ... }` 包装成功结果，调用时须严格遵循下列分类：

### A. 成功返回列表表、仅出错时返回 `CcbResult` 的查询

以下三个依赖活体句柄的查询接口在句柄合法时直接返回**裸表**，**仅在**句柄失效/过期/子类型错误或地图不可用时返回 `{ ok = false, error = { code, message } }`：

| 接口 | 成功返回值（裸表） | 失败返回值 |
| --- | --- | --- |
| `services.creatures.nearby(observer, options?)` | `CcbCreatureNearbyPage`（`items`、`total`、`returned`、`offset`、`radius`、`limit`、`kind`、`attitude`、`origin`、`visible_only`、`include_avatar`、`include_hallucinations`、`has_more`、`truncated`） | `CcbResult`（`ok = false`、`error`） |
| `services.characters.nearby(observer, options?)` | `CcbCharacterNearbyPage`（同上分页与过滤元数据） | `CcbResult`（`ok = false`、`error`） |
| `services.creatures.visible_monsters(observer, direction)` | `CcbVisibleMonsterSummary`（`direction`、`count`、`type_count`、`present`、`dangerous`） | `CcbResult`（`ok = false`、`error`） |

```lua
local page = ccb.services.creatures.nearby(avatar, {
    radius = 12,
    kind = "monster",
    attitude = "hostile",
    visible_only = true,
})
-- 必须判断 `page.ok == false`，切勿写成 `if page.ok then ...`！
if page.ok == false then
    return
end
for _, entry in ipairs(page.items) do
    -- entry.handle, entry.snapshot
end
```

### B. 纯裸值目录、值类型与世界查询接口

以下接口直接返回脱离态表、数组或标量，从不包裹 `CcbResult`：

| 类别 | 裸值返回接口 |
| --- | --- |
| **NPC 与载具原型目录** | `services.npcs.classes(options?)`（`CcbNpcClassPage`）、`services.npcs.class(id)`（`CcbNpcClassSnapshot`）、`services.vehicles.definitions(options?)`（`CcbVehicleDefinitionPage`）、`services.vehicles.definition(id)`（`CcbVehicleDefinitionSnapshot`） |
| **其他定义目录** | `achievements.{definitions, definition}`、`addictions.{definitions, definition}`、`bionics.{definitions, definition}`、`martial_arts.{definitions, definition, technique_definitions}`、`mutations.{definitions, definition}`、`proficiencies.{definitions, definition, categories, category}`、`skills.{definitions, definition}`、`spells.{definitions, definition}`、`statistics.{definitions, definition, transformations, event_types}`、`vitamins.{definitions, definition}`、`spawns.group_members` |
| **限额与环境快照** | `recipes.limits()`、`requirements.limits()`、`overmap.limits()`、`time.{snapshot, calendar, limits}`、`constants.snapshot()`、`safety.snapshot()`、`messages.recent(limit?)`、`mods.{active, is_active}`、`options.get(name)` |
| **世界与大地图查询** | `world.{bounds, dimension, has_line_of_sight, tile_has_flag, light_level, field_strength, region, items_nearby, vehicles}`、`overmap.{search, matches, is_camp, is_camp_start, is_in_city}` |
| **值类型、注册表与交互辅助** | `coords.*`、`enums.*`、`serde.*`、`units.*`、`random.real`、`registry.{kinds, get, list, revision, monster_default_faction}`、`registry.definitions.{kinds, describe, exists, get, list, revision}`、`sound.{play, play_ambient, channels}`、`targeting.*` |

### C. 返回 `CcbResult` 的变更与实体服务

活体实体句柄变更与状态查询返回 `CcbResult`（`{ ok = true, value = ... }` 或 `{ ok = false, error = { code, message } }`）。以下原本标注为 `any` 或缺少返回标注的方法已全部修正为 `CcbResult`：

- `services.activities`：`clear_backlog`、`dismount`、`drop_nonfavorite_items`、`read`、`resume`、`socialize`、`start_training`、`suspend`、`target_practice`、`wait_for_npc`。
- `services.gameplay.environment.clear_saved_dimension(dimension)`。
- `services.npcs`：`stop_temporary_following`、`make_neutral`、`start_fleeing`、`start_mugging`、`join_player`、`leave_player`、`set_guarding`、`become_hostile`、`warn_player_departure`、`clear_stolen_item_claim`、`destinations`、`plan_travel`、`set_goal`、`lead_to`、`set_guard_position`、`companion_state`、`set_companion_role`、`open_companion_missions`、`offer_item`、`open_control_menu`、`take_control`。
- `services.overmap`：`closest(origin, options?)`、`closest_city(origin, known?)`、`random(origin, options?)`。

## 3. 新校准的服务与方法清单

### 补全的 10 个 `ccb.services` 子服务

| 子服务 | 类型 | 导出函数与常量 |
| --- | --- | --- |
| `services.addictions` | `CcbAddictionsApi` | `definitions`、`definition`、`list`、`get`、`expose`、`remove`、`set`、`run_effect` |
| `services.constants` | `CcbConstantsApi` | `snapshot` |
| `services.enums` | `CcbEnumsApi` | `value`、`kinds`、`describe`、`values`、`has` |
| `services.followers` | `CcbFollowersApi` | `list`、`add`、`remove` |
| `services.mods` | `CcbModsApi` | `is_active`、`active` |
| `services.options` | `CcbOptionsApi` | `get` |
| `services.safety` | `CcbSafetyApi` | `snapshot` |
| `services.serde` | `CcbSerdeApi` | `encode`、`decode`、`types` + 常量 `format`、`version`、`max_bytes`、`max_depth`、`max_nodes`、`max_table_entries` |
| `services.statistics` | `CcbStatisticsApi` | `definitions`、`definition`、`values`、`value`、`transformations`、`transformation`、`event_types`、`event`、`scores`、`score` |
| `services.units` | `CcbUnitsApi` | `new`、`kinds`、`units` |

### 既有命名空间补全的函数与常量

| 表路径 | 新增校准函数与常量 |
| --- | --- |
| `ccb.content` | `edit_martial_art`、`edit_technique` |
| `services.achievements` | `definitions`、`definition`、`list`、`get`、`set_enabled`、`report`、`reset` |
| `services.bionics` | `definitions`、`list`、`get`、`install`、`remove`、`set_power`、`activate`、`deactivate`、`configure`、`quote_limb_repairs`、`repair_limbs` |
| `services.characters` | `by_id`、`count_nearby`、`can_see_location`、`armor`、`coverage`、`limb_score`、`set_attributes`、`modify_attributes`、`set_kill_xp`、`modify_kill_xp`、`choose_body_part`、`set_faction_relationship`、`is_alive`、`is_underwater`、`has_part_temp`、`set_movement_mode` |
| `services.coords` | 常量 `max_range_points` + `point`、`tripoint`、`kinds`、`project_remain`、`project_combine`、`line`、`rectangle`、`box`、全部 18 个 `point_<kind>` 与补齐的 14 个 `tripoint_<kind>` 构造器 |
| `services.effects` | `list`、`adjust_intensity`、`update` |
| `services.martial_arts` | `definitions`、`definition`、`technique_definitions`、`list`、`get`、`remove`、`select`、`set_hands_free`、`trigger` |
| `services.messages` | `recent` |
| `services.monsters` | `modify_disposition`、`set_summon`、`count_species_nearby`、`count_groups_nearby` |
| `services.mutations` | `definition`、`list`、`get`、`set_variant` |
| `services.needs` | `modify`、`set_calories`、`get_gut_calories`、`set_gut_calories`、`modify_gut_calories`、`get_gut_vitamin`、`set_gut_vitamin`、`modify_gut_vitamin`、`daily_calories`、`morale`、`add_morale`、`remove_morale`、`clear_morale`、`modify_sleep`、`reset_sleep`、`set_health` |
| `services.overmap` | `limits`、`search`、`closest`、`closest_city`、`random`、`matches`、`is_camp`、`is_camp_start`、`is_in_city` |
| `services.proficiencies` | `definitions`、`categories`、`category`、`list`、`grant`、`remove`、`set_progress` |
| `services.random` | `real` |
| `services.recipes` / `requirements` | `limits` |
| `services.registry` / `registry.definitions` | `kinds`、`revision`（`registry`）；`kinds`、`describe`、`exists`、`revision`（`registry.definitions`） |
| `services.relocation` | `local_at`、`clear_dimension` |
| `services.skills` | `definitions`、`definition`、`list`、`set_training`、`practice` |
| `services.sound` | `play`、`play_ambient`、`channels` |
| `services.spawns` | `group_members`、`monster_configured`、`monster_from_group`、`hallucination` |
| `services.spells` | `definitions`、`definition`、`list`、`knows`、`can_learn`、`learn`、`gain_experience`、`gain_levels`、`level_adjustment`、`set_level_adjustment`、`school_level_adjustment`、`set_school_level_adjustment`、`set_mana`、`modify_mana`、`set_casting_ignore`、`set_favorite`、`queue_cast` |
| `services.targeting` | `choose_adjacent`、`choose_direction`、`look_around`、`choose_overmap_point`、`choose_area`、`choose_adjacent_for_action`、`choose_adjacent_where` |
| `services.time` | `snapshot`、`calendar`、`limits`、`set_now`、`advance`、`reschedule` |
| `services.vitamins` | `definition`、`list`、`get`、`set`、`modify`、`reset_daily` |
| `services.world` | `bounds`、`dimension`、`has_line_of_sight`、`tile_has_flag`、`light_level`、`field_strength`、`region`、`items_nearby`、`vehicles`、`transform_line`、`emit`、`spawn_item_group`、`spawn_item_in_container`、`remove_item` |

### 用户类型成员校准

- **`ZoneToken.personal`**（`boolean`）：补齐缺失的只读属性，指示区域是否为角色随身个人区域。
- **`PointCoord.xy`**：移除幽灵声明（`xy()` 仅绑定在三维 `TripointCoord` 上，二维 `PointCoord` 不提供该方法）。
- **`GameHandle.kind` 与 `GameHandle.subtype`**：新增 `'computer'`，对应原生 `game_handle_kind::computer`（`talker_furniture` 计算机终端）。

## 4. Stage E 签名与句柄更新

1. **`services.npcs.open_dialogue(target, speaker, topic?)`**：
   - `target: GameHandle | CcbDialogueParticipant` — 现支持 NPC `GameHandle`、可对话怪物 `GameHandle`，以及计算机 `GameHandle` 或带隐藏 `__ccb_handle` 元表的 `talker_furniture` 计算机参与方快照表。
   - `topic?: string` — 现为可选参数；省略时自动打开目标默认的 `chat_topics`。返回值仍为 `CcbResult<CcbNpcDialogueResult>`。
2. **`services.npcs.open_control_menu(avatar?)`**：
   - `avatar?: GameHandle` — 现为可选参数；省略时（如 `avatar_death` 继任回调中）自动回退到当前主控 `primary_avatar()`；若显式传入非玩家角色句柄则依然失败封闭返回 `wrong_subtype`。返回 `CcbResult<CcbNpcControlMenuResult>`（含 `changed`、`speaker_id_before`、`speaker_id_after`、`handles_invalidated`）。
3. **`services.characters.knockback(creature, options?)`**：
   - `creature: GameHandle` — 已泛化为通过 `handle.resolve_creature(...)` 解析**任意活体 `Creature`**（同时支持 `Character` 与 `monster`）。
   - `options?: CcbCharacterKnockbackOptions`（`force?: integer`、`stun?: integer`、`dam_mult?: integer`、`target?: TripointCoord`、`direction?: TripointCoord`）。
4. **`services.variables.*`（`get`、`get_string`、`get_number`、`get_tripoint`、`set`、`remove`、`copy`、`resolve`、`set_resolved`）**：
   - 统一接受 `GameHandle | CcbDialogueParticipant`（生物、物品、载具以及 `talker_furniture` 计算机终端表），不再抛出 `expected game_handle, got table`。
5. **`PlatformDialogueContext`**：
   - 新增 `PlatformDialogueContext:set_interlocutor_variable_string(key: string, value: string)`（仅在可写 `on_action` 回调中可用，与 `set_speaker_variable_string` 对称，支持 NPC、怪物与 `talker_furniture` 计算机）。
   - 对 `sample_technique`、`grant_item_to_speaker`、`purchase_pet`、`gendered_text`、`speaker_variable_string` 与 `interlocutor_variable_string` 增加 `has_alpha` / `has_beta` 守卫（无对方参与方时安全返回 `nil`，不再触发 `debugmsg` 或误读发言方变量）。

## 5. 补全的 Options 与 Snapshot 结构

- **`CcbCreatureNearbyOptions` / `CcbCharacterNearbyOptions`**：`offset?`、`limit?`、`radius?`、`visible_only?`、`include_avatar?`、`include_hallucinations?`、`kind?`（`'any'|'character'|'avatar'|'npc'|'monster'`）、`attitude?`（`'any'|'hostile'`）、`origin?`（`TripointCoord`）。
- **`CcbCreatureSnapshot`**：补齐 `hallucination`、`hp_percent`、`moves`、`pain`、`speed`、`power_rating`、`speed_rating`、`ranged_target_size`、`underwater`、`on_ground`、`digging`、`warm`、`has_weapon`、`effect_count`、`type_id`、`friendly?`、`friendly_value?`、`anger?`、`morale?`、`difficulty?`、`grab_strength?`、`size_index?`、`vision_range?`。
- **`CcbCharacterSnapshot` 及其子快照**：补齐 `CcbCharacterSensesSnapshot`、`CcbCharacterMovementSnapshot`、`CcbCharacterNpcStateSnapshot`、`CcbCharacterCombatSnapshot`、`CcbCharacterEnvironmentSnapshot`、`CcbCharacterNeedsSnapshot`、`CcbCharacterCarryingSnapshot` 及 `services.characters.snapshot` 与快速世界角色快照的全部字段。
- **`CcbEffectSnapshot`**：补齐 `removes_effects: CcbEffectRelatedIdPage`。
- **`CcbVehicleSnapshot`**：补齐 `power`、`owner?`、`old_owner?`、`unloaded_mass`、`friendly_passengers`、`hostile_passengers`。
- **战斗选项类型**：新增定义 `CcbCharacterAttackOptions`、`CcbCharacterKnockbackOptions`、`CcbCharacterExplosionOptions` 与 `CcbLuaValue`。
