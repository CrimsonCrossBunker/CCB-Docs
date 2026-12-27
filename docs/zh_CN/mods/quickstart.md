---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.quickstart
title: 10 分钟做出第一个 Mod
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
- tools/create_lua_mod.py
- data/lua/templates/minimal/main.lua
- data/lua/templates/complete/main.lua
- data/mods/Lua_First_Example/mod.lua
- src/session/headless_main.cpp
source_symbols:
- ccb.ModDefinition
- --verify-only
- --check-mods
source_queries: []
source_fingerprint: 19e31a445ffa1dd93f940109289bfa12c83eadf488744bb5300d8ba9e0a73fac
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: f7d31e3f5bebae6d6daca6d2bbfefeb87ca2e4ba31063404b29284dec7e2b24f
prerequisites:
- mods.index
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids:
- lua-mod-scaffold
- lua-headless-verify
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/quickstart/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/quickstart/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/quickstart/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/quickstart/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: tools/create_lua_mod.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/create_lua_mod.py
- path: data/lua/templates/minimal/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/templates/minimal/main.lua
- path: data/lua/templates/complete/main.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/templates/complete/main.lua
- path: data/mods/Lua_First_Example/mod.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/mods/Lua_First_Example/mod.lua
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.quickstart%29%3A+&body=Document+ID%3A+mods.quickstart%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 10 分钟做出第一个 Mod

我们直接动手！只要新建一个文件夹、写一个二十来行的小文件，你就做出了人生中第一个 CCB Mod：进游戏会弹一句欢迎语，包里（或合成表里）还会多出一枚摸一下就能计数的“幸运净水吊坠”。

> **先吃一颗定心丸**：你**不需要**创建 `modinfo.json`。只要文件夹里有一个 `main.lua`，游戏就能认出你的 Mod。

## 1. 建一个文件夹和 `main.lua`

在你的任意目录（或者直接放进游戏的 `mods/` 目录）里，建好下面这个结构：

```text
my_first_mod/
└── main.lua
```

打开 `main.lua`，把下面这段代码完整复制进去：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_welcome", function(event)
    if event and event.new_game then
        ccb.services.message("我的第一个 Mod 已经生效啦！")
    end
end, 1)

ccb.runtime.handler("my_mod_use_charm", function(context)
    local uses = ccb.state.character.get("charm_uses", 0) + 1
    ccb.state.character.set("charm_uses", uses)
    context:message("吊坠微微发热，你已祈愿 " .. uses .. " 次。")
    return 0
end, 1)

ccb.runtime.on("world_ready", "my_mod_welcome")

local charm = ccb.content.Item {
    id = "my_first_charm",
    name = ccb.content.text("幸运净水吊坠"),
    description = ccb.content.text("用 Lua 亲手做出来的第一件小玩意。"),
    symbol = "*",
}
charm:mass_grams(25)
charm:volume_ml(10)
charm:price_cents(500)
charm:material("steel", 1)
charm:on_use("my_mod_use_charm", "摸一下吊坠")
ccb.content.add(charm)
```

就这么点代码，已经是一个完完整整的 Mod 了！

### 逐行看懂它做了什么

- `local ccb = require("ccb")`：拿一把“万能钥匙”，把游戏提供的 Lua 功能装进变量 `ccb` 里。
- `ccb.runtime.handler("my_mod_welcome", function(event) ... end, 1)`：给一段代码起个名字叫 `"my_mod_welcome"`（最后的 `1` 是这段数据的版本号，以后改存档结构会用到）。
  - `if event and event.new_game then`：只在“刚开新档”的时候执行，避免每次读档都刷屏。
  - `ccb.services.message(...)`：在游戏左下角消息栏打出一句欢迎语。
- `ccb.runtime.handler("my_mod_use_charm", function(context) ... end, 1)`：再注册一段“玩家使用吊坠时”要运行的代码。
  - `ccb.state.character.get("charm_uses", 0) + 1`：读取这个角色以前摸过几次吊坠（第一次没记录就当 `0`），再加 `1`。这个数字会跟着存档走，关掉游戏再读档依然记得！
  - `ccb.state.character.set("charm_uses", uses)`：把新次数存回去。
  - `context:message(...)`：给正在用吊坠的角色发一条消息，告诉他这是第几次祈愿。
  - `return 0`：告诉游戏“用完了，消耗 0 点额外充能”。
- `ccb.runtime.on("world_ready", "my_mod_welcome")`：告诉游戏：“等世界加载好（`world_ready`）的时候，就帮我跑一下 `my_mod_welcome`。”
- `local charm = ccb.content.Item { ... }`：先在草稿纸上捏一件新物品：
  - `id`：全游戏唯一的代号，建议带点自己 Mod 的前缀（别跟原版撞名）。
  - `name` / `description`：物品的名字和说明。用 `ccb.content.text(...)` 包起来，以后如果想给 Mod 做多语言翻译会特别方便；自己玩的话直接写中文也没问题。
  - `symbol = "*"`：在纯字符画面里显示的图标。
- `charm:mass_grams(25)` / `volume_ml(10)` / `price_cents(500)` / `material("steel", 1)`：依次设置重量（25 克）、体积（10 毫升）、价格（500 美分）和材质（钢）。
- `charm:on_use("my_mod_use_charm", "摸一下吊坠")`：给吊坠绑上刚才那段使用效果，按钮菜单里会显示“摸一下吊坠”。
- `ccb.content.add(charm)`：把草稿正式交给游戏。如果中间某个字段写错了，游戏会直接提示错误，不会留下一件坏掉的半成品。

## 2. 加一条合成配方，直接在游戏里做出来

光有物品还不够，加 10 行代码就能让你开局用 1 个废金属（`scrap`）搓出这枚吊坠，把下面这段贴到 `main.lua` 最底部就行：

```lua
local recipe = ccb.content.Recipe {
    id = "my_first_charm",
    result = "my_first_charm",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 500,
    autolearn = true,
}
recipe:component("scrap", 1)
ccb.content.add(recipe)
```

- `result = "my_first_charm"`：做出来的成品就是刚刚那件吊坠。
- `autolearn = true`：角色不用读书，开局就能在合成菜单里看到它。
- `recipe:component("scrap", 1)`：需要 1 个 `scrap` 当材料。

把 `my_first_mod` 文件夹放进游戏的 `mods/` 目录，新建世界时勾选启用它，进游戏打开合成菜单就能做出来、拿在手里按使用键测试啦！

## 3. Mod 变大以后：目录怎么分、怎么写 `mod.lua`

等你的点子越来越多，可以慢慢拆成几个小文件（文件夹名字你说了算，游戏并不强制）：

```text
my_first_mod/
├── mod.lua             -- 可选：给 Mod 起名字、写版本号和依赖
├── main.lua            -- 入口：挂事件、注册回调、把各文件串起来
├── content/            -- 可选：静态配置（新物品、食物、怪物等）
│   └── items.data.lua
└── runtime/            -- 可选：动态效果（使用效果、任务、对话逻辑）
    └── behaviour.lua
