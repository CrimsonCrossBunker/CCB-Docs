---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.reference.services-contracts
title: 接口返回值与常见坑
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
translation_source_fingerprint: b430da18e2db4c7f93170c0d49f1c1cae03e1e4ade9ee85d4cf5dfc1a6d140f0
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

# 接口返回值与常见坑

调用 `ccb.services.*` 下属的 68 个服务子模块时，引擎始终遵循**失败即拒绝（Fail-Closed）**与**脱离态拷贝（Detached Copy）**原则：Lua 永远不会拿到悬空的 C++ 原生指针，也不会在句柄过期后默默改错对象。

为了兼顾安全性与高频空间查询性能，`ccb.services` 共有三类返回值契约、三种有界分页游标、一套基于代数的句柄与领域令牌体系，以及严格区分原点的坐标空间。吃透本页的通用规则，就能在全系接口中零失误编写判断逻辑。

[游戏接口总览](services.md) · [角色与属性](services-characters.md) · [战斗、怪物与法术](services-combat.md) · [物品、背包与交易](services-items.md) · [世界、地图与载具](services-world.md) · [NPC、派系与任务](services-npcs.md) · [时间、弹窗与工具](services-utility.md)

---

## 三类返回值契约

最常见的入门踩坑，是误以为每一个 `ccb.services.*` 函数成功时都会返回 `{ ok = true, value = ... }`。实际上，平台按接口性质严格划分为以下三类：

### 标准结果信封

凡是**修改游戏状态**或**通过活体句柄/令牌读取动态实体**的接口，统一返回 `CcbResult` 表：成功时 `{ ok = true, value = ... }`，失败时 `{ ok = false, error = { code = string, message = string } }`。

```lua
local ccb = require("ccb")
-- 获取当前主控角色的活体代数句柄（GameHandle）
local avatar = ccb.services.handles.avatar()

-- 读取动态实体快照返回标准 CcbResult 信封：必须先核验 res.ok 再访问 res.value
local res = ccb.services.characters.snapshot(avatar)
if not res.ok then
    -- 句柄失效时 res.value 为 nil，通过 res.error.code 与 message 记录诊断日志
    ccb.services.messages.add("读取失败 [" .. res.error.code .. "]：" .. res.error.message, "warning")
    return
end
-- 成功后读取脱离态快照拷贝字段，不会持有任何悬空 C++ 指针
local actor_name = res.value.name
```

- **`res.ok`（`boolean`）**：唯一可信的成功标志；为 `true` 时 `res.value` 存放脱离态快照或结果表，为 `false` 时 `res.value` 为 `nil`。
- **`res.error.code`（`string`）**：稳定的机器可读错误码，适合做条件分支；`res.error.message` 为人类可读诊断文本。常见稳定错误码如下：
    - **运行时或世界世代失效**：`"stale_runtime"`（脚本热重载或运行时已销毁）、`"stale_world"`（重新读档或切换世界）。
    - **实体身份过期**：`"stale_identity"`、`"stale_avatar_identity"`、`"stale_monster_identity"`、`"stale_item"`、`"stale_vehicle"`、`"stale_vehicle_part"`、`"stale_camp"`（对象已死亡、被销毁、进出容器或卸载出气泡）。
    - **句柄种类不匹配**：`"wrong_kind"`（如把物品句柄传给生物接口）、`"wrong_subtype"`（如把怪物句柄传给仅限 `Character` 的接口，或把 NPC 传给仅限主角的接口）、`"wrong_vehicle"`。
    - **状态冲突或不支持的操作**：`"invalid_item"`、`"invalid_camp"`、`"unsupported_vehicle_mutation"`（尝试修改只读载具区域）、`"unsupported_transfer"`（尝试部分拆分带内容物的容器堆叠）。
