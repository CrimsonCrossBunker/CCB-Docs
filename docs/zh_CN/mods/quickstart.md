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
translation_source_fingerprint: 813713bdf6b4bc17afcf0f5dc722d522d64fb7c6507f94220a17492e944afa77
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

欢迎来到《大灾变：净化协议》的 Lua Mod 开发教程。读完这一章，你将亲手建好一个可运行的 Mod：它会在开新档时发出欢迎消息，往游戏里添加一枚自定义吊坠，赋予它跨存档保存的祈愿计数功能，并配上一条开局就能搓出来的合成配方。

整个过程不需要编译 C++，不需要手写 `modinfo.json`，每个阶段都只有十几行干净的 Lua 5.4 代码。

## 准备工作与目录

CCB 原生内置了 Lua Platform v1 脚本引擎。游戏启动时会自动扫描用户目录与数据目录下的 `mods/` 文件夹：只要某个子目录里包含 `main.lua` 或 `mod.lua`，引擎就会把它识别为一个独立的 Lua Mod。

每个 Mod 都运行在自己专属的隔离 Lua 虚拟机里：

- 你定义的全局变量和本地模块不会与其他 Mod 互相污染。
- 所有与游戏交互的能力都通过 `local ccb = require("ccb")` 统一获取。
- 在 Mod 内部调用 `require("foo.bar")` 时，引擎会优先在当前 Mod 根目录下查找 `foo/bar.lua` 或 `foo/bar/init.lua`。

你可以手动新建一个空文件夹起步，也可以用源码自带的脚手架脚本一键生成带代码补全的目录。

### 手动创建目录

找到游戏的存档与用户目录，在其中的 `mods/` 文件夹下新建一个名为 `my_first_mod` 的目录，先准备两个空文件：

```text
mods/
└── my_first_mod/
    ├── mod.lua     -- 可选：Mod 名称、版本、依赖与加载开关
    └── main.lua    -- 入口：注册事件、回调函数、物品与配方
```

目录名应使用不含空格与 `#` 号的英文、数字或下划线。即使省略 `mod.lua`，只要存在 `main.lua`，游戏也能正常发现并加载它。

### 脚手架与代码补全

如果你手头有 CCB 仓库检出目录，运行 `tools/create_lua_mod.py` 可以直接生成规范骨架，并自动写入 VS Code / LuaLS 类型声明（`.ccb-sdk/` 与 `.luarc.json`），敲下 `ccb.` 就能弹出完整的参数提示：

```sh
# validation: lua-mod-scaffold
python3 tools/create_lua_mod.py /tmp/ccb-mod-check/mods/my_first_mod --template complete
```

脚手架支持以下常用参数：

- `target`（必填路径）：目标 Mod 文件夹路径，文件夹名会自动填作默认 Mod ID；目标目录必须不存在或为空目录。
- `--template minimal`（默认值）：只生成最精简的 `main.lua` 欢迎示例。
- `--template complete`：生成分好层的 `main.lua`、`content/` 与 `runtime/` 示例文件。
- `--no-editor`：只生成运行时 Lua 文件，跳过 `.ccb-sdk/` 与 `.luarc.json` 编辑器配置。
- `--declarations <path>`：指定对应游戏版本的 `ccb_platform_v1.d.lua` 声明文件。

## 编写元数据清单

我们先打开 `mod.lua`，给这个 Mod 起一个在新建世界列表里清晰易读的名字。游戏在扫描 Mod 列表时会在独立沙盒里执行 `mod.lua`，它必须返回**且仅返回一个** `ccb.ModDefinition` 对象：

```lua
-- 引入 CCB Lua 平台总入口表
local ccb = require("ccb")

-- 返回单个 Mod 元数据清单；省略 id 时会默认采用文件夹名
return ccb.ModDefinition {
    id = "my_first_mod",
    -- 使用 ccb.content.text 包裹单数显示文本，便于后续提取多语言翻译
    name = ccb.content.text("我的第一个净水 Mod"),
    description = ccb.content.text("跟随快速入门亲手做出的吊坠与祈愿示例。"),
    version = "0.1.0",
    authors = { "YourName" },
    category = "content",
    -- 声明依赖原版核心包 "ccb"，确保原版材质与工具先于本 Mod 加载
    dependencies = { "ccb" },
}
```

`ccb.ModDefinition` 接收一张配置表，常用字段的含义、上限与默认值如下：

