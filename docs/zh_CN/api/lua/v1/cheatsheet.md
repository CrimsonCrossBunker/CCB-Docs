---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: api.lua.v1.cheatsheet
title: Mod API 快速速查表（Cheatsheet）
language: zh_CN
status: active
doc_type: reference
audiences:
- mod-author
- api-user
- experienced-contributor
owners:
- CCB Lua API maintainers
reviewers:
- Documentation reviewers
- Lua API reviewers
review_interval_days: 30
last_human_reviewer: LYHGLYTX
source_paths:
- data/lua/types/ccb_platform_v1.d.lua
- data/lua/types/ccb_hooks.d.lua
source_symbols:
- CcbPlatformV1
- PlatformCanvasContext
- CcbSpaceApi
source_queries:
- require("ccb_hooks")
source_fingerprint: 3a3e74c01b5a23fefc835f487f9928b20b93bca76f3cc6cc16a07ed3f3a356b4
authority: api-contract
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 59b5d69b7f3bf21d244744d11ae2384961e1f9d1acb60d2c6a6490b4ad0e793e
prerequisites:
- api.lua.v1.index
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
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/api/lua/v1/cheatsheet/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/api/lua/v1/cheatsheet/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: data/lua/types/ccb_platform_v1.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_platform_v1.d.lua
- path: data/lua/types/ccb_hooks.d.lua
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/data/lua/types/ccb_hooks.d.lua
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28api.lua.v1.cheatsheet%29%3A+&body=Document+ID%3A+api.lua.v1.cheatsheet%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# Mod API 快速速查表

一页最常用的 Lua 写法，直接复制改改就能用。想看某个函数的完整参数列表，点每节末尾的字典链接。

> 返回 [Mod API 字典首页](index.md) · [按 A–Z 查全部类与函数](reference/class-index.md) · [游戏事件与钩子字典](hooks-reference.md) · [边做边学教程](../../../mods/index.md)

<a id="entrypoint-and-mod-lua"></a>

## 1. 建一个 Mod

新建一个文件夹，放 `main.lua`（必选）和 `mod.lua`（可选，用来填名称和依赖）：

```lua
-- mod.lua（可选：写 Mod 名字、版本和依赖）
local ccb = require("ccb")

return ccb.ModDefinition {
    id = "my_mod",
    name = ccb.content.text("我的第一个 Mod"), -- 支持多语言翻译的文字
    version = "0.1.0",
    dependencies = { "ccb" },
    ordered_data_files = true, -- 开启后会自动加载 *.data.lua 静态配置
}
```

```lua
-- main.lua（必需：写动态效果）
local ccb = require("ccb")
assert(ccb.platform_version == 1) -- 确认游戏版本兼容
```

- `ccb` 顶层一共 **10** 个字段：
  - **7 个核心功能入口**：`ccb.content`（加内容）、`ccb.services`（操作游戏世界）、`ccb.state`（跨存档保存数据）、`ccb.tasks`（定时任务）、`ccb.presentation`（弹选项框/输入框）、`ccb.runtime`（监听事件）、`ccb.dialogue`（写对话）。
  - **3 个基础/桥接字段**：`ccb.ModDefinition`（声明 Mod 元数据）、`ccb.platform_version`（固定为 `1`）、`ccb._hooks_native`（供 `ccb_hooks.lua` 内部使用，日常请调用 `require("ccb_hooks")`）。
- 详细字段见 [入口与核心类型](reference/entrypoint-and-core.md)。

<a id="content-builders-and-data-lua"></a>

## 2. 加物品、配方、怪物

静态配置放 `*.data.lua`（比如 `content/items.data.lua`），配方和动态效果放 `main.lua`：

```lua
-- content/items.data.lua（静态配置：定义一件物品）
local ccb = require("ccb")

ccb.content.define_item {
    id = "my_sensor",
    category = "tools",
    name = ccb.content.text("便携水质检测仪"),
    description = ccb.content.text("轻轻一按就能测水质的小工具。"),
    symbol = "?",
    color = "light_cyan",
    mass = "120 g",
    volume = "100 ml",
}
```

```lua
-- content/monsters.data.lua（静态配置：定义一种怪物）
local ccb = require("ccb")

ccb.content.define_monster {
    id = "my_scout_bot",
    name = ccb.content.text("巡逻小机器人"),
    description = ccb.content.text("一直在营地周围转悠的小铁盒。"),
    symbol = "r",
    color = "light_blue",
}
```

```lua
-- main.lua（动态效果：用链式写法加一个配方）
local ccb = require("ccb")

local recipe = ccb.content.Recipe {
    id = "my_sensor",
    result = "my_sensor",
    category = "CC_OTHER",
    subcategory = "CSC_OTHER_OTHER",
    skill = "fabrication",
    difficulty = 1,
    duration_moves = 500,
    autolearn = true,
}
recipe:component("scrap", 1) -- 需要 1 份废金属
ccb.content.add(recipe)
```

