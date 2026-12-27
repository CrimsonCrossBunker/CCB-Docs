---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.layout-and-loading
title: Mod 目录与加载规则
language: zh_CN
status: active
doc_type: tutorial
audiences:
- mod-author
- api-user
- new-contributor
owners:
- CCB maintainers
reviewers:
- Documentation reviewers
review_interval_days: 90
last_human_reviewer: Pending human review
source_paths:
- data/lua/LUA_FIRST_PLATFORM.md
- data/lua/types/ccb_platform_v1.d.lua
- data/mods/Lua_First_Example/mod.lua
- data/mods/Lua_First_Example/main.lua
source_symbols:
- ModDefinition
- CcbModsApi
- CcbOptionsApi
- CcbRegistryApi
- CcbSafetyApi
source_queries: []
source_fingerprint: c0ee6b05cb96d0b81d8f0e863c8345d7b3264dd33890b8aa3f55211d58ebe6c7
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 4dd5701afd0fbfc101482094304f58a59a9bc16e62fe4be83899ade6310aa7e6
prerequisites:
- mods.quickstart
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids: []
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/layout-and-loading/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/layout-and-loading/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/layout-and-loading/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/layout-and-loading/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/mods/Lua_First_Example/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/mod.lua
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.layout-and-loading%29%3A+&body=Document+ID%3A+mods.layout-and-loading%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod 目录与加载规则

在[快速入门](quickstart.md)中，我们只用 `mod.lua` 和 `main.lua` 两个文件就跑通了第一枚护符。当你的 Mod 逐步扩展到几十种物品、多套运行时机制、可选跨 Mod 联动与多语言词条时，搞清引擎如何扫描目录、按什么顺序加载文件、出错时怎样回滚，能帮你避开绝大多数结构性踩坑。

本章完整拆解 CCB Lua Mod 的工程结构与生命周期规则，并系统讲解运行期最常用的 8 个底层查询与自检接口模块：`ccb.services.mods`、`ccb.services.options`、`ccb.services.gameplay`、`ccb.services.registry`、`ccb.services.types`、`ccb.services.enums`、`ccb.services.constants` 与 `ccb.services.safety`。

## 引擎如何隔离与加载 Mod

CCB 内置唯一的 Lua Platform v1 脚本引擎。游戏启动或载入存档时，加载器会同时扫描内置数据目录 `data/mods/` 与玩家用户目录 `mods/` 下的子文件夹。只要某个目录根目录包含 `main.lua` 或 `mod.lua`，引擎就会将其识别为原生 Lua Mod。

整套加载与运行机制建立在四条核心保障之上：

- **每 Mod 独立虚拟机**：每个启用的 Mod 都拥有独立的 Lua 5.4 状态机（`lua_State`），全局变量、模块缓存与所有权身份互不串扰。所有游戏能力均通过 `local ccb = require("ccb")` 获取，不存在全局 `game` 表或旧版 EOC 脚本层。
- **可信代码与完整标准库**：玩家主动勾选的 Mod 按可信代码运行，开放完整的 Lua 5.4 标准库与本地模块加载器；引擎在首次发现并执行外部 `mod.lua` 前会向玩家发出会话级执行风险提示。
- **原子内容事务与自动回滚**：启动阶段提交的全部物品、配方、怪物与地图规则都会先进入候选内容事务（`content_transaction`）。一旦某条引用缺失、单位越界或脚本报错，该候选事务会按注册逆序完整回滚，绝不向游戏注册表残留半截坏数据。
- **代际校验句柄安全**：运行期拿到的角色、物品、怪物或载具句柄（`GameHandle`）同时绑定所属 Mod 身份、脚本运行时代次与世界代次。世界切换、实体销毁或脚本重载后，旧句柄会自动失效并在调用时安全拦截，不会引发野指针崩溃。

## 标准目录结构与模块拆分

最小可运行的 Mod 只需要根目录下的一个 `main.lua`（纯静态数据或世界选项 Mod 甚至可以只保留 `mod.lua` 与数据文件）。在中大型工程中，推荐按“元数据、静态数据、总装入口、运行时逻辑、编译语言包”五块职责组织目录：

```text
my_cleanwater_mod/
├── mod.lua                         -- 元数据清单：ID、标题、依赖、冲突与数据开关
├── main.lua                        -- 总装入口：注册 handler、绑定事件、提交构建器
├── data/                           -- 静态有序数据目录（配合 data_path 与 ordered_data_files）
│   ├── 01_materials.data.lua       -- 先定义基础材质与自定义旗标
│   ├── 02_items.data.lua           -- 再用 define_item 批量注册工具与护甲
│   └── mod_interactions/           -- 可选跨 Mod 联动数据目录
│       └── aftershock_exoplanet/   -- 仅当对应联动 Mod 一并启用时才会扫描加载
│           └── 01_compat.data.lua
├── content/                        -- 由 main.lua 通过 require 加载的构建器子模块
│   └── recipes.lua
├── runtime/                        -- 运行期回调、定时任务、对话与界面逻辑子模块
│   ├── bootstrap.lua
│   └── radar.lua
└── lang/                           -- 外部用户 Mod 编译后的 gettext 翻译目录
    └── mo/
        └── zh_CN/
            └── LC_MESSAGES/
                └── my_cleanwater_mod.mo
```

加载器不会强制要求 `content/` 或 `runtime/` 这两个文件夹名；如果你在工程根目录保留了脚手架生成的 `.luarc.json` 与 `.ccb-sdk/`，它们仅用于编辑器 LuaLS 自动补全，引擎运行时会自动忽略。

### 批量数据文件的排序规则