| 字段 | 类型 | 默认值与规则说明 |
| --- | --- | --- |
| `id` | `string` | Mod 唯一稳定代号（1–256 字节，严禁包含 `#`）。省略时自动使用文件夹名 |
| `name` | `string \| LocalizedText` | Mod 选择界面显示的名称（1–512 字节）；省略时回退为 `id` |
| `description` | `string \| LocalizedText` | Mod 简介（上限 4096 字节）；只接受单数文本，传入复数文本会报错 |
| `version` | `string` | 作者自定义版本号（1–128 字节），用于展示与排错 |
| `dependencies` | `string[]` | 必须先于本 Mod 加载的依赖 ID 连续数组（最多 256 项），通常填 `{ "ccb" }` |
| `conflicts` | `string[]` | 与本 Mod 互斥的 Mod ID 数组，同时勾选时界面会阻止开档 |
| `authors` / `maintainers` | `string[]` | 作者与维护者名单，必须是无空洞的 `1..N` 字符串数组 |
| `category` | `string` | Mod 列表分类代号，如 `"content"`、`"rebalance"`、`"misc_additions"` |
| `entry` | `string` | 相对于 Mod 根目录的入口脚本路径（上限 4096 字节），默认 `"main.lua"` |
| `ordered_data_files` | `boolean` | 默认 `false`；设为 `true` 时按文件名顺序自动加载 `*.data.lua`（详见[普通物品、工具与批量配置](content-data-lua.md)） |
| `data_path` | `string` | 限制静态数据扫描的子目录（相对于 Mod 根目录）；`main.lua` 与 `require` 仍从根目录解析 |
| `world_options` | `table` | 覆盖世界外部选项的键值表（值可为布尔、数值或字符串），按 Mod 加载顺序生效 |

> **注意 Lua 5.4 的多返回值细节**：在 Lua 5.4 中，首次 `require("some_module")` 会同时返回模块表和加载路径**两个返回值**。由于引擎严格校验 `mod.lua` 只能返回 1 个 `ccb.ModDefinition`，如果你把元数据拆到子文件转发，务必加一层圆括号写成 `return (require("metadata"))` 来截断多余返回值。`require("ccb")` 本身永远只返回 1 张平台表，无需加括号。

## 入口脚本与欢迎语

理解 `main.lua` 只需要抓住一条核心规律——**加载注册期与世界运行期严格分离**：

1. **加载注册期**：进入世界前，引擎从上到下执行一遍 `main.lua`。此时地图和主角还不存在，脚本的任务是**登记回调函数、订阅事件、提交新物品与配方**。
2. **世界运行期**：世界生成或读档完毕后，引擎才会按时机调用你刚才登记好的回调函数。只有在这时，发消息、查背包、改血量等运行时服务才真正可用。

打开 `main.lua`，写下第一段欢迎逻辑：

```lua
local ccb = require("ccb")
-- 在脚本开头校验平台主版本号，跨大版本加载时能第一时间给出明确提示
assert(ccb.platform_version == 1, "需要 CCB Lua Platform v1")

-- 注册带稳定代号的回调函数；末尾的 1 是存档任务载荷版本号（推荐从 1 起步）
ccb.runtime.handler("my_mod_welcome", function(event)
    -- 仅在新建角色首次进世界（event.new_game == true）时提示，避免每次读档重复刷屏
    if event and event.new_game then
        ccb.services.message("我的第一个 Mod 已经生效啦！")
    end
end, 1)

-- 订阅世界就绪事件，等主角与地图初始化完成后自动触发上面的回调
ccb.runtime.on("world_ready", "my_mod_welcome")
```

这段代码里每一行都承担着明确的职责：

- `local ccb = require("ccb")`：取得 Lua Platform v1 的总入口表，下面挂载了 `content`（静态内容）、`runtime`（回调与事件）、`services`（游戏世界操作）、`state`（存档状态）、`tasks`（定时任务）和 `presentation`（非阻塞弹窗）。
- `ccb.platform_version`：整数常量 `1`。在开头用 `assert` 检查平台大版本，能在未来跨大版本加载时立刻给出清晰提示。
- `ccb.runtime.handler(id, callback, payload_version?)`：给一段函数注册稳定的字符串代号。
    - `id`（`string`，必填）：当前 Mod 内唯一的处理函数名，推荐带上自己 Mod 的前缀（如 `"my_mod_welcome"`）。
    - `callback`（`function`，必填）：触发时执行的 Lua 函数。
    - `payload_version`（`integer`，可选）：存档任务载荷的数据版本号，新写逻辑推荐固定填 `1`。
