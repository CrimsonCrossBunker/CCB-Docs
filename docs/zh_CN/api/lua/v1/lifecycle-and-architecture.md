---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.lifecycle-and-architecture
title: 加载顺序与存档规则
language: zh_CN
status: active
doc_type: explanation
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
- src/scripting/lua_platform/loader/ordered_data.cpp
- src/scripting/lua_platform/loader/mod_lifecycle.cpp
- src/scripting/lua_platform/runtime/transaction_apply_core.cpp
source_symbols:
- GameHandle
- CcbPlatformTasks
- CcbPlatformState
source_queries:
- ordered_data
- platform_version
source_fingerprint: bd1cb40a52138f2aa766d146602ba8eb404cbb927a8a6473647ae01417043abd
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 23b75cd276f35fc9df097c50ac686aaea3c21758ccfe96852c42778bd6ea6b5b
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/lifecycle-and-architecture/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/lifecycle-and-architecture/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/lifecycle-and-architecture/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/lifecycle-and-architecture/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/loader/ordered_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/ordered_data.cpp
- path: src/scripting/lua_platform/loader/mod_lifecycle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/loader/mod_lifecycle.cpp
- path: src/scripting/lua_platform/runtime/transaction_apply_core.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/scripting/lua_platform/runtime/transaction_apply_core.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.lifecycle-and-architecture%29%3A+&body=Document+ID%3A+api.lua.platform-v1.lifecycle-and-architecture%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 加载顺序与存档规则

编写稳定的 CCB Mod，核心在于摸清引擎在幕后维护的三条铁律：**静态定义与主脚本分阶段按事务加载**、**一切实体句柄与交互上下文都受代际生命周期约束**、**只有显式写入 `ccb.state` 与 `ccb.tasks` 的纯值数据才会进入存档**。

本页按引擎真实执行时间线，完整拆解从发现 `mod.lua`、缓存静态数据、原子提交 `main.lua`、热重载脚本，到存盘读档与旧档迁移的全部规则与精确配额。

> 返回 [Mod API 首页](index.md) · [脚本入门与总览](overview.md) · [常用写法速查](cheatsheet.md) · [接口返回值与常见坑](reference/services-contracts.md)

---

## 启动与加载时间线

从玩家选中世界 Mod 列表到退出存档，Lua Platform v1 严格按照以下 8 个阶段推进，每个阶段开放的接口边界截然不同：

| 顺序 | 生命周期阶段 | 执行文件或事件 | 允许的操作与底层动作 |
| --- | --- | --- | --- |
| 1 | 元数据发现 | `mod.lua` | 独立轻量虚拟机读取唯一的 `ccb.ModDefinition` 返回值，解析 `id`、`dependencies`、`conflicts`、`data_path` 与世界选项。 |
| 2 | 核心预热 | 本体 `core/main.lua` | 在选定世界前加载核心基础定义，供主菜单与创世界面使用。 |
| 3 | 静态数据阶段 | `*.data.lua` 或静态 `entry` | 开启 `ordered_data_files = true` 时，与原生 JSON 按加载及联动顺序交错运行 `ccb.content.define_*`，支持 FlatBuffer 二进制缓存重放。 |
| 4 | 主脚本候选准备 | 各 Mod 的 `main.lua` | 为每个启用 Mod 创建独立 Lua 5.4 状态机（暂停增量 GC），暂存 `ccb.content` 构建器、`ccb.runtime` 回调、`ccb.dialogue` 话题与 `ccb_hooks` 定义。 |
| 5 | 继承解析与原子提交 | 引擎校验管线 | 统一解析跨文件与跨 Mod 延迟继承，校验全部引用并 finalize；任一 Mod 失败则按注册**逆序回滚**整批候选，成功后正式激活。 |
| 6 | 世界挂载与就绪广播 | `hooks_frozen` → `character_ready` → `world_ready` | 递增 `world_generation`，加载角色与世界存档文件，冻结跨 Mod 钩子表，解锁 `ccb.services` / `ccb.state` / `ccb.tasks`，派发就绪事件并启动增量 GC。 |
| 7 | 回合循环 | `on_turn` 与同步钩子 | 实时触发 62 类 `ccb.runtime.hook`、`game:*` 事件、对话与弹窗回调；每回合结算到期 `ccb.tasks` 并步进增量 GC。 |
| 8 | 存盘与世界卸载 | `before_save` → 落盘 → `after_save` / `shutdown` | 存盘前先在内存中校验配额上限再写入磁盘；退回主菜单或换档时刷写字节码与二进制缓存，销毁活动运行时并作废全部旧句柄。 |