- **已统一为 `CcbResult` 的常见变更接口族**：
    - `services.activities`：`clear_backlog`、`dismount`、`drop_nonfavorite_items`、`read`、`resume`、`socialize`、`start_training`、`suspend`、`target_practice`、`wait_for_npc`。
    - `services.npcs`：`stop_temporary_following`、`make_neutral`、`start_fleeing`、`start_mugging`、`join_player`、`leave_player`、`set_guarding`、`become_hostile`、`warn_player_departure`、`clear_stolen_item_claim`、`destinations`、`plan_travel`、`set_goal`、`lead_to`、`set_guard_position`、`companion_state`、`set_companion_role`、`open_companion_missions`、`offer_item`、`open_control_menu`、`take_control`。
    - `services.overmap`：`closest(origin, options?)`、`closest_city(origin, known?)`、`random(origin, options?)`（无匹配项时 `res.ok == true` 且 `res.value == nil`）。
    - `services.gameplay.environment.clear_saved_dimension(dimension)`。

### 空间与任务裸表特例

全平台有 **5 个带实体句柄的高频查询接口**采用直接返回数据页表的特例：成功时直接返回裸结果表（此时 `page.ok` 为 `nil`！），仅在观察者/拥有者句柄失效或地图未加载时返回 `{ ok = false, error = ... }`。

**绝对不要对这 5 个接口写 `if page.ok then` 或 `if not page.ok then`，必须写成 `if page.ok == false then`：**

```lua
local ccb = require("ccb")

-- 查询半径 12 格（地图格）内视野可见的敌对怪物，单页最多返回 32 条（上限 256）
local page = ccb.services.creatures.nearby(avatar, {
    radius = 12,
    kind = "monster",
    attitude = "hostile",
    visible_only = true,
    limit = 32,
})
-- 成功时 page.ok 为 nil，因此只能显式判断 page.ok == false 来拦截失效句柄错误
if page.ok == false then
    return
end
for _, entry in ipairs(page.items) do
    -- entry.handle 为当帧有效的活体句柄，entry.snapshot 为脱离态 CcbCreatureSnapshot
end
```

| 特例接口 | 成功时直接返回的表结构 | 失败返回 |
| --- | --- | --- |
| `services.creatures.nearby(observer, options?)` | `CcbCreatureNearbyPage`（`items`、`total`、`returned`、`offset`、`radius`、`limit`、`kind`、`attitude`、`origin`、`visible_only`、`include_avatar`、`include_hallucinations`、`has_more`、`truncated`） | `{ ok = false, error }` |
| `services.characters.nearby(observer, options?)` | `CcbCharacterNearbyPage`（同上分页与过滤回显字段，仅含角色/NPC/主角） | `{ ok = false, error }` |
| `services.creatures.visible_monsters(observer, direction)` | `CcbVisibleMonsterSummary`（`direction`、`count`、`type_count`、`present`、`dangerous`） | `{ ok = false, error }` |
| `services.missions.active(owner, options?)` | `CcbMissionActivePage`（`items`、`total`、`offset`、`limit`、`returned`、`has_more`、`owner`） | `{ ok = false, error }` |
| `services.missions.list(owner, options?)` | `CcbMissionPage`（同上分页字段外加 `status` 过滤回显） | `{ ok = false, error }` |

### 只读目录与纯值接口

读取已加载的静态原型目录、全局限额、配置项以及纯数学/坐标换算工具时，直接返回普通表、数组或标量值，**既没有 `.ok` 包装，也不会返回错误信封**：

```lua
local ccb = require("ccb")

-- 静态原型目录、全局限额与激活 Mod 查询直接返回裸表或布尔值，不含 .ok 包装
local limits = ccb.services.recipes.limits()
-- 原型查询要求传入强类型 GameId<spell>，不可直接传裸字符串
local spell_id = ccb.services.types.id("spell", "my_spell")
local def = ccb.services.spells.definition(spell_id)
local active = ccb.services.mods.is_active("dda")
```

