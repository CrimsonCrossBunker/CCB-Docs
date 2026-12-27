---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.index
title: Mod 开发学习路线图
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
- data/mods/Lua_First_Example/README.md
- data/mods/Lua_First_Example/main.lua
source_symbols:
- require("ccb")
- ccb.ModDefinition
source_queries: []
source_fingerprint: ce9b0ad8b4de05dc1872fc4e1678abc682ea8a80b95d3d0da951368d83f33fcf
authority: docs-explanation
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 50f70efcc3f9b6a847b8a8b31e893ca10ab3b3b36636fe7bf093aa7c4e7b7c7a
prerequisites: []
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/LUA_FIRST_PLATFORM.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/LUA_FIRST_PLATFORM.md
- path: data/mods/Lua_First_Example/README.md
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/README.md
- path: data/mods/Lua_First_Example/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/main.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.index%29%3A+&body=Document+ID%3A+mods.index%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod 开发学习路线图

想给《大灾变：净化协议》（CCB）加一件自己设计的小玩意、一种新食物、一段 NPC 对话，甚至一座荒野小屋？你不需要懂 C++，也不用背一堆复杂的 JSON 格式——会一点点 Lua 就能马上开工。

这套教程借鉴了 Ren'Py 官方文档的写法：**先看一小段能跑的代码，再用大白话讲清楚每一行在干什么**，一章做成一个小成果。写代码时想查某个函数的具体参数，随时翻旁边的 **[Mod API 字典](../api/lua/v1/index.md)** 就行。

## 这一套教程带你做出来什么

| 章节 | 读完你能做出来 | 写代码时查哪一卷字典 |
| --- | --- | --- |
| **本页：学习路线图** | 搞懂教程怎么读、Mod 文件夹长什么样 | [API 字典总入口](../api/lua/v1/index.md) · [常用速查表](../api/lua/v1/cheatsheet.md) |
| [第 1 章：10 分钟做出第一个 Mod](./quickstart.md) | 做出第一件自定义物品，进游戏收到欢迎语，还能点开使用 | [入口与核心类型](../api/lua/v1/reference/entrypoint-and-core.md) · [生命周期与架构](../api/lua/v1/lifecycle-and-architecture.md) |
| [第 2 章：用 `.data.lua` 批量加内容](./content-data-lua.md) | 批量加普通物品、食物、武器、配方、怪物、法术、特质和载具 | [内容定义字典](../api/lua/v1/reference/content.md) |
| [第 3 章：写使用效果、回血与选项弹窗](./scripting-and-services.md) | 给玩家发物品、回血加状态、跨存档记数、定时触发、弹出选项框 | [领域服务字典](../api/lua/v1/reference/services.md) · [状态、任务与弹窗](../api/lua/v1/reference/state-tasks-presentation.md) |
| [第 4 章：在游戏事件里插代码](./native-hooks-and-events.md) | 在进世界、做东西、怪物升级等时机运行代码，并和其他 Mod 和平共处 | [Hooks 与事件字典](../api/lua/v1/hooks-reference.md) · [运行时与事件](../api/lua/v1/reference/runtime-and-events.md) |
| [第 5 章：写 NPC 对话与自定义房间](./dialogue-and-mapgen.md) | 做一棵会送奖励的 NPC 对话树，再搭一个荒野小房间 | [对话字典](../api/lua/v1/reference/dialogue.md) · [声明式对话指南](../api/lua/v1/reference/declarative-dialogue.md) |
| [第 6 章：进游戏调试与热重载](./debugging-and-testing.md) | 打开控制台看报错、不重启游戏刷新脚本、配好编辑器自动补全 | [速查表：命令行工具](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [验证快速上手](../validation/quickstart.md) |

## 开始前只要记住 4 件小事

1. **开头写一句 `local ccb = require("ccb")`**：这是你跟游戏打交道的总入口。每个 Mod 都在自己独立的小空间里运行，不用担心变量名跟别人的 Mod 撞车。想跟别的 Mod 协作扩展接口时，再多加一句 `require("ccb_hooks")`。
2. **一个 `main.lua` 就能启动**：CCB 的 Lua Mod 不需要 `modinfo.json`，也不用死守某个 `lua/` 子目录。最简单的 Mod 就是一个文件夹加一个 `main.lua`。等以后想写名字、版本号或依赖顺序，再补一个可选的 `mod.lua`。
3. **静态配置放 `.data.lua`，动态效果放 `main.lua`**：新物品、食物、武器、怪物、地形这些“摆在那里的设定”，推荐放进 `.data.lua`；进世界发欢迎语、点物品回血、每回合触发、弹选项框这些“会动起来的逻辑”，放进 `main.lua`。万一某条内容写错了，游戏会帮你拦下来并提示原因，不会悄悄弄坏半份数据。
4. **先检查对象还在不在、操作成没成功**：游戏里的角色、怪物和物品都用“临时引用编号”（`GameHandle`）表示，用之前记得检查 `is_valid()` 防止对象已经消失，也不要把它存进存档。多数会修改游戏的函数都会返回一个操作结果（比如 `res.ok`），先判断 `if not res.ok then return end` 就稳多了。想让玩家做选择时，直接用游戏自带的弹窗函数，这样录像回放、多人和自动测试都不会卡住。

## 教程和 API 字典怎么配合

- **Mod 教程（本栏目）**：按从零到一的顺序带你亲手做功能，每章只讲此刻用得到的知识，配上能直接复制的小例子。
- **Mod API 字典（[api/lua/v1/](../api/lua/v1/index.md)）**：根据游戏源码里的 `data/lua/types/ccb_platform_v1.d.lua` 和 `data/lua/types/ccb_hooks.d.lua` 自动整理，列出所有函数、参数和返回值，适合写到一半随时查。

## 可以照着抄的完整例子

- 最简示例：`examples/complete-lua-mod/`（只有 `mod.lua` + `main.lua`）。
- 本教程配套示例：`examples/lua-tutorial-mod/`（演示 `mod.lua`、`.data.lua`、自定义物品与配方、存档记数、延迟任务和选项弹窗）。
- 游戏本体自带的丰富示例：CCB 源码目录 `data/mods/Lua_First_Example/`。

准备好了吗？打开编辑器，直接去 **[第 1 章：10 分钟做出第一个 Mod](./quickstart.md)**！
