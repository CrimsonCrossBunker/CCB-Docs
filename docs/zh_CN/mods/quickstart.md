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
translation_source_fingerprint: 327ead42e888cf22bd61079a8e086569804f5ce4963e3ef55bbcd261bde40d0f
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

本章带你从零创建一个 **Lua Platform v1** Mod，包含元数据、一个可用物品、一条合成配方和一条世界就绪欢迎消息，并用 `ccb_headless` 验证加载成功。

> **关键约定**：CCB Lua Platform v1 Mod 是**无 manifest**的——不要创建 `modinfo.json`。元数据放在可选的根目录 `mod.lua` 中，通过 `ccb.ModDefinition { ... }` 返回。

## 1. 目录结构

加载器发现 Mod 只需要根目录下的 `main.lua`：

```text
my_first_mod/
└── main.lua
```

当 Mod 开始变大时，推荐按职责拆分为：

```text
my_first_mod/
├── mod.lua             -- 可选：ID、名称、版本、依赖与加载选项
├── main.lua            -- 入口：注册 handler、事件监听、装配内容模块
├── content/            -- 可选：静态内容定义（.lua 或 .data.lua）
│   └── items.lua
└── runtime/            -- 可选：运行时回调逻辑
    └── behaviour.lua
```

`content/`、`runtime/`、`lib/` 都只是推荐约定，加载器不会强制要求特定子目录名。

## 2. 使用脚手架生成项目

在 CCB 源码根目录执行 `tools/create_lua_mod.py`，生成带 LuaLS 编辑器配置（`.ccb-sdk/` 与 `.luarc.json`）的干净骨架：

```sh
# validation: lua-mod-scaffold
python3 tools/create_lua_mod.py /tmp/ccb-mod-check/mods/my_first_mod --template complete
```

常用参数：

- `--template minimal`：仅创建最小 `main.lua`。
- `--template complete`：创建含 `content/token.lua` 与 `runtime/behaviour.lua` 的分层示例。
- `--no-editor`：不写入 `.ccb-sdk/` 与 `.luarc.json`。
- `--declarations <path>`：指定目标 CCB 发行包中的 `ccb_platform_v1.d.lua`。

目标目录名会作为默认 Mod ID，不能包含 `#` 或空白字符。

## 3. 编写可选元数据 `mod.lua`

```lua
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_first_mod",
    name = ccb.content.text("My First Mod"),
    version = "0.1.0",
    dependencies = { "ccb" },
}
```

常用字段（完整定义见 [ModDefinitionOptions](../api/lua/v1/reference/entrypoint-and-core.md)）：

- `id`：稳定 Mod ID（省略时默认取目录名）。
- `name` / `description`：支持普通字符串或 `ccb.content.text(...)` 延迟翻译文本。
- `dependencies`：本 Mod 之前加载的 Mod ID 数组（最多 256 项）。
- `ordered_data_files`：设为 `true` 时，在原生数据加载阶段按顺序加载 `*.data.lua` 文件（详见[下一章](./content-data-lua.md)）。
- `entry`：自定义入口路径，默认 `main.lua`。

> **Lua 5.4 `require` 提醒**：`require` 首次加载会返回两个值（模块与加载器来源）。如果 `mod.lua` 转发其他模块返回的定义，请写成 `return (require("metadata"))`（外层括号只保留第一个返回值）。`require("ccb")` 始终只返回一个表，无需括号。

## 4. 编写最小物品、配方与入口脚本 `main.lua`

下面这段 `main.lua` 直接可运行——它检查平台版本、注册命名回调、声明一个带激活效果的物品和对应配方，并在进入世界时打印欢迎消息：

```lua
local ccb = require("ccb")
assert(ccb.platform_version == 1,
    "This Mod requires CCB Lua Platform v1; got " .. tostring(ccb.platform_version))

ccb.runtime.handler("my_mod_world_ready", function(event)
    if event and event.new_game then
        ccb.services.message("My First Mod is live!")
    end
end, 1)

ccb.runtime.handler("my_mod_use_token", function(context)
    local uses = ccb.state.character.get("token_uses", 0) + 1
    ccb.state.character.set("token_uses", uses)
    context:message("Token activated #" .. uses .. ".")
    return 0
end, 1)

ccb.runtime.on("world_ready", "my_mod_world_ready")

local token = ccb.content.Item {
    id = "my_first_token",
    name = ccb.content.text("clean-water token"),
    description = ccb.content.text("A starter item created purely with Lua Platform v1."),
    symbol = "*",
}
token:mass_grams(25)
token:volume_ml(10)
token:price_cents(500)
token:material("steel", 1)
token:on_use("my_mod_use_token", "Activate token")
ccb.content.add(token)

local recipe = ccb.content.Recipe {
    id = "my_first_token",
    result = "my_first_token",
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

要点速览：

- `ccb.runtime.handler(id, fn, payload_version)` 注册命名回调；物品 `:on_use` 与事件 `:on` 都引用这个稳定字符串 ID，确保热重载与存档恢复能重新绑定。
- `ccb.content.add(...)` 将构建好的原生定义暂存进加载事务；若字段非法或引用缺失，整批事务会回滚并报告错误。

## 5. 用 `ccb_headless` 验证加载

无界面可执行文件 `ccb_headless` 可以快速验证 Mod 发现、内容暂存与基础数据加载，无需启动图形界面：

```sh
# validation: lua-headless-verify
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

退出码为 `0` 表示核心数据与 `my_first_mod` 已通过加载检查。若想同时跑一段确定性仿真回合，加上 `--seed` 和 `--turns`：

```sh
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

注意：`--check-mods` 验证的是发现、静态注册与顶层脚本执行，不会触发完整新游戏中的 `world_ready` 回调；要验收玩法交互，请在新测试世界中启用该 Mod 或在调试控制台测试。

## 6. 本章配套示例与下一步

- 最小可运行示例：`examples/complete-lua-mod/`（仅 `mod.lua` + `main.lua`）
- 教程配套示例：`examples/lua-tutorial-mod/`（包含 `.data.lua`、`ccb.state`、`ccb.tasks` 与交互菜单）
- 配套字典：[入口与核心类型](../api/lua/v1/reference/entrypoint-and-core.md) · [快速速查表](../api/lua/v1/cheatsheet.md#entrypoint-and-mod-lua)

下一步：**[第 2 章：使用 `.data.lua` 定义声明式内容](./content-data-lua.md)**。