---

## 静态数据阶段

当 `mod.lua` 声明了 `ordered_data_files = true` 时，引擎会在加载世界数据的原生位置扫描 `data_path`（以及同时启用的联动同伴目录）下的所有 `*.data.lua` 文件。

### 顺序继承与二进制缓存

静态数据阶段专为**大批量、可继承的声明式条目**设计：

- **原生顺序交错**：`*.data.lua` 与同目录 JSON 按文件顺序交替进入同一套类型化 C++ 注册管线，因此 Lua 条目可以直接 `copy_from` 前置 JSON 或前置 Mod 的模板，后续文件也能继续继承它。
- **单文件变量隔离**：同一个 Mod 的静态加载会话共用一台 Lua 虚拟机以减少启动开销，但引擎会为每个 `.data.lua` 文件套上一层独立的局部环境表（`__index` 指向全局表）。你在 `a.data.lua` 里写的全局变量不会污染 `b.data.lua`。
- **FlatBuffer 二进制秒开缓存**：只要某个 `.data.lua` 文件仅调用纯静态 `ccb.content.define_*` 且文件大小与修改时间未变，引擎会将生成的记录打包落盘；下次启动时直接跳过 Lua 解析，重放二进制缓存。
- **哪些操作会跳过单个文件的缓存**：在 `.data.lua` 中调用 `require` 加载 `"ccb"` 以外的模块、调用 `ccb.content.is_mod_active(id)`、使用 `dialogue_predicates` / `dialogue_actions` / `widget_conditions`，或调用 `define_dialogue_topic`、`define_weakpoint_set`、`define_widget`、`define_mission`、`define_npc_class`、`set_martial_art_handler` 时，引擎会自动将该文件标记为动态（tainted）并回退到常规 Lua 执行，功能完全正常，只是不再重放静态二进制包。

### 静态阶段可用接口

在 `*.data.lua` 中直接调用 `ccb.content.define_*` 即可写入条目，**不需要也不应当**再套一层 `ccb.content.add(...)`：

```lua
-- content/terrain_and_items.data.lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "cleanwater_test_strip",
    category = "tools",
    name = ccb.content.plural_text("water test strip", "water test strips"),
    description = ccb.content.text("浸入水样 3 秒即可显色的快速试纸。"),
    symbol = "/",
    color = "white",
    mass = "5 g",
    volume = "5 ml",
}

if ccb.content.is_mod_active("aftershock_exoplanet") then
    ccb.content.define_ascii_art {
        id = "cleanwater_exo_badge",
        lines = { "<color_c_cyan>[EXO-PURE]</color>" },
    }
end
```

- **可用范围**：60 余个 `ccb.content.define_*`、`patch_overmap_terrain`、`text`、`plural_text`、`gendered_line`、`is_mod_active`，以及仅在该阶段开放的 `ccb.content.dialogue_predicates`、`dialogue_actions`、`widget_conditions`（详见 [静态对话与界面组件参考](reference/declarative-dialogue.md)）。
- **严禁调用**：此时游戏世界尚未创建，不可访问 `ccb.services`、`ccb.state`、`ccb.tasks`、`ccb.presentation` 或在 `.data.lua` 里注册 `ccb.runtime` 回调。

---

## 主脚本阶段与原子校验

静态货架摆好后，引擎进入第二阶段：按依赖拓扑顺序为每个启用的 Mod 创建独立的 Lua 5.4 状态机，并执行其 `main.lua`（或 `mod.lua` 中指定的 `entry`）。

