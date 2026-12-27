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
translation_source_fingerprint: 2950a440a08f0de8685474a23666151f6a8198a20ec4ee9645b2260467caf763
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

我们分三小步做完你的第一个 CCB Mod：先弹一句欢迎语，再加一枚自定义吊坠，最后让它记住你摸过几次。每一步只有几行代码，不用懂 C++，也**不需要**创建 `modinfo.json`。

## 1. 先建文件夹，打印一句欢迎语

在任意目录（或直接放进游戏的 `mods/` 目录）里，建好下面这个结构：

```text
my_first_mod/
└── main.lua
```

往 `main.lua` 里先贴 8 行代码，让游戏开新档时跟你打个招呼：

```lua
local ccb = require("ccb")

ccb.runtime.handler("my_mod_welcome", function(event)
    if event and event.new_game then
        ccb.services.message("我的第一个 Mod 已经生效啦！")
    end
end, 1)

ccb.runtime.on("world_ready", "my_mod_welcome")
```

- `local ccb = require("ccb")`（必填）：拿到游戏提供给 Lua 的全部功能入口，存进 `ccb` 变量里。
- `ccb.runtime.handler(id, fn, version)`：给一段回调代码起个稳定名字。
  - `id`（字符串，必填）：如 `"my_mod_welcome"`，全 Mod 唯一。
  - `fn`（函数，必填）：真正要跑的代码。`event.new_game` 为 `true` 表示刚开新档，这样每次读档就不会反复刷屏。
  - `version`（整数，可选，这里填 `1`）：标记这份回调数据的版本号，以后改存档结构时派得上用场。
- `ccb.services.message(text)`：在游戏左下角消息栏显示一行字。
- `ccb.runtime.on("world_ready", "my_mod_welcome")`：告诉游戏“世界加载完成后，帮我跑一下 `my_mod_welcome`”。

## 2. 做一件自定义吊坠

接着在 `main.lua` 后面补 11 行代码，捏出一枚“幸运净水吊坠”：

```lua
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
ccb.content.add(charm)
```

- `ccb.content.Item { ... }`：先在草稿纸上创建一件新物品。
  - `id`（字符串，**必填**）：全游戏唯一的代号，加自己 Mod 前缀能防撞名。
  - `name`（字符串或 `LocalizedText`，可选）：物品显示名；不填默认回退为 `id`。
  - `description`（字符串或 `LocalizedText`，可选）：物品简介；这里**不能**传 `plural_text`，否则会直接报错拦截。
  - `symbol`（字符串，可选）：纯字符画面里的符号；不填默认是 `"?"`。
- `:mass_grams(25)` / `:volume_ml(10)` / `:price_cents(500)`：依次设重量（克）、体积（毫升）、价格（美分），不调用时默认都是 `0`；颜色不设时默认 `"white"`。
- `:material("steel", 1)`：给物品加材质（钢，占比 1）。
- `ccb.content.add(charm)`：把草稿正式交给游戏。只要中间有字段写错，游戏会直接提示错误，不会留下一件坏掉的半成品。

## 3. 绑定点击计数（跨存档保存）

想让玩家摸一下吊坠就记一次数？在 `ccb.content.add(charm)` **之前**补上这 10 行代码：

```lua
ccb.runtime.handler("my_mod_use_charm", function(context)
    local uses = ccb.state.character.get("charm_uses", 0) + 1
    ccb.state.character.set("charm_uses", uses)
    context:message("吊坠微微发热，你已祈愿 " .. uses .. " 次。")
    return 0
end, 1)

charm:on_use("my_mod_use_charm", "摸一下吊坠")
```

- `ccb.state.character.get(key, default)`：读取跟着当前角色存档走的数值；第一次没记录时返回默认值 `0`。
- `ccb.state.character.set(key, value)`：把新数字存回角色存档，关游戏再读档也不会丢。
- `context:message(text)`：向正在使用这件物品的角色发消息。
- `return 0`：告诉游戏本次使用消耗 `0` 点额外充能。
- `charm:on_use(handler_id, label, description?, options?)`：把使用回调挂到物品上，`label` 是菜单按钮显示的文字。因为要修改物品草稿，记得写在 `ccb.content.add(charm)` 之前！

