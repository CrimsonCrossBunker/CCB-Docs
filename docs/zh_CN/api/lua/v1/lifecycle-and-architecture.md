---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.lifecycle-and-architecture
title: Lua Platform v1：两阶段生命周期与运行时架构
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
source_fingerprint: 788096129c85bb8d44539cfa7b85d384a4db0a39204ac70f876b1a932e5b3e98
authority: api-contract
verified_commit: 3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
verified_at: '2026-12-07'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 43eb15bc2b6021faa934c9fadb74c3fcc9ab4975cbaea73b108b97af608d6f04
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
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/data/lua/types/ccb_platform_v1.d.lua
- path: src/scripting/lua_platform/loader/ordered_data.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/loader/ordered_data.cpp
- path: src/scripting/lua_platform/loader/mod_lifecycle.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/loader/mod_lifecycle.cpp
- path: src/scripting/lua_platform/runtime/transaction_apply_core.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/3f9787e8f742d65abf6a85a51a6e99ac7bec5f31/src/scripting/lua_platform/runtime/transaction_apply_core.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.lifecycle-and-architecture%29%3A+&body=Document+ID%3A+api.lua.platform-v1.lifecycle-and-architecture%0ALanguage%3A+zh_CN%0AVerified+commit%3A+3f9787e8f742d65abf6a85a51a6e99ac7bec5f31%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 两阶段生命周期与架构（Lifecycle & Architecture）

Lua Platform v1 是 CCB 唯一的内容与行为运行时。它通过明确的**两阶段加载模型**、**每 Mod 隔离的 `lua_State`** 以及**代际安全句柄**把脚本逻辑稳固地接入引擎的 `L1/L2` 边界。

---

## 1. 两阶段执行模型

CCB 将静态数据加载与 Mod 运行时行为拆分为两个职责分明的阶段：

```text
[Stage 1: 有序静态数据加载]
  data/json/**/*.data.lua + ordered_data_files=true 的伴随目录
  └─ 共享有序 VM (ordered_data_session)
     ├─ 每个 .data.lua 在独立 env 表中执行
     ├─ 调用 ccb.content.define_* 写入 native_flex_writer / static_fb_capture
     └─ 纯静态记录可写入 FlatBuffer 缓存以加速冷启动

[Stage 2: 事务化内容构建与每 Mod 运行时]
  每个启用 Mod 的 main.lua
  └─ 独立隔离的 sol::state (per-mod runtime)
     ├─ 开放完整 Lua 5.4 标准库（Trusted Code 契约）
     ├─ 调用 ccb.content.* Builder（Item/Recipe/Monster/...）暂存候选事务
     ├─ 注册 ccb.runtime.handler / on / hook 与 ccb.dialogue.*
     └─ 统一 finalize -> 原子提交，任意校验失败则逆序回滚
```

### Stage 1：`*.data.lua` 共享有序静态 VM

当 Mod 在 `mod.lua` 中声明 `ordered_data_files = true` 与 `data_path`（例如 `data/mods/dda/mod.lua` 配置 `data_path = "../../json"`, `ordered_data_files = true`），引擎会在加载静态文件时按文件顺序运行目录中的 `*.data.lua`：

- **共享 VM 与按文件隔离环境**：`ordered_data_session` 仅初始化一个共享 `sol::state`，但为每个 `.data.lua` 文件创建独立的环境表 `env`（元表 `__index` 指向全局表），防止文件间隐式全局变量互相污染。
- **专用的声明式 API**：提供 `ccb.content.define_item`、`ccb.content.define_monster`、`ccb.content.define_construction`、`ccb.content.define_mapgen`、`ccb.content.define_dialogue_topic`、`ccb.content.define_ascii_art` 等接口，以及 `ccb.content.is_mod_active(mod_id)` 条件判定。
- **FlatBuffer 二进制重放缓存**：纯静态 `.data.lua` 通过 `native_flex_writer` 捕获并在后续启动中直接重放缓存（文件大小与 mtime 未变时）；一旦文件触发 `require(...)`、动态表工厂或非缓存路径，会自动标记为 tainted 并回退为常规 Lua 执行（参见 `src/scripting/lua_platform/loader/ordered_data.cpp`）。
- **核心示例**：

```lua
local ccb = require("ccb")

ccb.content.define_ascii_art {
    id = "example_cleanwater_cell",
    lines = {
        "<color_c_light_blue>[===]</color>",
    },
}
```

### Stage 2：每 Mod 隔离运行时 `lua_State`（`main.lua`）

进入常规 Mod 阶段时，引擎先以独立轻量状态机读取可选的 `mod.lua`（要求返回唯一一个 `ccb.ModDefinition` 值），随后在验证依赖顺序后，为**每个启用的 Mod** 创建专属的 `sol::state` 并执行 `main.lua`：