### 独立环境与暂存提交

在 `main.lua` 顶层执行期间，引擎会临时暂停该虚拟机的增量垃圾回收（`LUA_GCSTOP`），让成百上千条链式构建器高速运行而不在中途触发抖动，待顶层脚本返回后再统一回收并切入增量模式：

```lua
-- main.lua：顶层只做“注册回调 + 订阅事件 + 提交内容构建器”
local ccb = require("ccb")
assert(ccb.platform_version == 1)

ccb.runtime.handler("on_strip_use", function(ctx)
    ctx:message("试纸显色正常：未检出重金属污染。")
    return 1 -- 消耗 1 份充能或实例
end, 1)

local kit = ccb.content.Item {
    id = "cleanwater_field_kit",
    name = ccb.content.text("便携水质检测盒"),
    description = ccb.content.text("内置比色卡与试剂滴管的多用检测盒。"),
    symbol = "+",
}
kit:mass_grams(180)
kit:volume_ml(200)
kit:on_use("on_strip_use", "检测水样")
ccb.content.add(kit)
```

- **命名空间彻底隔离**：Mod A 与 Mod B 各自持有独立的 `_G` 全局表、`package.loaded` 与内容事务 owner。跨 Mod 协作必须走 `require("ccb_hooks")` 或 `ccb.runtime.call_number / call_character / call_creature`（引擎会自动把实体句柄重绑到目标 Mod 的运行时，绝不跨虚拟机裸传 userdata）。
- **顶层禁止访问世界服务**：`main.lua` 顶层运行时还没有进入存档世界，直接调用 `ccb.services.handles.avatar()` 或 `ccb.state.world.get(...)` 会失败；凡是操作世界与角色的代码，一律放进 `ccb.runtime.handler` 注册的回调函数里。

### 逆序回滚与运行期边界

所有启用 Mod 的 `main.lua` 都跑完后，引擎才开始执行跨 Mod 引用闭合与提交：

1. 先统一结算 JSON 与构建器中尚未闭合的跨文件延迟继承（`resolve_deferred`）；
2. 按加载顺序逐个校验并应用各 Mod 暂存的内容事务（`apply_prepared_content`）；
3. 执行全局最终一致性检查（`validate_finalized_prepared_content`）；
4. **全成或全退**：只要第 `k` 个 Mod 中有任意一条不存在的物品 ID、未注册的回调名或非法数值，引擎会按 `k -> k - 1 -> ... -> 1` 的**逆序**调用 `rollback_runtime_content` 撤销全部已应用改动，绝不留下半截坏注册表。

> **加载期事务 vs 运行期即时生效**：自动逆序回滚只保护**加载期内容注册**。进入游戏世界后，你在回合回调里调用 `ccb.services.*` 修改血量、生成怪物或写文件都会即时生效；除非接口文档明确声明原子预检（例如 `ccb.services.equipment.wield` 与 `ccb.services.trade.commit`），否则中途抛错不会自动倒回前一句已生效的世界修改。

---

## 进入世界与热重载

### 世界就绪事件顺序

当玩家新建角色或载入已有存档时，引擎按固定次序完成挂载并唤醒脚本：

1. **重置世界代次与令牌**：递增 `world_generation`，清空上一局残留的地图格令牌、大地图格令牌、尸潮令牌、交易报价令牌与旧对话会话。
2. **加载持久化状态与任务**：从磁盘读取当前角色的 `<角色存档前缀>.lua_platform.json` 与世界目录下的 `lua_platform_world.json`，恢复 `ccb.state` 键值与挂起的 `ccb.tasks` 队列，并将各运行时标记为 `world_is_ready = true`。
3. **冻结并派发 `hooks_frozen`**：锁定 `require("ccb_hooks")` 注册表（此后禁止再 `define / override / wrap / on`，同时开放 `call / query / emit`），向所有订阅了 `"hooks_frozen"` 的回调发送通知。
4. **开启事件桥并补发 `character_ready`**：连接原生游戏事件总线，向每个初始化或读档就绪的角色派发 `"character_ready"`（载荷含 `payload.actors.character` 与布尔值 `payload.new_character`）。
5. **派发 `world_ready` 与首轮任务结算**：向各 Mod 派发 `"world_ready"`（载荷含布尔值 `payload.new_game`），立即执行当前回合已到期的持久化任务，并为每台虚拟机配置平滑增量 GC（`LUA_GCINC`）。