| 类别 | 直接返回裸值的接口范围 |
| --- | --- |
| **内容原型目录** | `npcs.{classes, class}`、`vehicles.{definitions, definition}`、`achievements.{definitions, definition}`、`addictions.{definitions, definition}`、`bionics.{definitions, definition}`、`martial_arts.{definitions, definition, technique_definitions}`、`mutations.{definitions, definition}`、`proficiencies.{definitions, definition, categories, category}`、`skills.{definitions, definition}`、`spells.{definitions, definition}`、`statistics.{definitions, definition, transformations, event_types}`、`vitamins.{definitions, definition}`、`spawns.group_members` |
| **限额与环境快照** | `recipes.limits()`、`requirements.limits()`、`overmap.limits()`、`time.{snapshot, calendar, limits}`、`constants.snapshot()`、`safety.snapshot()`、`messages.recent(limit?)`、`mods.{active, is_active}`、`options.get(name)` |
| **世界与大地图纯查询** | `world.{bounds, dimension, has_line_of_sight, tile_has_flag, light_level, field_strength, region, items_nearby, vehicles}`、`overmap.{search, matches, is_camp, is_camp_start, is_in_city}` |
| **值构造与注册表** | `coords.*`、`enums.*`、`serde.*`、`units.*`、`random.real`、`registry.{kinds, get, list, revision, monster_default_faction}`、`registry.definitions.{kinds, describe, exists, get, list, revision}`、`sound.{play, play_ambient, channels}`、`targeting.*` |

---

## 分页与游标机制

为防止单次 Lua 调用复制成千上万个地图物品或任务导致卡顿，CCB 所有集合查询均强制有界，并按底层存储结构采用三种分页模式。

### 偏移量分页

绝大多数列表查询（如 `creatures.nearby`、`missions.active`、`zones.list`、`factions.list`、`hordes.*`、`vehicles.definitions`）在 `options` 中接受 `offset` 与 `limit`，并在返回页表中提供 `has_more`（或 `truncated`）：

```lua
local ccb = require("ccb")

local offset = 0
local limit = 50 -- 单页条数上限通常为 256，offset 默认从 0 起算
while true do
    -- zones.list 返回标准 CcbResult 信封（若调 creatures.nearby 或 missions.active 则判断 page.ok == false）
    local res = ccb.services.zones.list({ offset = offset, limit = limit })
    if not res.ok then break end
    local page = res.value
    for _, z in ipairs(page.items) do
        -- 处理当前页每条区域快照的 z.token（ZoneToken）、z.name 与 z.kind
    end
    -- has_more 为 false 时说明已读完最后一页
    if not page.has_more then break end
    offset = offset + page.returned
end
```

- **请求参数**：`offset` 默认 `0`（上限通常为 `1,000,000`）；`limit` 单页上限通常为 `256`（`world.points_nearby` 等空间点查询上限为 `1024`）。
- **页表公共字段**：`items`（从 `1` 开始的密集数组）、`total`（分页前总匹配条数）、`offset`、`limit`、`returned`（本页实际返回条数）、`has_more`（是否还有后续页）。

### 字典序键游标

枚举 `ccb.state.world.keys` 或 `ccb.state.character.keys` 时，使用基于排他字节序的键名游标 `after_key` 与返回字段 `next_after`：

```lua
local ccb = require("ccb")

-- 初次扫描传 nil 从字典序首键开始；若遍历中途增删了状态键，须重置为 nil 重新扫描
local cursor = nil
repeat
    -- 单页请求 50 个键名（允许范围 1..200，省略时默认 20）
    local page = ccb.state.world.keys(cursor, 50)
    for _, key in ipairs(page.items) do
        local val = ccb.state.world.get(key)
    end
    -- next_after 为排他字节序游标，读到最后一页时自动变为 nil
    cursor = page.next_after
until cursor == nil
```

- **游标规则**：`after_key` 为排他起点（结果严格大于 `after_key`，即使该键本身不存在也可传入）；单页 `requested_limit` 范围为 `1..200`（默认 `20`）。最后一页的 `page.next_after` 为 `nil`。若在遍历中途增删了状态键，请将游标重置为 `nil` 重新扫描。

### 单次物品遍历游标

由于背包口袋与容器树具有任意嵌套深度，`ccb.services.items.page(holder, options?, continuation?)` 使用不透明的**单次续读游标**（`CcbItemPageContinuation`，同时暴露在 `page.continuation` 和别名 `page.next` 上）：

