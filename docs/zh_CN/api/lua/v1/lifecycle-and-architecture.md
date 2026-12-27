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
translation_source_fingerprint: 5cf67e51f8c9c220ee278f978dc6c2967113336921cf0d8a0c164c0011421ea3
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

# Mod 怎么加载、句柄为什么会失效、数据怎么存档

写 Mod 时，你只需要搞懂三件事：**静态数据和逻辑脚本分两步加载**、**临时句柄不能直接塞进存档**、**跨存档数据要交给 `ccb.state` 和 `ccb.tasks`**。掌握这三点，就能避开九成常见报错。

---

## 1. 游戏启动时，Lua 代码分两步加载

你可以把 CCB 加载 Mod 想象成 **“先摆静态货架，再请店员上岗”**：

1. **第一步：先读静态配置（`*.data.lua`）**
   如果 Mod 在 `mod.lua` 里设置了 `ordered_data_files = true` 和 `data_path`，引擎会按文件顺序跑一遍 `*.data.lua`，加载纯静态定义（`ccb.content.define_*`）。只要文件没改动且没混入动态逻辑，下次启动会自动读二进制缓存加速；每个 `.data.lua` 的局部变量相互隔离，不会串台。
2. **第二步：再跑主脚本（`main.lua`）**
   静态货架摆好后，引擎为**每个启用的 Mod 分发一套独立的 Lua 5.4 运行环境**并执行 `main.lua`。你在里面调用 `ccb.content.add(...)` 提交的内容会先放进草稿箱，全部校验通过后再一次性生效；只要任意一项出错，整个 Mod 的改动会自动撤回并报错，不会留下半成品坏数据。

> **安全边界提示**：每个 Mod 独立一份 Lua 环境是为了隔离变量与模块名，**不是**防恶意代码的进程沙箱。CCB 开放完整 Lua 5.4 标准库（`io`、`os`、`debug`、`load`、`package` 等），默认信任玩家自己安装并启用的 Mod。

### 静态数据长什么样（`*.data.lua`）

纯静态数据文件直接调用 `ccb.content.define_*` 注册条目，不需要自己写 `add(...)`：

```lua
local ccb = require("ccb")

ccb.content.define_ascii_art {
    id = "example_cleanwater_cell",
    lines = {
        "<color_c_light_blue>[===]</color>",
    },
}
```

- **`ordered_data_files = true`**：写在 `mod.lua` 里，告诉引擎按顺序扫描 `data_path` 下的 `*.data.lua`。
- **`ccb.content.is_mod_active(mod_id)`**：可在 `.data.lua` 里判断某个其他 Mod 有没有一起启用。
- **热重载什么时候能用**：调试菜单里的 **Game → Reload Lua Mod scripts** 可以在不重启游戏的情况下重新加载 `main.lua` 脚本逻辑，但**前提是静态内容没有变动**，且当前没有 Mod 的 Lua 代码正在执行中。改了静态数据就需要重启或重载世界。

---

## 2. 为什么不能把人物或物品句柄直接存进存档？

通过 `ccb.services.handles.avatar()` 拿到的 `GameHandle`（以及 `MapTileToken`、`OvermapTileToken`、`MissionToken` 等专用令牌）只是一张 **“临时的房间号门牌”**，Lua 永远不会直接拿到 C++ 裸指针。

一旦对象死亡、被用掉销毁、走出加载区块，或者你读档、热重载了脚本，旧门牌就会立刻作废（`handle:is_valid()` 变成 `false`）。所以每次使用前都先检查一下：

```lua
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

local snap = ccb.services.characters.snapshot(avatar)
if snap.ok and snap.value then
    ccb.services.message("当前角色：" .. tostring(snap.value.name))
end
```

- **`avatar:is_valid()`**：返回布尔值。为 `false` 时说明这个临时句柄已经过期，继续拿它调服务会直接失败。
- **`snap.ok`**：大部分领域读写服务会返回一个结果表 `{ ok, value, error = { code, message } }`。先看 `snap.ok`，成功再读 `snap.value`，失败就看 `snap.error`。不同服务的返回值区别详见 [ccb.services 返回值与常见踩坑指南](reference/services-contracts.md)。

---

## 3. 关掉游戏再读档，数据存在哪里？

普通 Lua 全局变量**不会**写进存档。想让数据跨存档保留，请用 `ccb.state`：