当你在 `mod.lua` 中显式开启 `ordered_data_files = true` 时，引擎会在世界数据加载阶段递归扫描 Mod 根目录（若设置了 `data_path`，则仅扫描该相对子目录）下的所有 `*.data.lua` 文件，并在同一个共享有序加载虚拟机中批量执行它们。

文件执行顺序完全确定，绝不依赖操作系统文件系统的随机遍历次序：

1. **目录广度优先与字典序**：扫描器按子目录层级广度优先收集文件，并按相对路径与文件主名（去掉后缀后的词干）的字节字典序升序排列。使用 `01_flags.data.lua`、`02_items.data.lua`、`03_monsters.data.lua` 这样的数字前缀，就能精确锁定同包内的先后顺序。
2. **同名槽位内 JSON 先于 Lua**：当同一槽位下同时存在同名 `.json`、分片文件 `.data-part-000000` 与 `.data.lua` 时，引擎固定先加载无编号 `.json`，再按六位数字递增加载 `.data-part-NNNNNN`，最后执行 `.data.lua`。因此 `.data.lua` 可以直接继承同目录 JSON 中刚刚声明的抽象模板。
3. **跨 Mod 联动目录自动延后**：常规扫描会先跳过路径中名为 `mod_interactions` 的目录；等所有启用 Mod 的主数据跑完对应轮次后，引擎再按已启用伴随 Mod 的原生联动顺序依次执行 `mod_interactions/<伴随ModID>/` 下的 `.data.lua`。

下面是一个开启有序数据扫描并把静态目录收敛到 `data/` 文件夹的 `mod.lua` 示例：

```lua
local ccb = require("ccb")

-- 返回唯一的 ModDefinition 元数据对象，启用 data/ 下的 *.data.lua 自动排序加载
return ccb.ModDefinition {
    id = "my_cleanwater_mod",
    name = ccb.content.text("净水战术扩展包"),
    description = ccb.content.text("演示多文件工程结构、有序数据与运行时自检工具。"),
    version = "1.0.0",
    dependencies = { "ccb" },
    -- 仅在 data/ 子目录下扫描 JSON 与 *.data.lua，避免误扫 runtime/ 脚本
    data_path = "data",
    -- 开启后引擎会按字典序自动执行 data/ 内的 *.data.lua
    ordered_data_files = true,
}
```

### 子模块加载与根目录解析

在 `main.lua` 或任意子脚本中调用标准 `require("runtime.radar")` 时，CCB 安装在 `package.searchers` 最前端的本地模块查找器会优先以 **Mod 根目录**为基准，依次查找 `runtime/radar.lua` 与 `runtime/radar/init.lua`。注意即使你在 `mod.lua` 里把 `data_path` 设成了 `"data"`，`entry` 入口脚本与 `require` 依然始终从 Mod 根目录开始解析。

拆分多文件模块时，推荐让子模块返回一张纯函数导出表，由 `main.lua` 统一完成命名回调注册与内容组装：

```lua
local ccb = require("ccb")
-- 启动开头先断言平台大版本号为 1，防止跨大版本加载时出现模糊报错
assert(ccb.platform_version == 1, "需要 CCB Lua Platform v1")

-- require 始终从当前 Mod 根目录解析 content/recipes.lua 与 runtime/radar.lua
local recipes = require("content.recipes")
local radar = require("runtime.radar")

-- 注册命名回调：参数 3 的整数 1 为存档任务载荷版本号（payload_version）
ccb.runtime.handler("cleanwater_on_ready", radar.on_world_ready, 1)
ccb.runtime.handler("cleanwater_scan_area", radar.scan_surroundings, 1)

-- 订阅世界就绪生命周期事件，并在加载期提交配方构建器草稿
ccb.runtime.on("world_ready", "cleanwater_on_ready")
recipes.register(ccb)
```

> **留心 Lua 5.4 的 `require` 双返回值**：在 Lua 5.4 中，首次调用 `require("my_meta")` 会同时返回“模块返回值”和“模块文件路径”两个值。而 `mod.lua` 严格要求只返回 **1 个** `ccb.ModDefinition` 对象；如果你在 `mod.lua` 里转发另一个模块，务必外包一层圆括号写成 `return (require("my_meta"))` 丢弃第二个返回值。`require("ccb")` 本身由引擎直接注入，固定只返回 1 张平台根表。

## 元数据清单与加载顺序

`mod.lua` 在 Mod 列表发现阶段就会在独立元数据沙盒里执行。它接收 `ccb.ModDefinition(options)` 构造配置表，用来声明世界创建界面的展示信息、依赖拓扑与世界级外部选项覆写。

`ccb.ModDefinition` 支持的全部配置字段、类型上限与默认值如下：