## 4. 加一条合成配方，进游戏就能做出来

再往 `main.lua` 最底部贴 12 行代码，让角色开局用 1 个废金属（`scrap`）就能搓出吊坠：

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

- `id`（字符串，**必填**）：配方唯一代号。
- `result`（字符串，可选）：成品物品 ID；做纯脚本配方时才省略。
- `category` / `subcategory`：制作菜单分类，不填默认 `"CC_OTHER"` 和 `"CSC_OTHER_OTHER"`。
- `difficulty`（整数，可选，默认 `0`）：制作难度；`duration_moves`（整数，可选，默认 `100`）：耗时行动点。
- `autolearn`（布尔值，可选，默认 `true`）：无需读书，开局就会。
- `recipe:component(id, count, requirement?, recoverable?)`：需要 1 个 `scrap` 当材料（`requirement` 默认 `false`，`recoverable` 默认 `true`）。

把 `my_first_mod` 放进游戏的 `mods/` 目录，新建世界时勾选启用，进游戏就能搓出来、摸着玩啦！

## 5. Mod 变大后：怎么分文件夹和写 `mod.lua`

内容变多以后，可以拆成几个小文件（文件夹名你说了算，游戏并不强制）：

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

- `id`（可选）：固定代号；省略时默认用文件夹名（1–256 字节，不能含 `#`）。
- `name` / `description`（可选）：名称（默认等于 `id`）和简介（上限 4096 字节），普通字符串或 `ccb.content.text(...)` 都行。
- `version`（可选）：作者自定义版本号（1–128 字节）。
- `dependencies`（可选）：需要先加载的 Mod 列表（最多 256 个）。
- `ordered_data_files`（可选，默认 `false`）：设为 `true` 后自动按顺序读取 `*.data.lua`（下一章会用）。
- `entry`（可选，默认 `"main.lua"`）：想换入口文件名时再填。

> **Lua 5.4 小坑提醒**：第一次 `require` 某个文件会返回两个值。如果在 `mod.lua` 里直接转发别的模块，记得多加一层括号：`return (require("metadata"))`，只留第一个返回值。`require("ccb")` 本身永远只返回一个表，不用加括号。

## 进阶：用脚手架和命令行自动检查

如果你手里有 CCB 源码或命令行版程序，这两个工具可以帮你省事：

### 一键生成带编辑器补全的骨架

在 CCB 源码根目录运行 `tools/create_lua_mod.py`，它会自动生成目录、示例文件和 VS Code / LuaLS 自动补全配置（`.ccb-sdk/` 与 `.luarc.json`）：

```sh
# validation: lua-mod-scaffold
python3 tools/create_lua_mod.py /tmp/ccb-mod-check/mods/my_first_mod --template complete
```

- `--template minimal`：只生成一个最简 `main.lua`。
- `--template complete`：生成分好层的 `content/` 与 `runtime/` 示例。
- `--no-editor`：不生成 `.ccb-sdk/` 和 `.luarc.json`。
- `--declarations <path>`：手动指定某个游戏版本的 `ccb_platform_v1.d.lua`。

### 不开窗口，用 `ccb_headless` 快速体检

`ccb_headless` 是没有画面的命令行版游戏，几秒钟就能查出拼写错误或加载失败：

```sh
# validation: lua-headless-verify
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

退出码为 `0` 就说明基础数据和 `my_first_mod` 都加载成功。想再多跑 20 回合看看稳不稳定：

```sh
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

> 小提醒：`--check-mods` 只检查文件发现和静态加载，不会真的进世界触发 `world_ready`。欢迎语和使用效果还是要进游戏亲手点一下。

## 配套示例与下一章

- 最简示例：`examples/complete-lua-mod/`
- 本教程配套示例：`examples/lua-tutorial-mod/`
- 查字典：[入口与核心类型](../api/lua/v1/reference/entrypoint-and-core.md) · [快速速查表](../api/lua/v1/cheatsheet.md#entrypoint-and-mod-lua)

下一章我们逐类学习怎么加食物、武器、怪物和法术：**[第 2 章：用 `.data.lua` 批量加内容](./content-data-lua.md)**。
