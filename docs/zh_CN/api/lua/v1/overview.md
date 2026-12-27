---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.overview
title: 10 分钟跑通脚本
language: zh_CN
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 60
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/templates/minimal/main.lua
- data/lua/templates/complete/main.lua
- data/mods/Lua_First_Example/mod.lua
- data/mods/Lua_First_Example/main.lua
- tools/create_lua_mod.py
- tools/lua_api/mod_sdk.py
source_symbols:
- ModDefinition
- ccb.runtime.handler
- ccb.runtime.on
source_queries:
- require("ccb")
- world_ready
source_fingerprint: 8e682db0bd53619b60b8973691ed10b74281de42277b5cf57ed684292146bb75
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 9c78228ee3c0c9799eab0eb9eff38c0992ff41da3c7688d5b2a5d0a300887dd8
prerequisites: []
depends_on: []
redirect_from: []
supersedes:
- api.lua.v1.overview
license: CC-BY-SA-3.0
attribution: CCB contributors; see source paths and Git history.
example_validation_ids:
- lua-mod-load
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: lua-api
risk_level: high
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/overview/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/overview/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/overview/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/overview/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/templates/minimal/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/templates/minimal/main.lua
- path: data/lua/templates/complete/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/templates/complete/main.lua
- path: data/mods/Lua_First_Example/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/mod.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/create_lua_mod.py
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/mod_sdk.py
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.platform-v1.overview%29%3A+&body=Document+ID%3A+api.lua.platform-v1.overview%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 脚本入门与总览

《大灾变：净化协议》（CCB）将 **Lua Platform v1** 作为唯一受支持的脚本与内容扩展契约。所有 Mod 统一通过 `local ccb = require("ccb")` 获取游戏能力，不再需要 `modinfo.json` 或 `manifest.json` 清单文件，也不再存在旧版全局 `game.*` 表或 EOC（`effect_on_condition`）脚本树。

本页从 **API 全局视角**讲清 Mod 的目录结构、`mod.lua` 全部 19 项配置字段及默认值、`require("ccb")` 的 10 个顶层入口，并带你从零拼出一套带静态耗材、主动工具、跨存档冷却与定时脉冲的完整闭环。

> 想手把手做完第一个入门项目，可同步阅读 [快速上手教程](../../../mods/quickstart.md) · 查现成代码片段去 [常用写法速查](cheatsheet.md) · 查全量签名去 [Mod API 首页](index.md) 与 [游戏事件与钩子字典](hooks-reference.md)。

---

## 目录结构与模块解析

CCB 的 Mod 发现器以文件夹为单位工作，不强制规定任何子目录层级，只认根目录下的入口脚本。

### 最小结构与推荐分层

一个能被引擎加载的最小 Mod 只需要一个文件夹和一份 `main.lua`；如果只发静态数据或修改世界选项，甚至可以只放 `mod.lua` 与 `*.data.lua` 而省略 `main.lua`。随着项目变大，推荐按“静态数据 `content/` + 运行时行为 `runtime/`”组织：

```text
my_first_mod/
├── mod.lua                  # 可选：声明 Mod 名称、依赖、世界选项与静态加载开关
├── main.lua                 # 主入口：注册命名回调、配方构建器、事件与动态对话
├── content/                 # 推荐：按序加载的纯静态定义（需开启 ordered_data_files）
│   └── items.data.lua
├── runtime/                 # 推荐：游戏进入世界后的交互、状态与定时任务逻辑
│   └── beacon.lua
├── .luarc.json              # 可选：VS Code / LuaLS 智能补全配置（运行时忽略）
└── .ccb-sdk/                # 可选：本地 API 类型声明快照（运行时忽略）
```

### 模块查找顺序

每个已启用的 Mod 拥有各自独立的 Lua 5.4 虚拟机与 `package.loaded` 缓存表，调用 `require(name)` 时按以下优先级解析：

- **`require("ccb")`**：保留入口，始终返回绑定到当前 Mod 身份的 Platform v1 根表。
- **`require("ccb_hooks")` 与 `require("std.*")`**：内置纯 Lua 平台库，包含跨 Mod 扩展钩子 SDK 以及 `std.table`、`std.math`、`std.variables`、`std.task_migrations` 四个工具模块。
- **Mod 本地相对模块**：例如 `require("runtime.beacon")` 会优先查找 `<Mod根目录>/runtime/beacon.lua` 与 `<Mod根目录>/runtime/beacon/init.lua`，不同 Mod 内同名子模块互不冲突。
- **标准 Lua 5.4 与原生扩展库**：本地未命中时回退到宿主 `package.path` 与 `package.cpath`（同时支持加载 Mod 根目录下的 `?.so` 或 Windows `?.dll`，由作者自行保证目标平台 ABI 兼容）。