| 字段名 | 类型 | 默认值与校验边界 |
| --- | --- | --- |
| `id` | `string` | Mod 稳定唯一标识符（`1..256` 字节，禁止包含 `#`）；省略时默认取 Mod 根目录文件夹名 |
| `name` | `string \| LocalizedText` | 世界创建列表显示的标题（`1..512` 字节）；省略时默认回退为解析后的 `id` |
| `description` | `string \| LocalizedText` | 面向玩家的详情简介（最长 `4096` 字节）；只接受单数文本，传入 `plural_text` 会报错 |
| `version` | `string` | 作者自定义版本号文本（`1..128` 字节），用于日志输出与排错核对 |
| `authors` | `string[]` | 作者名单，必须是 `1..N` 连续且无重复项的字符串数组 |
| `maintainers` | `string[]` | 当前维护者名单，同样要求 `1..N` 连续无空洞字符串数组 |
| `category` | `string` | Mod 分类栏代号，如 `"content"`、`"rebalance"`、`"items"`、`"misc_additions"`、`"total_conversion"` |
| `dependencies` | `string[]` | 前置依赖 Mod ID 连续数组（最多 `256` 个唯一 ID），引擎保证它们先于本 Mod 加载；常规扩展填 `{ "ccb" }` |
| `conflicts` | `string[]` | 与本 Mod 互斥的 Mod ID 数组；玩家在建档界面无法同时启用冲突双方 |
| `core` | `boolean` | 默认 `false`；设为 `true` 表示核心基础包（每个世界必须以唯一的核心包作为加载起点，原版核心为 `"ccb"`） |
| `obsolete` | `boolean` | 默认 `false`；设为 `true` 时从“新建世界”列表中隐藏，但已启用它的旧存档仍可正常读取运行 |
| `entry` | `string` | 相对于 Mod 根目录的入口脚本路径（最长 `4096` 字节），默认 `"main.lua"`；声明了静态数据或世界选项的 Mod 可省略 `main.lua` |
| `data_path` | `string` | 相对于 Mod 根目录的静态数据子目录；限制 JSON 与 `*.data.lua` 扫描范围，不影响 `entry` 和 `require` |
| `ordered_data_files` | `boolean` | 默认 `false`；设为 `true` 时按槽位字典序在数据加载期执行目录及联动目录中的 `*.data.lua` |
| `load_with_data` | `boolean` | 默认 `false`；设为 `true` 时在世界数据加载期按原生 Mod 与联动顺位立即执行静态入口 |
| `world_options` | `table<string, boolean\|number\|string>` | 在本 Mod 数据加载完毕后、下一个 Mod 开始前覆写的世界或外部选项键值表 |
| `interaction_world_options` | `table<string, table<string, boolean\|number\|string>>` | 以已启用伴随 Mod ID 为键的嵌套选项表，在对应伴随联动数据加载后立即生效 |
| `loading_images` | `string[]` | 相对于 Mod 目录树的加载界面背景图文件名数组 |
| `disable_other_loading_screens` | `boolean` | 默认 `false`；设为 `true` 时用本 Mod 的 `loading_images` 替换前置加载画面 |

### 依赖解析与冲突拦截

当玩家在“创建世界”勾选一批 Mod 时，Mod 管理器会先执行拓扑排序与约束校验：

- **核心包置顶**：`core = true` 的核心包（标准游戏为 `"ccb"`，历史旧别名 `"dda"` 在查询中会自动规范化为 `"ccb"`）固定排在加载顺序第 `0` 位。
- **依赖先行**：若 Mod B 的 `dependencies` 声明了 `{"ccb", "mod_a"}`，加载器保证 `ccb` 与 `mod_a` 的静态数据、`world_options` 及 `main.lua` 均先于 Mod B 执行。因此 Mod B 可以放心通过 `copy_from` 继承 `mod_a` 的物品，或用 `ccb.content.replace` 覆盖它的定义。
- **缺失与环路拦截**：如果前置依赖未安装、存在循环依赖，或者同时勾选了列在 `conflicts` 中的互斥 Mod，建档或 `--check-mods` 会直接拒绝启动并指出具体冲突 ID。
- **平滑退役旧包**：维护大型合集时，若某个旧子包已合并进主包，只需在旧子包的 `mod.lua` 里加上 `obsolete = true`，新玩家建档时不会再误选它，而老玩家的旧存档也不会因为找不到 Mod 目录而报错。

### 事务校验与出错自动回滚

CCB 不会在脚本每调一次构建器函数时就立刻往底层 C++ 全局表硬塞数据，而是围绕整个加载阶段维护一条严密的**原子内容事务**：

1. **暂存草稿**：执行 `*.data.lua` 与 `main.lua` 期间，所有 `ccb.content.*` 调用都在当前 Mod 专属的候选事务中登记草稿与操作类型（新增、替换、局部编辑、合并或扩展）。
2. **引用解析与继承合并**：脚本跑完后，引擎按确定性依赖顺序展开 `copy_from` 继承链，校验材质、技能、弹药类型、掉落组与命名 `handler` 是否真实存在，并统一计算派生属性缓存与静态内容指纹。
3. **原子提交或逆序回滚**：全部校验通过后，候选事务一次性调用 `commit` 封存生效；只要任意一步抛出 Lua 异常或校验失败，事务立即执行 `discard()`，按登记逆序逐条撤销物品、配方、怪物、角色系统、界面与世界生成表的修改，同时作废该候选运行时的所有权令牌。

这套指纹机制同样保护着游戏内的脚本热重载：打开 **调试菜单 → 游戏 → 重新加载 Lua Mod 脚本** 时，引擎会重新比对静态内容指纹。如果你只修改了 `runtime/*.lua` 里的回调函数体，热重载无需重启即可当场替换生效；但只要增删或改动了 `ccb.content.*` 或 `*.data.lua` 里的静态定义，指纹变化就会拦截热重载并提示你重新载入世界数据。

## 启动注册期与世界运行期

编写 CCB 脚本最核心的心智模型，就是严格区分**启动注册期**与**世界运行期**：

| 对比维度 | 启动注册期 | 世界运行期 |
| --- | --- | --- |
| **执行时机** | 加载世界数据、从上到下执行 `*.data.lua` 与 `main.lua` 顶层代码时 | 世界生成或读档完成、触发 `world_ready` 及后续事件/物品/定时任务回调时 |
| **世界与主角状态** | 地图、日历、主角与存档尚未就绪 | 地图、主角、背包与存档均已载入内存 |
| **允许调用的接口** | `ccb.content.*`（定义与修补内容）、`ccb.content.is_mod_active`、`ccb.services.tileset.register`、`ccb.runtime.handler` / `on` / `hook`、`ccb.dialogue.*` | `ccb.services.*`（全部世界与角色操作）、`ccb.state.world` / `character`、`ccb.tasks.*`、`ccb.presentation.*` |
| **禁止调用的操作** | 调用 `ccb.services.message`、`handles.avatar()`、`ccb.state.*` 等依赖活跃世界的接口（会直接报错拦截） | 再调用 `ccb.content.add` / `edit_*` 注册新静态内容（事务已封存，会抛出 `content transaction is no longer building`） |