### 脚本热重载与控制台

开发调试阶段，无需退出游戏即可通过 **调试菜单 → 游戏 → 重新加载 Lua Mod 脚本** 热替换全部活动 Mod 的 `main.lua` 运行时逻辑，但引擎会执行三道硬性安全守卫：

- **无活跃调用栈与防重入**：若任意 Mod 当前仍有正在执行的 Lua 调用栈（例如你正停在某个 Lua 弹窗或钩子回调内部），或者上一轮重载尚未结束，热重载会立即拒绝并提示稍后重试。
- **静态内容指纹必须一致**：引擎会先在候选状态机中重新跑一遍各 Mod 的 `main.lua`，计算确定性的静态内容指纹（包含补丁字段是“省略继承”还是“显式赋默认值”以及翻译语境）。一旦发现静态内容有增删改，热重载会中止并返回 `requires_full_data_reload`，原有运行状态保持完好——修改了静态定义请重启或重新加载世界数据。
- **热重载保留什么、作废什么**：`ccb.state.world`、`ccb.state.character` 与待执行的 `ccb.tasks` 全部原样保留；新的 `ccb.runtime` 回调、钩子与动态对话立即接管；同时 `runtime_generation` 递增，此前缓存在 Lua 表里的旧 `GameHandle` 全部立即失效。

此外，**调试菜单 → 控制台 → Lua** 允许你选定任意已加载的 Mod 状态机，在 ImGui 绘制帧之外直接运行一段测试代码（用 `return` 查看结果）：最多展示 `16` 个返回值、单字符串最多读取 `1,024` 字节、每张表最多展开 `20` 个原始字段（不触发 `__tostring` 或 `__pairs` 元方法）。控制台操作即时生效，出错不回滚。

---

## 句柄何时失效