- `event.new_game`：`world_ready` 事件传入的布尔字段。刚创建新角色开局时为 `true`，中途读档恢复时为 `false`。加上这层判断后，玩家每次读档就不会被重复刷屏。
- `ccb.services.message(text)`：往游戏消息栏输出一条普通提示。注意**千万不要**在 `main.lua` 最外层直接调用它——最外层执行时世界尚未就绪，所有世界操作都必须放进 `handler` 回调内部。
- `ccb.runtime.on("world_ready", "my_mod_welcome")`：订阅生命周期事件 `"world_ready"`。一旦世界和主角准备妥当，引擎就会自动运行 `"my_mod_welcome"`。

## 创建第一件物品

接下来我们往 `main.lua` 底部追加代码，用链式构建器 `ccb.content.Item` 捏出一枚“幸运净水吊坠”。

`ccb.content.Item` 采用“先写草稿、最后一次性提交”的事务设计：你先在草稿对象上链式设置重量、体积、价格和材质，最后调用 `ccb.content.add(charm)` 提交。只要其中任何字段不合法（例如漏填 `id`、传入了负数重量），引擎会立刻报错并完整回滚，绝不会往游戏里塞进一件残缺的坏物品。

```lua
-- 新建一件物品草稿；id 在全游戏与所有已启用 Mod 中共享，务必加上专属前缀
local charm = ccb.content.Item {
    id = "my_first_charm",
    name = ccb.content.text("幸运净水吊坠"),
    description = ccb.content.text("一枚打磨光滑的钢制小吊坠，握在手里微凉。"),
    symbol = "*",
    color = "light_cyan",
}
-- 设置物理属性：重量单位为克（25 g），体积单位为毫升（10 ml = 0.01 L），未设置时默认均为 0
charm:mass_grams(25)
charm:volume_ml(10)
-- 灾变前标价与灾变后交易价单位均为美分（500 美分 = 5 美元，100 美分 = 1 美元）
charm:price_cents(500)
charm:price_postapoc_cents(100)
-- 指定由 1 份钢材制成，并打上商人倾向保留不轻易出售的原生标签
charm:material("steel", 1)
charm:flag("TRADER_KEEP")
-- 一次性校验并提交草稿；提交后不可再对 charm 调用修改方法
ccb.content.add(charm)
```

`ccb.content.Item` 构造表与常用链式方法的规则如下：

- `id`（`string`，**必填**）：全游戏唯一的物品类型 ID。所有原版与已启用 Mod 共用同一个物品命名空间，因此一定要加上你的 Mod 专属前缀（例如 `my_first_`）。
- `name`（`string | LocalizedText`，可选）：玩家看到的显示名；不填时默认等于 `id`。用 `ccb.content.text(...)` 包住后，翻译工具就能自动提取这句文本；需要区分英文单复数时可改用 `ccb.content.plural_text("singular", "plural")`。
- `description`（`string | LocalizedText`，可选）：物品详情页里的长说明。注意说明文字**只接受单数文本**，如果误传 `plural_text`，加载器会直接拦截报错。
- `symbol` 与 `color`（`string`，可选）：字符模式下的单个显示符号（不填默认 `"?"`）与原生颜色名（不填默认 `"white"`）。
- `:mass_grams(grams)` / `:mass_milligrams(mg)`：设置非负整数重量（克或毫克），不调用时默认为 `0`。若直接在构造表里填字段，`mass_grams` 与 `mass_milligrams` 二选一，不能同时传。
- `:volume_ml(ml)`：设置非负整数体积（毫升，`250` 毫升即 `0.25 L`），默认为 `0`。
- `:price_cents(cents)` / `:price_postapoc_cents(cents)`：灾变前标价与灾变后交易价值（单位均为美分，`500` 即 5 美元），默认均为 `0`。
- `:material(id, portions)`：添加一种已有材质及其占比权重（正整数，例如 `"steel", 1`）。可连续调用多次组成复合材质。
- `:flag(id)`：打上原生物品标签（如 `"TRADER_KEEP"`、`"BELTED"`）。
- `ccb.content.add(charm)`：封存草稿并正式注册。**提交之后不能再对 `charm` 继续调用修改方法**。

## 绑定物品使用效果