当你需要做可选跨 Mod 联动时，在 `main.lua` 顶层注册期应使用 `ccb.content.is_mod_active(mod_id)`，而在进入游戏后的回调里则切换为 `ccb.services.mods` 与各类运行期服务：

```lua
local ccb = require("ccb")

-- 启动注册期：此时世界尚未创建，用 content.is_mod_active 判断联动 Mod 是否被本存档选中
if ccb.content.is_mod_active("aftershock_exoplanet") then
    local cell = ccb.content.Item {
        id = "cleanwater_exo_cell",
        name = ccb.content.text("外星净水高能电池"),
        symbol = "=",
    }
    -- 重量单位为克（180 g），体积单位为毫升（120 ml），价格单位为美分（1500 = $15.00）
    cell:mass_grams(180):volume_ml(120):price_cents(1500)
    ccb.content.add(cell)
end
```

等到世界生成或读档完毕后，引擎才会触发你预先登记的 `world_ready` 回调，此时主角句柄与各类运行期服务正式就位：

```lua
local ccb = require("ccb")

-- 世界运行期回调：只有进入回调后，主角句柄、状态存档与消息栏才真正可用
ccb.runtime.handler("cleanwater_boot_check", function(event)
    -- 每次回调现场重新获取主角句柄，切勿把 GameHandle 缓存到模块全局变量里
    local avatar = ccb.services.handles.avatar()
    if not avatar:is_valid() then
        return
    end
    -- character_snapshot 返回 CcbResult，必须先检查 res.ok 再读取 res.value
    local res = ccb.services.character_snapshot(avatar)
    if res.ok and event and event.new_game then
        ccb.services.message("欢迎幸存者 " .. res.value.name .. "，净水系统已上线。")
    end
end, 1)

ccb.runtime.on("world_ready", "cleanwater_boot_check")
```

请始终养成两条安全习惯：

- **即用即取并校验 `:is_valid()`**：`GameHandle` 只是带代次校验的值对象，不能存进 `ccb.state` 或 `ccb.tasks` 载荷（序列化器会直接拒绝实时句柄），也不应缓存在模块顶层变量里跨回合复用。
- **解包前先判 `res.ok`**：凡是返回 `CcbResult` 信封的接口，在句柄过期或目标不合法时都会返回 `{ ok = false, error = { code = "...", message = "..." } }`，先判 `if res.ok then` 即可优雅兜底。

## 查询已启用 Mod 与游戏选项

进入世界运行期后，脚本经常需要根据当前存档启用了哪些扩展包、加载先后次序如何、玩家设置了多长的季节或难度倍率，以及脚下地图环境处于白天还是黑夜来动态分支。下面这组服务专门负责运行时环境自检。

### 检查当前存档的 Mod 顺序

运行期查询 Mod 状态由两个互补入口配合完成：`ccb.services.mods` 提供当前存档启用列表快照，而挂载在 `ccb.services.gameplay.mods` 下的查询器还能进一步读取精确的 0 起始加载顺位下标，并自动把历史核心别名 `"dda"` 规范化为 `"ccb"`：

```lua
local ccb = require("ccb")

-- 在运行时回调中检查当前世界的启用 Mod 清单与两个 Mod 的覆盖先后顺序
ccb.runtime.handler("cleanwater_inspect_mods", function()
    -- active() 返回包含 items（按加载顺序排列的 ID 数组）、total 与 world_active 的快照表
    local snapshot = ccb.services.mods.active()
    if not snapshot.world_active then
        return
    end
    -- load_order 返回 0 起始的加载位置索引（核心包 ccb 通常为 0，未启用返回 -1）
    local core_idx = ccb.services.gameplay.mods.load_order("ccb")
    local self_idx = ccb.services.gameplay.mods.load_order("my_cleanwater_mod")
    if ccb.services.mods.is_active("my_cleanwater_mod") and self_idx > core_idx then
        ccb.services.message(
            string.format("当前共启用 %d 个 Mod，本包加载顺位下标：%d", snapshot.total, self_idx)
        )
    end
end, 1)
```

两个模块的完整函数签名与边界行为如下：

- `ccb.services.mods.is_active(id)`：检查 `1..256` 字节（不含控制字符）的 Mod `id` 是否在当前世界启用列表中；无活跃世界时安全返回 `false`。
- `ccb.services.mods.active()`：返回当前世界激活 Mod 的独立快照表，包含 `items`（按加载顺序排列的 `1..N` Mod ID 字符串数组）、`total`（启用总数）与 `world_active`（布尔值，当前是否已载入世界）。
- `ccb.services.gameplay.mods.is_active_in_world(mod_id)`：检查规范化后的 `mod_id`（传入 `"dda"` 自动按 `"ccb"` 匹配）是否出现在当前世界的 `active_mod_order` 中。
- `ccb.services.gameplay.mods.is_loaded(mod_id)`：只要目标 Mod 拥有活跃的 Lua Platform 运行时实例，或者位于当前世界的启用顺序列表中，即返回 `true`。
- `ccb.services.gameplay.mods.load_order(id)`：返回目标 Mod 在当前世界启用顺序中的 **0 起始整数下标**（可用于判断两个联动 Mod 谁后加载、谁的覆盖优先级更高）；未启用或无活跃世界时返回 `-1`。