```lua
local ccb = require("ccb")

-- 指定遍历根容器为主角背包槽位，递归展开最多 8 层嵌套口袋（max_depth 上限 64，page_size 上限 256）
local holder = { kind = "character", character = avatar, slot = "inventory" }
local opts = { page_size = 64, max_depth = 8, recursive = true }
local cursor = nil

repeat
    -- 续读期间 holder 与 opts 必须保持不变，且不得在遍历中途增删容器内物品
    local res = ccb.services.items.page(holder, opts, cursor)
    if not res.ok then break end
    local page = res.value
    for _, entry in ipairs(page.items) do
        -- entry.handle 为活体物品句柄，entry.depth 为嵌套深度，entry.holder 为精确所属容器
    end
    -- continuation 为一次性不透明续读令牌；自然遍历完毕或触发 stale_cursor 时为 nil
    cursor = page.continuation
until cursor == nil
```

- **`holder`（`CcbItemHolder`）必填根容器**：支持 `'character'`（配 `character` 与 `slot = 'inventory'|'worn'|'wielded'`）、`'map_tile'`（配 `tile = MapTileToken`）、`'container_pocket'`（配 `container` 物品句柄与从 `0` 起算的 `pocket_index`）以及 `'vehicle_cargo'`（配 `vehicle` 与稳定的 `part` 部件句柄）。
- **`options` 默认值**：`page_size` 默认 `64`（上限 `256`）；`max_depth` 默认 `8`（上限 `64`）；`recursive` 默认 `true`。
- **游标铁律**：`continuation` 是**一次性消费**的不透明令牌——不可手工伪造、不可重复传入两次，且续读期间 `holder` 与 `options` 必须完全一致、容器不得发生任何物品增删，否则会停下并返回 `stop_reason == "stale_cursor"`。遍历自然结束时 `page.complete == true` 且 `page.continuation == nil`。

---

## 句柄生命周期与令牌

### 实体句柄代数校验

`GameHandle` 是指向游戏世界中活体实体的轻量级代数引用，绝不是固定不变的数据库主键：

```lua
local function inspect_handle(h)
    -- 先用 :is_valid() 快速校验运行时、世界及实体身份代数是否全部有效
    if not h or not h:is_valid() then
        -- 失效时调用 :status() 获取标准 CcbResult，从 error.code 读取精确失效原因
        local st = h and h:status()
        return false, st and st.error and st.error.code or "nil_handle"
    end
    -- 读取脱离态定位快照（切勿将活体 GameHandle 本身跨回合缓存在全局表或存档状态中）
    local loc = h:locator()
    return true, h.kind .. ":" .. h.subtype .. "#" .. tostring(loc.stable_id)
end
```

- **属性与方法全解**：
    - `h.kind`：底层大类，取值为 `'creature'|'item'|'vehicle'|'vehicle_part'|'camp'|'computer'|'none'`（其中 `'computer'` 代表可交互的计算机终端家具）。
    - `h.subtype`：细分提示，取值为 `'avatar'|'character'|'npc'|'monster'|'creature'|'item'|'vehicle'|'vehicle_part'|'camp'|'computer'`。各服务接口在执行时仍会二次核验真实活体子类型。
    - `h.identity_generation`：原生身份代数。当物品被装入口袋/扔到地上、角色死亡、怪物升级替换或区块卸载重载时，代数都会递增，旧句柄随即失效。
    - `h:is_valid()`：快速返回 `boolean`，检查运行时、世界及目标实体代数是否全部有效。
    - `h:status()`：返回 `CcbResult`，失效时可通过 `status.error.code` 获知精确失效原因。
    - `h:locator()`：返回脱离态定位拷贝表 `{ scope, stable_id, owner_generation, position = { x, y, z }, path }`。
- **持久化禁忌**：永远不要把 `GameHandle` 保存在模块级 `local` 表里跨回合复用，也不要塞进 `ccb.state`；需要跨回合跟踪角色或物品时，请通过 `ccb.tasks.after` 的 `actor`/`participants` 或 `require("ccb_hooks").schedule` 交由引擎托管。

