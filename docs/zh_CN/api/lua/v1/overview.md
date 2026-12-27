---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.platform-v1.overview
title: Lua Platform v1：从零到运行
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
translation_source_fingerprint: a306a45b187dbd99ac0c6ef69bb98a71a9a3d0f01bfb55b177beb4976adc5127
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

# Lua Platform v1：API 视角 5 分钟总览

本页从 **API 入口视角**带你 5 分钟看清 CCB Mod 的最小目录、`require("ccb")` 的 10 个顶层字段和两阶段运行方式。如果你想跟着做一个带物品与点击效果的完整入门 Mod，请直接看**[快速上手教程](../../../mods/quickstart.md)**。

旧教程里的 Lua v5、`game.*` 全局变量、`modinfo.json` 和 EOC（`effect_on_condition`）都已经移除，新建 Mod 不用管它们。

> 想查某个具体函数，直接去 **[Mod API 字典首页](index.md)** · **[快速速查表](cheatsheet.md)** · **[游戏事件与钩子字典](hooks-reference.md)**；想一步步跟着做，从 **[Mod 开发学习路线图](../../../mods/index.md)** 开始。

---

## 写一个最小的 Mod

新建一个文件夹，先放一个 `main.lua`：

```lua
local ccb = require("ccb")
assert(ccb.platform_version == 1,
    "需要 CCB Lua Platform v1，当前为 " .. tostring(ccb.platform_version))

ccb.runtime.handler("welcome", function()
    ccb.services.message("我的第一个 CCB Mod 跑起来啦！")
end, 1)

ccb.runtime.on("world_ready", "welcome")
```

这几行在做的事很简单：
- `require("ccb")` 拿到游戏提供给 Mod 的全部工具；
- `assert(...)` 确保当前游戏版本匹配；
- `ccb.runtime.handler(...)` 给一段函数起个名字 `"welcome"`；
- `ccb.runtime.on("world_ready", "welcome")` 告诉游戏：“世界加载好后，运行 `"welcome"` 弹一条消息”。

如果你想给 Mod 加上名字、版本号、依赖项，或者让它自动加载 `*.data.lua` 静态配置，再放一个可选的 `mod.lua`：

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("My First Mod"), -- 支持多语言翻译的文字
    version = "0.1.0",
    dependencies = { "dda" },
}
```

目录长这样就够了：

```text
my_first_mod/
├── main.lua
└── mod.lua        # 可选
```

不需要额外的 JSON 描述文件，也不强制建 `lua/` 子文件夹。以后文件多了，可以自己建 `content/`（放 `*.data.lua` 静态配置）和 `runtime/`（放动态效果），用普通的 `require("content.xxx")` 引入就行。

---

## 一键建项目与 VS Code 自动补全

仓库自带的小脚本能帮你生成现成的 Mod 目录，并配好 VS Code / LuaLS 的代码提示（`.luarc.json` + `.ccb-sdk/ccb.lua`）：

```sh
python3 tools/create_lua_mod.py /path/to/my_first_mod --template complete
```

如果已经有 Mod 目录了，可以这样补上自动补全并做一次语法检查：

```sh
python3 tools/lua_api/mod_sdk.py init /path/to/my_first_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_first_mod
```

`.luarc.json` 和 `.ccb-sdk/` 只用来在编辑器里给你补全和报错提示，游戏运行时不需要它们；发布 Mod 时带不带都可以。

---

## 放进游戏并测一下能不能跑

把 `my_first_mod` 放进 CCB 用户目录的 `mods/` 下，然后跑一条命令看看能不能正常加载：

```sh
mkdir -p /tmp/ccb-mod-check/config /tmp/ccb-mod-check/mods
# 将 my_first_mod 放入 /tmp/ccb-mod-check/mods/
# validation: lua-mod-load
./cataclysm-tiles --userdir /tmp/ccb-mod-check/ --check-mods my_first_mod
```

命令退出码是 `0` 就说明 Mod 已经被识别，内容和代码都顺利加载成功了。不想开窗口的话，还可以用无界面程序 `ccb_headless` 跑一遍加载检查和 20 回合模拟：

```sh
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

想在不启动游戏的情况下查看存档里保存的 Mod 数据，可以运行 `python3 tools/lua_api/inspect_state.py`。

---

## 接下来去哪看

### 加载流程与实战示例（Cookbook）

- [两阶段加载与运行流程](lifecycle-and-architecture.md)：一图看懂 `.data.lua` 静态配置和 `main.lua` 动态效果分别是怎么运行的，以及 `GameHandle`（临时引用编号）、`ccb.state`（跨存档保存数据）和 `ccb.tasks`（定时任务）的用法。
- [物品、武器、护甲、多口袋容器、配方与建造](cookbook/items-and-recipes.md)
- [主动物品、Buff、突变、仿生、法术与定时任务](cookbook/active-items-buffs-and-tasks.md)
- [怪物、特殊攻击、物品组、地图生成与刷怪](cookbook/monsters-and-mapgen.md)
- [NPC 对话树、派系、营地与任务](cookbook/dialogue-and-missions.md)
- [游戏事件钩子、拦截改写、跨存档数据与联机规则](cookbook/hooks-state-and-coop.md)
- [把老版 CDDA JSON + EOC 改写成 Lua](cookbook/cdda-eoc-migration.md)

### 7 卷 API 字典

1. [入口与核心类型](reference/entrypoint-and-core.md)
2. [内容定义与构建器 (`ccb.content`)](reference/content.md)
3. [运行时与事件载荷 (`ccb.runtime`)](reference/runtime-and-events.md)
4. [领域服务接口 (`ccb.services`)](reference/services.md)
5. [NPC 对话系统 (`ccb.dialogue`)](reference/dialogue.md)
6. [状态、任务与界面表现 (`ccb.state` / `ccb.tasks` / `ccb.presentation`)](reference/state-tasks-presentation.md)
7. [完整类、函数与 A–Z 索引](reference/class-index.md)

### 仓库里的原始参考文件

- `data/lua/types/ccb_platform_v1.d.lua` — 完整的 LuaLS 类型提示文件（所有参数与返回值都以它为准）
- `data/lua/reference/ccb_platform_api_v1.json` — 供脚本读取的公开接口清单
- `data/lua/LUA_FIRST_PLATFORM.md` — 平台设计说明
- `data/mods/Lua_First_Example/` — 游戏仓库内置的完整示例 Mod

---

## 版本兼容性约定

- 建议在 `main.lua` 里检查 `ccb.platform_version == 1`；
- 进入 RC 测试版后，公开的 Platform v1 接口就会冻结；
- 同一个稳定版周期内不会删除或改名已有接口；
- 只有必须做不兼容改动时，才会升级到 Platform v2。