### 读取引擎选项与世界参数

无论是原版内置的季节长度（`"SEASON_LENGTH"`）、怪物速度倍率（`"MONSTER_SPEED"`），还是 Mod 通过 `define_external_option` / `world_options` 注入的外部参数，都可以在运行期通过 `ccb.services.options` 或功能更完整的 `ccb.services.gameplay.options` 读取：

```lua
local ccb = require("ccb")

-- 安全读取季节天数与自定义难度倍率，不因未知选项名抛出异常
ccb.runtime.handler("cleanwater_check_options", function()
    local gopts = ccb.services.gameplay.options
    -- 对确定存在的内置选项，可直接用 options.get 读取序列化字符串
    local raw_season = ccb.services.options.get("SEASON_LENGTH")
    -- 用 get(id) 读取完整元数据快照；若选项未注册会安全返回 nil
    local snap = gopts.get("MONSTER_SPEED")
    if snap then
        -- get_number 会自动把数值或布尔选项（1/0）折算为 Lua number
        local speed_pct = gopts.get_number("MONSTER_SPEED")
        ccb.services.message(
            string.format("季节长度：%s 天｜%s：%d%%", raw_season, snap.name, speed_pct)
        )
    end
end, 1)
```

选择哪一个选项接口，取决于你是否确定该选项一定存在：

- `ccb.services.options.get(name)`：轻量快速读取。`name` 必须是 `1..128` 字节且**已在选项管理器注册**的选项键名，返回序列化字符串；若传入未知选项名会直接抛出参数错误。
- `ccb.services.gameplay.options.has(id)`：检查 `1..256` 字节的选项键名是否已注册，返回 `boolean`，绝不报错。
- `ccb.services.gameplay.options.value(id)`：安全读取序列化原始字符串值；选项未知时静默返回 `nil`，不会触发底层未知选项告警。
- `ccb.services.gameplay.options.get(id)`：返回独立的 `CcbGameplayOptionSnapshot` 元数据快照表（未知选项返回 `nil`），包含以下 10 个只读字段：
    - `id`（选项键名）、`type`（原生类型，如 `"int"`、`"float"`、`"bool"`、`"string_select"`、`"string_input"`）。
    - `value`（底层序列化值）、`display_value`（面向玩家的本地化显示值）、`default_value`（原生默认值描述）。
    - `name`（菜单本地化名称）、`description`（悬停提示说明）、`page`（所属设置页 ID）。
    - `hidden`（是否隐藏）与 `prerequisite_satisfied`（前置条件是否满足）。
- `ccb.services.gameplay.options.get_number(id)` 与 `get_string(id)`：直接按原生数值槽（含布尔值 `1`/`0` 折算）或字符串槽读取；若传入未知名称或类型不兼容，会触发引擎原生诊断提示并返回该类型的原生默认值。

### 环境与字符串快捷查询

除了 `.mods` 和 `.options`，`ccb.services.gameplay` 还挂载了高频使用的地图环境快捷读写子表 `.environment` 与紧凑字符串数组判重子表 `.strings`。注意 `.environment` 中所有坐标参数都要求传入**绝对地图方格坐标**（`abs_ms` 尺度的 `TripointCoord`）：

```lua
local ccb = require("ccb")

-- 检查主角脚下是否处于夜晚露天环境，并校验一组标签中是否存在重复项
ccb.runtime.handler("cleanwater_check_env", function()
    local env = ccb.services.gameplay.environment
    local avatar = ccb.services.handles.avatar()
    -- 通过 creatures.snapshot 取得主角携带绝对地图格坐标（abs_ms）的快照
    local snap = ccb.services.creatures.snapshot(avatar)
    if not snap.ok then
        return
    end
    local pos = snap.value.position
    -- any_equal 检查至少 2 项的纯字符串紧凑数组里是否有重复值
    local has_dup = ccb.services.gameplay.strings.any_equal({ "rain", "fog", "rain" })
    if env.is_night() and env.is_outside(pos) and has_dup then
        ccb.services.message("夜间露天巡检：当前脚下地形 ID 为 " .. env.terrain_id(pos))
    end
end, 1)
```

`ccb.services.gameplay.strings` 与 `ccb.services.gameplay.environment` 常用方法速查：