### 领域安全令牌类型

除通用 `GameHandle` 外，地图格点、大地图格点、区域、任务、尸潮和交易报价各自拥有绑定了世界与所有权代数的强类型令牌（均支持 `:is_valid()`）：

| 令牌类型 | 获取入口 | 绑定维度与关键失效规则 |
| --- | --- | --- |
| `MapTileToken` | `services.map.tile(abs_ms)` | 绑定当前已加载现实气泡内的绝对格点 `position`；调用 `map.edit` 或 `map.trap_set` 时还须传入 `snapshot.revision` 进行乐观并发核对 |
| `OvermapTileToken` | `services.overmap.tile(abs_omt)` | 绑定绝对大地图地形坐标 `abs_omt` 与运行时/世界代数，支持 `==` 相等比较 |
| `ZoneToken` | `services.zones.{list, at, create}` | 含 `kind`（`'global'\|'personal'\|'vehicle'`）与只读布尔属性 `personal`、`vehicle`；调整个人区域位置须向 `set_position` 传 `relative_start`/`relative_end` 相对坐标；载具区域为只读视图 |
| `MissionToken` | `services.missions.*` | 绑定任务实例 `uid`、`identity_generation` 与世界代数；单靠整数 `uid` 无法在任务替换后恢复令牌 |
| `HordeEntityToken` | `services.hordes.*` | 绑定 `abs_ms` 坐标、`GameId<monster>` 与 4 重世代，追踪大地图活跃尸潮个体 |
| `LegacyHordeToken` | `services.hordes.*` | 绑定 `abs_sm` 子地图坐标与 `GameId<monster_group>`，操作传统怪物群落 |
| `TradeQuoteToken` | `services.trade.quote(...)` | 极严格的单回合交易报价单：同时绑定买卖双方、价格、阵营、欠款、好感代数以及全局物品容器变更代数（`holder_mutation_generation`）和 `expires_turn`；**世界内发生任何物品转移或过期都会立即作废全部未提交报价** |

*(注：`CampBlueprintToken` 是静态配方 `:camp_blueprint` 中声明营地升级能力的纯配置项 `{ id, amount? }`，不是运行期活体令牌。)*

---

## 坐标空间与尺度换算

CCB 绝不允许把意义不明的裸表 `{ x = 10, y = 20, z = 0 }` 直接传给地图或大地图接口，所有空间操作都使用携带原点（`origin`）与尺度（`scale`）标签的 `PointCoord`（二维）和 `TripointCoord`（三维）强类型值。

### 常用坐标系对照

| 坐标系标签 | 构造函数 | 物理尺度与适用场景 |
| --- | --- | --- |
| `abs_ms` | `coords.tripoint_abs_ms(x, y, z)` / `point_abs_ms` | **全局绝对地图格**（`1` 格 = `1` 步）。玩家移动导致现实气泡平移时坐标**绝不漂移**；`services.map.tile`、`services.world.*`、`items.on_map`、存档变量与延时任务均强制使用此坐标系 |
| `bub_ms` | `coords.tripoint_bub_ms(x, y, z)` / `point_bub_ms` | **现实气泡局部地图格**。随玩家跨子地图移动而不断平移，仅限当帧局部气泡换算，切勿写入存档 |
| `abs_sm` / `bub_sm` | `coords.tripoint_abs_sm` / `tripoint_bub_sm` | **子地图坐标**（`1 sm = 12 × 12 ms`），用于传统尸潮（`LegacyHordeToken`）与底层地图块定位 |
| `abs_omt` / `om_omt` | `coords.tripoint_abs_omt` / `tripoint_om_omt` | **大地图地形格**（`1 omt = 2 × 2 sm = 24 × 24 ms`），`services.overmap.*` 以及大地图进出回调统一使用 `abs_omt` |
| `abs_om` / `abs_seg` | `coords.tripoint_abs_om` / `tripoint_abs_seg` | 整张大地图（`180 × 180 omt`）与大地图区块段尺度 |
| `rel_ms` / `rel_omt` | `coords.tripoint_rel_ms` / `tripoint_rel_omt` | **相对偏移向量**，专用于个人区域（`ZoneToken` `kind = "personal"`）起止偏移或相对位移 |