```lua
-- 记录当前角色拿过几次护符（多人模式各自独立）
local count = ccb.state.character.get("charm_uses", 0)
ccb.state.character.set("charm_uses", count + 1)

-- 需要删掉某个键时，直接设为 nil
ccb.state.character.set("old_flag", nil)
```

### 两个作用域怎么选？

| 接口 | 绑定范围 | 常见用途 |
| --- | --- | --- |
| `ccb.state.character` | 当前角色（多人模式各自独立） | 角色专属进度、冷却计数、个人标记 |
| `ccb.state.world` | 整个世界存档（当前 Mod 独立命名空间） | 全局事件进度、世界阶段开关 |

可用方法都是 `.get(key, fallback)`、`.set(key, value)` 与 `.keys(after_key?, limit?)`。

### 能存什么、不能存什么、容量上限是多少？

- **允许存**：数字、布尔值、字符串、绝对方格坐标 `TripointCoord`（`tripoint_abs_ms`）、显式空值 `ccb.services.types.null`，以及**稠密数组**（最多 **`512`** 个节点、**`8`** 层嵌套）。
- **禁止存**：`GameHandle`、函数或稀疏表（中间跳下标的表）。
- **精确容量红线**：
  - 单个作用域最多 **`1,024`** 个键，键名 **`<= 256`** 字节；
  - 单个字符串 **`<= 64 KiB`**，单个值 **`<= 512 KiB`**；
  - 单个角色状态总大小 **`<= 1 MiB`**，世界状态文件 **`<= 16 MiB`**。

---

## 4. 定时与周期任务（`ccb.tasks`）

用 `ccb.tasks.after(turns, handler_id, payload, payload_version, scope, actor, participants)` 或 `ccb.tasks.every(...)` 安排延后执行。

- 存档里存的是**回调名 + 版本号 + 对象永久编号**，而不是临时句柄。
- 读档后，引擎会自动重新换发新的 `GameHandle` 传给回调（`task.actor`、`task.participants`）。
- 如果目标对象刚好在未加载区块，任务会自动顺延 **`3,600`** 回合再重试，不会直接丢掉。
- Mod 升级改了 `payload` 结构时，注册 `ccb.runtime.migrate_task_payload(handler_id, from_version, to_version, callback)` 就能平滑迁移旧存档里的任务。

<details>
<summary>给引擎开发者：展开查看底层缓存、GC 暂停与四重校验细节</summary>

- **Stage 1（`ordered_data.cpp`）**：`ordered_data_session` 初始化单个共享 `sol::state`，但为每个 `.data.lua` 创建独立 `env` 表（`__index` 指向全局表）。纯静态记录通过 `native_flex_writer` / `static_fb_capture` 捕获 FlatBuffer 二进制缓存（文件大小与 mtime 未变时重放）；一旦触发 `require(...)` 或动态路径则标记 tainted 并回退常规执行。
- **Stage 2（`mod_lifecycle.cpp`、`transaction_apply_core.cpp`）**：执行 `main.lua` 顶层代码时调用 `lua_gc(..., LUA_GCSTOP)` 暂停增量 GC；`apply_prepared_content` 在解析跨 Mod 继承后统一 `finalize`，失败则按注册逆序调用 `rollback_runtime_content`。`mod.lua` 由独立轻量状态机读取，要求返回唯一一个 `ccb.ModDefinition` 值。
- **热重载安全守卫（`mod_lifecycle.cpp:590-630`）**：`reload_active_mods` 会检查 `lua_getstack` 确认无活跃 Lua 调用栈，检查 `script_reload_in_progress` 防重入，并断言 `prepared_content_fingerprint() == active_fingerprint`。
- **句柄四重校验（Fail-Closed）**：每次调用联合校验 Owner Mod ID、`runtime_generation`、`world_generation` 与 `identity_generation`。
- **数值精度**：持久化数值采用 IEEE-754 往返精度（上限源码：`script_persistent_state.h:88-92`、`rt_lifecycle_internal.h:32-33`、`lua_platform_values.cpp:432`、`lua_platform_runtime_internal.h:96-99`）。

</details>

---

## 相关页面

- [Lua Platform v1：从零到运行](overview.md)
- [事件钩子、拦截、状态持久化与多人 Co-op 规则](cookbook/hooks-state-and-coop.md)
- [运行时回调与钩子 API 参考](reference/runtime-and-events.md)
- [持久化状态与定时任务 API 参考](reference/state-tasks-presentation.md)
