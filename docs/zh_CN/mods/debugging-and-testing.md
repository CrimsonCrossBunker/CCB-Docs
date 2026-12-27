---
# GENERATED FROM docs-catalog.yml. DO NOT EDIT THIS BLOCK.
id: mods.debugging-and-testing
title: 调试控制台、热重载、IDE 补全与自动化测试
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
- src/legacy_frontends/debug_console.cpp
- src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
- src/legacy_frontends/imgui/debug_console_lua_tab.cpp
- src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
- src/domains/systems/lua_error_log.h
- src/domains/systems/lua_error_log.cpp
- tools/lua_api/mod_sdk.py
- src/session/headless_main.cpp
source_symbols:
- LUA_ERROR_NOTIFY
- tab_hooks_view
- tab_lua_view
- tab_lua_errors_view
- requires_full_data_reload
- --list-hooks
- compare-release
source_queries: []
source_fingerprint: e4632b00ff8fc55c00faf983251f62eb592bb643072770682ab6808159a2e050
authority: source-and-tests
verified_commit: 190733344837853438b0954ab27d54926f060802
verified_at: '2026-12-27'
generated: false
generated_by: null
include_in_search: true
include_in_ai_index: true
translation_status: current
translation_stale_since: null
translation_source_fingerprint: 693f976d3e976ece3ff0f4522a8beaf027d2dd13cc9674ff2106bb45657edd13
prerequisites:
- mods.dialogue-and-mapgen
depends_on: []
redirect_from: []
supersedes: []
license: CC-BY-SA-3.0
attribution: CCB contributors; verified against Cataclysm-Cleanwater-Bomb source.
example_validation_ids:
- lua-sdk
- lua-mod-load
api_version: '1'
deprecated: false
deprecation_replacement: null
risk_group: mods
risk_level: normal
pending_source_pr: null
stale_reason: null
canonical_url: https://crimsoncrossbunker.github.io/CCB-Docs/mods/debugging-and-testing/
alternate_urls:
  zh: https://crimsoncrossbunker.github.io/CCB-Docs/mods/debugging-and-testing/
  en: https://crimsoncrossbunker.github.io/CCB-Docs/en/mods/debugging-and-testing/
  x-default: https://crimsoncrossbunker.github.io/CCB-Docs/mods/debugging-and-testing/
source_repository: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb
source_commit_url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/commit/190733344837853438b0954ab27d54926f060802
source_urls:
- path: src/legacy_frontends/debug_console.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/debug_console.cpp
- path: src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_hooks_tab.cpp
- path: src/legacy_frontends/imgui/debug_console_lua_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_lua_tab.cpp
- path: src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/legacy_frontends/imgui/debug_console_lua_errors_tab.cpp
- path: src/domains/systems/lua_error_log.h
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/lua_error_log.h
- path: src/domains/systems/lua_error_log.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/domains/systems/lua_error_log.cpp
- path: tools/lua_api/mod_sdk.py
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/tools/lua_api/mod_sdk.py
- path: src/session/headless_main.cpp
  url: https://github.com/CrimsonCrossBunker/Cataclysm-Cleanwater-Bomb/blob/190733344837853438b0954ab27d54926f060802/src/session/headless_main.cpp
documentation_issue_url: https://github.com/CrimsonCrossBunker/CCB-Docs/issues/new?title=docs%28mods.debugging-and-testing%29%3A+&body=Document+ID%3A+mods.debugging-and-testing%0ALanguage%3A+zh_CN%0AVerified+commit%3A+190733344837853438b0954ab27d54926f060802%0A%0ADescribe+the+documentation+problem%3A%0A
---

# 调试控制台、热重载、自动补全与检查工具

代码没按预期跑？别慌！CCB 自带一套好用的调试控制台——不用重启游戏就能看报错、现场试代码、一键刷新脚本。