---

## 元数据与配置项

当你需要指定 Mod 在列表中的多语言名称、控制与其他 Mod 的加载先后顺序、启用 `*.data.lua` 静态加载或覆盖世界外部选项时，在根目录新建 `mod.lua`。

`mod.lua` 必须返回**恰好一个** `ccb.ModDefinition` 对象：

```lua
-- mod.lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("净水信标示例"),
    description = ccb.content.text("演示静态耗材、主动信标、存档冷却与定时脉冲。"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
}
```

> **转发模块时的单返回值陷阱**：Lua 5.4 的 `require("...")` 首次加载模块时会返回“模块值”和“加载路径”两个结果。如果 `mod.lua` 需要返回另一个文件的定义，必须用圆括号包裹写为 `return (require("my_meta"))`，否则加载器会因收到两个返回值而拒绝该 Mod。

### 基础身份与入口

`ccb.ModDefinition` 接收的配置表（[`ModDefinitionOptions`](reference/entrypoint-and-core.md#moddefinitionoptions)）支持以下身份与加载路径字段：

| 字段名 | 类型 | 默认值 | 作用与校验边界 |
| --- | --- | --- | --- |
| `id` | `string` | 文件夹名 | Mod 稳定唯一 ID，1–256 字节，不能包含 `#` 或空字节 `\0`。 |
| `name` | `string \| LocalizedText` | 解析后的 `id` | 玩家可见名称，1–512 字节；可用 `ccb.content.text(...)` 标记单数延迟翻译。 |
| `version` | `string` | `""` | 作者自定义版本号，非空时限 1–128 字节。 |
| `description` | `string \| LocalizedText` | `""` | 列表详情说明，最多 4,096 字节；仅接受单数文本，传入 `plural_text` 会报错。 |
| `entry` | `string` | `"main.lua"` | 相对于 Mod 根目录的主脚本路径（`<= 4096` 字节，禁止越出根目录）；声明了静态数据或世界选项时可省略主脚本文件。 |
| `data_path` | `string` | `""` | 扫描 JSON 与 `*.data.lua` 静态文件的子目录（相对于根目录）；`entry` 与 `require` 仍从根目录起算。 |
| `ordered_data_files` | `boolean` | `false` | 设为 `true` 时，在世界静态数据阶段按原生顺序自动加载 `data_path` 及联动目录下的 `*.data.lua`。 |
| `load_with_data` | `boolean` | `false` | 设为 `true` 时，在世界静态数据加载位置按 Mod 及联动顺序直接执行静态 `entry`。 |

### 依赖兼容与世界选项

其余 11 个字段控制加载排序、创世列表分类、加载画面以及外部世界参数覆盖：

| 字段名 | 类型 | 默认值 | 作用与校验边界 |
| --- | --- | --- | --- |
| `dependencies` | `string[]` | `{}` | 必须在当前 Mod 之前加载的唯一 Mod ID 稠密数组（1 起始连续下标，最多 256 项）。 |
| `conflicts` | `string[]` | 未设置 | 与当前 Mod 互斥的 Mod ID 稠密数组（最多 256 项），同时启用时阻止建档。 |
| `authors` | `string[]` | `{}` | 作者署名稠密字符串数组（最多 256 项）。 |
| `maintainers` | `string[]` | 未设置 | 当前维护者署名稠密字符串数组（最多 256 项）。 |
| `category` | `string` | `""` | Mod 管理器中的已有分类 ID。 |
| `core` | `boolean` | `false` | 是否作为核心本体包（每个世界仅选一个核心包）。 |
| `obsolete` | `boolean` | `false` | 设为 `true` 后从新建世界列表隐藏，仅保留给已启用该 Mod 的旧存档继续加载。 |
| `loading_images` | `string[]` | 未设置 | 相对于 Mod 目录树的加载背景图路径稠密数组。 |
| `disable_other_loading_screens` | `boolean` | `false` | 设为 `true` 时仅展示本 Mod 的 `loading_images`，屏蔽前置加载图。 |
| `world_options` | `table<string, boolean\|number\|string>` | `{}` | 在本 Mod 数据加载完毕后立即生效的世界或外部选项键值表（整数限 32 位 `int`，浮点限有限 `float`）。 |
| `interaction_world_options` | `table<string, table<...>>` | `{}` | 以联动同伴 Mod ID 为键的嵌套选项表，仅在该同伴 Mod 同时启用并加载完对应联动数据后按序覆盖。 |

---

## 十大顶层入口

调用 `local ccb = require("ccb")` 返回的表（[`CcbPlatformV1`](reference/entrypoint-and-core.md#ccbplatformv1)）一共只有 **10 个顶层字段**。按它们在游戏生命周期里生效的阶段记忆，就不会在错误的时机调错接口：

| 顶层入口 | 生效阶段 | 用白话说清它负责什么 | 对应参考字典 |
| --- | --- | --- | --- |
| `ccb.platform_version` | 全程可读 | 平台主版本号常量，当前固定为整数 `1`；建议在 `main.lua` 首行用 `assert` 校验。 | [入口与核心类型](reference/entrypoint-and-core.md#ccbplatformv1) |
| `ccb.ModDefinition` | `mod.lua` 发现期 | 校验并构造 Mod 元数据对象，供 `mod.lua` 作为唯一返回值交回加载器。 | [入口与核心类型](reference/entrypoint-and-core.md#moddefinition) |
| `ccb.content` | `.data.lua` 与 `main.lua` 加载期 | 注册新物品、配方、怪物、法术、突变、地形和静态对话；提供 `.data.lua` 专用的 `define_*` 与 `main.lua` 事务化构建器。 | [内容定义与构建器](reference/content.md) |
| `ccb.runtime` | `main.lua` 加载期注册，运行期派发 | 给回调函数命名并标注载荷版本（`handler`），订阅生命周期事件（`on`）、62 个同步引擎钩子（`hook`）、角色周期策略与任务迁移规则。 | [运行时与事件载荷](reference/runtime-and-events.md) |
| `ccb.dialogue` | `main.lua` 加载期注册 | 用 Lua 函数动态生成 NPC 台词与选项（`register_topic`），或向原版既有话题无损追加回复（`extend_topic`）。 | [NPC 对话系统](reference/dialogue.md) |
| `ccb.services` | `world_ready` 之后 | 操作鲜活游戏世界的总入口：包含 22 个顶层快捷函数和 68 个领域模块（角色、战斗、背包、地图、载具、NPC、时间等）。 | [游戏接口总览](reference/services.md) |
| `ccb.state` | `world_ready` 之后 | 随存档自动落盘的键值存储，分 `ccb.state.world`（全服共享但按 Mod 隔离）和 `ccb.state.character`（按角色独立）。 | [状态、任务与界面表现](reference/state-tasks-presentation.md#ccbplatformstate) |
| `ccb.tasks` | `world_ready` 之后 | 存盘读档后依然准时触发的回合定时器（`after` 单次、`every` 周期、`cancel` 取消，以及角色行动回合队列）。 | [状态、任务与界面表现](reference/state-tasks-presentation.md#ccbplatformtasks) |
| `ccb.presentation` | `world_ready` 之后的运行回调中 | 向玩家弹出选项菜单（`choose`）、确认框（`confirm`）、文本输入框（`input_text`）、通知（`notice`）、音效与实时自绘窗口（`canvas`）。 | [状态、任务与界面表现](reference/state-tasks-presentation.md#ccbplatformpresentation) |
| `ccb._hooks_native` | 内部桥接 | 供内置 `ccb_hooks` 模块使用的底层 C++ 注册桥；编写业务脚本时请调用 `require("ccb_hooks")`，不要直接访问该字段。 | [跨 Mod 钩子 SDK](reference/native-hooks.md) |

---

## 完整功能走查

下面用 4 个短文件拼出一个可运行的完整功能闭环：定义一枚静态“净水电容”（`my_filter_cell`），制作一台可反复激活的“便携恢复信标”（`my_recovery_beacon`），激活时扣除 1 枚电容、记录 60 回合角色冷却，并在 10 回合后自动为角色恢复 80 点耐力。

### 声明项目配置

先在 Mod 根目录放置 `mod.lua`，开启 `ordered_data_files = true` 以便引擎自动扫描 `*.data.lua`：

```lua
-- my_first_mod/mod.lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("便携恢复信标"),
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true,
}
```

### 定义静态耗材

在 `content/items.data.lua` 中使用 `ccb.content.define_item` 注册纯静态耗材。静态阶段文件没有动态副作用时，下次启动游戏会自动重放二进制缓存：

```lua
-- my_first_mod/content/items.data.lua
local ccb = require("ccb")

ccb.content.define_item {
    id = "my_filter_cell",
    category = "spare_parts",
    name = ccb.content.plural_text("purifier capacitor", "purifier capacitors"),
    description = ccb.content.text("为便携恢复信标供能的一次性净水电容。"),
    symbol = "=",
    color = "light_cyan",
    mass = "80 g",
    volume = "50 ml",
}
```

- `mass` 与 `volume` 在 `define_item` 中直接支持 `"80 g"`、`"50 ml"` 这类带原生单位的字符串；`plural_text` 确保英文环境下单复数名称都能正确展示。

### 编写交互与冷却逻辑

新建 `runtime/beacon.lua` 存放世界就绪后的回调函数。注意**绝不在模块顶层直接调用 `ccb.services` 或 `ccb.state`**，所有世界读写都放在触发回调内部执行：

```lua
-- my_first_mod/runtime/beacon.lua
local ccb = require("ccb")
local M = {}

function M.on_world_ready(payload)
    if payload and payload.new_game then
        ccb.services.message("便携恢复信标配方已解锁，可在制作菜单中合成。")
    end
end

function M.on_pulse_tick(task)
    if task.actor and task.actor:is_valid() then
        ccb.services.needs.modify(task.actor, { stamina = 80 })
        ccb.services.message("信标脉冲生效，体力恢复了一截！")
    end
end
```

接着在同一文件末尾补上主动使用物品回调 `M.on_use_beacon` 并返回模块表 `M`：

```lua
-- 接续 my_first_mod/runtime/beacon.lua
function M.on_use_beacon(context)
    local now = ccb.services.turn()
    if ccb.state.character.get("beacon_ready_turn", 0) > now then
        context:message("信标仍在散热冷却中。")
        return 0
    end
    local cell = ccb.services.types.id("item", "my_filter_cell")
    if not ccb.services.inventory.consume(context.character, cell, 1).ok then
        context:message("需要携带 1 枚净水电容才能启动信标。")
        return 0
    end
    ccb.state.character.set("beacon_ready_turn", now + 60)
    ccb.tasks.after(10, "my_beacon_pulse", { bonus = 80 }, 1, "character", context.character)
    context:message("已消耗 1 枚电容，10 回合后将释放恢复脉冲。")
    return 0
end

return M
```

- **`context.character` 与返回值**：物品 `:on_use` 回调收到的 `context` 自带使用者句柄 `context.character` 与消息辅助 `context:message(...)`；返回整数 `0` 表示本次激活不扣减信标自身的充能。
- **跨存档安全**：冷却回合号存在 `ccb.state.character` 中（多人联机时每位玩家互不干扰）；10 回合后的脉冲通过 `ccb.tasks.after` 绑定 `context.character`，就算玩家在第 5 回合存盘退出、第二天重新读档，剩余 5 回合走完后脉冲依然会准确落在同一角色身上。

### 装配主脚本与配方

最后编写根目录的 `main.lua`，把命名回调、生命周期订阅、主动工具构建器和合成配方一次性装配起来：

```lua
-- my_first_mod/main.lua
local ccb = require("ccb")
assert(ccb.platform_version == 1, "需要 CCB Lua Platform v1")
local beacon = require("runtime.beacon")

ccb.runtime.handler("my_beacon_ready", beacon.on_world_ready, 1)
ccb.runtime.handler("my_use_beacon", beacon.on_use_beacon, 1)
ccb.runtime.handler("my_beacon_pulse", beacon.on_pulse_tick, 1)
ccb.runtime.on("world_ready", "my_beacon_ready")

local tool = ccb.content.Item {
    id = "my_recovery_beacon",
    name = ccb.content.text("便携恢复信标"),
    description = ccb.content.text("插入净水电容后可释放耐力恢复脉冲。"),
    symbol = "*",
}
tool:mass_grams(220)
tool:volume_ml(150)
tool:material("steel", 1)
tool:on_use("my_use_beacon", "启动恢复脉冲")
ccb.content.add(tool)
```

再在 `main.lua` 底部补上它的自动解锁配方：

```lua
-- 接续 my_first_mod/main.lua
local recipe = ccb.content.Recipe {
    id = "my_recovery_beacon",
    result = "my_recovery_beacon",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 600,
    autolearn = true,
}
recipe:component_any { { id = "scrap", count = 2 }, { id = "steel_chunk", count = 1 } }
ccb.content.add(recipe)
```

- **先注册 `handler` 还是先 `add`？** 只要都在 `main.lua` 顶层同步执行完毕即可。引擎会在 `main.lua` 跑完后统一校验 `:on_use("my_use_beacon", ...)` 引用的回调名是否已存在；如果拼错名字，整个 Mod 的候选事务会自动回滚并给出清晰报错。

---

## 脚手架与运行验证

### 生成骨架与补全配置

不想手建目录时，用仓库自带的 `tools/create_lua_mod.py` 可一键生成带 `.luarc.json` 和 `.ccb-sdk/ccb.lua` 类型提示的完整项目骨架（`--template` 默认 `minimal`，传 `complete` 会附带分层示例目录）：

```sh
python3 tools/create_lua_mod.py /path/to/my_first_mod --template complete

# 若已有现成 Mod 目录，可单独注入编辑器 SDK 并执行 LuaLS 静态类型检查：
python3 tools/lua_api/mod_sdk.py init /path/to/my_first_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_first_mod
```

### 命令行加载与模拟

把 `my_first_mod` 放入独立测试用户目录的 `mods/` 下，使用 `--check-mods` 即可实测引擎能否完整通过静态数据加载与主脚本事务校验：

```sh
mkdir -p /tmp/ccb-mod-check/config /tmp/ccb-mod-check/mods
# 将 my_first_mod 放入 /tmp/ccb-mod-check/mods/
# validation: lua-mod-load
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_first_mod
```

退出码为 `0` 代表所有静态条目、配方引用和 Lua 语法均已通过校验。在无图形环境的终端或 CI 中，还可以直接用 `ccb_headless` 执行快速验证与确定性回合模拟：

```sh
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/

# 离线查看存档目录里的 lua_platform_world.json 或角色状态文件：
python3 tools/lua_api/inspect_state.py /path/to/save/lua_platform_world.json
```

---

## 版本兼容与进阶阅读

Platform v1 遵循明确的版本稳定承诺：建议在 `main.lua` 首行保留 `assert(ccb.platform_version == 1)`；每轮版本进入 RC 候选发布后公开接口即行冻结，整个稳定版周期内不会删除或做破坏性改名；未来只有在确需引入不兼容契约变更时，才会升级到 `platform_version == 2`。

- **必读底层机制**
  - [加载顺序与存档规则](lifecycle-and-architecture.md)：吃透两阶段加载时间线、`GameHandle` 四重失效条件、`ccb.state` 精确配额与 `ccb.tasks` 存档迁移。
  - [接口返回值与常见坑](reference/services-contracts.md)：分清 `CcbResult` 信封、直出分页表与纯值函数的判错姿势。
- **常见玩法做法**
  - [物品、护甲、多口袋容器与配方](cookbook/items-and-recipes.md) · [主动物品、状态效果、突变、法术与定时任务](cookbook/active-items-buffs-and-tasks.md)
  - [怪物、特殊攻击、物品组与地图生成](cookbook/monsters-and-mapgen.md) · [对话树、派系、营地与任务](cookbook/dialogue-and-missions.md)
  - [事件钩子、跨存档状态与多人联机规则](cookbook/hooks-state-and-coop.md) · [旧版 JSON 与 EOC 迁移指南](cookbook/cdda-eoc-migration.md)
- **分卷 API 参考字典**
  - 基础与注册：[入口与核心类型](reference/entrypoint-and-core.md) · [内容定义与构建器](reference/content.md) · [运行时与事件载荷](reference/runtime-and-events.md) · [跨 Mod 钩子 SDK](reference/native-hooks.md)
  - 对话与状态：[NPC 对话系统](reference/dialogue.md) · [静态对话与界面组件](reference/declarative-dialogue.md) · [状态、任务与界面表现](reference/state-tasks-presentation.md)
  - 六大玩法服务：[游戏接口总览](reference/services.md)（[角色与属性](reference/services-characters.md) · [战斗、怪物与法术](reference/services-combat.md) · [物品、背包与交易](reference/services-items.md) · [世界、地图与载具](reference/services-world.md) · [NPC、派系与任务](reference/services-npcs.md) · [时间、弹窗与工具](reference/services-utility.md)）
  - 全局检索：[全部类与函数 A–Z 索引](reference/class-index.md) · 仓库内置完整范例 `data/mods/Lua_First_Example/`