| 函数 | 参数与默认值 | 用途与返回值说明 |
| --- | --- | --- |
| `gameplay.strings.any_equal(values)` | `values`: `2..1024` 项纯字符串数组 | 数组中存在至少两项完全相同的字符串时返回 `true` |
| `gameplay.strings.all_equal(values)` | `values`: `1..1024` 项纯字符串数组 | 数组中所有元素完全一致时返回 `true`（单元素数组固定为 `true`） |
| `gameplay.environment.dimension()` | 无参数 | 返回当前活动维度的前缀 ID；主世界默认维度返回空字符串 `""` |
| `gameplay.environment.is_night()` | 无参数 | 太阳高度处于或低于民用晨昏蒙影线时返回 `true`；判断白昼直接用 `not` 取反 |
| `gameplay.environment.is_outside(pos)` | `pos`: `abs_ms` 坐标 | 方格无屋顶遮蔽时返回 `true`（坐标超出活动地图边界时同样按原生规则返回 `true`） |
| `gameplay.environment.is_indoor_tile(pos)` | `pos`: `abs_ms` 坐标 | 位于活动地图内且有屋顶/室内遮蔽时返回 `true`（越界固定返回 `false`） |
| `gameplay.environment.is_passable(pos)` | `pos`: `abs_ms` 坐标 | 综合地形与家具未被阻挡时返回 `true` |
| `gameplay.environment.is_divable(pos)` | `pos`: `abs_ms` 坐标 | 该格为可潜入/游泳的深水格时返回 `true` |
| `gameplay.environment.terrain_id(pos)` / `furniture_id(pos)` | `pos`: `abs_ms` 坐标 | 返回地形或家具字符串 ID；无家具或越界分别返回 `"f_null"` 与 `"t_null"` |
| `gameplay.environment.terrain_has_flag(pos, flag)` / `furniture_has_flag(pos, flag)` | `pos`: `abs_ms` 坐标，`flag`: 标志名 | 判断该格地形或家具是否带有如 `"TRANSPARENT"`、`"SEALED"` 等标志 |
| `gameplay.environment.field_exists(pos, field_id, alive_only?)` | `alive_only` 默认 `true` | 检查该格是否存在如 `"fd_fire"` 等场地；传 `false` 可同时包含待清理的衰减条目 |
| `gameplay.environment.line_of_sight(from, to, range, with_fields?)` | `with_fields` 默认 `true` | 检查 `range` 格内是否有视线（传负 `range` 不限距离，`false` 忽略浓烟等场地遮挡） |
| `gameplay.environment.safe_mode_dangerous(direction)` | `"N"`/`"NE"`/`"E"`/`"SE"`/`"S"`/`"SW"`/`"W"`/`"NW"` | 查询玩家安全模式视野是否将该罗盘方向标记为有危险敌对生物 |
| `gameplay.environment.set_terrain(pos, id, radius?, square?, avoid_creatures?)` | `radius` 默认 `1`（单格传 `0`），后两项默认 `false` | 在当前已加载地图单 Z 层圆形或方形范围内批量改写地形，返回实际变更格数 |
| `gameplay.environment.set_furniture(pos, id, radius?, square?, avoid_creatures?)` | 传 `"f_null"` 可清除家具 | 在活动地图单 Z 层批量放置或清除家具，返回成功调用的方格数 |
| `gameplay.environment.set_trap_area(pos, trap_id, radius?, square?)` | 传 `"tr_null"` 可清除陷阱 | 在活动地图边界内批量布置或清除陷阱，返回尝试执行的方格数 |
| `gameplay.environment.add_field_area(pos, field_id, options?)` | `radius=1`, `intensity=1`, `age=1 turn`, `square=false` | 在单 Z 层批量铺设场地（还支持 `outdoor_only`、`indoor_only`、`hit_player`），返回成功格数 |
| `gameplay.environment.marlossify(pos)` / `clear_saved_dimension(dim)` | 需处于可写回调阶段 | 单格触发玛洛斯真菌散播（推进共享 RNG），或清理非当前活动维度的存档子目录 |

## 反射类型、枚举与内容注册表

在给角色添加状态效果、发放物品或检索游戏数据库时，直接传裸字符串很容易直到触发分支时才暴露拼写错误。CCB 提供了 `ccb.services.types`、`ccb.services.enums` 和只读内容目录 `ccb.services.registry`，让你在脚本里就能做严密的类型校验与目录搜索。

### 强类型 ID 与显式空值

许多运行期写入接口（如发放物品、施加效果、增删突变）都要求传入强类型 `GameId` 而非裸字符串。通过 `ccb.services.types.id(kind, value)` 构造 `GameId` 后，你可以立刻调用 `:is_valid()` 检查该定义在当前世界的内容库里是否真实存在：

```lua
local ccb = require("ccb")

-- 构造强类型物品 ID 并在真正发放前校验定义是否存在，同时演示显式空值占位
ccb.runtime.handler("cleanwater_validate_ids", function()
    local types = ccb.services.types
    -- 构造 item 类别的强类型 GameId；注意仅构造不会报错，由 :is_valid() 检查注册表
    local filter_id = types.id("item", "water_clean")
    if filter_id:is_valid() and not filter_id:is_null() then
        ccb.services.message("确认有效物品定义：" .. filter_id.kind .. ":" .. filter_id.value)
    end

    -- types.null 是不可变显式空值（NullValue）：与会直接删键的 nil 不同，它能保留表键存在
    local ctx = { target_note = types.null }
    if ctx.target_note == types.null then
        ccb.services.diagnostic("target_note 键仍存在，且已被显式标记为空值")
    end
end, 1)
```

`ccb.services.types` 与 `GameId` 的核心属性和易错点：

- `ccb.services.types.id(kind, value)`：按种类名（如 `"item"`、`"monster"`、`"effect"`、`"mutation"`、`"bionic"`、`"skill"`、`"spell"`、`"recipe"`、`"body_part"`、`"damage_type"`）与字符串代号构造 `GameId` 对象。
- `ccb.services.types.id_kinds()`：返回当前平台支持的全部 `GameId` 种类名称的 `1..N` 升序字符串数组。
- `GameId` 对象字段与方法：拥有只读字段 `.kind`（种类名）、`.value`（字符串 ID），支持 `==` 相等比较，并提供 `:is_valid()`（在当前已加载内容库中存在有效定义时为 `true`）与 `:is_null()`（是否为原生空哨兵 ID）。
- `ccb.services.types.null`（`NullValue`）：Lua 原生的 `t.k = nil` 会直接把键从表里抹掉；而在对话上下文、`ccb.services.variables`、任务标量载荷或 `ccb.state` 中存入 `ccb.services.types.null`，可以把“这个键明确存在，但当前值为空”完整持久化下来。注意在 Lua 里所有非 `false`/`nil` 对象布尔求值都为真，因此判断显式空值**必须写 `val == ccb.services.types.null`**，绝不能写 `if not val`，且 `tostring(types.null)` 返回空字符串 `""`。

### 枚举反射与安全构造