```

想在选 Mod 界面显示漂亮的名字和版本号，就在根目录加一个 `mod.lua`：

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("我的第一个 Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
}
```

常用字段（完整列表见 [入口与核心类型](../api/lua/v1/reference/entrypoint-and-core.md)）：

- `id`：Mod 的固定代号（不写的话默认用文件夹名）。
- `name` / `description`：名字和简介，普通字符串或 `ccb.content.text(...)` 都行。
- `dependencies`：希望在自己之前先加载的 Mod 列表（最多 256 个）。
- `ordered_data_files`：设为 `true` 后，游戏会按顺序自动读取你的 `*.data.lua` 文件（下一章就用它）。
- `entry`：想换掉入口文件名时用，默认就是 `main.lua`。

> **一个小坑提醒**：Lua 5.4 的 `require` 在第一次加载文件时会返回两个值。如果以后你在 `mod.lua` 里转发别的模块返回的定义，记得多包一层圆括号：`return (require("metadata"))`，只保留第一个返回值。`require("ccb")` 本身永远只返回一个表，不用加括号。

## 进阶：用脚手架和命令行自动检查

上面手建文件夹的方法最适合上手。如果你已经在电脑上准备好了 CCB 源码或命令行版本，也可以让小工具帮你省事：

### 一键生成带编辑器补全的骨架

在 CCB 源码根目录运行 `tools/create_lua_mod.py`，它会自动建好目录、示例文件和 VS Code / LuaLS 自动补全配置（`.ccb-sdk/` 与 `.luarc.json`）：

```sh
# validation: lua-mod-scaffold
python3 tools/create_lua_mod.py /tmp/ccb-mod-check/mods/my_first_mod --template complete
```

常用选项：

- `--template minimal`：只生成一个最精简的 `main.lua`。
- `--template complete`：生成分好层的 `content/` 与 `runtime/` 示例。
- `--no-editor`：不生成 `.ccb-sdk/` 和 `.luarc.json`。
- `--declarations <path>`：手动指定某个游戏版本里的 `ccb_platform_v1.d.lua`。

文件夹名会成为默认 Mod ID，注意不要带 `#` 或空格。

### 不开游戏窗口，用 `ccb_headless` 快速体检

`ccb_headless` 是没有画面的命令行版游戏，跑一次几秒钟就能帮你检查 Mod 有没有拼写错误或加载失败：

```sh
# validation: lua-headless-verify
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

命令退出码为 `0` 就说明基础数据和 `my_first_mod` 都顺利加载了。想再多跑 20 回合看看稳不稳定，可以加上 `--seed` 和 `--turns`：

```sh
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

> 小提醒：`--check-mods` 只检查文件加载和静态内容有没有问题，不会真的进入新世界触发 `world_ready`。欢迎语和使用效果还是要进游戏（或在调试控制台）亲手点一下哦。

## 配套示例与下一章

- 最简示例：`examples/complete-lua-mod/`
- 本教程配套示例：`examples/lua-tutorial-mod/`
- 随时查字典：[入口与核心类型](../api/lua/v1/reference/entrypoint-and-core.md) · [快速速查表](../api/lua/v1/cheatsheet.md#entrypoint-and-mod-lua)

下一章我们一口气学怎么加食物、武器、怪物和法术：**[第 2 章：用 `.data.lua` 批量加内容](./content-data-lua.md)**。