### 坐标构造与投影计算

同一坐标系下的坐标可直接做 `+`、`-`、`*`、`:game_distance` 运算；跨尺度换算使用 `:project_to`、`project_remain` 与 `project_combine`：

```lua
local coords = require("ccb").services.coords

-- 构造全局绝对地图格坐标（1 格 = 1 步，现实气泡移动时绝不漂移，适合存档与世界服务）
local pos_ms = coords.tripoint_abs_ms(125, -40, 0)
local pos_omt = pos_ms:project_to("omt")            -- 投影到粗粒度大地图格 abs_omt（1 omt = 24 × 24 ms）
local rem_ms = coords.project_remain(pos_ms, "omt") -- 提取在该大地图格内部的局部余数格偏移
local rebuilt = coords.project_combine(pos_omt, rem_ms) -- 由大地图格与余数偏移无损还原回原 abs_ms

local flat_2d = pos_ms:xy()                         -- 丢弃 z 轴转为二维 PointCoord（仅三维坐标提供 :xy()）
-- 计算同坐标系两点间的有界直线路径（第 3 个参数 32 为最大返回格点上限）
local line_pts = coords.line(pos_ms, pos_ms + coords.tripoint_abs_ms(4, 0, 0), 32)
```

- **禁止跨坐标系混算**：把 `abs_ms` 与 `bub_ms` 或 `rel_ms` 直接相加减会立即报错。
- **二维 `PointCoord` 没有 `.xy`**：`:xy()` 方法仅存在于三维 `TripointCoord` 上（用于丢弃 `z` 轴转成同坐标系的 `PointCoord`）。
- **钩子拷贝坐标表还原**：部分同步钩子载荷（如 `on_monster_upgraded` 或陷阱 `on_trigger`）提供纯表快照 `{ coordinate_space = "abs_ms", x = ..., y = ..., z = ... }`；传给世界服务前请用 `coords.tripoint_abs_ms(p.x, p.y, p.z)` 转回坐标对象。

---

## 易错接口签名细节

1. **`services.npcs.open_dialogue(target, speaker, topic?)`**
    - `target` 同时支持 NPC 句柄、可对话怪物句柄，以及计算机终端（`GameHandle` 或参与方表）。
    - `topic` 可省略，省略时自动打开目标默认 `chat_topics`；返回值属于标准 `CcbResult`，须检查 `.ok`。
2. **`services.npcs.open_control_menu(avatar?)`**
    - `avatar` 可省略（例如在主角阵亡后的继任回调中无须持有旧主角句柄，会自动回退到当前主控角色）；但若显式传入非主角句柄，会返回 `error.code == "wrong_subtype"`。
3. **`services.characters.knockback(creature, options?)`**
    - 第一个参数接受任意活体 `Creature` 句柄（同时支持玩家/NPC `Character` 与 `monster`）。
    - `options` 支持 `{ force?, stun?, dam_mult?, target?, direction? }`。
4. **`services.variables.*` 读取结果有两层**
    - `get`、`get_string`、`get_number`、`get_tripoint`、`set`、`remove`、`copy`、`resolve`、`set_resolved` 均同时接受 `GameHandle` 和计算机终端参与方表。
    - 读取成功时 `res.ok == true`，但键未设置时 `res.value.exists == false`（此时 `res.value.value` 为空），切勿把 `res.value` 直接当成字符串或数字参与运算。
5. **`PlatformDialogueContext:set_interlocutor_variable_string(key, value)`**
    - 仅可在对话选项的可写 `on_action` 回调中调用，统一支持 NPC、怪物与计算机终端；当无对话目标（`ctx:has_interlocutor() == false`）时，调用 `ctx:interlocutor_variable_string(key)` 会安全返回 `nil`。
6. **`services.map.edit(tile, expected_revision, changes)` 乐观锁**
    - 先调 `local snap = services.map.snapshot(tile)` 取得 `snap.value.revision`，再把该版本号传给 `expected_revision`；另外 `changes.field` 中不支持 `hit_player` 字段（传入会被显式拒绝）。