当接口需要原生 C++ 枚举（例如方向、声道、消息级别或阵营态度），或者你想确认某个旧概念在当前引擎里究竟是固定枚举还是已经迁成了动态 `GameId`，可以用 `ccb.services.enums` 反射查询：

```lua
local ccb = require("ccb")

-- 检查枚举族状态并安全构造强类型 GameEnum 对象
ccb.runtime.handler("cleanwater_inspect_enums", function()
    local enums = ccb.services.enums
    -- describe 会告知该类别是原生枚举 'native'，还是已改为动态 ID 的 'dynamic_id'
    local dmg_meta = enums.describe("DamageType")
    if dmg_meta.status == "dynamic_id" then
        ccb.services.diagnostic("伤害类型已迁移，请改用：" .. dmg_meta.replacement)
    end
    -- 先用 has 校验成员名，再用 value 构造带 kind/name/ordinal 的 GameEnum
    if enums.has("MsgType", "good") then
        local good_enum = enums.value("MsgType", "good")
        ccb.services.message(
            string.format("枚举 %s.%s 的底层序号为 %d", good_enum.kind, good_enum.name, good_enum.ordinal)
        )
    end
end, 1)
```

`ccb.services.enums` 的 5 个函数与返回值约定：

- `enums.kinds()`：列出全部已登记的枚举族名称数组（包含 `'native'` 原生枚举、`'dynamic_id'` 迁移提示项与 `'not_applicable'` 退役占位项）。
- `enums.describe(kind)`：返回独立描述表 `{ kind, status, available, replacement, reason, count }`。当 `status == "dynamic_id"` 时，`replacement` 会直接给出应改用的类型（如 `"GameId<damage_type>"`）。
- `enums.has(kind, name)`：检查 `kind` 枚举族是否可用且包含成员 `name`（若枚举族已标记为 `'not_applicable'` 则安全返回 `false`；传入完全未登记的 `kind` 名会抛参数错误）。
- `enums.value(kind, name)`：构造强类型 `GameEnum` 值，包含只读属性 `.kind`、`.name` 与 0 起始整数序号 `.ordinal`，支持 `==` 比较。
- `enums.values(kind, offset?, limit?)`：分页返回指定可用枚举族下的 `GameEnum` 数组；`offset` 默认 `0`（范围 `0..1000000`），`limit` 默认 `128`（上限 `512`）。

### 检索静态定义注册表

如果你想在游戏内制作自定义图鉴、按关键词搜索所有带技能加成的书籍，或者动态读取某种怪物的血量与默认阵营，`ccb.services.registry`（按字符串查询）及其子表 `ccb.services.registry.definitions`（按强类型 `GameId` 查询）提供了完整的只读目录视图：

```lua
local ccb = require("ccb")

-- 在物品注册表中检索名称或 ID 含 "water" 的前 10 个条目，并展开详细属性快照
ccb.runtime.handler("cleanwater_search_registry", function()
    local reg = ccb.services.registry
    -- revision() 在玩家切换界面语言、刷新本地化名称索引时会自动单调递增
    local rev = reg.revision()
    local page = reg.list("item", {
        query = "water",
        limit = 10,
        -- 开启 details = true 后，每项都会附带重量、体积、旗标，书籍还会附带 book_skill
        details = true,
        order = "id",
    })
    ccb.services.message(
        string.format("目录版本 #%d：共匹配 %d 件净水相关物品（本页返回 %d 件）", rev, page.total, page.returned)
    )
end, 1)
```

`ccb.services.registry` 与 `registry.definitions` 的完整能力对照：

- **10 类可枚举完整快照目录**（`registry.kinds()`）：`'bionic'`、`'body_part'`、`'furniture'`、`'item'`、`'json_flag'`、`'monster'`、`'mutation'`、`'recipe'`、`'skill'`、`'terrain'`。
- `registry.get(kind, id)`：按上述 10 类目录名和 `1..256` 字节字符串 `id` 读取单条 `CcbRegistryRawSnapshot`（含 `kind`、`id`、本地化 `name` 及类别专属属性，如物品的 `weight_grams` / `volume_ml` / `flags` / `book_skill`、怪物的 `hp` / `speed` / `difficulty` / `default_faction`）；不存在时返回 `nil`。
- `registry.list(kind, options?)`：按 `CcbRegistryQuery` 分页搜索 10 类目录：
    - `offset`（默认 `0`，上限 `1000000`）与 `limit`（默认 `64`，范围 `0..256`）。
    - `query`（可选，最长 `128` 字节的不区分大小写子串，同时匹配 ID 与当前语言译名）。
    - `details`（默认 `false` 仅返回轻量 `{ kind, id, name }`；设为 `true` 展开完整属性快照）。
    - `order`（默认 `"id"` 按 ID 字典序排列；传 `"native"` 保留底层注册表原始枚举顺序）。
    - 返回表包含 `kind`、`revision`、`offset`、`limit`、`total`、`returned`、`has_more` 与 1 起始数组 `entries`。
- `registry.monster_default_faction(id)`：按原始怪物类型 ID 字符串直接读取底层工厂的默认阵营名字符串。
- `registry.revision()` / `registry.definitions.revision()`：返回单调递增的非负整数修订号。如果你在 Lua 模块里缓存了本地化物品名称，只需在 `revision()` 变化时清空重取即可自动适配玩家中途切换游戏语言。
- **强类型子表 `registry.definitions`**：覆盖与 `types.id_kinds()` 相同的全部 `GameId` 种类。提供 `kinds()`、`describe(kind)`（查看 `enumerable` 与 `detail_level`）、`exists(game_id)`、`get(game_id)`（10 类核心目录返回 `detail_level = "snapshot"` 完整属性，其余种类返回 `detail_level = "identity"` 存在性快照，无效返回 `nil`）以及面向 10 类可枚举种类的 `list(kind, options?)`。