现在吊坠已经能拿在手里了，但如果玩家在游戏里按下 `a`（使用物品），它还什么都不会做。我们给它绑上一段自定义 Lua 使用逻辑：每摸一次吊坠，就把祈愿次数加 1，并把次数写进角色的存档空间里。

把下面这段代码插在 `ccb.content.add(charm)` **之前**：

```lua
-- 注册物品主动使用的回调函数；context 携带当前使用者、具体物品实例与所在坐标
ccb.runtime.handler("my_mod_use_charm", function(context)
    -- 从本 Mod 专属的角色存档空间读取计数（首次尚未记录时回退为默认值 0），加 1 后写回存档
    local uses = ccb.state.character.get("charm_uses", 0) + 1
    ccb.state.character.set("charm_uses", uses)
    -- 向当前使用者发送绿色正面提示（"good"）
    context:message("吊坠微微发热，你已累计祈愿 " .. uses .. " 次。", "good")
    -- 返回本次消耗的充能点数：填 0 代表不扣充能，可无限次重复触摸
    return 0
end, 1)

-- 在提交草稿前挂载按 a 激活菜单项；首参必须传已注册的字符串代号而非裸函数
charm:on_use(
    "my_mod_use_charm",
    ccb.content.text("摸一下吊坠"),
    ccb.content.text("轻触吊坠表面，记录一次祈愿。")
)
```

这里串起了物品构建器、使用上下文与角色存档三块核心机制：

- **`charm:on_use(handler_id, label?, description?, options?)`**：为物品草稿挂载主动使用动作（必须在 `ccb.content.add(charm)` 之前调用）。
    - `handler_id`（`string`，必填）：由 `ccb.runtime.handler` 注册的处理函数代号。注意传的是字符串名字，不是函数本体。
    - `label`（`string | LocalizedText`，可选）：玩家按 `a` 打开使用菜单时看到的动作名称；省略时回退为 `handler_id`。
    - `description`（`string | LocalizedText`，可选）：物品信息面板里展示的功能说明。
    - `options`（`table`，可选）：支持 `{ id = "...", ammo_scale = 1 }`，用于自定义动作槽 ID 或调整激活前的余量检查倍率。
- **`context`（`ItemUseContext` 使用上下文）**：回调被触发时，引擎传入的现场对象：
    - `context.character`（`GameHandle?`）：正在使用该物品的角色句柄（玩家或 NPC；若由地图机关无角色触发则为 `nil`）。
    - `context.item`（`GameHandle`）：当前被激活的这件具体物品实例句柄。
    - `context.item_id`（`string`）、`context.charges`（`integer`）、`context.damage_level`（`integer`）：物品类型 ID、当前剩余充能与破损等级。
    - `context.position`（现实气泡坐标 `bub_ms`）与 `context.item_position`（绝对地图格坐标 `abs_ms`）。
    - `context:message(text, severity?)`：专门对当前使用者输出提示（当使用者是玩家时显示在消息栏；可选严重度如 `"good"`、`"warning"`、`"bad"`、`"info"`，默认普通中性色）。
    - `context:require_wielded()`：检查角色是否正将该物品握在手中，未握持时自动给出原生提示并返回 `false`。
    - `context:transform(target_item_id, active?)`：将当前这件物品原地变形为另一种物品（需传 `ccb.services.types.id("item", "...")`）。
- **回调返回值（消耗充能数）**：返回整数 `0` 表示本次使用不消耗充能，吊坠可以无限次重复触摸；对于带电量的工具或消耗品，返回正整数 `n` 就会按引擎规则扣除 `n` 点充能。
- **`ccb.state.character.get(key, fallback)` 与 `set(key, value)`**：每个 Mod 独享的角色级键值存档柜。第一次读取 `"charm_uses"` 时还没有记录，自动返回默认值 `0`；调用 `set` 写入后，即使保存退出、重启游戏再读档，祈愿次数依然原封不动地保留在该角色身上。

## 添加开局合成配方

为了让新角色一进游戏就能正大光明地把吊坠做出来，我们在 `main.lua` 最末尾再补一条合成配方——任意 1 块废金属或钢块，拿锤子或路边的石头敲几下就能成型：