写代码时随时翻字典：[速查表：命令行工具](../api/lua/v1/cheatsheet.md#cli-and-tooling) · [验证快速上手](../validation/quickstart.md)。

## 1. 打开游戏内调试控制台

打开游戏内的调试控制台后，写 Mod 最常用的就是下面这三个标签页：

### `Lua` 标签页（现场试代码 & 看状态）

- **直接跑多行脚本**：选好你的 Mod，写几行代码按 `Ctrl+Enter` 就能跑（按 `Ctrl+Up/Down` 可以翻最近 50 条历史）；面板里还自带 `Turn`、`Avatar`、`GC Info`、`Print Demo` 快捷小片段。
- **看输出结果**：`print(...)` 打印的文字和 `return` 返回的值会直接显示在下面（最多展示 16 个返回值、每个字符串最多 1024 字节、表最多 20 个原始字段；嵌套表只显示类型，不会触发 `__pairs` 或 `__tostring`——这只是显示上限，不影响你的脚本真正运行）。
- **一键刷新 & 体检**：顶部有 **`Reload Lua Mod scripts`** 热重载按钮；展开 `Runtime Health & Tasks` 可以看到每个 Mod 占了多少内存、注册了多少函数和钩子、还有几个定时任务在排队，还能点按钮手动清理内存（`Step` / `Full` GC）。下方表格会列出 `avatar` 和 `character` 的回合任务队列。
- **小提醒**：控制台里改了什么会**立刻生效**，中途报错不会退回；也别在重载过程中或递归执行时重复点运行。

### `Lua Errors` 标签页（看报错）

- **自动去重记录**：不管开没开 debug 模式，只要 Lua 出错了都会记在这里，相同的错会合并成一条，显示出错次数 `Count` 以及第一次/最近一次发生在第几回合。
- **筛选和复制**：可以按 Mod、阶段和关键词过滤；点中一条就能看到完整报错堆栈，还能直接点 `Copy This Error`、`Copy Report`（Markdown）、`Copy JSON` 发给朋友帮忙看，或者点 `Clear` 清空。
- **红色提醒徽标**：只要还有没清理的报错，控制台顶栏和 `Lua` 标签页上就会亮起一个红色的 `Lua Errors: N` 按钮，点一下立刻跳过去。

### `Hooks` 标签页（查事件有没有撞车）

- **单行实时算式**：选好 Mod，输入 `1 + 2` 之类的表达式回车就能算；勾上 `auto/turn` 还能每过一回合自动刷新结果。
- **钩子浏览器**：搜一下钩子名或 Mod 名，右边就能看到 `slot`、`owner_mod_id`、`when_owner_mod_id`、`run_owner_mod_id`、**`Sibling Conflicts`**（撞车警告）、**`Provider Chain`**（谁覆盖了谁）、**`Wrappers`**、**`Listeners`** 和 **`Params`**。
- **顺藤摸瓜**：点一下 `Filter in Trace`，就能直接跳到 Trace 标签页只看这个钩子的执行记录。

## 2. 怎么看懂一条报错 & 设置提醒方式

在 `Lua Errors` 里，每条记录都会把关键信息归在一起：`(mod_id, source, handler, error)`。排错时只要按顺序看三件事：

1. **哪个 Mod / 哪个文件第几行**（`source` 与报错文字里的行号）；
2. **在哪个回调里炸的**（`handler`）；
3. **出错原因**（比如 `attempt to index a nil value` 多半是忘了判空，或忘了检查 `is_valid()`）。

你还可以按喜好切换出错时的提醒方式——在 `Lua Errors` 标签页的 **Notify** 下拉框，或者游戏设置 `LUA_ERROR_NOTIFY` 里选：

| 设置值 | 界面名称 | 会发生什么 |
| --- | --- | --- |
| `popup`（默认） | Popup alert (deduplicated) | 弹窗提醒（同样的错不反复烦你） |
| `notice` | Notice + console badge | 左下角发一条消息 + 控制台红标提醒 |
| `silent`（也认 `record_only`） | Record only | 安静记到 `Lua Errors` 里，不打断游玩 |

用命令行跑自动测试（`ccb_headless`）时，永远不会弹出窗口卡住你。

### 排障样例 1：静态物品说明里误用了复数文字

在加载阶段看到下面这条报错时，说明把 `plural_text` 传进了只接受单数的 `description` 字段（核自 `item_builders.cpp`）：

```text
item description does not accept plural text
```

改成 `ccb.content.text(...)` 即可：

```lua
local charm = ccb.content.Item {
    id = "my_first_charm",
    -- 不要在这里写 plural_text
    description = ccb.content.text("用 Lua 亲手做出来的第一件小玩意。"),
}
```

### 排障样例 2：复用了过期或换世界后的 `GameHandle`

如果你把角色句柄存进了全局变量，读档或切换世界后再拿出来用，调用相关服务时会收到 `stale_world` 错误（核自 `lua_platform_handle.cpp`）：

```text
stale_world: GameHandle belongs to a different world generation
```

解决办法是**每次回调现取现查**，不要跨存档缓存句柄：

```lua
local ccb = require("ccb")
local avatar = ccb.services.handles.avatar()
if not avatar or not avatar:is_valid() then
    return
end
ccb.services.characters.heal_all(avatar, 5)
```

## 3. 不重启游戏：热重载你的脚本

改完 `main.lua` 或其他运行时脚本后，不用关掉游戏再开——点下面任意一个地方就能立刻刷新：

- **调试菜单 → 游戏 → Reload Lua Mod scripts**（也能直接在调试动作里搜索）。
- 调试控制台 **`Lua` 标签页** 顶部的 **`Reload Lua Mod scripts`** 按钮。

记住两条规则就好：

- 如果你**只改了脚本逻辑**，而且此刻没有 Mod 函数正在跑，热重载会立刻生效。
- 如果你**改了 `.data.lua` 等静态物品/配方定义**，控制台会提示 `requires_full_data_reload`——这时候重新加载世界或重启一次游戏就行。
- 热重载成功只说明新代码替换进去了，记得顺手瞄一眼消息日志和 `Lua Errors` 确认没报错。

## 4. 给 VS Code 配上自动补全和拼写检查

不想靠死记硬背函数名？用 `tools/lua_api/mod_sdk.py` 一键给你的 Mod 文件夹装好 LuaLS 类型提示：

```sh
# validation: lua-sdk
python3 tools/lua_api/mod_sdk.py init /path/to/my_mod
python3 tools/lua_api/mod_sdk.py check /path/to/my_mod
```

- `init` 会生成 `.ccb-sdk/ccb.lua`（复制自 `data/lua/types/ccb_platform_v1.d.lua`）、`.ccb-sdk/version.json`（带校验值）和 `.luarc.json`（设好 `runtime.version: "Lua 5.4"` 与 `workspace.library: [".ccb-sdk"]`）。
- 游戏更新到新版本后，先跑一下 `compare-release`，就能提前知道哪些函数签名变了：

```sh
python3 tools/lua_api/mod_sdk.py compare-release /path/to/my_mod \
    --declarations data/lua/types/ccb_platform_v1.d.lua
```

- 如果你的 Mod 用到了 `require("ccb_hooks")`，顺手把 CCB 的 `data/lua/types/ccb_hooks.d.lua` 也加进编辑器的 `workspace.library`，就能连钩子一起自动补全。

## 5. 用命令行自动检查（进阶）

`ccb_headless` 可以在不开窗口的情况下帮你跑一遍体检，支持下面这些参数（对应 `src/session/headless_main.cpp`）：

| 参数 | 作用 |
| --- | --- |
| `--verify-only` | 只检查数据和启动流程，不跑回合 |
| `--jsonverify` | 静态数据校验 |
| `--check-mods [mod...]` | 找到并检查指定的 Mod 能不能顺利加载 |
| `--list-hooks [--json] [mod...]` | 列出解析完的钩子列表（可选 JSON 格式） |
| `--seed <u64>` | 固定随机种子，方便每次复现同一局 |
| `--turns <n>` | 往后推进指定回合数 |
| `--datadir <dir>` | 指定 `data/` 文件夹位置 |
| `--user-dir <dir>` / `--userdir <dir>` | 指定包含 `mods/` 的用户目录 |
| `--help` / `-h` | 查看帮助 |

平时最常用的检查命令：

```sh
# validation: lua-mod-load
./ccb_headless --check-mods my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

```sh
# 固定种子多跑 50 回合，并导出钩子列表检查有没有冲突
./ccb_headless --seed 424242 --turns 50 --datadir data --user-dir /tmp/ccb-mod-check/
./ccb_headless --list-hooks --json my_first_mod --datadir data --user-dir /tmp/ccb-mod-check/
```

## 6. 两个顺手小工具

- **直接偷看存档里存了什么**：不用进游戏，查看 `lua_platform_world.json` 或角色存档里的 Mod 数据：
  `python3 tools/lua_api/inspect_state.py <save_file>`
- **导出待翻译文字**：从代码里的 `ccb.content.text` / `plural_text` 和 `ccb.services.translate` / `translate_plural` 提取翻译清单：
  `python3 tools/lua_api/extract_translations.py <mod_dir>`

---

恭喜你，7 章 CCB Mod 教程全部闯关成功！以后写代码时随时把 **[Mod API 字典总入口](../api/lua/v1/index.md)** 和 **[常用速查表](../api/lua/v1/cheatsheet.md)** 放手边查就行，祝你做出超好玩的 Mod！