## 读取引擎常量与安全模式态势

最后两个工具模块 `ccb.services.constants` 与 `ccb.services.safety` 让你无需硬编码魔法数字，就能直接读取引擎核心体温/光照基准阈值以及玩家周围九宫格的实时威胁感知快照。

### 体温与光照基准常量

`ccb.services.constants.snapshot()` 需要在可读的活跃世界上下文中调用，返回一份脱离底层对象的独立常量表：

```lua
local ccb = require("ccb")

-- 读取引擎生理体温与环境光照常量，避免在脚本里硬编码摄氏度阈值
ccb.runtime.handler("cleanwater_check_constants", function()
    local consts = ccb.services.constants.snapshot()
    -- body_temperature 中的三个阈值均已由引擎统一换算为摄氏度（°C）浮点数
    local temp = consts.body_temperature
    local weather = ccb.services.weather_snapshot()
    if weather.temperature_c < temp.cold_c then
        ccb.services.message(
            string.format("气温 %.1f°C 低于寒冷基准 %.1f°C（明亮光照阈值：%.1f）",
                weather.temperature_c, temp.cold_c, consts.lighting.ambient_lit)
        )
    end
end, 1)
```

`constants.snapshot()` 返回结构包含两个子表：

- `body_temperature`：包含三个摄氏度（`°C`）浮点数字段——`cold_c`（受寒阈值 `BODYTEMP_COLD`）、`normal_c`（正常体温基准 `BODYTEMP_NORM`）与 `hot_c`（过热阈值 `BODYTEMP_HOT`）。
- `lighting`：包含 `ambient_lit`（环境明亮光照阈值 `LIGHT_AMBIENT_LIT`），可用于和地图方格光照强度直接比对。

### 安全模式与九宫格威胁快照

当你编写战术雷达、自动停步提示或营地哨兵告警时，`ccb.services.safety.snapshot()` 可以一次性抓出主控玩家当前的安全模式状态，以及八个罗盘方位加近身格内的可见怪物与危险计数（调用时要求已有活跃游戏与主控角色）：

```lua
local ccb = require("ccb")

-- 扫描玩家周围八个方位与脚下区域的可见危险目标，输出战术预警
ccb.runtime.handler("cleanwater_tactical_alert", function()
    local safety = ccb.services.safety.snapshot()
    -- 若附近没有危险目标且没有刚进入视野的威胁，直接安静退出
    if not safety.dangerous_in_proximity and not safety.newly_seen then
        return
    end
    -- directions 固定包含 9 项：8 个罗盘方向加第 9 项 "local"（近身区域）
    for _, dir in ipairs(safety.directions) do
        if dir.dangerous and dir.monsters > 0 then
            ccb.services.message(
                string.format("警告［安全模式：%s］：%s 方向发现 %d 只危险怪物！",
                    safety.mode, dir.id, dir.monsters)
            )
        end
    end
end, 1)
```

`safety.snapshot()` 返回的独立态势表字段说明：

- `mode`（`string`）：玩家当前安全模式状态，取值为 `"off"`（已关闭）、`"on"`（开启监控中）或 `"triggered"`（已因发现威胁触发停步阻断）。
- `triggered`（`boolean`）：安全模式当前是否正处于已触发停步状态（等价于 `mode == "triggered"`）。
- `dangerous_in_proximity`（`boolean`）：警戒距离内是否存在危险敌对生物。
- `newly_seen`（`boolean`）：本轮是否有新进入玩家视野的威胁目标。
- `directions`（长度为 `9` 的 `1..9` 连续数组）：依次对应 `"north"`、`"northeast"`、`"east"`、`"southeast"`、`"south"`、`"southwest"`、`"west"`、`"northwest"` 与 `"local"`。每个方位子表包含：
    - `id`（方位名称字符串）。
    - `monsters`（该方向可见怪物总数）与 `monster_groups`（按怪物种类聚合的可见组数）。
    - `npcs`（该方向可见 NPC 数量）。
    - `dangerous`（布尔值，该方向是否存在触发安全模式的危险目标）。

## 延伸阅读与接口字典

掌握了工程目录、依赖事务与底层自检服务后，你可以按接下来的开发目标继续深入：

- **继承、修补原版与多语言翻译**：前往下一章 [修改原版与多语言](editing-vanilla-and-i18n.md)，学习 `copy_from`、`edit_*`、`upsert_*`、`replace`、`retire_recipe` 与完整 gettext 本地化工作流。
- **批量编写静态内容**：阅读 [普通物品、工具与批量配置](content-data-lua.md) 与 [合成配方、拆解与建造](recipes-and-construction.md)。
- **深入运行时角色操作与调试**：阅读 [角色属性、技能与日常活动](scripting-and-services.md) 与 [调试、热重载与自动化测试](debugging-and-testing.md)。
- **查阅完整 API 字典分卷**：
    - [入口与核心类型](../api/lua/v1/reference/entrypoint-and-core.md)（`ModDefinition`、`GameId`、`GameEnum`、`GameHandle`、`NullValue`）
    - [定义游戏内容](../api/lua/v1/reference/content.md)（`ccb.content` 构建器与事务注册函数）
    - [事件、回调与运行时](../api/lua/v1/reference/runtime-and-events.md)（`ccb.runtime` 生命周期与钩子）
    - [时间、弹窗与工具](../api/lua/v1/reference/services-utility.md)（本章全部 8 个查询与反射模块的逐函数字典）
    - [接口返回值与常见坑](../api/lua/v1/reference/services-contracts.md)（`CcbResult` 错误码与读写阶段边界）