---

## 校准服务与快照总览

以下 10 个独立子模块与扩展快照字段均已完成 C++ 绑定与 `.d.lua` 双端对齐（完整方法签名请按分类进入对应分卷查阅）：

| 子服务 | 类型名 | 核心函数与常量 |
| --- | --- | --- |
| `services.addictions` | `CcbAddictionsApi` | `definitions`、`definition`、`list`、`get`、`expose`、`remove`、`set`、`run_effect` |
| `services.constants` | `CcbConstantsApi` | `snapshot` |
| `services.enums` | `CcbEnumsApi` | `value`、`kinds`、`describe`、`values`、`has` |
| `services.followers` | `CcbFollowersApi` | `list`、`add`、`remove` |
| `services.mods` | `CcbModsApi` | `is_active`、`active` |
| `services.options` | `CcbOptionsApi` | `get` |
| `services.safety` | `CcbSafetyApi` | `snapshot` |
| `services.serde` | `CcbSerdeApi` | `encode`、`decode`、`types` + 限额常量 `format`、`version`、`max_bytes`、`max_depth`、`max_nodes`、`max_table_entries` |
| `services.statistics` | `CcbStatisticsApi` | `definitions`、`definition`、`values`、`value`、`transformations`、`transformation`、`event_types`、`event`、`scores`、`score` |
| `services.units` | `CcbUnitsApi` | `new`、`kinds`、`units` |

- **常用快照补齐要点**：
    - `CcbCreatureNearbyOptions` / `CcbCharacterNearbyOptions`：支持 `offset`、`limit`（`1..256`）、`radius`、`visible_only`、`include_avatar`、`include_hallucinations`、`kind`（`'any'|'character'|'avatar'|'npc'|'monster'`）、`attitude`（`'any'|'hostile'`）、`origin`（`TripointCoord` `abs_ms`）。
    - `CcbCreatureSnapshot`：包含 `hallucination`、`hp_percent`、`moves`、`pain`、`speed`、`power_rating`、`speed_rating`、`ranged_target_size`、`underwater`、`on_ground`、`digging`、`warm`、`has_weapon`、`effect_count`、`type_id` 等完整战斗态势字段。
    - `CcbCharacterSnapshot`（含感官、移动、NPC 状态、战斗、环境、生理需求、负重子表）、`CcbEffectSnapshot.removes_effects` 与 `CcbVehicleSnapshot`（`power`、`owner?`、`old_owner?`、`unloaded_mass`、`friendly_passengers`、`hostile_passengers`）。

---

## 引擎反射校验机制

<details>
<summary>给引擎开发者：展开查看 C++ 导出与 LuaLS 声明的自动核对流水线</summary>

- **双源静态覆盖门禁**：`tools/lua_api/platform_api_reflection.py` 结合 `check_platform_coverage.py` 与 `ccb_platform_api_v1_coverage.schema.json`，强制校验零遗漏导出、零幽灵声明函数以及零未映射的 `.set_function` 绑定。
- **声明文件尾部锁**：`tools/lua_api/check_luals_declarations.py` 保证 `data/lua/types/ccb_platform_v1.d.lua` 全局仅有一个 `return ccb`，防止任何声明悬空在文件末尾之外。
- **实机 Lua VM 反射测试**：`tests/lua_platform_luals_reflection_test.cpp`（标签 `[lua][platform][luals][reflection]`）启动真实运行时与有序加载模式虚拟机，递归比对活体导出表及用户类型元表（包括 `PlatformDialogueContext`、`PlatformCanvasContext` 与 `ModDefinition`）。
- **重新生成 API 参考分卷**：当 `ccb_platform_native_inventory.json`、`ccb_platform_api_v1.json` 或覆盖清单更新后，运行 `scripts/generate_lua_platform_v1_reference.py` 即可将 **1,494** 个类、**2,098** 个函数与 **183** 个 C++ 导出根同步到 `reference/*.md` 及 [游戏事件列表](../hooks-reference.md)。

</details>