在 Lua Platform v1 中，脚本永远拿不到 `Creature*`、`item*` 或 `vehicle*` 这类 C++ 裸指针。无论是通过 `ccb.services.handles.avatar()`、`creatures.nearby(...)` 还是事件载荷拿到的 [`GameHandle`](reference/entrypoint-and-core.md#gamehandle)（包括 `MapTileToken`、`OvermapTileToken`、`MissionToken`、`TradeQuoteToken` 等专用令牌），本质上都是一张**带四重防伪印章的临时门牌**。

### 四重代际校验机制

每次你把句柄传给 `ccb.services.*` 时，底层都会按 Fail-Closed（校验不通过即安全拒绝）原则联合核对四项身份：

1. **所属 Mod 身份**：Mod A 拿到的句柄如果原样塞进 Mod B 的私有表里调用服务，会因 Owner 不匹配被直接拒绝（使用 `ccb.runtime.call_character` 或 `ccb_hooks` 跨 Mod 传参时，平台会自动在边界上为接收方重新签发合法句柄）。
2. **运行时代次 `runtime_generation`**：执行脚本热重载或替换候选运行时后递增，重载前留在内存里的旧句柄瞬间失效。
3. **世界代次 `world_generation`**：每次读档、退回主菜单或切换世界时递增，彻底杜绝跨存档串号。
4. **实体身份代次 `identity_generation`**：当怪物或角色死亡、物品被消耗/合并堆叠/销毁、载具或实体走出当前加载的现实气泡（Reality Bubble）时立刻变更或退役。例如主角最终阵亡事件 `avatar_death` 故意只传复制出来的 `character_id` 与绝对坐标 `position`，绝不提供已死亡的失效句柄。

```lua
local ccb = require("ccb")

local function inspect_target(handle)
    -- 1) 快速布尔检查：失效时直接退出
    if not handle or not handle:is_valid() then
        return
    end
    -- 2) 需要知道具体失效原因（如 stale / dead / unloaded）时调用 :status()
    local st = handle:status()
    if not st.ok then
        ccb.services.diagnostic("句柄不可用 [" .. st.error.code .. "]: " .. st.error.message)
        return
    end
    -- 3) 读取分离快照：snap.value 是只读纯数据拷贝，修改它不会改动引擎实体
    local snap = ccb.services.creatures.snapshot(handle)
    if snap.ok then
        ccb.services.message("目标名称：" .. snap.value.name)
    end
end
```

### 地图令牌与乐观并发

修改地图方格（`ccb.services.map`）同样采用代际令牌加版本号（Compare-And-Swap）保护，防止回调中途地形已被其他逻辑改写：

```lua
local ccb = require("ccb")

local function clear_tile_trap(abs_pos)
    local tok_res = ccb.services.map.tile(abs_pos) -- 必须传 tripoint_abs_ms 绝对坐标
    if not tok_res.ok then return end

    local snap = ccb.services.map.snapshot(tok_res.value)
    if not snap.ok or not snap.value.trap then return end

    -- 传入刚才拍下的 snap.value.revision，若期间格子被改过则安全拒绝
    ccb.services.map.edit(tok_res.value, snap.value.revision, { trap_clear = true })
end
```

---

## 什么内容会被存档

需要跨退出、跨读档保留的数据，应显式存入 `ccb.state`（Mod 私有结构化状态）或 `ccb.services.variables`（与原生对话条件互通的实体/全局变量）。

### 世界与角色双作用域

`ccb.state` 提供两个完全对称的存储空间，均支持 `.get(key, fallback?)`、`.set(key, value)` 与分页枚举键名 `.keys(after_key?, limit?)`：

| 存储接口 | 落盘位置 | 隔离粒度与多人联机表现 | 典型用途 |
| --- | --- | --- | --- |
| `ccb.state.world` | `<世界目录>/lua_platform_world.json` | 按 `mod_id` 独立分区，整个世界共享同一份 | 全局剧情阶段、世界事件计数器、全服解锁开关 |
| `ccb.state.character` | 角色自身存档及 `.lua_platform.json` 附属文件 | 按角色 ID + `mod_id` 双重隔离；联机 Co-op 每名玩家各自独立 | 个人技能冷却、角色专属支线进度、随身标记 |

- **卸载 Mod 不丢档保护**：如果玩家在某次进游戏时暂时取消勾选了你的 Mod，存档里属于你 `mod_id` 的既有键值和 `last_task_id` 任务计数器会被引擎作为孤儿记录原样保留，再次存盘也不会被清空。
- **分页查键规则**：`keys(after_key?, limit?)` 必须在 `world_ready` 后调用，按字节字典序返回严格排在 `after_key` 之后的键名拷贝（不含值），`limit` 默认 `20`（范围 `1..200`）；仅当还有下一页时才带 `next_after` 游标。

### 可存数据类型与配额

序列化器在内存暂存阶段就实时检查配额与类型，一旦超限会直接抛出错误并中止写入，**绝不会覆盖或损坏磁盘上已有的旧存档文件**：

```lua
local ccb = require("ccb")

-- 整数与浮点数在存盘读档后严格保持各自类型（浮点数采用 IEEE-754 无损往返精度）
ccb.state.world.set("stage", 2)
ccb.state.world.set("purity_ratio", 0.9875)

-- 绝对地图格坐标（tripoint_abs_ms）是纯值，可直接安全存档
local beacon_pos = ccb.services.coords.tripoint_abs_ms(120, -45, 0)
ccb.state.world.set("last_beacon_pos", beacon_pos)

-- 用 ccb.services.types.null 显式保留“值为空的键”；传 nil 则是彻底删掉该键
ccb.state.character.set("optional_note", ccb.services.types.null)
ccb.state.character.set("obsolete_key", nil)
```

| 校验维度 | 精确规则与硬性红线 |
| --- | --- |
| 允许的基础标量 | `boolean`、64 位整数 `integer`、有限浮点数 `number`（拒绝 `NaN` 与 `math.huge`）、`string`、显式空值 `ccb.services.types.null`、绝对地图格坐标 `TripointCoord`（`tripoint_abs_ms`）。 |
| 允许的复合容器 | `ccb.state` 支持 **1 起始的稠密数组**（元素可递归为上述允许类型），单个值最多 **`512`** 个节点、最多 **`8`** 层嵌套；`ccb.tasks` 的 `payload` 表还额外支持字符串键嵌套字典。 |
| 键数量与键长上限 | 单个 Mod 在每个作用域（`world` 或单个 `character`）最多 **`1,024`** 个键；键名必须非空且 **`<= 256`** 字节。 |
| 单值与总体积红线 | 单个字符串 **`<= 64 KiB`**（`after_character_turn` 附带数据中为 `8,192` 字节）；单个序列化值 **`<= 512 KiB`**；单角色状态编码上限 **`<= 1 MiB`**；单个作用域存档文件上限 **`<= 16 MiB`**。 |

---

## 什么内容绝不能塞进存档

下面这些对象如果直接放进 Lua 全局变量或传给 `ccb.state.*.set` / `ccb.tasks` 载荷，要么会在读档后静默丢失，要么会被序列化器当场拒绝：

| 错误做法 | 为什么会坏或被拒绝 | 正确的持久化替代方案 |
| --- | --- | --- |
| 存进普通 Lua 全局变量或模块顶层 `local tbl = {}` | Lua 虚拟机内存不随存档落盘，退出游戏、读档或热重载脚本后立即清零。 | 写入 `ccb.state.world` 或 `ccb.state.character`；派生缓存统一在 `world_ready` 中重建。 |
| 把 `GameHandle`、`MapTileToken`、`MissionToken` 塞进 `ccb.state` 或任务 `payload` | 句柄绑定当次会话代次，重进游戏必定过期，序列化器会直接抛错拒绝。 | 定时任务请传给 `ccb.tasks.after` 的 `actor` 与 `participants` 参数；静态类型存 `game_id.value` 字符串；地点存 `tripoint_abs_ms`。 |
| 存 Lua 函数、闭包、协程或 `PlatformDialogueContext` | 可执行代码与瞬时回调栈无法跨会话序列化。 | 用 `ccb.runtime.handler("name", fn, ver)` 注册稳定名称，存档里只存字符串名称或状态枚举。 |
| 存带空洞的稀疏数组（如 `{ [1] = "a", [3] = "c" }`）或循环引用表 | 违背稠密数组契约，序列化器直接拒绝。 | 保持 `1..N` 连续下标；中间需要占空位时填入 `ccb.services.types.null`（注意 `tostring(null)` 为 `""`，判空请直接与 `ccb.services.types.null` 做 `==` 比较）。 |
| 把现实气泡相对坐标（`bub_ms`）拆成 `{ x, y, z }` 数字存盘 | 玩家每走过一个子地图边界，气泡原点都会平移，旧相对坐标读出来会偏到别处。 | 存盘前用 `ccb.services.world.to_absolute(pos)` 转为 `tripoint_abs_ms` 绝对坐标对象直接存储。 |

---

## 定时任务与旧档迁移

`ccb.tasks` 把“回合倒计时 + 命名回调 + 版本化载荷 + 关联实体永久身份”打包写入存档，是实现延时效果、周期巡检与跨区块追赶的标准方式。

### 实体重绑与区块重试

调用 `ccb.tasks.after` 或 `ccb.tasks.every` 时，把角色、物品、怪物或载具句柄传给第 6 个参数 `actor` 和第 7 个参数 `participants`（最多 `4` 个角色名键，键名须匹配 `[A-Za-z_][A-Za-z0-9_]{0,31}`）：

```lua
local ccb = require("ccb")

ccb.runtime.handler("escort_check", function(task)
    -- 读档或跨回合触发时，引擎已自动把永久 UID 重新换发为新鲜的 GameHandle
    local leader = task.actor
    local crate = task.participants.supply_box
    if leader and leader:is_valid() and crate and crate:is_valid() then
        ccb.services.message("护送目标与补给箱均在视野区块内。")
    end
end, 1)

-- 在运行回调中排程（单 Mod 最多同时挂起 1,024 个持久化任务）
local function start_escort_timer(avatar_handle, crate_handle)
    return ccb.tasks.after(
        30, "escort_check", { stage = 1 }, 1, "character",
        avatar_handle, { supply_box = crate_handle }
    )
end
```

- **未加载区块自动顺延 `3,600` 回合**：到期结算时，如果绑定的物品、怪物或载具恰好落在玩家当前现实气泡之外（未加载地图块），引擎**不会**丢弃任务或强行推进周期，而是把该参与者标记为 `pending` 并自动推迟 **`3,600` 回合**（1 小时游戏时间）后再试，直到玩家走近加载该区块为止。
- **同轮取消保障**：同一回合到期的多个任务按“到期回合 + 任务 ID”顺序派发；排在前面的回调调用 `ccb.tasks.cancel(later_id)` 时，只要后面那个任务还没开始执行，就能被当场安全取消。

### 版本迁移与静默退役

当你的 Mod 发布新版本、修改了某个定时任务的 `payload` 字段结构，或者删掉了旧版废弃的任务回调时，注册迁移规则即可无缝兼容玩家手里的老存档：

```lua
local ccb = require("ccb")

-- 新版回调升级到 payload_version = 2
ccb.runtime.handler("escort_check", function(task)
    ccb.services.diagnostic("当前阶段标签：" .. tostring(task.payload.stage_label))
end, 2)

-- 把旧存档里的 v1 载荷平滑升级为 v2（支持 v1 -> v2 -> v3 链式多跳迁移）
ccb.runtime.migrate_task_payload("escort_check", 1, 2, function(old_payload, meta)
    return {
        stage_label = "phase_" .. tostring(old_payload.stage or 1),
    }
end)

-- 若某个旧版任务已彻底删除，传 nil 静默退役，避免读档时弹出“找不到回调”警告
ccb.runtime.migrate_task_handler("my_mod", "legacy_removed_timer", nil)
```

- **迁移失败兜底**：若存档中存在找不到对应 `handler` 或载荷迁移抛错的任务，引擎会安全丢弃该条失效任务，把详细原因写入 `debug.log` 并在消息栏汇总条数，不会导致整份存档损坏无法进入。也可使用 `require("std.task_migrations")` 批量管理重命名与退役列表。

---

## 信任模型与调试边界

- **每 Mod 独立虚拟机不是操作系统沙箱**：CCB 将玩家主动安装并启用的 Mod 视为**受信任的可执行代码**。平台开放完整 Lua 5.4 标准库（`io`、`os`、`debug`、`load`、`package` 等）及原生动态库加载能力；每 Mod 独立 `sol::state` 仅用于隔离全局变量、模块路径与句柄归属权，不承诺拦截死循环、原生扩展崩溃或外部文件读写副作用。
- **API 有界校验始终生效**：尽管不对信任代码强加全局指令配额，`ccb.services`、`ccb.state`、`ccb.tasks` 与 `ccb.presentation` 依然严格执行分页上限、坐标空间匹配、四重代际句柄校验与存档体积上限，帮作者在第一时间暴露逻辑错误。

---

## 相关阅读

- [脚本入门与总览](overview.md) · [常用写法速查](cheatsheet.md)
- [接口返回值与常见坑](reference/services-contracts.md) · [状态、任务与界面表现参考](reference/state-tasks-presentation.md)
- [运行时与事件载荷参考](reference/runtime-and-events.md) · [事件钩子、跨存档状态与多人联机规则](cookbook/hooks-state-and-coop.md)