1. **命名与所有权隔离**：每个 Mod 拥有独立的全局变量、`package.loaded` 与运行时所有者身份（`owner_mod_id`）。注意：`package.loaded["ccb"]` 始终绑定到该 state 专属的 `CcbPlatformV1` 表。
2. **可信代码标准库契约（Trusted Code）**：CCB 明确将玩家启用的 Mod 视为可信可执行代码，开放完整的 Lua 5.4 标准库（`io`、`os`、`debug`、`load`、`loadfile`、`dofile`、`package` 以及平台支持的 `package.loadlib` 原生动态库），并在标准查找器前插入 Mod 根目录优先查找器。各 Mod 状态的隔离用于区分所有权与模块命名空间，**不是进程沙箱或崩溃隔离**；在发现 `mod.lua` 前引擎会发出执行风险告知。
3. **事务暂存、GC 暂停与原子提交**：执行 `main.lua` 顶层代码时暂停增量 GC（`LUA_GCSTOP`），避免 Builder 链式调用中途抖动；所有 `ccb.content.*` 构造器通过 `ccb.content.add` / `replace` / `upsert` / `extend_item_group` 暂存候选变更。随后 `apply_prepared_content` 在解析跨 Mod 继承后统一验证并 `finalize`；任意候选校验失败都会按**注册逆序执行回滚**（`rollback_runtime_content`）。
4. **热重载边界（脚本替换门禁）**：调试菜单中的 **Game -> Reload Lua Mod scripts** 支持在不重启进程的情况下热替换运行时脚本，但**前提是静态内容指纹未发生变化**且当前没有任何活动 Mod 处于 Lua 调用栈执行中。若修改了静态内容定义，必须重启或重新加载世界数据。

---

## 2. 代际安全句柄（`GameHandle`）与 Token

Lua 永远不会持有 C++ 裸指针。引擎通过值语义的 **`GameHandle`** 和专用 Token（`MapTileToken`、`OvermapTileToken`、`MissionToken`、`CampExpansionToken`、`MapgenUpdateToken`）暴露实体与地形引用：

- **四重校验**：每次服务调用都会联合校验 **所属 Mod 身份**（Owner）、**运行时生成代次**（`runtime_generation`）、**世界代次**（`world_generation`）以及对象自身的 **`identity_generation`**。
- **Fail-Closed 契约**：对象死亡、被转移、跨块卸载、热重载或世界重置后，旧句柄立即失效（`handle:is_valid()` 返回 `false`，`handle:status()` 返回失败状态）。
- **结构化返回信封 `CcbResult`**：领域读写服务统一返回 `{ ok = boolean, value = ..., error = { code = ..., message = ... } }`，作者必须显式检查 `result.ok` 而不是假定句柄或容器操作必然成功。

```lua
local ccb = require("ccb")

ccb.runtime.handler("inspect_avatar_status", function()
    local avatar = ccb.services.handles.avatar()
    if not avatar:is_valid() then
        return
    end
    local snap = ccb.services.characters.snapshot(avatar)
    if snap.ok and snap.value then
        ccb.services.message("当前角色：" .. tostring(snap.value.name))
    end
end, 1)
```

---

## 3. `ccb.state` 与 `ccb.tasks` 跨存档生命周期

因为全局 Lua 变量不会自动写入存档，跨保存/读档的状态与延时逻辑必须通过 Platform 托管接口：

- **作用域持久化（`ccb.state`）**：
  - `ccb.state.character.get(key, fallback)` / `.set(key, value)` / `.keys(after_key?, limit?)`：绑定当前回调关联的角色（在多人 Co-op 中按各自角色独立隔离）。
  - `ccb.state.world.get(key, fallback)` / `.set(key, value)` / `.keys(after_key?, limit?)`：绑定整个世界存档的该 Mod 命名空间。
  - **可持久化类型与配额**：仅允许标量（`boolean`/`number`/`string`）、显式空值哨兵 `ccb.services.types.null`、绝对方格坐标 `TripointCoord`（`tripoint_abs_ms`）以及**稠密数组**（最多 512 个节点、8 层嵌套）；严禁存入 `GameHandle`、函数或稀疏表。单个状态编码上限 `1 MiB`，单作用域文件上限 `16 MiB`，数值采用 IEEE-754 往返精度。
- **持久定时任务（`ccb.tasks`）**：
  - `ccb.tasks.after(turns, handler_id, payload, payload_version, scope, actor, participants)` 与 `ccb.tasks.every(...)` 绑定**命名 Handler ID**、版本号、受限载荷以及持久化的稳定身份（如 `actor_character_id`、`actor_item_uid`、`actor_monster_uid`、`actor_vehicle_uid`）。
  - **重载重解析与延迟重试**：读档后平台将稳定身份重新解析为全新代次的瞬态 `GameHandle` 传入回调（`task.actor`、`task.participants`）；若所需实体当前处于未加载区块，整个任务会自动延后 `3600` 回合重试而不丢失或触发部分执行。
  - **载荷版本迁移**：当 Mod 升级更改任务 payload 结构时，注册 `ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, callback)` 即可在派发或重载前完成平滑迁移。

---

## 相关页面

- [Lua Platform v1：从零到运行](overview.md)
- [事件钩子、拦截、状态持久化与多人 Co-op 规则](cookbook/hooks-state-and-coop.md)
- [运行时回调与钩子 API 参考](reference/runtime-and-events.md)
- [持久化状态与定时任务 API 参考](reference/state-tasks-presentation.md)