- 想修改原版或别的 Mod 的内容，用 `ccb.content.edit_item("id")`、`edit_recipe("id")` 等；存在就更新、没有就新建，用 `upsert_*`。
- 需要单复数翻译时，用 `ccb.content.plural_text("sensor", "sensors")`；更多写法见 [内容定义与构建器](reference/content.md) · [教程：加物品与配方](../../../mods/content-data-lua.md)。

<a id="services-quick-reference"></a>

## 3. 找玩家与发提示消息

```lua
local ccb = require("ccb")

local avatar = ccb.services.handles.avatar()
-- GameHandle 是游戏对象的“临时引用编号”，用前先检查 is_valid()
if not avatar:is_valid() then return end

local turn = ccb.services.turn() -- 当前是第几回合
ccb.services.message("欢迎回来！现在是第 " .. tostring(turn) .. " 回合。")
```

- `ccb.services.translate("文字")` 可以把文本交给翻译系统；`ccb.services.format(...)` 负责带占位符的文本拼接。
- 全部 68 个子模块用途一览见 [领域服务接口](reference/services.md)。

<a id="ccbresult-and-gamehandle"></a>

## 4. 改血量、状态、加 Buff

大多数操作函数会返回一个操作结果（`CcbResult`），先看 `res.ok` 是不是 `true` 再读 `res.value`：

```lua
-- 1) 读取状态并给所有部位回 10 点血
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

local snap = ccb.services.characters.snapshot(avatar)
if not snap.ok then return end -- 出错就直接返回，不崩溃

local healed = ccb.services.characters.heal_all(avatar, 10)
if healed.ok then
    ccb.services.message("感觉精神多了！")
end
```

```lua
-- 2) 给主角加一个持续 30 回合的状态效果
local eff_id = ccb.services.types.id("effect_type", "my_boost")
local dur = ccb.services.time.duration_from_turns(30)
ccb.services.effects.add(avatar, eff_id, dur, { intensity = 1 })
```

```lua
-- 3) 查附近怪物（这类查询成功时直接返回列表表，只在出错时才是 ok == false）
local page = ccb.services.creatures.nearby(avatar, { radius = 12, kind = "monster" })
if page.ok == false then return end
for _, entry in ipairs(page.items) do
    -- entry.handle 是该生物的临时引用编号
end
```

- 常用还有：`characters.heal(avatar, body_part, amount)`、`characters.damage(avatar, damage_type, amount)`、`effects.has(...)`、`effects.remove(...)`、`services.wounds`（伤口）、`services.needs`（饥饿/口渴/疼痛）。
- 各函数返回格式详见 [`ccb.services` 返回值与常见踩坑指南](reference/services-contracts.md)。

<a id="give-items-and-inventory"></a>

## 5. 给物品与查背包

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar:is_valid() then return end

-- 先拿到玩家脚下的位置，把物品刷到身边
local snap = ccb.services.creatures.snapshot(avatar)
if snap.ok then
    local item_id = ccb.services.types.id("itype", "my_sensor")
    ccb.services.world.spawn_item(snap.value.position, item_id, 1, true)
end

-- 看看玩家背包里有什么（limit 可选）
local inv = ccb.services.inventory_snapshot(avatar, 20)
if inv.ok then
    -- 读取 inv.value 里的物品列表
end

-- 查手里拿的物品，或者有没有穿着某件装备
local wielded = ccb.services.inventory.wielded(avatar)
local wearing = ccb.services.inventory.is_wearing(avatar, ccb.services.types.id("itype", "backpack"))
```

- 需要把某件物品从地上或容器挪到玩家背包时，用 `ccb.services.items.transfer(item_handle, from_holder, to_holder, qty)`；换武器或穿脱衣服用 `ccb.services.equipment.wield / wear / unequip`。

<a id="state-and-tasks"></a>

## 6. 存跨存档数据与定时触发

```lua
local ccb = require("ccb")

-- 跨存档保存数据：按“整个世界”或“当前角色”分开存
-- 可以存数字、文字、布尔值、坐标表和普通数组，但不要存 GameHandle（临时引用编号）
ccb.state.world.set("my_mod.counter", 1)
local count = ccb.state.world.get("my_mod.counter", 0) -- 第二个参数是默认值
ccb.state.character.set("visited", true)
local page = ccb.state.character.keys(nil, 50) -- 分页列出已存的键名

-- 定时任务：10 回合后执行 "my_timer_done"，存盘读盘后依然有效
local avatar = ccb.services.handles.avatar()
if avatar:is_valid() then
    local task_id = ccb.tasks.after(10, "my_timer_done", { step = 1 }, 1, "character", avatar)
    -- 不需要时可以随时取消：
    ccb.tasks.cancel(task_id)
end
```

- 周期性重复运行用 `ccb.tasks.every(interval_turns, handler_id, ...)`；其他辅助方法见 [状态、任务与界面表现](reference/state-tasks-presentation.md)。

<a id="presentation-and-canvas"></a>

## 7. 弹选项菜单、输入框

```lua
-- 弹一个选项框、输入框和确认框
local ccb = require("ccb")