```lua
-- 定义合成配方草稿；配方 id 通常与产出的成品 result 保持一致
local recipe = ccb.content.Recipe {
    id = "my_first_charm",
    result = "my_first_charm",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    -- 耗时单位为行动点（moves）：标准 100 速度下 100 行动点 = 1 秒，500 约合 5 秒
    duration_moves = 500,
    -- autolearn 默认即为 true（达标自动学会）；reversible 允许反向拆回可回收材料
    autolearn = true,
    reversible = true,
}
-- 多选一消耗材料：满足 1 块废金属或 1 块钢块其中任意一项即可合成
recipe:component_any {
    { id = "scrap", count = 1 },
    { id = "steel_chunk", count = 1 },
}
-- 多选一借用工具：身边有锤子或随手捡的石头即可开工，不消耗工具本体
recipe:tool_any {
    { id = "hammer", count = 1 },
    { id = "rock", count = 1 },
}
-- 校验并正式注册配方
ccb.content.add(recipe)
```

`ccb.content.Recipe` 的核心字段、单位换算与构建器方法如下：

- `id`（`string`，**必填**）：配方唯一 ID，通常与成品物品 ID 保持一致；同一种物品有多条配方时可加后缀区分（如 `"my_first_charm_alt"`）。
- `result`（`string`，可选）：产出的成品物品 ID。仅当配合完成回调编写无实物的纯脚本配方时才可省略。
- `category` / `subcategory`（`string`，可选）：制作界面所属的大类与子页签，不填时默认归入 `"CC_OTHER"` 与 `"CSC_OTHER_OTHER"`（其他 -> 其他）。
- `skill`（`string`，可选）与 `difficulty`（`integer`，可选，默认 `0`）：主技能 ID（此处 `"fabrication"` 为制造）与所需技能等级。
- `duration_moves`（`integer`，可选，默认 `100`）：基础制作耗时，单位为**行动点（moves）**。角色在标准 100 速度下每秒拥有 100 行动点，因此 `500` 约等于 5 秒游戏时间。
- `autolearn`（`boolean`，可选，在 `ccb.content.Recipe` 中默认为 `true`）：达到对应技能等级即可自动学会，无需翻书；若想做成必须读配方书才解锁的隐藏配方，显式设为 `autolearn = false` 并调用 `recipe:book("书本ID", 等级)`。
- `reversible`（`boolean`，可选，默认 `false`）：设为 `true` 后允许玩家按拆解键把吊坠拆回原材料。
- `:component_any(choices)` 与 `:component(id, count, requirement?, recoverable?)`：声明消耗材料。`component_any` 接收 `1..128` 项备选列表，满足其中任意一项即可（此处为 1 个 `scrap` **或** 1 个 `steel_chunk`）；`recoverable` 默认为 `true`，控制拆解时能否回收。
- `:tool_any(choices)` 与 `:tool(id, count)`：声明只借用、不消耗的工具（此处手头有 `hammer` **或** 随处可见的 `rock` 均可开工）。想按工具等级匹配（例如“任意 1 级锤击工具”），可以改调 `recipe:quality("HAMMER", 1, 1)`。

## 启用测试与查日志

到这里，你的第一个完整 Mod 已经写完了！总共只有 `mod.lua` 和 `main.lua` 两个文件。下面我们进游戏验证效果，并学会用命令行与日志文件快速排查拼写小错误。

### 进游戏启用与试玩

1. 确认 `my_first_mod` 文件夹已经放在游戏用户目录的 `mods/` 下（其中包含 `mod.lua` 和 `main.lua`）。
2. 启动游戏，进入 **创建世界** 流程，切换到 **Mod 选择** 页签，在列表里找到“我的第一个净水 Mod”并激活它。
3. 使用该世界创建一名新角色进入游戏：
    - 看一眼消息栏（按 `P` 可翻看历史消息），你会看到 `"我的第一个 Mod 已经生效啦！"`。
    - 捡一块石头和一块废金属（或按调试菜单生成材料），按 `&` 打开制作菜单，搜“幸运净水吊坠”将它制作出来。
    - 按 `a` 选择激活吊坠里的“摸一下吊坠”，消息栏会亮起绿色提示 `"吊坠微微发热，你已累计祈愿 1 次。"`。
    - 保存并退出到主菜单，重新读档进入：你会发现欢迎语不会重复刷屏，再次摸吊坠时计数直接涨到了 `2`！

### 无窗口快速体检

如果你编译或下载了无界面的命令行校验程序 `ccb_headless`，不用每次开窗口点菜单，在终端里两秒钟就能测完语法、字段合法性与 Mod 挂载：

```sh
# validation: lua-headless-verify
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

这两条命令加起来是最省时间的改码体检套餐：

- `--verify-only`：加载并校验基础游戏数据完整性，成功后以状态码 `0` 退出。
- `--check-mods <mod_id...>`：在不启动图形窗口的情况下发现、解析并完整执行指定 Mod 的 `mod.lua`、`*.data.lua` 与 `main.lua` 注册事务。只要有任何字段名拼错、材质 ID 不存在或 Lua 语法错误，终端会直接打印出错文件名与行号并返回非零退出码。

因为 `--check-mods` 只验证静态加载阶段，不会真正创建地图和主角，所以不会触发 `world_ready` 回调。想连开局事件和世界运行一起跑几回合冒烟测试，可以指定随机种子模拟 20 回合：

```sh
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-mod-check/
```

### 查看报错与日志

刚开始写 Lua 时难免手滑写错单词，CCB 的错误隔离机制会帮你兜底：

- **加载期写错字段**：游戏会弹出清晰的错误提示，指明是哪个 Mod、哪个文件、哪条物品或配方的哪个字段被拒绝，不会把半截脏数据带进存档。
- **运行期回调出错**：某次点击物品触发了 Lua 报错（例如访问了 `nil` 变量）时，引擎只会中止当前这次回调并在消息栏提示错误，游戏主循环不会闪退。
- **详细堆栈位置**：打开用户目录下 `config/debug.log`，搜索你的 Mod ID（如 `my_first_mod`）即可看到完整的 Lua 调用栈与行号。后续工程进阶篇还会教你开启游戏内脚本控制台与免重启热重载（详见[调试、热重载、补全与测试](debugging-and-testing.md)）。

## 拆分多文件结构

当你的 Mod 从一件吊坠扩展到十几件工具和几套机制时，把所有代码堆在同一个 `main.lua` 里会越来越难找。这时只需按“静态内容”和“动态逻辑”新建两个子目录，用标准的 `require` 串起来即可：

```text
my_first_mod/
├── mod.lua                 -- Mod 名称、依赖与加载开关
├── main.lua                -- 总装入口：注册 handler、订阅事件、汇总模块
├── content/
│   └── charm.lua           -- 导出 register(ccb)，集中放 Item 与 Recipe
└── runtime/
    └── behaviour.lua       -- 导出 welcome(event) 与 use_charm(context)
```

拆分后，`main.lua` 会变成一张一目了然的“接线总表”：

```lua
local ccb = require("ccb")
-- require 默认从当前 Mod 根目录解析 content/charm.lua 与 runtime/behaviour.lua
local charm_content = require("content.charm")
local behaviour = require("runtime.behaviour")

-- 集中登记运行时回调函数与世界就绪事件（载荷版本均设为 1）
ccb.runtime.handler("my_mod_welcome", behaviour.welcome, 1)
ccb.runtime.handler("my_mod_use_charm", behaviour.use_charm, 1)
ccb.runtime.on("world_ready", "my_mod_welcome")

-- 调用子模块一次性提交所有静态物品与配方草稿
charm_content.register(ccb)
```

如果你想参考现成的完整工程，可以直接对照：

- 文档仓库配套示例：`examples/complete-lua-mod/`（极简双文件）与 `examples/lua-tutorial-mod/`（完整分层工程）。
- 游戏源码内置范例：`data/mods/Lua_First_Example/`。
- API 字典备查：[入口与基础类型](../api/lua/v1/reference/entrypoint-and-core.md) · [定义游戏内容](../api/lua/v1/reference/content.md) · [常用写法速查](../api/lua/v1/cheatsheet.md)。

## 下一步学什么

跑通第一个 Mod 后，推荐按顺序继续下面三章，打牢工程基础与批量内容开发：

- **[Mod 目录与加载规则](layout-and-loading.md)**：彻底搞懂多文件包结构、`mod.lua` 依赖与冲突排序，以及加载期注册与运行期存档的安全边界。
- **[修改原版与多语言](editing-vanilla-and-i18n.md)**：学习用 `copy_from` 与增量 `inheritance` 无损微调原版数值，以及导出 `.po` 多语言翻译词条。
- **[普通物品、工具与批量配置](content-data-lua.md)**：开启 `ordered_data_files = true`，用 `.data.lua` 批量注册材料、电池充能工具与物品分类，并掌握物理单位换算。