local choice = ccb.presentation.choose("要怎么处理？", {
    { id = "yes", label = "继续" },
    { id = "no", label = "算了" },
})
local name = ccb.presentation.input_text("给小机器人起个名字", {})
local ok = ccb.presentation.confirm("确定要这么做吗？")
ccb.presentation.notice("操作完成！")
```

```lua
-- 自己画一个带关闭按钮的小画布窗口，并读取键盘/鼠标
ccb.presentation.canvas({ title = "Demo", width = 320, height = 200 }, function(ctx)
    if ctx:key_pressed("escape") then ctx:close() return end
    local mouse = ctx:mouse()
    ctx:rect(0, 0, 320, 200, 16, 20, 28, 255)
    ctx:text(12, 12, string.format("mouse: %d,%d", mouse.x, mouse.y), 255, 255, 255, 255)
    if ctx:button("close", "关闭", 12, 48, 80, 28, false) then ctx:close() end
end)
```

- `PlatformCanvasContext` 支持 `:is_open()`、`:close()`、`:key_down(key)`、`:key_pressed(key)`、`:mouse()`、`:rect(...)`、`:text(...)`、`:sprite(...)`、`:button(...)`。详情见 [状态、任务与界面表现](reference/state-tasks-presentation.md#platformcanvascontext)。

<a id="native-hooks-and-std"></a>

## 8. 监听事件与钩子

```lua
local ccb = require("ccb")

-- 1) 监听游戏自带事件（先注册回调名，再绑定事件）
ccb.runtime.handler("on_ready_greet", function()
    ccb.services.message("Mod 已就绪！")
end, 1)
ccb.runtime.on("world_ready", "on_ready_greet")
-- 监听引擎事件钩子（例如合成结束）：
ccb.runtime.handler("after_craft", function(payload)
    ccb.services.message("合成完成！")
end, 1)
ccb.runtime.hook("on_craft_result", "after_craft")
```

```lua
-- 2) 定义你自己的游戏事件钩子，方便别的 Mod 扩展或包一层逻辑
local hooks = require("ccb_hooks")

hooks.define {
    id = "my_mod:sample.greet",
    kind = "action", -- "action" | "query" | "event"
    params = { actor = "character?" },
    run = function(p)
        ccb.services.message("你好！")
    end,
}

hooks.wrap("my_mod:sample.greet", function(next_fn, p)
    return next_fn(p) -- 先调原来的逻辑，也可以前后加代码
end)

-- 等所有 Mod 加载完、钩子列表固定之后再调用：
hooks.call("my_mod:sample.greet", { actor = avatar }, { optional = true })
hooks.schedule(5, "my_mod:sample.greet", { actor = avatar })
```

- 自带实用小工具模块：`require("std.table")`、`require("std.math")`、`require("std.variables")`、`require("std.task_migrations")`。
- 所有 62 个引擎事件名见 [游戏事件与钩子字典](hooks-reference.md)。

<a id="dialogue"></a>

## 9. 写 NPC 对话

简单对话直接写在 `.data.lua` 静态配置里；需要根据游戏情况动态生成台词或选项，再在 `main.lua` 里用 `ccb.dialogue.register_topic`：

```lua
-- content/dialogue.data.lua（静态配置：定义对话节点）
local ccb = require("ccb")

ccb.content.define_dialogue_topic {
    id = "TALK_MY_GUIDE",
    line = ccb.content.text("你好，有什么需要帮忙的吗？"),
    replies = {
        { text = ccb.content.text("聊聊附近的情况"), success = { topic = "TALK_MY_GUIDE_INFO" } },
        { text = ccb.content.text("先这样，再见"), success = { topic = "TALK_DONE" } },
    },
}
```

```lua
-- main.lua（动态效果：用代码生成台词与回调）
local ccb = require("ccb")

ccb.dialogue.register_topic {
    id = "TALK_MY_DYNAMIC",
    dynamic_line = function(ctx)
        return "现在是第 " .. tostring(ccb.services.turn()) .. " 回合。"
    end,
    responses = {
        { text = "知道了", topic = "TALK_DONE" },
    },
}
```

- 想给原版 NPC 对话多加一个选项，用 `ccb.dialogue.extend_topic(...)`。详情见 [NPC 对话系统](reference/dialogue.md) · [静态对话与界面组件参考](reference/declarative-dialogue.md)。

<a id="cli-and-tooling"></a>

## 10. 命令行小工具（建项目与测试）

```sh
# 一键生成新 Mod 文件夹（带 VS Code 代码补全配置）
python3 tools/create_lua_mod.py /path/to/my_mod --template complete

# 刷新代码补全声明并做静态检查
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod \
  --declarations /path/to/ccb/data/lua/types/ccb_platform_v1.d.lua
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod

# 不开游戏窗口，快速检查 Mod 能不能正常跑
./ccb_headless --verify-only --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --seed 424242 --turns 20 --datadir data --user-dir /tmp/ccb-check/
./ccb_headless --list-hooks --json
```
